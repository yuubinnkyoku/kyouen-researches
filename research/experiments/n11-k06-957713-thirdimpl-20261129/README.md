# n11 k06 957713 third-implementation corroboration 2026-11-29

Kit of the third-implementation corroboration for the k06 WIN(1)
row of the k06 957713 15M re-escalation (kit `62de7a88`),
declared single-owner publish-then-execute at `0ccb3ebc` (the
same single-owner pillars declaration as the k06 cppgate kit).
11x11 verdict status: **UNKNOWN everywhere**.

## Result

- third_impl.js sha256 `08ea958f...` (the canonical third
  implementation, fetched fresh from the published k05 thirdimpl
  kit, sha-verified on this host).
- Invocation: `--row=k06 --stones=5 --legal=88
  --lo=1152921504624676864 --hi=68719476736 --cap=400000000
  --wallcap=260 --memo-power=22`, two independent runs.
- **CORROBORATION-PASS: result 1 (WIN, consistent with the
  published 15M WIN(1) row and the C++ gate GATE-PASS
  88,15000000,1,2530544), passes identical (nodes 2,921,465 /
  expansions 1,605,193 / ttOverwrites 28,547 / quads 95,670 in
  both runs; wall_s 8.29 / 8.05; legalDerived 88 == legalIn).**
  A pre-declaration scratch run (disclosed in the declaration)
  matched these values exactly.  Output rows in
  output/ti/k06.p1.txt, k06.p2.txt; flat v1 summary in
  output/pillars-summary.json.
- Claim status: pillar bookkeeping only; NO verdict consumed.
  The k06 WIN(1) row is adopted into the canonical head only by
  a separate single-owner adoption Part.  The standard 11x11
  empty board and every closure class (34269, 34207, 34912
  included) stay UNKNOWN; nodes, expansions and wall_s are
  bookkeeping.
