# 2026-11-29 n11 k22 415110 15M adoption PRE-DECLARATION KIT SCRATCH (second host)

This lane's OWN k22 415110 15M adoption Part (declaration -> kit ->
completion log) remains sequenced AFTER the k21 415109 adoption Part
by its owner (751f6449 lineage); at the latest main re-fetch (HEAD
44b1572c, 2026-11-29T20:34Z) the k21 adoption Part is still
unpublished, so nothing is adopted here and no verdict is consumed.
This scratch supersedes the (env-reset, lost) pre-declaration kit
scratch of log 41f4ccdc by rebuilding the ENTIRE k22 adoption kit
scratch ON THIS SECOND HOST from published bytes, this time on top
of THIS HOST'S OWN VALIDATED k21 dual-construction scratch (log
ead17d06).  The standing anchor remains the k21 SCEN candidate head
of record 30db3ff3... until the k21 adoption Part lands; if the
owner's k21 merged head differs, this scratch is void.

## Kit scratch (UNPUBLISHED, reusable at k22 declaration time)

- Maker make_adoption_k22_415110.py (sha 33314949...), a machine
  adaptation of this host's validated k21 maker (ead17d06, sha
  566baaa3...): computation regions structurally byte-identical to
  the k20/k21 template with k22 constants only (BASE 30db3ff3 6,929
  rows WIN 234 / LOSS 6,695 - rebuilt BY THIS HOST's dual-construction
  hand-merge from the published k20 head a6dfdd15 and byte-verified,
  OUT 6,930/234/6,696, ROWS k22 1152921573326324769:0 res 2 nodes
  2,829,839 legal 76, EXPECT_QUAD 76,15000000,2,2829839, gate and
  scratch-disclosed raws 2fc73076..., third fresh pair
  e6128470.../55466c72..., third scratch pair 821947a2.../
  b5471aef..., third 3,249,001/1,852,014/76,502/95,670,
  batch-summary pins s5_index 415110 / head basis 30db3ff3 /
  declaration fc8d7448, G2c STRICT byte-identity version, hand-merge
  calibration lists extended with the k20+k21 -> 30db3ff3 and
  k21+k22 -> f8691176 steps).
- MAKER-PASS x2 on independent fresh trees: increment 87d28ab8...
  (exactly 1 data row s5verdict,1152921573326324769,0,5,2,2829839),
  merged f8691176... = the published k22 premeasure SCEN pin
  BYTE-IDENTICAL (6,930 rows WIN 234 / LOSS 6,696, insert pos 795
  0-based), kitout byte-identical across both runs.
- LIVE GATE RESULT ON THIS HOST (declaration-relevant): the maker's
  G1 live re-run (gate_runner.sh, 2 cold passes, budget 15M)
  reproduced GATE-PASS 76,15000000,2,2829839 with BOTH live pass raws
  BYTE-IDENTICAL to the published formal fresh pair 2fc73076...
  INCLUDING wall_s 5/5 (no straddling on this host, as in the kit's
  own 4-cold-pass record).
- third_impl.js 08ea958f re-run fresh x2 on this host: ALL
  node-level fields reproduce exactly (LOSS(2) nodes 3,249,001 /
  expansions 1,852,014 / ttOverwrites 76,502 / quads 95,670 / clean /
  legalDerived 76 == legalIn); wall_s 10.09/9.87 bookkeeping only.
- Battery battery_k22_415110.py (final sha 1e4c0efd...), machine
  adaptation of this host's validated k21 battery: N1-N3 + T1-T6
  ALL FAIL-CLOSED (10/10) and the clean control PASS with kitout
  byte-identical to the canonical kitout.
- DISCLOSED development incidents caught by the fail-closed checks
  themselves (evidence the gates work as designed): (a) the first
  k22 maker build carried a full-sha TRANSCRIPTION TYPO in GATE_RAW
  / SCRATCH_DISCLOSED (2fc73076...fd9e99 instead of ...fd0e99) and
  the maker correctly aborted GATE FAILED at the G1 published-raws
  pin; (b) the first k22 battery build used the k21 kit head-basis
  numbers in the T5 batch-summary patch and the battery's own
  coherence assert caught it before any case mis-ran.

## Resume (next run: re-fetch latest main FIRST)

- If the k21 adoption Part is published with merged head 30db3ff3
  and its reaudit is under way or done, this lane proceeds to the
  k22 adoption declaration -> kit -> completion log, reusing this
  scratch (all shas above); the live gate re-run and battery re-run
  at declaration time are still required by publish-then-execute on
  the then-current host.  The k22 reaudit refresh clone (231ec53d
  lineage, 2-region byte-clone of f306885e) is additionally
  pre-validated on this host (log 44b1572c).
- If a parallel session has already declared the k22 adoption
  (declaration-commit first-line prefix check, not contains), fall
  back to independent verification with this scratch as the
  dual-construction basis.
- The standard 11x11 empty board, all 19 central-reply roots, the
  two-stone root {60,27}, its remaining third moves {100,108}, S2
  and every closure class (12264, 12290, 12291, 29734 included)
  remain UNKNOWN at all times; verdicts are not consumed; nodes/
  wall_s are bookkeeping.
