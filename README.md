# System Design Quiz

A system design book with a quiz for every chapter: https://dhanesh12twice.github.io/system-design-quiz/

`questions.json` holds the questions, hints, notes and the book. The web app and the Android app read it each time they open, so a change here reaches them without a new release.

To change something:

1. Edit `questions.json`. Keep each question's `i` (id) and each book section's key the same, because saved progress uses them.
2. Raise `version` by 1 and set `updated` to today. The apps ignore a file whose version has not gone up.
3. Run `python3 check.py` and push to `main`.

| Field of a question | Meaning |
| --- | --- |
| `i` | id |
| `l` | level: E, M or H |
| `t` | topic, the same as the chapter title |
| `q` | question, up to 15 words |
| `o` | four options, up to 3 words each |
| `a` | position of the right answer, counted from 0 |
| `h` | hint |
| `n` | key of its "More to know" note and its book section |

In `book`, `chapters` is the contents list and `text` holds each section: `e` is its list of notes, each one `[term, one-line meaning, example]`, `say` is the rule of thumb, and `t` is the title if the section has no note of the same key.

The other files are the web app: `index.html` (screens and logic), `data.js` (a copy of the questions for the first start), `config.js`, `sw.js` (offline use), `manifest.webmanifest`, `fonts` and `icons`.
