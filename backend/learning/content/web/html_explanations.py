"""Author text for the HTML presentations and notes."""
from pathlib import Path

from ..web_lessons import screen


def load_text():
    lessons = {}
    for section in Path(__file__).with_suffix('.txt').read_text(encoding='utf-8').strip().split('\n\n'):
        header, *rows = section.splitlines()
        if len(rows) % 3:
            raise ValueError(header)
        lessons[header[1:-1]] = {
            rows[i]: (rows[i + 1].split(' | '), rows[i + 2].split(' | '))
            for i in range(0, len(rows), 3)
        }
    return lessons


TEXT = load_text()
TABLE = '<table>\n  <tr><th>Course</th><th>Hours</th></tr>\n  <tr><td>HTML</td><td>12</td></tr>\n  <tr><td>CSS</td><td>20</td></tr>\n</table>'
EXAMPLES = {
    ('html-document', 'purpose'): ('<h1>Book Club</h1>\n<p>Read with us on Friday.</p>', ''),
    ('html-document', 'nesting'): ('<body>\n  <p>Read a book.</p>\n</body>', ''),
    ('html-text', 'article'): ('<h1>Book Club</h1>\n<h2>Meeting</h2>\n<p>We meet on Friday.</p>\n<h2>Books</h2>\n<p>Bring one book.</p>', ''),
    ('html-text', 'attributes'): ('<h2 id="books" class="section">Books</h2>\n<h2 id="time" class="section">Time</h2>', ''),
    ('html-paths', 'folders'): (
        '<pre>project/\n├── index.html\n├── pages/\n│   └── about.html\n└── images/\n    └── course.svg</pre>', '',
    ),
    ('html-paths', 'child'): ('<a href="pages/about.html">About the club</a>', ''),
    ('html-tables', 'data'): (TABLE, ''),
    ('html-tables', 'borders'): (TABLE.replace('<table>', '<table border="3">'), ''),
    ('html-forms', 'journey'): ('<form>\n  <label>Name <input name="name"></label>\n  <button type="submit">Join</button>\n</form>', ''),
    ('html-form-choices', 'upload'): (
        '<form method="post" enctype="multipart/form-data">\n'
        '  <label>Photo <input type="file" name="photo"></label>\n'
        '  <input type="hidden" name="course" value="html">\n'
        '  <button type="submit">Send</button>\n</form>', '',
    ),
}


def explain(lesson):
    slug = lesson['slug']
    intro = lesson['position'] == 0
    blocks = []
    for original in lesson['blocks']:
        key = original['key']
        if slug == 'html-text' and key == 'unordered':
            blocks.append(screen('lists', 'comparison', '', '',
                                 '<ul>\n  <li>Milk</li>\n  <li>Bread</li>\n</ul>',
                                 other_html='<ol>\n  <li>Open the recipe</li>\n  <li>Read the steps</li>\n</ol>'))
        block = {**original, 'config': dict(original['config'])}
        if (slug, key) in EXAMPLES:
            block['code'], css = EXAMPLES[slug, key]
            if css:
                block['config']['css'] = css
        if slug == 'html-tables':
            # Owner 2026-11-16: table lines come from the border attribute, no CSS in HTML lessons.
            block['code'] = block['code'].replace('<table>', '<table border="1">')
            for name in ('css', 'comparison_css'):
                block['config'].pop(name, None)
            if 'comparison_html' in block['config']:
                block['config']['comparison_html'] = block['config']['comparison_html'].replace('<table>', '<table border="1">')
        blocks.append(block)
    if {block['key'] for block in blocks} != TEXT[slug].keys():
        raise ValueError(f'Mismatched explanation keys for {slug}')
    separator = '\n\n' if intro else '\n'
    for block in blocks:
        ru, uz = TEXT[slug][block['key']]
        block.update(ru=separator.join(ru), uz=separator.join(uz))
    return {**lesson, 'blocks': blocks}
