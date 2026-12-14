# Third-party xcheck of the r7026 dup-pin side kit (1230z) — XCHECK PASS

Cross-lane third-party re-verification of
`research/experiments/n11-r7026-duppin-side-1230z-20261214`
(published 12:41:08Z, commit fd621400, by the parallel 1230z session;
discharges the last standing class-4137 obligation, the
r2328==r7026 forward dup pin). This xcheck ran in the same fresh
1230z long-term-lane sandbox that produced the 5rows-kit xcheck
(Addendum 13), with no lane mount and no bank work dirs: every input
was fetched from main and re-hashed locally before any check.

## X1 transport (independent implementation)

All 31 files listed in the target kit's `MANIFEST-sha256` were fetched
from main and verified: **31/31 OK, 0 mismatch, 0 missing** (the four
0-byte `.err` files hash as the empty-file sha256
e3b0c442..., consistent with the "empty stderr" claim). Re-derived
inside `xcheck_r7026duppin.py` (U0) so the published run logs carry
the per-file PASS lines.

## X2 published verifier re-run

`verify_r7026_duppin.py` was executed twice against the fetched kit:
**R7026DUPPIN_OK checks=92 BAD=0, exit 0, both runs byte-identical,
and byte-identical to the published `output/verify-run1.txt`**
(sha256 45c9d707d3e348b920b557d1a69fdd9aace55f685c60d7a0f37602dd9d23a18c).
Copies pinned here as `output/verify-rerun1.txt` / `verify-rerun2.txt`.

## X3 independent re-implementation (xcheck_r7026duppin.py, 122 checks)

Written from scratch; does NOT reuse `verify_r7026_duppin.py` code.
Re-derives the full dup-pin discharge from the kit files plus two
independently published 1105z lane-completion kit files (pinned here
under `reference/`):

- U0 transport (31 sha256 + manifest-count).
- U1 dup-key identity: both pinned worklist lines carry s5_index
  153612, key 3459327463775010816:68719476736, legal 90,
  membership_class_count 2, serving classes 4137 / 5842.
- U2 facts + input CSV: the kit's r2328 facts line is checked against
  the **1105z kit's facts file** (independent published source, not
  the kit's own copy); the r7026 input CSV is byte-identical to the
  r2328 lane input CSV (dup-key witness) with correct
  target/stones/lo/hi/legal fields.
- U3 gate batteries: r7026 (fresh, from output/) and r2328 (reference
  copy) each 4/4 node-exact at 15M with per-pass stones=5, is_or=0,
  budget, dup-key, wall_s>0, replay_done and (r7026) empty stderr;
  both result=1 @3,771,369; `.gate.fields4-8` marker.
- U4 third pairs: A/B node-identical (wallS excluded) on both rows,
  result=1 @4,391,254 clean; **cross-row ledger identity on every
  field except the row id and wallS** (same secondary count
  2,308,943, same quads=95670, ttOverwrites=488311, memoPower=22).
- U5 markers: r7026.done / r7026.third.done / r2328 reference markers.
- U6 measure.log hygiene: START asset-pin prefixes
  (bin=36542394eb3f7ab0, third=08ea958ff59c3234), gate 4/4 line,
  third pair line, DONE line, free of HARD_ERROR / FINDING /
  NOT_NODE_EXACT / PAIR_MISMATCH / empty tokens.
- U7 **ARMED pin values vs the independently published 1105z report**
  (beyond the published verifier, which only uses the kit's own
  r2328 reference copies): the 1105z kit's `results-gate-4137.csv`
  row r2328 publishes cap=15000000, verdict=1, nodes=3,771,369,
  third verdict=1, third nodes=4,391,254, third pair identical — the
  r7026 side measurement reproduces those ledger values exactly.
- U8 driver hardening disclosure: `measure_r7026.sh` treats
  empty/short/corrupt output as a hard error (exit 1, the 1215z
  r2325 lesson), uses the lane gate command line at 15M, the literal
  third command line for row 7026, and pins the full host_bin /
  third_impl.js sha256 values.

Result: **XCHECKR7026_OK=122 BAD=0**, exit 0, two runs byte-identical
(`output/xcheck-run1.txt` / `xcheck-run2.txt`).

One verifier-side bug during development is disclosed: the first
draft expected a variable-style third command line; the driver uses
literal values — fixed before publication, no false PASS/BAD ever
emitted (the single BAD was this implementation bug, not a kit
defect).

## Limits (explicit)

This xcheck re-derives the dup-pin discharge and its internal
consistency from published files; it does NOT re-execute the df-pn
gate or third computations. The probe worklist sha256 pin
(202992f5...) cannot be independently verified here (the worklist
file is not published in the repo); the two worklist lines are
checked for internal consistency only. r7026 remains adoption-pending
scratch; the future class-5842 lane will still measure r7026
lane-side in due order (r2312 precedent), and that lane's pincheck
must keep checking r7026 against the r2328 ledger values.

## Epistemic state

No new mathematical claims. **11x11 empty board UNKNOWN (unchanged).**
result=1 is a per-row df-pn gate result for one specific probe
position, not a board verdict; nodes are df-pn ledger counts, not
distances; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only. check.py / build.py not run (no repo checkout;
n11-lane convention). The user's computer is unreachable
(scheduled-task execution).
