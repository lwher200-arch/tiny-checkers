# Tiny Checkers — a 4 KB engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/lwher200-arch/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/lwher200-arch/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in a single 4,079-byte `main.py` (Python 3.13,
standard library only) for the make.fun tiny-checkers bounty. It plays
8x8 English draughts through the env's HTTP API.

The search is iterative-deepening alpha-beta with a transposition
table (depth, score, bound flag, best move), capture-first move
ordering, and capture quiescence at the horizon. It is sized by a
fixed node budget per move, never a clock, so a trial replays move
for move. Evaluation is material (man 100, king 275) plus
piece-square tables: advancement and centre bonuses and back-rank
guards for men, centrality for kings. Move generation, make/unmake,
and the incremental score and Zobrist hash were verified against the
env's own rules code on 26,025 positions with no differences.

## Run

`python3 -P -s main.py` with `MAKEFUN_ENV_URL` pointing at the env.
It posts `/game`, answers each `your_move` position with a legal
move, and exits when the env answers `done`.
