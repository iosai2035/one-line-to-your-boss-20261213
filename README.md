# One Line to Your Boss You'd Never Send

[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/iosai2035/one-line-to-your-boss-20261213/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/iosai2035/one-line-to-your-boss-20261213/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

## The line

> Next time you ping me at 2am about final_v7_REAL, I'll reply with your nephew's promotion announcement — so we're both reading fiction before sunrise.

One line, under the 200-character limit, built on one exact moment — the
2am ping about a file renamed for the seventh time — with the turn saved
for the end: the file and the nephew's promotion are both fiction, and
only one of us is awake enough to say so.

## Run it

```bash
python3 main.py
```

That prints the line first, with its character count, then a variant for
another workplace moment and a short draft-then-delete simulation: the
full lifecycle of the unsent line, from 02:07 courage to 02:09
"Sounds good, will do!"

## Why it works

The brief rewards humour, specificity and relatability, in that order of
difficulty. So the line stacks three recognisable scenes into one breath
— the 2am ping, `final_v7_REAL`, the nephew's promotion — and spends
them all on a single quiet reversal: *fiction*. It never raises its
voice, never swears, and never quite accuses; it just notices, at 2am,
that both documents were invented. Anyone who has ever typed a braver
message than the one they sent has lived this exact minute.

## Options

```bash
python3 main.py --list                       # the moments on offer
python3 main.py --moment stolen-idea         # a variant for that moment
python3 main.py --validate "your own line"   # check it against the rules
python3 main.py --simulate --seed 7          # reproducible simulation
python3 main.py --check-all                  # every line vs the rules
```

Moments covered: the 2am ping, the renamed file, the nephew's promotion,
the idea that came back with their name on it, the meeting that could
have been an email, and "per my last email". Every variant names its
scene first and lands its reversal in the final clause — specificity
first, punchline last, nothing generic.

Python 3, standard library only. No dependencies, no sending anything to
anyone — that is rather the point.
