"""OOP lesson 01 revision (2026-11-14): lesson texts/visuals, class practice, new homework.

Idempotent. Writes a JSON backup of the lesson and its task collection first.
Run AFTER update_oop_intro / group_oop_tasks (they restore the old version).
"""
import json
from datetime import datetime
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Content, ContentTranslation, LessonBlock, BlockTranslation, Subject, TeacherTaskSolution
from learning.content.oop import lesson01_revision as rev


def dump(item):
    return {'slug': item.slug, 'translations': list(item.translations.values('language', 'title', 'summary')),
            'blocks': [dict(key=b.key, kind=b.kind, position=b.position, code=b.code, config=b.config,
                            correct_answer=b.correct_answer, visualization=b.visualization,
                            translations=list(b.translations.values('language', 'text', 'hint'))) for b in item.blocks.all()],
            'solutions': list(item.teacher_solutions.values('task_key', 'code'))}


def write_blocks(item, blocks):
    item.blocks.all().delete()
    for position, data in enumerate(blocks, 1):
        b = LessonBlock(content=item, position=position, **{k: data[k] for k in ('key', 'kind', 'code', 'config', 'correct_answer', 'visualization')})
        b.full_clean(); b.save()
        for language in ('ru', 'uz'):
            BlockTranslation.objects.create(block=b, language=language, text=data[language], hint=data['hint_' + language])


class Command(BaseCommand):
    help = 'Install the revised OOP lesson 01, its class practice and new homework.'

    @transaction.atomic
    def handle(self, *args, **options):
        subject = Subject.objects.get(slug='oop')
        lesson = Content.objects.get(slug=rev.LESSON['slug'])
        homework = Content.objects.get(slug=rev.HOMEWORK_SLUG)
        folder = Path(settings.BASE_DIR) / 'local-backups'; folder.mkdir(exist_ok=True)
        stamp = datetime.now().strftime('%Y%m%d-%H%M%S-%f')
        (folder / f'oop-lesson01-before-revision-{stamp}.json').write_text(
            json.dumps({'lesson': dump(lesson), 'homework': dump(homework)}, ensure_ascii=False, indent=2))

        for language, data in (('ru', rev.LESSON['ru']), ('uz', rev.LESSON['uz'])):
            ContentTranslation.objects.update_or_create(content=lesson, language=language, defaults=data)
        write_blocks(lesson, rev.LESSON['blocks'])

        practice, _ = Content.objects.get_or_create(slug=rev.PRACTICE_SLUG, defaults={
            'subject': subject, 'kind': 'exercise', 'position': 41, 'published': True, 'is_example': True})
        for item, title, summary, tasks in ((practice, rev.PRACTICE_TITLE, rev.PRACTICE_SUMMARY, rev.PRACTICE),
                                            (homework, rev.HOMEWORK_TITLE, rev.HOMEWORK_SUMMARY, rev.HOMEWORK)):
            for i, language in enumerate(('ru', 'uz')):
                ContentTranslation.objects.update_or_create(content=item, language=language,
                                                            defaults={'title': title[i], 'summary': summary[i]})
            write_blocks(item, rev.collection_blocks(tasks))
            item.related.add(lesson)
            item.teacher_solutions.all().delete()
            for t in tasks:
                s = TeacherTaskSolution(content=item, task_key=t['key'], code=t['solution'], files=[])
                s.full_clean(); s.save()
        self.stdout.write(self.style.SUCCESS(
            f"oop-class-instance: {len(rev.LESSON['blocks'])} blocks; {rev.PRACTICE_SLUG}: {len(rev.PRACTICE)} tasks; "
            f"{rev.HOMEWORK_SLUG}: {len(rev.HOMEWORK)} new tasks with teacher solutions"))
