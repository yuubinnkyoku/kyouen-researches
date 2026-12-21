# 2026-12-05 n11 q7 IE key-packing second-host 139th host (kit 2)

Long-term lane, 139th host execution, second kit. Audit-only; no
measurement; standard 11x11 empty board UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## What was done

The carried-over item "q7 IE fixed orders_allfull.js (979102fc)
second-host" (open since the 137th host kit 3 log): a second-host
verification of the 32-bit key-packing fix in
four-row-q7-allfull-bonferroni-20261205, the IE side of the
two-algorithm determination of N(20,24).

## Verified facts (all gates PASS, verifier run 2x byte-identical)

- **F1 (new defect finding)**: the published "fixed"
  orders_allfull.js at main HEAD (blob 5b2b73fb, identical at
  979102fc) is NOT EXECUTABLE. It references POW inside main()
  (key = Smask * POW + packed and the byS recovery), but POW is a
  const local to buildSplit() that is not returned. Every run exits
  with ReferenceError: POW is not defined before any counting
  (verified live at m=8). The orders_m20.jsonl record published in
  the same commit (ms=478531) cannot have been produced by this
  exact file; the publishing host ran a working variant that was
  not the one committed. One-line omission, not a semantic
  difference.
- **F2**: a one-line repair (const POW = 2 ** NC in main;
  scripts/orders_allfull_repaired.js, otherwise byte-identical to
  the published file) reproduces the published fixed-IE records
  exactly (N, full S histogram, NC, rows, total_tuples,
  subsets_used, dropped_orders; ms excluded) for m=7..19, all 13
  cells re-run on this host. This host is ~2x faster than the
  publishing host (m=19: 209-229 s vs 492 s published).
- **F3**: the published pre-fix script (blob 9689d29d, broken
  packing (Smask << NC) | packed with >>> NC recovery) re-run
  unchanged at m=17, 18, 19 agrees exactly with the repaired script
  and the published records. m=19 is NC=16, the boundary cell of
  the "NC<=16 / m<=19 safe" claim: verified at its boundary on a
  second host.
- **F4**: mechanism demo of the original bug: at NC=17,
  (0x8000 << 17) | 0 evaluates to 0 in JavaScript 32-bit shift
  semantics and collides with the Smask=0 key, while the Number key
  0x8000 * 2^17 + 0 = 2^32 does not. Circle indices 15, 16 are
  silently dropped at m=20; the published broken record
  (N=2220111863420387084, subsets_used=2241 vs fixed 3606) is the
  resulting Bonferroni violator.
- **F5 (hazard)**: two attempts to re-run m=20 both exceeded the
  300 s command cap; the environment reset each time (lane-log
  resets #10 and #11). The m=20 cell remains open on the IE side;
  its value is already cross-confirmed by the independent
  transfer-matrix (K1715, second-hosted as the 137th host kit 3).
  The pre-fix m=20 run was not attempted for the same reason.

## Note for the publishing lane / owner

The in-place repair of the published script is left to the
publishing lane or the owner (the experiment directory is their
primary record per AGENTS.md). This kit documents the defect, the
repaired copy, and the byte-level reproduction of all reachable
published values.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point of this kit. This kit audits reproducibility
of a q=7 wall-counting IE experiment only; no game-theoretic
measurement was made and no verdict was consumed.

## Next resume

- The m=20 fixed-IE rerun needs a host with a longer command cap
  (or a split/checkpointed runner); everything up to m=19 is now
  second-hosted.
- The next closeout window is (this kit, next HEAD] and includes
  the 138th host kits 1-3 and the 139th host kits 1-2.
- Re-fetch latest main before any push; hourly parallel-run
  caution.
