# n11 k23 415111 15M reescalation PRE-DECLARATION SCRATCH (2026-11-29)

Third-host pre-declaration scratch for the TWENTY-EIGHTH selection
FIFTEENTH probe candidate k23 (s5 index 415111), prepared while the
k21 adoption Part is still unpublished by its owner (single-owner
sequencing holds: the k22 adoption Part belongs to this lane and
remains gated on the owner's k21 adoption Part; NOTHING here adopts
a row, consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before and during this scratch (HEAD moved
ffeb3377 -> a85987ce, fast-lane K1433/K1434 items only, paths
non-overlapping). The k21 415109 15M adoption Part (declaration ->
kit -> completion log) is NOT yet published by the k21 premeasure
owner. The k22 415110 15M adoption Part is this lane's assignment
and stays unstarted. This scratch therefore targets the NEXT
worklist head only as a pre-validated candidate.

## Environment reconstruction (all from published bytes, sha-verified)

- gate sources trio pinned at commit 154f3b7a fetched and
  sha256-verified: root kyouen_dfpn_root.cpp 9193f5b6...,
  micro kyouen_residual_micro.hpp 5976935d...,
  quarantine n11_s5_quarantine.hpp 2e36d694...
- zig 0.13.0 tarball d45312e6... verified; gate built with
  `zig c++ -std=c++20 -O2`; host binary sha256 2d286fc396fce02ae2
  0b3eaf7ff1d23483417f1bf52ffa28fb8c68075fcaf438 (fresh host, new
  binary sha as expected).
- k18 CALIBRATION: the published k18 input csv (40a6aa78...,
  key 1152921504606848033:268435456, legal 88) replayed at the 15M
  budget reproduces the published k18 raw BYTE-EXACTLY, sha256
  04975a19ee7eca543a90d9f24e384f44cf2325e9ed48b3d0fbccd39581a98e12
  INCLUDING the wall_s 5 bookkeeping field (single pass; the host is
  fast enough to hold wall_s 5).
- pinned refresh inputs fetched and sha-verified: dependency-graph
  54f9c364..., update8 b658290a..., Board independent.py 954d3a10...,
  evidence policy 78655e94..., quarantine 81d23160... (all five
  exact).
- SCEN reconstruction by hand-merge: published k20 head a6dfdd15...
  (6,928 rows, from the k20 adoption kit output/merged) + the
  published k21 row `s5verdict,1152921538966586401,0,5,2,3618190`
  -> 6,929 rows, sha256 30db3ff3... (k21 SCEN pin, byte-exact,
  insert 0-based 767 = 1-based 768), then + the published k22 row
  `s5verdict,1152921573326324769,0,5,2,2829839` -> 6,930 rows, sha256
  f8691176660ec03c977009d18ad899dc17b8e0e0ac625f914271f86f0ad0c506
  (k22 SCEN pin, byte-exact, insert 0-based 795). TWO consecutive
  step merges byte-exact on this fresh host.
- published k22 premeasure refresh script f306885e (reaudit/scripts/
  refresh-premeasure-k22-415110.py) re-run 3x against the
  reconstructed SCEN: ALL FOUR published output pins reproduced
  BYTE-IDENTICALLY on every run: summary d3f05554...,
  closure-classes 647b790d..., per-root-coverage be1b75cf...,
  probe-worklist d2698a1f... (3,712,907 B, 64,223 rows + header).
  Third independent host confirmation of the k22 premeasure.

## k23 row identity (mechanical, not transcribed)

The reconstructed probe-worklist head row is:
`1,415111,1152939096792892449,0,87,12264,19,0,5,3`
i.e. k23 = s5 415111, key 1152939096792892449:0, legal 87, serving
class 12264 with class_unknown_now 19, matching the published k22
premeasure commit adb40c36. The scratch input csv
`target,0,5,1152939096792892449,0,87,0,0,0,0,0`
(sha256 ad8149354117da5aa8b622a324544ac3d90b0fa112647bac9b6731d39afb320f)
was hand-typed from the published commit message FIRST and then
verified field-by-field against the mechanically reconstructed
worklist head; zero deviation. Disclosure: the mechanical
verification came after the first gate run (the hand-typed row was
already correct; no rerun needed).

## k23 15M scratch result (MEASURED, fail-closed, pre-declaration)

- C++ gate pair (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`):
  p1 = p2 = **LOSS(2), nodes 4,001,807 = 26.7% of the 15M budget**
  (4001807/15000000 = 26.68%), wall_s 8/8, raws BYTE-IDENTICAL:
  sha256 0b3e1421a7691eaf4b9faf8961f19aa3137db8105b66c8acab1fc4afd30f7bde
  for BOTH passes. If sustained through the formal reescalation
  (after k21 and k22 adoption Parts land and the worklist head is
  re-derived at the then-current head of record), this would be the
  FIFTEENTH consecutive worklist-head LOSS of the chain (k09..k22
  are the first fourteen); WIN-stop did not fire (it is
  WIN-specific).
- third_impl.js (published canonical second implementation,
  08ea958f...) fresh 3 passes:
  p1 = p2 = p3 = **LOSS(2), nodes 4,636,586, expansions 2,571,905,
  ttOverwrites 659,034, quads 95,670, legalDerived 87 == legalIn,
  reason clean**, wall 14.23 / 13.98 / 13.79 s - all node-level
  fields identical across the three passes. Result-level agreement
  with the C++ gate.

## VOID clause

The gate replay row is self-contained (the row's key and budget
fully determine the search), but the SELECTION context is not: this
scratch assumes the k22 adoption merged head will be byte-identical
to the k22 premeasure SCEN pin f8691176... and that the worklist
head at that head will be s5 415111. If the owner's k21 adoption
Part or this lane's k22 adoption Part produces a different merged
head, or if the worklist head at the actual k23 selection differs,
this scratch is VOID as a reescalation pre-registration and the
formal k23 reescalation must re-derive and re-run everything fresh
(the row result itself stands as an experiment fact about one s5
position either way).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position. It is NOT a
verdict for the serving class 12264, NOT a win-hit, NOT a coverage
event, and NOT an adoption. Nothing was adopted in this scratch and
no canonical adoption effect (census, ladder, owner union, update8,
worklist) is asserted.

## Claim status

NO verdict claimed or consumed. The standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure
class (12264 and all co-owners): UNKNOWN. Nodes and wall_s are
bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The gate run needs ONLY the pinned sources + zig 0.13.0 + the
  input csv; it does NOT read the merged cache (the exact-replay
  row is self-contained), so the k23 gate result is independent of
  the adoption sequencing; only the worklist-head derivation needs
  the SCEN.
- Working tree /home/user/lane63/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log (gate sources 154f3b7a trio, zig d45312e6, k20 head a6dfdd15
  from the k20 adoption kit, the two verdict rows, the k22
  premeasure script f306885e, the five pinned refresh inputs).
- Re-fetch latest main before any further step (hourly parallel
  runs; the fast lane is actively pushing K-items).
