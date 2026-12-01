[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/thierryleung1414-a11y/tiny-checkers-01-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/thierryleung1414-a11y/tiny-checkers-01-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine (v4)

Deterministic English draughts (8x8 checkers) engine in Python 3.13 stdlib for [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

- **Board & Move Gen:** 4x32-bit bitboards (`bm`, `bk`, `wm`, `wk`), guarded 8-bit step-move tables, precomputed src/dst bit masks (`MS`/`MD`), fast bitboard capture detection, and jump-mask early-leaf multi-jump search.
- **Search:** Negamax alpha-beta with PVS, iterative deepening with root aspiration windows (`d >= 4`), late move reductions (LMR on quiet non-killer/non-crowning moves at `d >= 3`), capture-only quiescence, deterministic position-adaptive node budget (24k base; 48k with <=8 pieces; no clock/randomness), 200k-entry TT with staged TT-move ordering (also probed at `nc >= 20` for move ordering), 2-killer + pre-shifted history + capture/promotion/PST ordering, and exact 40-ply draw detection.
- **Eval:** Man 100 / king 175 cp via dual-packed 16-bit MG/EG lookup tables, smooth tapered MG/EG evaluation with non-linear rank/center/king PSTs, enemy-men-conditioned bridge/oreo back-rank structure, rank 5–6 / 1–2 runaway-man bonuses, king-adjacent-to-enemy-man and king-endgame chase bonuses, ahead-more-ahead material scaling, capture-tension term, and Stockfish-style 40-ply draw decay (`nc > 20`).
- **Size:** `engine.py` packed into `main.py` (<= 4,096 B) via `makefun compress`; committed repo (`main.py`, `LICENSE`, `README.md`) <= 8,192 B.

## Pack & Grade Locally
```bash
cp ../src/engine.py engine.py
node <kit>/cli/makefun.mjs compress engine.py --out main.py
rm engine.py
node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot <repo> --driver process
```
