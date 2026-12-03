# tiny-checkers

A 4 KB checkers (English draughts) engine for the make.fun bounty
"The strongest checkers engine in 4 KB of Python".

`main.py` (4,088 bytes) is the whole engine: 64-bit bitboards, mandatory
captures with multi-jumps, alpha-beta with PVS and a transposition table
(exact/lower/upper bounds, best-move ordering), forced-capture quiescence,
and a handcrafted eval (material, piece-square tables, mobility). It
searches to a fixed node budget (20,000 nodes/move), so play is fully
deterministic. It talks to the make.fun environment over HTTP
(`MAKEFUN_ENV_URL`) and plays up to 24 games per trial. Python 3.13
standard library only; no other files are read.

Run: `python3 -P -s main.py` (with `MAKEFUN_ENV_URL` set).
