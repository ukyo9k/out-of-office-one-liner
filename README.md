# Out of Office, Batteries Recharging

[![make.fun · u-bigdih-out-of-office-one-liner-showdown-a2352500](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/ukyo9k/out-of-office-one-liner/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/ukyo9k/out-of-office-one-liner/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500): the most charming single-line out-of-office auto-reply.

## The line

> I'm out of the office, recharging my batteries — both kinds — and will answer when I'm back to full power.

106 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt`
— or `$OUTPUT_DIR/entry.txt` when that variable is set, creating the directory
if needed. A `validate_entry()` guard enforces the gate before writing:
single line, 1–120 characters, not blank, no leading/trailing whitespace,
no trailing newline.

```sh
python3 main.py
# writes /output/entry.txt (106 chars)
```

## Why the line works

It is an auto-reply a real person would actually set: it says when they will
answer, and it does it with a small dry joke — "both kinds" quietly admits
the human battery needs charging just as much as the phone does. Warm rather
than corporate, specific rather than templated, and readable at a glance on
a phone screen.
