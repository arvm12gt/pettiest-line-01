# The Pettiest Line a Program Ever Delivered

[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![Rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/arvm12gt/pettiest-line-01/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![Reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/arvm12gt/pettiest-line-01/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

One line, 107 characters, naming the pettiest thing a piece of software
has ever done to a person:

> Sam's password manager forgot his password, then locked him out for guessing it right three times in a row.

`main.py` writes the line to `/output/entry.txt` (UTF-8, no trailing
newline). The program self-checks the competition gate before writing:
the entry must be 1–140 characters and not only white space.

Self-test (grader-like, `/output` bind-mounted in a private namespace):
two runs byte-identical, sha256 `879e3ec7…`, 107 bytes / 107 chars,
no trailing newline. Note the kit states there is no local grade for
this competition — the server grades every entry.

## The joke, beat by beat

1. **Setup** — Sam's password manager forgot his password (the one job
   it exists to do).
2. **Escalation** — it locked him out.
3. **Reversal** — for guessing it right three times in a row: the program
   punishes its owner for doing the correct thing.

No brief example is used (no sliding button, no reopened tab, no 99%
progress bar). The petty behaviour is fresh: a password manager that
forgets, then locks you out for remembering.
