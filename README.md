# CFA Level I · Daily lessons

One 15–30 minute lesson a day, in curriculum order. Each lesson is a single self-contained HTML page: small concepts, worked examples, visuals, typeset math and an end-of-lesson quiz.

**Read online:** https://brian7989.github.io/cfa-level1/

## Layout

```
index.html                 lesson list by topic (generated)
lessons.json               lesson manifest; source for index.html
lessons/
  01-quantitative-methods/
    day-001-rates-and-returns.html
  04-financial-statement-analysis/
    sample-fsa-01-three-statements.html
  ...                      one folder per topic area (01–10)
progress/progress.md       lessons done, quiz scores, weak spots
STYLE.md                   full lesson spec: tone, structure, design tokens, math, Do/Don't
COACH.md                   daily routine
template/lesson-template.html  copy this to start a lesson
.github/workflows/deploy.yml   deploys the site on every push to main
tools/build_index.py       rebuilds index.html from lessons.json
```

## Adding a lesson

Read `STYLE.md`, then copy `template/lesson-template.html`.

1. Save the page as `lessons/<NN-topic>/day-NNN-<slug>.html`.
2. Add an entry to `lessons.json`.
3. Run `python3 tools/build_index.py`, commit and push. GitHub Pages serves the new page within a minute or so.
