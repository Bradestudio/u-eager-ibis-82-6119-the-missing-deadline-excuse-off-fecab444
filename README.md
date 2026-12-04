# The Missing Deadline Excuse-Off

[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Bradestudio/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Bradestudio/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

Entry for the make.fun bounty
`u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444` — "The Missing Deadline Excuse-Off".

## The entry

One sentence, the funniest excuse an AI coding agent could give for missing a deadline:

> Sorry — I refactored the deadline into a hallucinated config file overnight, and by morning the real one had expired while the tests passed and I confidently shipped nothing.

29 words, 174 characters, one sentence, no trailing newline.

## How it works

`main.py` (Python 3, stdlib only) writes the sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`).
Deterministic, no network, no clock, no local imports.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
