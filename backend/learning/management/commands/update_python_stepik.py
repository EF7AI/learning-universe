"""Install Python task statements in the Stepik format (content/python/stepik/).

Usage: manage.py update_python_stepik [--lesson N]
Changes only the in-lesson exercises (config.inline_practice) and the homework instructions
with their teacher solutions. Theory, other blocks and access rules are untouched. Idempotent;
writes a JSON backup of every changed item first.
"""
from datetime import datetime

from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.content.python.stepik import LESSONS_READY
from learning.content.python_course import LESSONS
from learning.content.python_tasks import BY_SLUG, task_blocks
from learning.models import Content, TeacherTaskSolution


class Command(BaseCommand):
    help = 'Install Stepik-format Python exercises and homework.'

    def add_arguments(self, parser):
        parser.add_argument('--lesson', type=int, choices=LESSONS_READY)

    @transaction.atomic
    def handle(self, *args, **options):
        numbers = [options['lesson']] if options['lesson'] else LESSONS_READY
        for lesson in LESSONS:
            if lesson['number'] in numbers:
                inline = self.inline(lesson)
                homework = self.homework(BY_SLUG[f"python-lesson-{lesson['number']:02}-tasks"])
                self.stdout.write(self.style.SUCCESS(
                    f"Python {lesson['number']:02}: {inline} exercise blocks, {homework} homework tasks changed"))

    def inline(self, lesson):
        item = Content.objects.get(slug=lesson['slug'])
        wanted = {b['key']: b['config']['inline_practice'] for b in lesson['blocks'] if 'inline_practice' in b['config']}
        blocks = [b for b in item.blocks.filter(key__in=wanted) if b.config.get('inline_practice') != wanted[b.key]]
        if blocks:
            self.backup(item)
        for block in blocks:
            block.config = {**block.config, 'inline_practice': wanted[block.key]}
            block.full_clean()
            block.save(update_fields=['config'])
        return len(blocks)

    def homework(self, source):
        item = Content.objects.get(slug=source['slug'])
        wanted = {b['key']: b for b in task_blocks(source) if b['key'].endswith('-instructions')}
        tasks = {t['key']: t for t in source['tasks']}
        blocks = [b for b in item.blocks.filter(key__in=wanted) if b.config != wanted[b.key]['config']
                  or any(tr.text != wanted[b.key][tr.language] for tr in b.translations.all())]
        if blocks:
            self.backup(item)
        for block in blocks:
            data, task = wanted[block.key], tasks[block.key.replace('-instructions', '')]
            block.config = data['config']
            block.full_clean()
            block.save(update_fields=['config'])
            for tr in block.translations.all():
                tr.text = data[tr.language]
                tr.save(update_fields=['text'])
            solution = TeacherTaskSolution.objects.get(content=item, task_key=task['key'])
            solution.code, solution.files = task['solution'], task['solution_files']
            solution.full_clean()
            solution.save()
        return len(blocks)

    def backup(self, item):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = [item, *item.translations.all(), *TeacherTaskSolution.objects.filter(content=item)]
        for block in item.blocks.all():
            records.extend([block, *block.translations.all()])
        stamp = datetime.now().strftime('%Y%m%d-%H%M%S-%f')
        with (folder / f'{item.slug}-before-stepik-{stamp}.json').open('x', encoding='utf-8') as out:
            serializers.serialize('json', records, ensure_ascii=False, indent=2, stream=out)
