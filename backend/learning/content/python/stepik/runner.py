"""Runs author solutions only (build command and tests); student code never executes on the server."""
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from importlib import import_module
from pathlib import Path


def execute(code, stdin='', files=()):
    with tempfile.TemporaryDirectory(prefix='lu-stepik-') as directory:
        for f in files:
            Path(directory, f['name']).write_text(f['code'], encoding='utf-8')
        return subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', 'import sys;sys.path.insert(0,".");\n' + code], cwd=directory,
                              input=stdin, capture_output=True, text=True, encoding='utf-8', timeout=10)


def jobs(numbers=None):
    """[(key, task, solution, files)] for every task of the given lessons."""
    from . import SOURCES
    from learning.content.python_course import LESSONS
    from learning.content.python_tasks import COLLECTIONS
    out = []
    for lesson, collection in zip(LESSONS, COLLECTIONS):
        number = lesson['number']
        if number not in SOURCES or (numbers and number not in numbers):
            continue
        module = import_module(f'learning.content.python.lesson{number:02}')
        for block in lesson['blocks']:
            for item in block['config'].get('inline_practice', ()):
                files = getattr(module, 'SOLUTION_FILES', {}).get(item['id'], item.get('files', ()))
                out.append((f"{number}:{item['id']}", SOURCES[number]['inline'][item['id']], module.SOLUTIONS[item['id']], files))
        for item in collection['tasks']:
            out.append((f"{number}:{item['key']}", SOURCES[number]['homework'][item['key']], item['solution'], item['solution_files']))
    return out


def run_all(numbers=None):
    """{key: [CompletedProcess, ...]} — one result per test."""
    from . import runs
    todo = [(key, code, stdin, files) for key, task, solution, files in jobs(numbers) for code, stdin in runs(task, solution)]
    with ThreadPoolExecutor(min(6, os.cpu_count() or 2)) as pool:
        results = list(pool.map(lambda x: execute(*x[1:]), todo))
    out = {}
    for (key, *_), done in zip(todo, results):
        out.setdefault(key, []).append(done)
    return out
