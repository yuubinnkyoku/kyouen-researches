# DECLARATION — ag2q17-q19 k=8 exhaustion, fixed-triangle cap census, leaf-count verification, q>=23 upper bounds (2026-11-29)

Publish-then-execute disclosure, K1412 precedent (scratch-first): the long
computations were started before this declaration; this commit pins the
in-progress state, the tool sources, and the exact claims that will be made,
contingent on the committed run outputs. HEAD pin: 9fce1701 (fetched fresh
immediately before this commit; the n11 long-lane commits on other paths are
unrelated to this kit's paths).

## Tools (all pinned, byte-identical to published sources)

- ecc = K1412 kit `research/experiments/ag2q-prime-complete-cap-minima-20261129/scripts/exhaustive_complete.c` (rebuild: zig cc 0.13.0 -O2)
- greedy_cap.py / verify_witness.py / witness_search.py = same K1412 kit, unchanged
- new in this kit: capcount.c (cap census DFS, no attacked masks), leafcount.py / leafcount.c (independent combinations brute force)

## Pre-registered claims (contingent on committed outputs, published as-is)

1. AG(2,17) k=8 ecc exhaustion: scratch run1 reports
   `EXHAUSTED leaves=335351688 complete=0` — this will be published with the
   run2 determinism double-run output if it completes in-session (disclosed
   otherwise). The leaves value equals the independent capcount.c depth-8
   census (335,351,688) — cross-check of the traversal by two implementations.
   Claim if confirmed: **AG(2,17) has no complete 8-cap; 9 <= min complete cap
   AG(2,17) <= 10** (lower needs K1410/K1412 lemmas k<=7; upper = K1412
   verified greedy k=10 terminal). Via the external-line reduction
   (28+8*11=116 < 307): **no complete 8-arc in PG(2,17); min complete arc
   PG(2,17) >= 9** (upper open).
2. AG(2,19) k=8 ecc exhaustion: in progress at declaration time; the outcome
   (EXHAUSTED complete=0, or witnesses) will be committed as run and the
   corresponding claim made. Heuristic expectation (SA/greedy negatives,
   NOT evidence): complete=0.
3. Fixed-triangle cap census AG(2,17) d=3..8:
   1 / 241 / 23,835 / 1,175,930 / 29,093,050 / 335,351,688 (exact, capcount.c).
4. Independent confirmation of the published ecc leaf counts 39,216 (q11 k6)
   and 1,429,940 (q13 k7) by leafcount.py / leafcount.c / capcount.c.
5. Verified complete-cap upper bounds: AG(2,23) k=12 (all 24 directions),
   AG(2,29) k=14, AG(2,31) k=15, AG(2,37) k=16 (all 38 directions) — greedy
   terminals, independent verifier PASS; bounds 9<=min<=12, 10<=min<=14,
   10<=min<=15, 10<=min<=16 with the lemma table. PG: 9<=min arc PG(2,23)<=12,
   10<=min arc PG(2,37)<=16.

## Explicitly not claimed

No exhaustion at k=9 (q17/q19) or any k for q>=23; no PG upper bounds for
q=17,19,29,31; no prime-power statements; SA negatives are heuristics only;
11x11 board and all game positions UNKNOWN (bookkeeping only, no verdict
consumed).
