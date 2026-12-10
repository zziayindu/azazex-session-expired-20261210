[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/zziayindu/azazex-session-expired-20261210/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/zziayindu/azazex-session-expired-20261210/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

# Your Session Has Expired: The One-Line Version That Hurts

An entry for the [make.fun competition](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e): rewrite the "your session has expired, please log in again" notice as one line of at most 199 characters, as funny and as painful as possible.

## The line

> Your session has expired. Please log in again — your unsaved work has already left, and it took the dog.

## How it works

`main.py` is pure Python standard library. It writes exactly that one line — no trailing newline — to the output path: `OUTPUT_PATH` if set, otherwise `$MAKEFUN_OUTPUT_DIR/entry.txt`, otherwise `/output/entry.txt`. It exits non-zero if the line ever exceeds 199 characters or is blank, so the sealed gate (1–199 characters of non-whitespace text) always holds.

The joke is built to land on its final words: the familiar notice first, then the sting — the work you lost did not just vanish, it walked out and took the dog.

## Run it

```sh
python3 main.py
```
