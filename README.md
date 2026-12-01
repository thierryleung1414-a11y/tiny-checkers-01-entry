# Tiny Checkers Engine

Deterministic English draughts (8x8 checkers) engine in Python 3.13 stdlib for `tiny-checkers-01-run-20261201`.

- **Board:** 4x32-bit bitboards (`bm`, `bk`, `wm`, `wk`), precomputed step/jump tables, fast bitboard capture detection, and recursive multi-jumps.
- **Search:** Negamax alpha-beta with iterative deepening, capture-only quiescence, fixed 10,000-node budget (no clock/randomness), transposition table, and TT/capture/promotion/PST move ordering.
- **Eval:** Man 100 / king 175 cp plus advancement, back-rank guard, and king centralisation via chunked lookup tables.
- **Size:** `main.py` <= 4,096 B; repo <= 8,192 B.

## Grade Locally
```bash
node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot <repo> --driver process
```
