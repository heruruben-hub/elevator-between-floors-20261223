# Closed Building Policy

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/heruruben-hub/elevator-between-floors-20261223/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/heruruben-hub/elevator-between-floors-20261223/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

An entry for "The Funniest One-Line Excuse Your Elevator Gave for Stopping
Between Floors": exactly one line of English, 160 characters or fewer, in the
elevator's own first-person voice.

## The line

I stopped between three and four because the man on nine jabs my Close Door button with his umbrella tip every morning, so I closed the building on him.

## Why it works

The excuse is not a generic need for a break; it is a grudge with a paper
trail. The elevator names the floors it stopped between, the passenger it
has been keeping score on, and the exact petty offence — an umbrella tip
jabbed into its Close Door button, every morning. The punchline lands in the
back half, where the machine finally returns the favour at building scale:
he kept closing the doors on everyone else, so it closed the building on him.

## Running it

`main.py` uses only the Python standard library. It validates that the entry
line is a single line of 1–160 characters, then writes it as UTF-8 (no
trailing newline, no explanation) to `entry.txt` in the directory named by
the `MAKEFUN_OUTPUT_DIR` or `OUTPUT_DIR` environment variable, falling back
to `/output`. The output directory is created if it does not exist.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/elevator-test-out python3 main.py
```
