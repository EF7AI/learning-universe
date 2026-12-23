"""Stepik-style statements: every published test must match the real output of the solution."""
from importlib import import_module
from django.core.exceptions import ValidationError
from django.test import SimpleTestCase
from .content.python.stepik import LABELS, LESSONS_READY
from .content.python_course import LESSONS
from .content.python_tasks import COLLECTIONS
from .python_content import validate_tests
from .test_python_continuation import execute_lesson


class StepikFormatTests(SimpleTestCase):
    def check_task(self, item, solution, files):
        self.assertGreaterEqual(len(item['tests']), 3)
        self.assertEqual(len({(x['input'], x['output']) for x in item['tests']}), len(item['tests']))
        for language in ('ru', 'uz'):
            self.assertTrue(item['title_' + language])
            for label in LABELS[language][:2]:
                self.assertIn(f'**{label}**\n', item['prompt_' + language])
        for test in item['tests']:
            run = execute_lesson(solution, test['input'], files)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(run.stdout, test['output'])

    def test_inline_exercises(self):
        for lesson in LESSONS:
            if lesson['number'] not in LESSONS_READY:
                continue
            module = import_module(f"learning.content.python.lesson{lesson['number']:02}")
            for block in lesson['blocks']:
                for item in block['config'].get('inline_practice', ()):
                    with self.subTest(lesson=lesson['number'], task=item['id']):
                        files = getattr(module, 'SOLUTION_FILES', {}).get(item['id'], item.get('files', ()))
                        self.check_task(item, module.SOLUTIONS[item['id']], files)

    def test_homework(self):
        for collection in COLLECTIONS:
            if collection['number'] in LESSONS_READY:
                for item in collection['tasks']:
                    with self.subTest(lesson=collection['number'], task=item['key']):
                        self.check_task(item, item['solution'], item['solution_files'])

    def test_fewer_than_three_tests_are_rejected(self):
        with self.assertRaises(ValidationError):
            validate_tests([{'input': '', 'output': '1\n'}] * 2)
