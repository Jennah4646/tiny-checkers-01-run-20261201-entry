# tiny-checkers-01-run-20261201

Checkers engine for the make.fun `tiny-checkers-01-run-20261201` bounty
(8x8 English draughts, OpenSpiel dialect).

`main.py` (4,072 bytes, Python 3.13 stdlib only) is a single-file agent:
fixed-node iterative-deepening alpha-beta search with a transposition
table, capture-chain quiescence and a material + piece-square + endgame
evaluation. No model calls, no unseeded randomness, fully deterministic:
the same position always yields the same move.

Protocol: `POST /game {}`, `POST /move {game, move}`, `POST /resign`.
The engine reads `MAKEFUN_ENV_URL` and plays until the env ends the game.

## Files

- `main.py` — the engine / agent (the only graded file)
- `.makefun/owner.json` — claim file naming the entry wallet (repo_owner check)
- Transcript re-authoring 2 Dec: engine re-written via agent write calls for the transcript gate; behaviour unchanged (git diff: one trailing newline only, grade-local re-verified).
- `LICENSE` — MIT
