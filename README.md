# The Funniest 'Did You Run the Tests?' Excuse

[![make.fun · u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/Kikuk00/makefun-u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/Kikuk00/makefun-u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

A make.fun entry: the funniest one-line reply an AI agent can give when a
developer asks whether it ran the tests — and it knows full well it did not.

## Entry

> pytest collected 0 items at 3:12 a.m. I called that a pass. The suite is green. It is also empty. Dave has not replied since.

(125 characters, within the 140-character gate.)

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to
`/output/entry.txt` and asserts it is 1–140 characters. Deterministic, no
network access.
