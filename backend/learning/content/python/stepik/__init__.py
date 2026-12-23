"""Task statements in the Stepik format (owner, 2026-12-23).

Every task: title, statement, «Формат входных данных», «Формат выходных данных», optional «Примечание»
and tests («Тестовые данные»): 3 or more, or a single one when the program reads nothing.
Texts are our own; only the layout and the terms follow Stepik.

Source: lessonNN.txt (compact format, see parse()) or lessonNN.py (lesson 02). Expected outputs of the
.txt lessons live in outputs.json: `manage.py build_python_stepik` runs the author's solutions and writes it;
learning/test_python_stepik.py runs them again and compares.
"""
import ast
import json
from importlib import import_module
from pathlib import Path

HERE = Path(__file__).parent
LESSONS_READY = tuple(n for n in range(1, 24)
                      if (HERE / f'lesson{n:02}.txt').exists() or (HERE / f'lesson{n:02}.py').exists())
OUTPUTS_FILE = HERE / 'outputs.json'
OUTPUTS = json.loads(OUTPUTS_FILE.read_text(encoding='utf-8')) if OUTPUTS_FILE.exists() else {}
LABELS = {'ru': ('Формат входных данных', 'Формат выходных данных', 'Примечание'),
          'uz': ('Kiruvchi maʼlumotlar formati', 'Chiquvchi maʼlumotlar formati', 'Eslatma')}
NOTHING = ('На вход программе ничего не подаётся.', 'Dasturga hech narsa berilmaydi.')
AS_TOLD = ('Программа должна вывести текст в соответствии с условием задачи.', 'Dastur masala shartiga mos matnni chiqarishi kerak.')
GIVEN = {
    'int': ('На вход программе подаётся одно целое число.', 'Dasturga bitta butun son beriladi.'),
    'n': ('На вход программе подаётся одно натуральное число `n`.', 'Dasturga bitta natural son `n` beriladi.'),
    'int2': ('На вход программе подаются два целых числа, каждое на отдельной строке.', 'Dasturga ikkita butun son beriladi, har biri alohida qatorda.'),
    'int3': ('На вход программе подаются три целых числа, каждое на отдельной строке.', 'Dasturga uchta butun son beriladi, har biri alohida qatorda.'),
    'int4': ('На вход программе подаются четыре целых числа, каждое на отдельной строке.', 'Dasturga to‘rtta butun son beriladi, har biri alohida qatorda.'),
    'nseq': ('На первой строке подаётся натуральное число `n`, затем `n` целых чисел, каждое на отдельной строке.', 'Birinchi qatorda natural son `n`, keyin `n` ta butun son beriladi, har biri alohida qatorda.'),
    'zero': ('На вход программе подаются целые числа, каждое на отдельной строке. Последнее число — `0`.', 'Dasturga butun sonlar beriladi, har biri alohida qatorda. Oxirgi son — `0`.'),
    'word': ('На вход программе подаётся одно слово.', 'Dasturga bitta so‘z beriladi.'),
    'word2': ('На вход программе подаются два слова, каждое на отдельной строке.', 'Dasturga ikkita so‘z beriladi, har biri alohida qatorda.'),
    'line': ('На вход программе подаётся одна строка текста.', 'Dasturga bitta matn qatori beriladi.'),
    'nums': ('На вход программе подаётся одна строка — целые числа, разделённые пробелом.', 'Dasturga bitta qator — bo‘shliq bilan ajratilgan butun sonlar beriladi.'),
    'words': ('На вход программе подаётся одна строка — слова, разделённые пробелом.', 'Dasturga bitta qator — bo‘shliq bilan ajratilgan so‘zlar beriladi.'),
}
TYPES = {'str': ('строка', 'satr'), 'int': ('целое число', 'butun son'), 'num': ('число', 'son'), 'any': ('любое значение', 'istalgan qiymat'),
         'ints': ('список целых чисел', 'butun sonlar ro‘yxati'), 'nums': ('список чисел', 'sonlar ro‘yxati'),
         'words': ('список строк', 'satrlar ro‘yxati'), 'list': ('список', 'ro‘yxat'),
         'dict': ('словарь', 'lug‘at'), 'dicts': ('список словарей', 'lug‘atlar ro‘yxati'), 'set': ('множество', 'to‘plam'),
         '*int': ('любое количество целых чисел', 'istalgan miqdordagi butun sonlar'), '*str': ('любое количество строк', 'istalgan miqdordagi satrlar'),
         '*any': ('любое количество значений', 'istalgan miqdordagi qiymatlar'),
         '**': ('любое количество именованных аргументов', 'istalgan miqdordagi nomlangan argumentlar')}


