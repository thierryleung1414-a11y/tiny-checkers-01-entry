# Tiny Checkers Engine

Deterministic English draughts (8x8 checkers) engine in Python 3.13 stdlib for `tiny-checkers-01-run-20261201`.

- **Board:** 4x32-bit bitboards (`bm`, `bk`, `wm`, `wk`), precomputed step/jump tables, fast bitboard capture detection, and recursive multi-jumps.
- **Search:** Negamax alpha-beta with iterative deepening, capture-only quiescence, deterministic position-adaptive node budget (20k; 40k with <=8 pieces; no clock/randomness), TT, 2-killer + history + capture/promotion/PST move ordering, and 40-ply root draw-awareness.
- **Eval:** Man 100 / king 175 cp, ahead-more-ahead material scaling, PSTs, and capture-tension bonus.
- **Size:** `main.py` <= 4,096 B; repo <= 8,192 B.

## Grade Locally
```bash
node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot <repo> --driver process
```
