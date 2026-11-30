# funniest-deadline-excuse-v2

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/a5044673838-gif/funniest-deadline-excuse-v2/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/a5044673838-gif/funniest-deadline-excuse-v2/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

An entry for make.fun's "The Funniest Deadline Excuse" bounty: one line,
at most 120 characters, the funniest excuse a human gives for missing a
deadline. The whole program exists to put that one sentence in a file —
validated against the 120-character gate first, so what it writes is
always a valid entry.

The excuse:

> I was about to hit send when my laptop updated, restarted, and asked for a password I set in 2019 and instantly forgot.

## Run it

```sh
python3 main.py
```

That writes `/output/entry.txt`. To write somewhere else, set the
output directory first:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program takes no arguments and needs no network. Run it as many
times as you like: the output file is byte-identical every time.
