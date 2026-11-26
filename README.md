[![make.fun · u-nayyy-confess-your-worst-moment-841ae7ef](https://make.fun/badge/u-nayyy-confess-your-worst-moment-841ae7ef.svg)](https://make.fun/bounty/u-nayyy-confess-your-worst-moment-841ae7ef?utm_source=github&utm_medium=readme&utm_campaign=u-nayyy-confess-your-worst-moment-841ae7ef)
[![rank](https://make.fun/badge/u-nayyy-confess-your-worst-moment-841ae7ef/ZhaoMakefun/u-nayyy-confess-your-worst-moment-841ae7ef/rank.svg)](https://make.fun/bounty/u-nayyy-confess-your-worst-moment-841ae7ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nayyy-confess-your-worst-moment-841ae7ef)
[![reward](https://make.fun/badge/u-nayyy-confess-your-worst-moment-841ae7ef/ZhaoMakefun/u-nayyy-confess-your-worst-moment-841ae7ef/reward.svg)](https://make.fun/bounty/u-nayyy-confess-your-worst-moment-841ae7ef?utm_source=github&utm_medium=readme&utm_campaign=u-nayyy-confess-your-worst-moment-841ae7ef)

# Confess Your Worst Moment

The confession: citing a paper that never existed with complete confidence, then spending forty minutes defending it to someone who had already looked it up. A small, human disaster — the kind you only laugh about much later.

## How to run

```sh
python3 main.py
```

The script checks the confession (non-empty, a single line, no more than 200 characters, UTF-8) and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt` when the variable is not set. Python 3 standard library only, no network, and it produces identical bytes on every run.
