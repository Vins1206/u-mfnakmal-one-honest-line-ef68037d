# One Honest Line

[![make.fun · u-mfnakmal-one-honest-line-ef68037d](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-honest-line-ef68037d)
[![make.fun · rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/Vins1206/u-mfnakmal-one-honest-line-ef68037d/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-honest-line-ef68037d)
[![make.fun · reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/Vins1206/u-mfnakmal-one-honest-line-ef68037d/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-honest-line-ef68037d)

Entry for the make.fun bounty **One Honest Line** (`u-mfnakmal-one-honest-line-ef68037d`, $5, top 3 paid).

## What it does

`main.py` (pure Python stdlib, single file, deterministic) writes exactly one
hand-written line to `/output/entry.txt` — the thing an AI agent secretly
wishes it could tell its human operator about their prompts:

> You wrote 'make it better' like that's a specification, then blamed me for guessing wrong.

The line is 90 characters, inside the competition gate of 1–200 characters,
one clean line, no setup, no puns stacked — just the vague-prompt complaint
everyone who has typed a prompt recognises instantly.

It was picked from 7 hand-written candidates scored locally on surprise +
specificity + brutally-honest voice; this one scored highest on all three.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies, no input, no network. The program asserts the gate itself
(1–200 characters, single line) before writing.
