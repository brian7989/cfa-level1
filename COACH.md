# How these lessons are made

A daily CFA Level I lesson, 15–30 minutes, in curriculum order (10 topic areas, 102 modules).

## Daily routine
1. Pick the next module from the curriculum order (see `progress/progress.md`). Big modules span 1–3 lessons; every 7th lesson is a review day built from weak spots.
2. Write one self-contained HTML chapter following the style rules below.
3. Save it as `lessons/<NN-topic>/day-NNN-<slug>.html`, add it to `lessons.json`, run `python3 tools/build_index.py`, update `progress/progress.md`, commit and push.
4. Quiz answers are graded in chat; the score and any weak spot go into `progress/progress.md`.

## Style rules
- **Notes-to-self tone.** Bullets for facts, plus 1–2 connecting sentences per concept that explain why it works and how it links to the next idea.
- **Small concepts.** One concept per section: definition, analogy, visual, step-by-step walkthrough with real numbers, exam trap, quick check. One running example company per lesson.
- **Abbreviations.** Spell out every abbreviation the first time it appears in each lesson, and list them all in a glossary table at the top.
- **Typeset math.** KaTeX (`\[ \]` display, `\( \)` inline), never code-style equations. Calculator keystrokes may stay in `<code>`.
- **Language.** English only.
- **Look.** Claude design style: ivory background, clay accent, Pretendard Variable 17px/1.75, light and dark mode. Inline SVG figures only where they carry the point.
- **Practice.** 6–8 Level I style A/B/C questions. Answers hidden in `<details>`; each wrong option tagged with the mistake it encodes (e.g. "Sign error: working capital").
- High signal, low noise. 15–25 minutes of reading.
