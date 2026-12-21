# claim (1330z): farrow6 lane HARVEST — FARROW6_DONE 15:00:38Z observed

- Observed: 2026-12-16 15:00:38Z FARROW6_DONE (queue complete), 6/6 rows done+third, 0 error lines in the lane log (lane launched 14:54:53Z under claim 289a1083, 14:54:39Z).
- Harvest: independent re-parse (assemble_farrow6.py, adapted from the published 223rd assemble with the dup-pin exact cross-check added) + consolidation (consolidate_farrow6.py), each run 3x byte-identical before publication.
- Headline (assemble, BAD=0): win=0 loss=6 indef=0; two_impl 6/6 agree; dup_pin_exact 6/6 — every far row reproduces its same-key 223rd-lane partner pin exactly (verdict, gate nodes, third nodes): r4772=r3073, r11063=r3064, r12981=r3065, r17433=r3067, r18018=r3101, r63237=r3093, all result=2 @15M.
- This closes the ENTIRE X5 post-DONE forward-side open set (6/6 groups). Post-harvest X5 re-derivation to follow (expected open set 0 qualifying / 0 exclusions).
- Verdicts are NOT consumed; rows remain adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only. The 11x11 empty board remains UNKNOWN.