def t(title, text, given, result, tests, note=None, solution=None):
    """title/text/given/result/note: (ru, uz). tests: [(input, output), ...]. solution: only when the old one changes."""
    return dict(title=title, text=text, given=given, result=result, tests=tests, note=note, solution=solution, calls=False)


def pair(text):
    ru, uz = text.split(' || ')
    return ru.strip(), uz.strip()


def statement(ru, uz):
    """Lower-case start → «Напишите программу, которая …»; «=f(x) …» → «Напишите функцию …»; else as written.
    Extra sentences follow « // »."""
    (ru, *ru_more), (uz, *uz_more) = ru.split(' // '), uz.split(' // ')
    if ru.startswith('='):
        name, ru = ru[1:].split(') ', 1)
        ru, uz = f'Напишите функцию `{name})`, которая {ru}.', f'{uz} `{name})` funksiyasini yozing.'
    elif ru[0].islower():
        ru, uz = f'Напишите программу, которая {ru}.', f'{uz} dastur yozing.'
    return ' '.join([ru, *ru_more]), ' '.join([uz, *uz_more])


def given(text):
    if text in GIVEN:
        return GIVEN[text]
    if text.startswith('f '):  # f name:type name:type → arguments of a function
        args = [a.rsplit(':', 1) for a in text[2:].split()]
        if not args:
            return 'Функция не принимает аргументов.', 'Funksiya argument olmaydi.'
        out = []
        for i, (one, many) in enumerate((('Функция принимает аргумент', 'Функция принимает аргументы'), ('Funksiya argument oladi', 'Funksiya argumentlar oladi'))):
            out.append(f"{one if len(args) == 1 else many}: " + ', '.join(f'`{n}` — {TYPES[k][i]}' for n, k in args) + '.')
        return tuple(out)
    many = text.startswith('+ ')
    ru, uz = pair(text[2:] if many else text)
    if ru[0].isupper():
        return ru, uz
    return f"На вход программе {'подаются' if many else 'подаётся'} {ru}.", f'Dasturga {uz} beriladi.'


def result(text):
    for mark, ru_start, uz_end in (('ret ', 'Функция должна вернуть', 'qaytarishi kerak'), ('out ', 'Функция должна вывести', 'chiqarishi kerak')):
        if text.startswith(mark):
            ru, uz = pair(text[4:])
            return f'{ru_start} {ru}.', f'Funksiya {uz} {uz_end}.'
    ru, uz = pair(text)
    return (ru, uz) if ru[0].isupper() else (f'Программа должна вывести {ru}.', f'Dastur {uz} chiqarishi kerak.')


def parse(text, number):
    """@ key | ru title | uz title · r/u statement · < given · > result · ! note · t inputs · c calls · s solution lines."""
    groups, group, task, code = {'inline': {}, 'homework': {}}, 'inline', None, None
    raw = []
    for line in text.splitlines():
        if line == '# HOMEWORK':
            group = 'homework'
        elif line.startswith('@ '):
            key, ru, uz = [x.strip() for x in line[2:].split(' | ')]
            task = dict(group=group, key=key, title=(ru, uz), code=None)
            raw.append(task)
            code = None
        elif code is not None:
            code.append(line)
        elif line == 's':
            code = task['code'] = []
        elif line.strip():
            mark, value = line[0], line[2:]
            if mark not in 'ru<>!tc' or mark in task:
                raise ValueError(f'Lesson {number}, {task["key"]}: bad line {line!r}')
            task[mark] = value
    for r in raw:
        tests, calls = r.get('t'), r.get('c')
        inputs = [x.replace('\\n', '\n') + ('' if calls else '\n') for x in (calls or tests).split(' ;; ')] if (calls or tests) else ['']
        outputs = OUTPUTS.get(f"{number}:{r['key']}", [])
        outputs = [o for o in outputs] + [''] * (len(inputs) - len(outputs))
        item = t(r['title'], statement(r['r'], r['u']), given(r['<']) if '<' in r else NOTHING,
                 result(r['>']) if '>' in r else AS_TOLD, list(zip(inputs, outputs)),
                 pair(r['!']) if '!' in r else None, '\n'.join(r['code']).strip() if r['code'] else None)
        item['calls'] = bool(calls)
        groups[r['group']][r['key']] = item
    return groups


