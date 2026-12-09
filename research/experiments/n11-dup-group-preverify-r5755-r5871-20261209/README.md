# n11 dup-key group preverify: r5755==r1272 and r5871==r1275 (third-party, read-only)

Session: 2026-12-09 ~03:45Z long-term-lane session (third party; lanes
14161/14168/12857 were measured by earlier owner sessions; this kit
only reads primary on-disk outputs and consumes no verdicts).

## Scope

The two dup-key group candidates carried over from the 00:50/00:55Z
preverify kits ("reflect into the next census") are mechanically
confirmed here from primary sources, so the next coverage census can
cite this kit instead of re-deriving:

- group 1: r5755 (14161 lane, `_n11-220th-class14161-lane`) ==
  r1272 (12857 lane, `_n11-164th-class12857-lane`)
- group 2: r5871 (14168 lane, `_n11-177th-class14168-lane`) ==
  r1275 (12857 lane, `_n11-164th-class12857-lane`)

Both rows in each group are already two-impl closed (gate 4/4 +
third A/B pair) on BOTH sides, so the dup closure is a pure
bookkeeping/compute-saving fact: no new computation is owed for the
duplicate side, and the cross-lane agreement doubles as a
determinism check of the pinned engine across lanes.

## What is checked (verify_dup_groups.py, from-scratch parser)

Per group, 12 checks (24 total, all PASS, 0 FAIL):

- D1: `input.csv` byte-identical across the two lanes (sha256).
- K: worklist key `lo:hi:legal` identical (probe-worklist.csv pin
  202992f5434aeeaa).
- G1-G4: gate pass i (i=1..4) replay fields 4-8 node-exact across
  lanes, i.e. same legal count, cap, result and nodes per pass.
- GD: `r*.done` marker content equal across lanes.
- TA/TB: third A and third B node-identical across lanes on
  fields 3-8,10+ (row id and wallS excluded by design).
- TP: A/B pair-identical within each row (wallS excluded).
- TD: `r*.third.done` marker content equal across lanes.

## Results (output/verify-output.txt, 2-run byte-identical)

- r5755 == r1272: WIN(1) two-impl on both sides.
  gate 4/4 node-exact WIN(1) @9,974,293 @15M;
  third A/B pair-identical WIN(1) @11,769,370 (second 6,310,944,
  quads=95670, ttOverwrites=7,575,066); input sha256 3685da02f7fe7b5d...
- r5871 == r1275: WIN(1) two-impl on both sides.
  gate 4/4 node-exact WIN(1) @7,055,066 @15M;
  third A/B pair-identical WIN(1) @8,238,527 (second 4,536,006);
  input sha256 2b694bd09a2038f2...

SUMMARY ok=24 bad=0. Determinism re-run byte-identical
(verify-output-run2.txt). Only row-id and wall-clock fields differ
across lanes, as designed.

## Census effect (for the next census to apply)

Two additional closed dup-key groups beyond the 56 groups in the
2345Z census edition (`_coverage-census-20261208-2230z`), pending
the census's own re-gather. No closeout-queue reordering is claimed
here; the census parser decides queue effects.

## Epistemic status

Standard 11x11 empty board, all 19 roots, the two-stone root
{60,27}, third moves {100,108}, S2, and every closure class
(incl. 14161/14168/12857) remain UNKNOWN at all times. Verdicts
are NOT consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner only. Nodes/wall_s are
df-pn bookkeeping, not game outcomes or distances.

(check.py/build.py not run; no repo checkout; computer unreachable.)
