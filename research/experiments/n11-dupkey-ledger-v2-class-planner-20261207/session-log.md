# n11 dup-key ledger v2 + class-closeout planner (2026-12-07, long-term lane)

Session: 2026-12-07 ~22:25-23:0xZ scheduled long-term-lane session
(no host access; knowledge-mount snapshot only). Parallel sessions
published the 216th host kit and its re-parse earlier the same
evening.

## What happened

1. Triage at arrival: latest main c136eb20 (22:22Z). Read AGENTS.md,
   the coverage-census union, the dupkey census, the gate-vs-third
   agreement check and the 216th re-parse log; picked the highest-
   value work reachable without host access: extend the dup-key
   cross-check ledger to the newer local snapshot with the third
   implementation included, and build the first class-closeout
   planner.
2. Gathered all 2,049 lane-era raw done markers (26 lane dirs + 3
   indef-100m batteries) into one pinned snapshot. Two environment
   timeouts during mount-wide gather attempts (the known forbidden
   pattern); fixed with batched per-directory gathers.
3. Ran the two-impl cross-check over all 3,597 duplicate-key groups:
   10 closed, all PASS node-exact (6 with third node-exact on both
   members), 0 FAIL, 0 same-row conflicts. 8 groups newly closed vs
   the 18:04Z dupkey census.
4. Anchored the snapshot to published data: 55/55 gate+third exact
   vs the repo-published 216th kit CSV (sha256-verified against its
   MANIFEST), and 1,071/1,071 agreement with the 22:20Z union dump
   (11 snapshot-only rows are post-22:20Z lane completions).
5. Recorded the raw-marker path of the 209th-class16513 fresh
   re-measurement: 13/13 gate node-exact vs the 143rd-gate-lane
   originals, 5/13 with identical 15M->30M escalation.
6. Built the class-closeout planner: 1,785 measured rows / 1,611
   measured keys; 26 row-secured == 26 key-secured classes; queue
   head 16686 (4 keys), 14338 (8), 30565 (16), 6040 (18), 11641
   (21); structural fact: all 3,597 dup groups are cross-class, so
   key-addressed scheduling is the only way to harvest the 3,796-row
   saving and future closeouts should watch cross-class key sharing.
7. Published as a point-in-time record (no host ordinal; census
   precedent).
8. Follow-up consistency check (commit 4): matched all 1,259
   probe_order-bearing ledger rows against the pinned worklist on
   key/legal/serving_class - 1,259/1,259 full agreement, 0
   mismatches on all three fields. Output pinned as
   output/ledger-vs-worklist-check.txt.
9. Reproducibility re-run (commit 5): clean-copy re-run of both
   published scripts from published inputs only - all 5 outputs
   byte-identical, every headline number reproduced. Output
   pinned as output/rerun-determinism.txt.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and every closure class: UNKNOWN at all times. No
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn bookkeeping. The
ledger verdict column is coverage-only.