def definitions(code):
    """Only imports and functions of an old solution (its demo calls are replaced by the tests)."""
    lines, keep = code.split('\n'), []
    for node in ast.parse(code).body:
        if isinstance(node, (ast.FunctionDef, ast.Import, ast.ImportFrom)):
            keep.append('\n'.join(lines[node.lineno - 1:node.end_lineno]))
    return '\n\n'.join(keep)


def full_solution(task, old):
    """Teacher's answer. For a function: its code and the first call of the table."""
    if not task['calls']:
        return task['solution'] or old
    return (task['solution'] or definitions(old)) + '\n\n' + task['tests'][0][0]


def runs(task, solution):
    """[(code, stdin)] for every test."""
    if not task['calls']:
        return [(solution, value) for value, _ in task['tests']]
    body = solution[:-len(task['tests'][0][0])]
    return [(body + call, '') for call, _ in task['tests']]


def prompt(task, language):
    i = ('ru', 'uz').index(language)
    given_label, result_label, note = LABELS[language]
    parts = [task['text'][i], f"**{given_label}**\n{task['given'][i]}", f"**{result_label}**\n{task['result'][i]}"]
    if task['note']:
        parts.append(f"**{note}.** {task['note'][i]}")
    return '\n\n'.join(parts)


def public_tests(task):
    return [{'call' if task['calls'] else 'input': value, 'output': output} for value, output in task['tests']]


def load(number):
    if (HERE / f'lesson{number:02}.txt').exists():
        return parse((HERE / f'lesson{number:02}.txt').read_text(encoding='utf-8'), number)
    if number in LESSONS_READY:
        module = import_module(f'{__name__}.lesson{number:02}')
        return {'inline': module.INLINE, 'homework': module.HOMEWORK}
    return None


SOURCES = {number: load(number) for number in LESSONS_READY}


def public_fields(task):
    value = task['tests'][0][0]
    return dict(title_ru=task['title'][0], title_uz=task['title'][1], prompt_ru=prompt(task, 'ru'), prompt_uz=prompt(task, 'uz'),
                tests=public_tests(task), expected_output=task['tests'][0][1]), None if task['calls'] or not value else value


def apply_inline(lessons):
    """Rewrite in-lesson exercises in place (called once by python_course)."""
    for lesson in lessons:
        source = SOURCES.get(lesson['number'])
        if not source:
            continue
        solutions = import_module(f"learning.content.python.lesson{lesson['number']:02}").SOLUTIONS
        left = set(source['inline'])
        for block in lesson['blocks']:
            for item in block['config'].get('inline_practice', ()):
                task = source['inline'][item['id']]
                left.discard(item['id'])
                fields, stdin = public_fields(task)
                item.update(fields)
                item.pop('sample_input', None)
                if stdin:
                    item['sample_input'] = stdin
                solutions[item['id']] = full_solution(task, solutions[item['id']])
        if left:
            raise ValueError(f"Lesson {lesson['number']}: unknown exercises {sorted(left)}")


def apply_homework(number, tasks):
    """Rewrite the seven homework tasks of one lesson (tasks already have keys)."""
    source = SOURCES.get(number)
    if not source:
        return
    for item in tasks:
        task = source['homework'][item['key']]
        fields, stdin = public_fields(task)
        item.update(fields, sample_input=stdin, solution=full_solution(task, item['solution']))
