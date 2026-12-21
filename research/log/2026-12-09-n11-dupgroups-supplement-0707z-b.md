# 2026-12-09 n11 dup-group supplement B (0707Z, third session)

Full PAIRS-level verification of the two census-candidate dup pairs NOT
covered by the pinned verify_dup_groups.py pair list. Both sides of both
pairs were already fully measured; this supplement re-derives everything
from primary raws on both lane mounts (supplement-dupgroups-0707z-b.py,
2 runs byte-identical, 16/16 PASS, SUPPB_BAD=0).

## B1: r3058(34197) == r1175(34263) — FULLY-VERIFIED dup pair

- worklist key 1152921504623625216:73014444032 identical (legal 82)
- gate 4/4 node-exact both lanes, independent drivers: LOSS(2)
  @2,875,877 @15M
- third LOSS(2) @3,298,421 @15M pair-identical on BOTH lanes; A-side and
  B-side raw fields identical across lanes (row id and wall excluded by
  design)

## B2: r5911(14168) == r2777(14171) — FULLY-VERIFIED dup pair

- worklist key 1152921504606847008:70368811286530 identical (legal 100)
- gate 4/4 node-exact both lanes, independent drivers: LOSS(2)
  @10,287,374 @15M
- third LOSS(2) @12,166,790 @15M pair-identical on BOTH lanes; A-side and
  B-side raw fields identical across lanes

With supplements 0707Z (r5947==r597) and 0707Z-B, the fully-verified dup
pair set for the next census is now: r6378==r1694, r6379==r1780,
r5929==r1278, r6409==r1898, r5947==r597, r3058==r1175, r5911==r2777.
Remaining open obligations (14170 side): r5960==r5794, r5967==r5910,
r5954==r649, and the newly flipped r5969==r2779 (must reproduce gate
'2 7147849 15000000' node-exactly).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (34197, 34263, 14168,
14171 included) are UNKNOWN at all times. No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only; nodes
are df-pn bookkeeping, not win/loss distance. check.py / build.py not run
(no repo checkout; customary disclosure). User's computer unreachable
(scheduled task run).
