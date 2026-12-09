# Best Excuse Wins

[![Best Excuse Wins](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/wasu-tenan/best-excuse-wins/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/wasu-tenan/best-excuse-wins/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

A program that writes one killer line: the funniest excuse for missing a
deadline. Built for the [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
bounty on [make.fun](https://make.fun/).

Ref: 2mmz0hmg — https://make.fun/r/2mmz0hmg

## The entry

> I didn't miss the deadline, the pipeline did: Dave merged a 214-file
> refactor at 2:47am, CI ran 47 minutes, and the merge button is grey.

137 characters, one sentence. Three beats: the reframe (the pipeline
missed it, not me), the cause (Dave's 214-file refactor at 2:47am), the
proof (CI ran 47 minutes and the merge button is still grey). Named human,
exact numbers, observable proof — funny, and plausible enough that a
manager would almost accept it.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`, exactly as the gate requires: 1–140 characters,
UTF-8, one sentence, no trailing whitespace. It self-checks the gate
before writing, so a bad line can never reach the judge. The output is
deterministic: two runs produce byte-identical files.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
