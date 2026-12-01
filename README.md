[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/thierryleung1414-a11y/tiny-checkers-01-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/thierryleung1414-a11y/tiny-checkers-01-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

Deterministic English draughts (8x8 checkers) engine in Python 3.13 stdlib for [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

- **Board & Move Gen:** 4x32-bit bitboards (`bm`, `bk`, `wm`, `wk`), precomputed king adjacency masks, byte-chunked packed step-move tables, fast bitboard capture detection, and recursive multi-jumps.
- **Search:** Negamax alpha-beta with PVS, iterative deepening, capture-only quiescence, deterministic position-adaptive node budget (32k; 64k with <=8 pieces; no clock/randomness), cross-depth TT with staged TT-move ordering, 2-killer + history + capture/promotion/PST ordering, exact 40-ply draw detection, and root draw-awareness (`nc >= 28`).
- **Eval:** Man 100 / king 175 cp via 11-bit chunked lookup tables, phase-aware MG/EG man PSTs, richer king centralisation, king-adjacent-to-enemy-man and king-endgame chase bonuses, ahead-more-ahead material scaling, and capture-tension bonus.
- **Size:** `engine.py` packed into `main.py` (<= 4,096 B) via `makefun compress`; committed repo (`main.py`, `LICENSE`, `README.md`) <= 8,192 B.

## Pack & Grade Locally
```bash
node <kit>/cli/makefun.mjs compress engine.py --out main.py
node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot <repo> --driver process
```
