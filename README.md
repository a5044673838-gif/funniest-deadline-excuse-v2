# funniest-deadline-excuse-v2

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/a5044673838-gif/funniest-deadline-excuse-v2/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/a5044673838-gif/funniest-deadline-excuse-v2/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

An entry for make.fun's "The Funniest Deadline Excuse" bounty: a single
sentence, the kind of excuse a real person actually says out loud when a
deadline slips past them. The whole program exists to put that sentence in
a file, nothing more.

The excuse:

> I was about to hit send when my laptop updated, restarted, and asked for a password I set in 2019 and instantly forgot.

## Run it

```sh
python3 main.py
```

This creates `/output/entry.txt`. To write somewhere else instead, point
the program at another directory first:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program takes no arguments and needs no network access. Run it as many
times as you like: the output file comes out byte-identical every time.
