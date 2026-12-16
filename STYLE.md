# Lesson spec

Everything an agent needs to write a new lesson that looks and reads exactly like the reference. If this file and a lesson disagree, this file wins.

**Reference lesson:** [`lessons/04-financial-statement-analysis/sample-fsa-01-three-statements.html`](lessons/04-financial-statement-analysis/sample-fsa-01-three-statements.html). **Start every lesson by copying** [`template/lesson-template.html`](template/lesson-template.html) (same `<head>`, CSS and KaTeX setup as the reference, with a commented skeleton of every component). Only swap the content. Do not rewrite the CSS. `day-001` is an older, non-atomic layout and is not the model.

## The reader

A software engineer with limited finance background, studying for CFA Level I (exam Nov 2027), learning one lesson a day. Learns best by seeing small things fully worked, not by heavy reading. Needs exam-level depth, not simplification. Software analogies only when they are exact.

## Language and tone

- **English only.** Every word: prose, headings, tables, glossary, questions, answers.
- **Notes-to-self voice**, not a tutor. No "you", "we", "let's", "try this", pep talk, or explanations of why the format is used. Short declarative sentences, bullets for facts.
- **Concise, but not terse.** Each concept gets note-style content *plus* **1–2 connecting sentences** saying *why* it works and how it links to the previous or next concept, so the page reads as a flow. Cut anything that is not a definition, formula, rule, number, trap, or one of those "why/how" sentences.
- **Abbreviations:** spell out every abbreviation in full the first time it appears in the lesson, with a few-word meaning, e.g. "accounts receivable (AR: money customers still owe)". Section headings count ("Balance sheet (BS)"). Also list *all* abbreviations and units in the **glossary table** at the top (Abbreviation | Full term | Meaning), including those used only in quiz questions or figures. Never rely on earlier lessons.
- Faithful to CFA Institute curriculum terminology and conventions (US GAAP vs IFRS differences where relevant).

## Lesson structure (in this order)

1. **Overline** `CFA Level I · <topic area> · Day N · k concepts · ~25 min`, **H1** title, one short **lead**.
2. **Glossary** (`.los` box with a table).
3. **Guess first** (`.pre`): 3 one-line questions, answered later inside the concepts ("Answers guess #2").
4. **Warm-up** (`.warm`): 2–3 spaced-review questions from earlier days / the weak spots. Skip on Day 1.
5. **TOC** (`.toc`).
6. **3–6 concepts**, each a `<section class="atom">` with exactly these parts:
   - `Concept n / k`, then H2 `Name (ABBR): one-line point`
   - **Definition** (`.def`) + typeset formula in `.eq` where there is one
   - **Analogy** (`.analogy`, dashed clay border): exact, 1–3 sentences
   - **1–2 why/how sentences**
   - **Step by step** with *real numbers* from **one running example company** used for the whole lesson: a worked table (`table.num`, total row `tr.tot`) and, where it helps, a **visual**: waterfall (`.wf`), numbered walk (`ol.walk`), decision tree (`.tree`) or an inline SVG figure
   - **Exam trap** (`.trap`): the specific wrong-answer pattern the exam uses
   - **Check** (`.check`): one Level I question, answer hidden in `<details>`
7. Optional **checkpoint** section tying the numbers together; **summary** (`.sum`, 4–6 bullets).
8. **Practice questions** (`.q`): 6–8, Level I style, 3 options A/B/C ("most likely", "least likely", "closest to"). Answers hidden in `<details>` with `Answer: X`, never visible before opening. Every wrong option explains itself and carries a **mistake tag** (`<span class="tag">`), e.g. `Sign error: working capital`, `Wrong denominator`, `Definition swap`, `Misread stem`, `Omitted item`, `Period vs point in time`. Reuse tag names across lessons so mistakes can be counted.
9. End line: what the next lesson covers.

Length: 15–30 minutes of reading. Dense, not long. Review day every 7th lesson, built from weak spots (`progress/progress.md`).

## Math

- **Typeset math only, via KaTeX 0.16.9** (cdnjs `katex.min.css`, `katex.min.js`, `contrib/auto-render.min.js`) with the auto-render call already in the template. Display math: `<div class="eq">\[ … \]</div>`; inline: `\( … \)`. Delimiters `\[ \]` and `\( \)` only (not `$`).
- Real fractions, subscripts, exponents, roots, `\text{}` for words. **Never** code-style equations (`P_end`, `^(1/n)`, `x/y`, `sqrt()`) in running text, tables, or figures where a typeset form is possible.
- Calculator keystrokes (BA II Plus) may stay in `<code>`.
- Validate every expression renders without error before publishing.

## Design tokens (Claude look: ivory, clay accent)

Already in the template CSS. Light / dark pairs; the page follows the system theme.

