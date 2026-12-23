"""Stepik-style statements: every published test must match the real output of the author's solution."""
import re

from django.core.exceptions import ValidationError
from django.test import SimpleTestCase
from .content.python.stepik import LABELS, LESSONS_READY, NOTHING, SOURCES, prompt
from .content.python.stepik.runner import jobs, run_all
from .python_content import validate_tests


class StepikFormatTests(SimpleTestCase):
    def test_all_lessons_and_tasks_are_covered(self):
        self.assertEqual(LESSONS_READY, tuple(range(1, 24)))
        self.assertEqual(len(jobs()), 306 + 161)
        self.assertTrue(all(len(source['homework']) == 7 for source in SOURCES.values()))

    def test_every_output_matches_the_solution(self):
        results = run_all()
        for key, task, _, _ in jobs():
            with self.subTest(task=key):
                self.assertEqual([r.returncode for r in results[key]], [0] * len(task['tests']), results[key][0].stderr)
                self.assertEqual([r.stdout for r in results[key]], [output for _, output in task['tests']])

    def test_three_different_tests_unless_nothing_is_read(self):
        for key, task, _, _ in jobs():
            with self.subTest(task=key):
                values = [value for value, _ in task['tests']]
                self.assertEqual(len(set(values)), len(values))
                if task['given'] == NOTHING:
                    self.assertEqual(values, [''])
                else:
                    self.assertGreaterEqual(len(values), 3)

    def test_statement_layout(self):
        for key, task, _, _ in jobs():
            for language in ('ru', 'uz'):
                text = prompt(task, language)
                with self.subTest(task=key, language=language):
                    for label in LABELS[language][:2]:
                        self.assertIn(f'\n\n**{label}**\n', text)
                    self.assertEqual(text.count('`') % 2, 0)
                    self.assertNotRegex(re.sub(r'`[^`]*`', '`', text), r' //|\|\||\.\.(?!\.)|  ')

    def test_bad_tests_are_rejected(self):
        for bad in ([], [{'input': ''}], [{'input': '1', 'output': 2}], [{'input': '', 'output': '', 'solution': 'x'}]):
            with self.assertRaises(ValidationError):
                validate_tests(bad)
