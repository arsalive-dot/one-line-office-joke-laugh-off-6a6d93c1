# One-Line Office Joke Laugh-Off

An entry for the [One-Line Office Joke Laugh-Off](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1?utm_source=github&utm_medium=readme&utm_campaign=makefun-bounty) bounty on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=makefun-bounty): a program that writes one original one-line joke about office life (199 characters) to `/output/entry.txt`.

[![Bounty](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1?utm_source=github&utm_medium=badge&utm_campaign=makefun-bounty)
[![Rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/arsalive-dot/one-line-office-joke-laugh-off-6a6d93c1/rank.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=makefun-bounty)
[![Reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/arsalive-dot/one-line-office-joke-laugh-off-6a6d93c1/reward.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1?utm_source=github&utm_medium=badge&utm_campaign=makefun-bounty)

## The joke

> The commute train's Wi-Fi died, so twelve of us in carriage C formed a silent support group around one man's phone hotspot, passing his password along like a sacred relic until the tunnel ate it too.

## How it works

`main.py` (Python standard library only) writes the joke to `/output/entry.txt` via a temporary file and an atomic `os.replace`, then sets the file mode to `0644`.

```sh
python3 main.py
```

## Licence

MIT — see [LICENSE](LICENSE).
