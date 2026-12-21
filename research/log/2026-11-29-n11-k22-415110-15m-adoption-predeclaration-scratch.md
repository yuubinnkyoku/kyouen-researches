# 2026-11-29 n11 k22 415110 15M adoption PRE-DECLARATION SCRATCH preparation

Single-owner lane note.  The k22 415110 15M canonical LOSS-row adoption
Part belongs to the k22 premeasure owner (this lane, premeasure commit
adb40c36) but is sequenced AFTER the k21 415109 adoption Part by its
owner (k21 premeasure 751f6449 lineage).  At the latest main re-fetch of
this session (HEAD b5fadc13, 2026-11-29T20:00Z) the k21 adoption
declaration/kit/completion log are NOT yet published, so this session
pushed nothing to the adoption Part and instead completed the full
pre-declaration scratch for it on a fresh host.  NOTHING is adopted
here; no verdict is consumed; the standing anchor remains the k21
SCEN candidate head of record 30db3ff3... until the k21 adoption Part
lands.  If the k21 adoption owner's published merged head differs from
30db3ff3... for any reason, this scratch is void and must be redone.

## Fresh-host environment reconstruction (all from published bytes)

- Pinned inputs sha-verified: dependency graph 54f9c364..., Board
  independent.py 954d3a10..., evidence policy 78655e94..., quarantine
  81d23160..., update8 plan b658290a....
- k20 head of record a6dfdd15... fetched from the published k20
  adoption kit (290,436 B) and sha-verified; hand-merge reproduced the
  published k21 SCEN pin 30db3ff3... byte-identically (insert pos 767
  0-based, 6,929 rows WIN 234 / LOSS 6,695) and then the k22 premeasure
  SCEN pin f8691176... byte-identically (k22 row
  s5verdict,1152921573326324769,0,5,2,2829839, insert pos 795 0-based,
  6,930 rows WIN 234 / LOSS 6,696).
- Published k22 premeasure refresh f306885e re-run 3x against the
  reconstructed SCEN: ALL FOUR outputs byte-identical to the published
  premeasure pins (refresh-summary d3f05554..., closure-classes
  647b790d..., per-root-coverage be1b75cf..., probe-worklist
  d2698a1f... 3,712,907 B) and to each other.
- C++ scrutiny gate rebuilt on this host from the pinned sources
  (kyouen_dfpn_root.cpp 9193f5b6..., kyouen_residual_micro.hpp
  5976935d..., n11_s5_quarantine.hpp 2e36d694..., commit 154f3b7a)
  with zig 0.13.0 (tarball sha d45312e6... verified); host binary
  ab6b236b....  Calibration: the published k18 15M raw 04975a19...
  is reproduced BYTE-EXACT including wall_s 5 on both passes.
  Live k22 15M gate pair on this host: GATE-PASS 76,15000000,2,2829839,
  both pass raws byte-identical 2fc73076... (wall_s 5/5, no
  straddling).  third_impl.js 08ea958f fresh pair re-run: all
  node-level fields reproduce (LOSS(2) nodes 3,249,001 / expansions
  1,852,014 / ttOverwrites 76,502 / quads 95,670 / clean / legalDerived
  76 == legalIn; wall_s 9.93/10.13 bookkeeping).

## Pre-declaration kit scratch (UNPUBLISHED, reusable next run)

- Maker make_adoption_k22_415110.py (sha fd69bf51...), a machine
  adaptation of the published k20 maker (kit 6eab67e0, maker sha
  02de81fc...): counted replacements only, computation regions
  byte-identical to the k20 template's structure with k22 constants
  (BASE 30db3ff3, merged expected f8691176, EXPECT_QUAD
  76,15000000,2,2829839, gate raw 2fc73076, third 3,249,001/1,852,014/
  76,502/95,670, batch-summary pins 415110/30db3ff3/fc8d7448), G2c
  STRICT byte-identity version (no wall_s straddling this Part), and
  the hand-merge calibration list extended with the k19+k20 ->
  a6dfdd15 and k20+k21 -> 30db3ff3 steps.
- MAKER-PASS x2 on independent fresh trees: increment
  f06c833e... (1 row), merged f8691176... = the published premeasure
  SCEN pin byte-identical, merge-audits run1/2/3
  b7faa2a9.../8f19b0d8.../fd9ad4c6..., adoption-manifest
  85753894...; kitout byte-identical across both maker runs.
- Battery battery_k22_415110.py (sha 3af3fd96...), machine adaptation
  of the published k20 battery: N1-N3 + T1-T6 ALL FAIL-CLOSED (10/10)
  and the clean control PASS with kitout byte-identical to the
  canonical kitout.
- Reaudit refresh clone refresh-adoption-k22-415110.py (sha
  231ec53d...), 2-region byte-clone of the published premeasure
  refresh f306885e (docstring + CACHE path only, expected sha
  unchanged): 3 runs byte-identical; closure-classes / per-root /
  probe-worklist byte-equal to the premeasure outputs; refresh-summary
  differs in EXACTLY 1 field (pins/merged_cache/path) per the k19
  precedent.

## Resume (next run: re-fetch latest main FIRST)

- If the k21 adoption Part is published and its merged head is
  30db3ff3..., this lane proceeds to the k22 adoption declaration ->
  kit -> completion log, reusing this scratch (all shas above); the
  live gate re-run and battery re-run at declaration time are still
  required by the publish-then-execute procedure on the then-current
  host.
- If a parallel session has already declared the k22 adoption Part
  (declaration-commit first-line prefix check, not contains), fall
  back to independent verification of the owner's kit with this
  scratch as the dual-construction basis.
- The k22 adoption reaudit (measurer + battery-external + census
  deltas, k20 reaudit kit bdcbc2b3/071bfc64/a134e669 template) then
  follows; the reaudit refresh clone above is ready.
- The standard 11x11 empty board, all 19 central-reply roots, the
  two-stone root {60,27}, its remaining third moves {100,108}, S2 and
  every closure class (12264, 12290, 12291, 29734 included) remain
  UNKNOWN at all times; verdicts are not consumed; nodes/wall are
  bookkeeping.
