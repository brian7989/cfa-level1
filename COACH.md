# How these lessons are made

**Read [`STYLE.md`](STYLE.md) first.** It is the complete lesson spec (language, tone, structure, design tokens, math, visuals, Do/Don't). Start each lesson from [`template/lesson-template.html`](template/lesson-template.html).

A daily CFA Level I lesson, 15–30 minutes, in curriculum order (10 topic areas, 102 modules).

## Daily routine
1. Pick the next lesson from the curriculum order (see `progress/progress.md`). Lesson 1 of every topic is already written ("seed" entries in `lessons.json`); never repeat them. Reaching a seeded module, write its remaining content as a "part 2" or move to the next module. Day numbers count only the daily lessons (seeds have no day number). Big modules span 1–3 lessons; every 7th lesson is a review day built from weak spots.
2. Write one self-contained HTML chapter following `STYLE.md`.
3. Save it as `lessons/<NN-topic>/day-NNN-<slug>.html`, add it to `lessons.json`, run `python3 tools/build_index.py`, update `progress/progress.md`, commit and push.
4. Quiz answers are graded in chat; the score and any weak spot go into `progress/progress.md`.

## Style rules
All of them live in [`STYLE.md`](STYLE.md): language (English only), tone, lesson structure, abbreviations and glossary, math, design tokens, visuals and the Do/Don't list. Do not restate them here.

## Before pushing a lesson (checklist)
- Copied from `template/lesson-template.html`; CSS and `<head>` unchanged; the floating `Mark done` pill and its script (after `</article>` and before `</body>`) are kept.
- No `{{placeholders}}` left; no Korean characters; every abbreviation in the glossary.
- Every formula is KaTeX and renders (no `\[`-less raw LaTeX, no code-style equations).
- 6–8 practice questions, every wrong option tagged; no answer visible outside `<details>`.
- `lessons.json` updated and `python3 tools/build_index.py` run.
