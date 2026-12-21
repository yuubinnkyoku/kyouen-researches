# r5960 third-party preregistration CONFIRMED (2026-12-09 ~09:58Z)

The 14170 remaining-queue dup-partner preregistration (commit aab72372,
09:35:39Z, kit n11-14170-dup-prereg-20261209) was published BEFORE the
14170 driver reached r5960 (START 09:40:31Z, lane14170.log). The
measurement is now complete and matches the pinned predictions
byte-exactly:

- r5960.done = "2 11227634 15000000" == pinned == r5794.done (14161 lane)
- r5960.third.done = "2 13241289 15000000 pair-identical" == pinned ==
  r5794.third.done
- gate decided 4/4 node-exact at 15M (09:48:13), zero WIN/LOSS
  conflicts, zero node-count deviations.

confirm_r5960.py (C1-C4): CONFIRM_OK=7 / BAD=0, two runs
byte-identical. This closes the first end-to-end third-party prereg
chain in the family: pinned prediction -> driver measurement ->
byte-exact match -> cross-lane partner agreement (14161 vs 14170,
independent lane runs, node-exact determinism).

Remaining pinned predictions from aab72372 still open at this note's
time: r5967==r5910 and r5969==r2779 (driver on r5961 at 09:53:41Z);
r5964==r5853 mutual obligation still open on both lanes.

11x11 UNKNOWN at all times; no verdicts consumed; adoption-pending
scratch; WIN/LOSS adjudication chain-owner only; check.py/build.py not
run; no repo checkout; computer unreachable.

## Files

- confirm_r5960.py - pinned confirmation checker (C1-C4)
- output/confirm-output.txt - run 1 (exit 0)
- output/confirm-output-run2.txt - run 2 (byte-identical)
- MANIFEST-sha256
