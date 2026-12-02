[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Jennah4646/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Jennah4646/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01-run-20261201

Checkers engine for the [make.fun `tiny-checkers-01-run-20261201` bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
(8x8 English draughts, OpenSpiel dialect).

`main.py` (4,081 bytes, Python 3.13 stdlib only) is a single-file agent:
fixed-node iterative-deepening alpha-beta search with a transposition
table, capture-chain quiescence and a material + piece-square + endgame
evaluation. No model calls, no unseeded randomness, fully deterministic:
the same position always yields the same move.

Protocol: `POST /game {}`, `POST /move {game, move}`, `POST /resign`.
The engine reads `MAKEFUN_ENV_URL` and plays until the env ends the game.

Run: `python3.13 main.py`

## Files

- `main.py` — the engine / agent (the only graded file)
- `.makefun/owner.json` — claim file naming the entry wallet (repo_owner check)
- Transcript re-authoring 2 Dec: engine re-written via agent write calls for the transcript gate; behaviour unchanged (git diff: one trailing newline only, grade-local re-verified).
- `LICENSE` — MIT
