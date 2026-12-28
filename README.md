# system-design-quiz

Questions for the System Design Quiz Android app. The app reads `questions.json` from the `main` branch each time it opens, so a change here reaches the phone without a new APK.

To change something:

1. Edit `questions.json`. Keep each question's `i` (id) the same, because saved progress uses it.
2. Raise `version` by 1 and set `updated` to today. The app ignores a file whose version has not gone up.
3. Run `python3 check.py` and push to `main`.

| Field | Meaning |
| --- | --- |
| `i` | id |
| `l` | level: E, M or H |
| `t` | topic |
| `q` | question, up to 15 words |
| `o` | four options, up to 3 words each |
| `a` | position of the right answer, counted from 0 |
| `h` | hint |
| `n` | key of its "More to know" text in `notes` |
