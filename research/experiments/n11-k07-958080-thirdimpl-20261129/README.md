# n11 k07 958080 third-implementation corroboration 2026-11-29

Kit of the third-implementation corroboration for the k07 WIN(1)
row of the k07 958080 15M re-escalation (kit `fe663686`),
declared single-owner publish-then-execute at `331daebb` (the
same single-owner pillars declaration as the k07 cppgate kit).
11x11 verdict status: **UNKNOWN everywhere**.

## Result

- third_impl.js sha256 `08ea958f...` (the canonical third
  implementation, sha-verified on this host, unchanged from the
  published k06 thirdimpl kit).
- Invocation: `--row=k07 --stones=5 --legal=76
  --lo=1152921508919640064 --hi=68719476736 --cap=400000000
  --wallcap=260 --memo-power=22`, two independent runs.
- **CORROBORATION-PASS: result 1 (WIN, consistent with the
  published 15M WIN(1) row and the C++ gate GATE-PASS
  76,15000000,1,4701704), passes identical (nodes 5,427,297 /
  expansions 3,063,352 / ttOverwrites 1,287,210 / quads 95,670 in
  both runs; wall_s 16.38 / 15.47; legalDerived 76 == legalIn).**
  A pre-declaration scratch pair (disclosed in the declaration)
  matched these values exactly (scratch wall_s 15.43 / 15.43).
  Output rows in output/ti/k07.p1.txt, k07.p2.txt; flat v1
  summary in output/pillars-summary.json.
- Claim status: pillar bookkeeping only; NO verdict consumed.
  The k07 WIN(1) row is adopted into the canonical head only by a
  separate single-owner adoption Part (which must first
  re-measure the non-serving owner statuses 34255/34266 fresh at
  the then-current head).  The standard 11x11 empty board and
  every closure class (34269, 34255, 34266 included) stay
  UNKNOWN; nodes, expansions and wall_s are bookkeeping.
