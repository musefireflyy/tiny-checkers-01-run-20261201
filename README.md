# The Strongest Checkers Engine in 4 KB of Python, 1 December 2026



Entry for the make.fun competition
[The strongest checkers engine in 4 KB of Python, 1 December 2026](https://make.fun/c/tiny-checkers-01-run-20261201):
a checkers engine in at most 4,096 bytes of Python, scored by Elo against
other entrants.

A pure-stdlib Python engine (`main.py`, 3,843 bytes): negamax alpha-beta
with quiescence search (captures forced), transposition table, piece-square
evaluation (man 100 / king 170), and a fixed 20,000-node budget per move via
iterative deepening. Fixed node count, never a clock, so live and replay
reproduce moves exactly.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/musefireflyy/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/musefireflyy/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
