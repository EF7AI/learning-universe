"""Fill content/python/stepik/outputs.json with the real output of every author solution.

Run after editing lessonNN.txt; then review the diff and install with update_python_stepik.
"""
import json

from django.core.management.base import BaseCommand, CommandError

from learning.content.python.stepik import HERE, OUTPUTS_FILE
from learning.content.python.stepik.runner import run_all


class Command(BaseCommand):
    help = 'Run author solutions and store expected outputs of the Stepik-format tests.'

    def handle(self, *args, **options):
        results = run_all()
        failed = [f'{key}: {r.stderr.strip().splitlines()[-1]}' for key, rs in results.items() for r in rs if r.returncode]
        if failed:
            raise CommandError('Solutions failed:\n' + '\n'.join(failed))
        data = {key: [r.stdout for r in rs] for key, rs in results.items()
                if (HERE / f"lesson{int(key.split(':')[0]):02}.txt").exists()}
        OUTPUTS_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        self.stdout.write(self.style.SUCCESS(f'{len(data)} tasks, {sum(map(len, data.values()))} tests'))
