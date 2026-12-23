"""Task statements in the Stepik format (owner, 2026-12-23).

Every task: title, statement, «Формат входных данных», «Формат выходных данных», optional «Примечание»
and at least 3 tests («Тестовые данные»). One module per lesson (lessonNN.py) with two dicts:
  INLINE   - in-lesson exercises, by exercise id
  HOMEWORK - «Задачи», by task key (task-01 … task-07)
Texts are our own; only the layout and the terms follow Stepik. Every test output is checked
by running the solution (learning/test_python_stepik.py).
"""
from importlib import import_module

LESSONS_READY = (2,)
LABELS = {'ru': ('Формат входных данных', 'Формат выходных данных', 'Примечание'),
          'uz': ('Kiruvchi maʼlumotlar formati', 'Chiquvchi maʼlumotlar formati', 'Eslatma')}


def t(title, text, given, result, tests, note=None, solution=None):
    """title/text/given/result/note: (ru, uz). tests: [(input, output), ...]. solution: only when the old one changes."""
    return dict(title=title, text=text, given=given, result=result, tests=tests, note=note, solution=solution)


def prompt(task, language):
    i = ('ru', 'uz').index(language)
    given, result, note = LABELS[language]
    parts = [task['text'][i], f"**{given}**\n{task['given'][i]}", f"**{result}**\n{task['result'][i]}"]
    if task['note']:
        parts.append(f"**{note}.** {task['note'][i]}")
    return '\n\n'.join(parts)


def public_tests(task):
    return [dict(input=given, output=result) for given, result in task['tests']]


def load(number):
    return import_module(f'{__name__}.lesson{number:02}') if number in LESSONS_READY else None


def apply_inline(lessons):
    """Rewrite in-lesson exercises in place (called once by python_course)."""
    for lesson in lessons:
        source = load(lesson['number'])
        if not source:
            continue
        module = import_module(f"learning.content.python.lesson{lesson['number']:02}")
        left = dict(source.INLINE)
        for block in lesson['blocks']:
            for item in block['config'].get('inline_practice', ()):
                task = left.pop(item['id'])
                item.update(title_ru=task['title'][0], title_uz=task['title'][1], prompt_ru=prompt(task, 'ru'),
                            prompt_uz=prompt(task, 'uz'), tests=public_tests(task), expected_output=task['tests'][0][1])
                item.pop('sample_input', None)
                if task['tests'][0][0]:
                    item['sample_input'] = task['tests'][0][0]
                if task['solution']:
                    module.SOLUTIONS[item['id']] = task['solution']
        if left:
            raise ValueError(f"Lesson {lesson['number']}: unknown exercises {sorted(left)}")


def apply_homework(number, tasks):
    """Rewrite the seven homework tasks of one lesson (tasks already have keys)."""
    source = load(number)
    if not source:
        return
    for item in tasks:
        task = source.HOMEWORK[item['key']]
        item.update(title_ru=task['title'][0], title_uz=task['title'][1], prompt_ru=prompt(task, 'ru'),
                    prompt_uz=prompt(task, 'uz'), tests=public_tests(task),
                    sample_input=task['tests'][0][0] or None, expected_output=task['tests'][0][1])
        if task['solution']:
            item['solution'] = task['solution']
