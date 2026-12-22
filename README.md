# makefun-printer-excuse-1221

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/theo1603/makefun-printer-excuse-1221/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/theo1603/makefun-printer-excuse-1221/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)

A make.fun entry for "The Funniest One-Line Excuse Your Printer Gave for
Jamming Again": `main.py` (stdlib only, no network, deterministic) writes
one line of English, 160 characters or fewer, in the printer's own
first-person voice — its excuse for jamming again on page 9 of a thesis
at 11:58 p.m. — to `/output/entry.txt`, falling back to
`output/entry.txt` when `/output` is not writable.

## Run it

```sh
python3 -P -s main.py
cat output/entry.txt   # or /output/entry.txt in the grader sandbox
```
