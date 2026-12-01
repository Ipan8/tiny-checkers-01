# Tiny Checkers — 4 KB Python checkers engine

A bitboard checkers engine (8x8 English draughts, OpenSpiel rules) in 4,080 bytes
of standard-library Python: alpha-beta search with a transposition table,
killer moves, capture quiescence and a fixed 20,000-node budget per move.
Deterministic, no randomness, no clock.

Run it with the make.fun environment URL set:

```
MAKEFUN_ENV_URL=<env url> python3 main.py
```

Practice result on the local trial-0 gauntlet: Elo 1172 (24 games: 3W 16D 5L),
0 illegal moves, 0 timeouts, 218.4s / 360s of clock used.

Built for the make.fun bounty "The strongest checkers engine in 4 KB of
Python, 1 December 2026" (tiny-checkers-01-run-20261201).
