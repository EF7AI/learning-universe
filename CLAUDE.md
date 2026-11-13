# Learning Universe — context for Claude Code

Read `AGENTS.md` first (project rules and the full history of approved decisions), then the latest entries of `docs/PROGRESS.md`.

## Who and what
- Owner: a backend teacher at a training centre. The site is his classroom tool + students' self-study (RU and Uzbek Latin).
- Course order: HTML0 (free) → HTML 01–06 → CSS → Bulma → Python 01–23 → OOP 01–05 → Django. 96 sessions × 2h (~6 reserve).
- Built earlier with Codex. The full Codex session was read on 2026-11-14 (chatgpt.com/s/cx_6af7542f13cc8191ad54ea776e5e82b0) — no need to re-read it; its decisions are below and in AGENTS.md.

## How the owner wants lessons written
- His own RU Google Slides are the base and may be copied; make them clearer, not fancier.
- No philosophy. "**Term** (plain words in brackets)", then code, then result. «Запомните…» hooks where things get confused.
- Code examples use simple English text; prose is RU/UZ. No CSS in HTML lessons' examples (except given table borders).
- Lesson «Практика» = class work. Section «Задачи» = homework and must be DIFFERENT tasks (Evol-style: realistic page, short statement, «Помощь: теги»).
- OOP is considered good — do not touch.
- Python: content/order from Stepik «Поколение Python», explanation style of the OOP PDF. Known gaps: `for` over strings, slicing.
- Django: rebuild by the 23 Uzbek "iteration" slides (5 basics + 7 blog + 11 e-commerce); the owner is still learning Django himself, so lessons must be step-by-step. Not started yet — needs his go-ahead per part.

## Sources (local, gitignored)
- `source-materials/slides/ru/*.pdf` — 48 RU slide decks (html, css, python, oop, django); manifest `docs/source-manifest.json`.
- `source-materials/slides/uz/*.pdf|txt` — 23 UZ Django decks; manifest `docs/source-manifest-uz.json`.
- Render a PDF page for viewing: `swift` + PDFKit (no poppler installed); see the HTML audit in PROGRESS for the approach.

## Status (2026-11-14)
- HTML 01–06 audited against slides and extended (text formatting, comments, lorem, target, semantic tags on the owner's logoipsum mock-up, login form). Commands: `update_html_additions`, `update_html_homework --lesson N`.
- All 30 HTML homework tasks redesigned (`content/web/html_homework_v2.py`).
- CSS (owner-approved scope 2026-11-14, see PROGRESS): lesson 03 «Цвета и фоны» rewritten as the sample (`update_css_lesson --lesson 9`); remaining CSS lessons follow after his review. Then Python gaps, then Django.

## Running
- Backend: `DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py runserver 127.0.0.1:8000`
- Frontend: `cd frontend && npm run dev -- --port 5173 --strictPort`
- Tests: `backend/.venv/bin/python backend/manage.py test learning` (with the env vars above); `cd frontend && npx vitest run`. `src/WebCourse.test.tsx` fails since before 2026-11-14 (known, unrelated).
- Always back up `backend/local.sqlite3` to `backend/local-backups/` before DB content commands.

## Git / GitHub
- Remote: https://github.com/EF7AI/learning-universe (PRIVATE), branch `main`. `gh` CLI is logged in as EF7AI.
- Commit author for this repo: EF7AI with the GitHub noreply email (the account blocks pushes with its real email).
- When the owner says «сохрани в git и отправь»: check `git status` for secrets (DB, .env, slides are gitignored), commit with a clear message, `git push`.