| Token | Light | Dark | Use |
|---|---|---|---|
| `--bg` | `#faf9f5` | `#262624` | page |
| `--card` | `#ffffff` | `#30302e` | cards, equation boxes |
| `--sunk` | `#f0eee6` | `#1f1e1d` | glossary, warm-up, details, tracks |
| `--ink` | `#141413` | `#f5f4ee` | text, total bars |
| `--mute` | `#6b6a64` | `#a6a39b` | secondary text, captions |
| `--line` | `#e8e6dc` | `#3e3e3a` | borders, rules |
| `--clay` | `#d97757` | same | accent: markers, negative bars, underline |
| `--clayd` | `#b85c3d` | `#e8906f` | accent text (labels, summaries) |
| `--claysoft` | `#f6e3da` | `#40302a` | traps, tags, guess-first |
| `--s1` | `#cfccc0` | `#5a5852` | chart series 1 (neutral light) |
| `--s2` | `#a8a597` | `#7a776e` | series 2 (neutral mid) |
| `--s4` | `#e8b49c` | `#a8664b` | series 4 (soft clay) |
| `--s5` | `#6b6a64` | `#bdb9ae` | series 5 (dark neutral), positive bars |

- **Font:** Pretendard Variable for everything (jsdelivr `pretendard@1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.css`), 17px/1.75 body (16px under 600px), letter-spacing −0.01em, headings weight 700, H1 `clamp(32px,5.6vw,44px)`. Monospace only for `<code>`.
- **Layout:** single column, `article` max-width 720px, generous whitespace, rounded 10–14px cards, 1px `--line` borders. Concept sections open with a 2px `--ink` rule.
- **Components and classes** are fixed by the template (`.los .pre .warm .toc .atom .def .eq .analogy .trap .check .q .tag .sum .wf .walk .tree`). Reuse them; add new CSS only if no existing class fits, and keep it on tokens.
- **Accessibility:** color is never the only signal; focus outlines kept; tables in `.scroll` wrappers for mobile.

## Visuals (inline SVG, static, no libraries)

- Use only the token palette above (neutral ramp + clay). Colors via `var(--…)` so dark mode works. Text in SVG uses `.lab` (13px muted), `.val` (13px bold), `.in` (dark labels on fills), `.eqs` (large muted "=" between the two bars of a balance figure).
- Show the **real numbers** of the running example. One point per figure; caption states the point ("Figure n. …").
- Stacked-bar "balance" figures, waterfalls and flow diagrams are the proven forms. Max 1–3 figures per lesson; none just for decoration.

## Do / Don't (from Brian's feedback)

**Do**
- Small atomic concepts, each fully worked: definition, analogy, visual, step-by-step with numbers, trap, check.
- Notes-to-self tone, concise, **plus** 1–2 sentences of "why" per concept so it flows.
- Spell out abbreviations on first use and keep the glossary at the top.
- Typeset (KaTeX) equations; real numbers in every walkthrough; one running example company.
- Mistake-tagged A/B/C practice questions with answers hidden until opened.
- High signal, low noise: lead with the point; tables and short rules over paragraphs.

**Don't**
- No code-style equations (`P_end`, `^(1/n)`, underscores).
- No tutor voice ("let's", "you should try", "great job"), no pep talk, no filler.
- Not too terse: bullets alone with no connecting explanation reads as fragments.
- Not too wordy either: no repeated explanations, no throat-clearing.
- No unexplained abbreviations or jargon, anywhere (including quiz stems and figures).
- No Korean text (English only).
- No step-by-step "slide" screens or interactive click-through UIs; it is one scrollable chapter page.
- No wall of text in chat; the lesson lives on the page, chat gets one line plus the link.
- Do not use the Notion palette or other foreign palettes here; stay on the Claude tokens (this page style is the intended place for the clay orange accent).
- Do not reveal answers outside `<details>` (including in "how to reply" examples).
- No images from external hosts; everything is inline HTML/SVG/CSS (only fonts and KaTeX load from CDNs).

## Mark done pill
Every lesson has a floating `Mark done` pill, bottom-center (frosted ivory; `○ Mark done` → clay `✓ Done`), with a thin ring that fills with scroll progress. It hides while scrolling down and shows on scroll up or near the end; `article` has extra bottom padding and the pill respects iPhone safe-area insets. It lives right after `</article>` plus a script before the other scripts' end; keep it from the template. State: `localStorage` key `cfa-done:<filename>` (`"1"` = done; no server). Hook: `window.cfaDone = {key, get(), set(bool)}`; `set()` fires `cfa-done-change` on `document` (`detail: {key, done}`), which `assets/sync.js` uses. `index.html` shows done ticks. Re-apply with `python3 tools/add_done.py <file>` (idempotent, replaces any older variant).

## Progress sync
Every lesson loads `assets/sync.js` (kept in the template; `python3 tools/add_sync.py <file>` re-applies it). On `cfa-done-change` it writes `progress/done.json` (`{"done": {"<filename>": "<ISO time>"}}`) on `main` through the GitHub contents API, using a fine-grained token (Contents read/write on this repo only) the reader pastes once; it is kept in that browser's `localStorage`. No token means local-only. Pushes to `progress/done.json` do not trigger a Pages deploy. Nothing about quiz answers is stored.
