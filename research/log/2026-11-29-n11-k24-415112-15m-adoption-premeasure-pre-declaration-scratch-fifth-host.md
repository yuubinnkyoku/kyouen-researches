# n11 k24 415112 15M adoption-premeasure PRE-DECLARATION SCRATCH (2026-11-29)

Fifth-host pre-declaration scratch for the k24 415112 15M canonical
LOSS-row ADOPTION PREMEASURE, prepared while the k21 adoption Part is
still unpublished by its owner (single-owner sequencing holds: the k22
adoption Part belongs to this lane and remains gated on the owner's
k21 adoption Part; NOTHING here adopts a row, consumes a verdict, or
claims a board outcome).  This scratch extends the published k23
premeasure scratch 01821f24 and the k24 reescalation scratch 1663335d
with: (a) fifth-host reproductions of the k22 refresh and the k23
premeasure pins, (b) the k24 SCEN candidate construction (a NINE-step
hand-merge calibration, all byte-exact), (c) the FULL k24
adoption-premeasure measurement (three-region clone of the published
k22 refresh, three byte-identical runs), and (d) the pre-registered
k24 deltas, plus the k25 415113 15M reescalation pre-declaration
scratch published separately.

## Situation at HEAD

Latest main re-fetched before this scratch (HEAD 1663335d, no new
commits since the previous lane session; the k21 415109 15M adoption
Part (declaration -> kit -> completion log) is still NOT published by
the k21 premeasure owner).  The k22 415110 15M adoption Part is this
lane's assignment and stays unstarted.  This scratch therefore only
PRE-MEASURES the next-next worklist head k24 as a pre-validated
candidate.

## Environment reconstruction (all from published bytes, sha-verified)

- gate sources trio pinned at commit 154f3b7a fetched and
  sha256-verified: root kyouen_dfpn_root.cpp 9193f5b6..., micro
  kyouen_residual_micro.hpp 5976935d..., quarantine
  n11_s5_quarantine.hpp 2e36d694... (all three exact).
- zig 0.13.0 tarball d45312e6... verified; gate built with
  `zig c++ -std=c++20 -O2`; host binary sha256
  3b7687b5dd291b2d6b8aedadf63b6be056749f1892296b98c727380c27d733a7
  (fresh host, new binary sha as expected).
- k18 CALIBRATION: the published k18 input csv (40a6aa78..., key
  1152921504606848033:268435456, legal 88) replayed at the 15M
  budget reproduces the published k18 raw BYTE-EXACTLY, sha256
  04975a19ee7eca543a90d9f24e384f44cf2325e9ed48b3d0fbccd39581a98e12
  INCLUDING the wall_s 5 bookkeeping field.
- pinned refresh inputs fetched and sha-verified: dependency-graph
  54f9c364..., update8 b658290a..., Board independent.py
  954d3a10..., evidence policy 78655e94..., quarantine
  81d23160... (all five exact).
- published head caches fetched from the adoption kits and
  sha-verified: k16 a0aeb868 (6,924), k17 5d4106a5 (6,925), k18
  0efa02ca (6,926), k19 eb147098 (6,927), k20 a6dfdd15 (6,928);
  published increments k17..k20 sha-verified.

## Hand-merge calibration (nine steps, all byte-exact)

The sorted-insert hand-merge procedure reproduces LIVE on this host,
byte-exactly, ALL NINE consecutive steps: k16+k17row -> 5d4106a5,
k17+k18row -> 0efa02ca, k18+k19row -> eb147098, k19+k20row ->
a6dfdd15 (all four DIFFED against the published head-of-record files,
byte-identical), k20+k21row -> 30db3ff3 (k21 SCEN pin, insert row-pos
0-based 767), k21SCEN+k22row -> f8691176 (k22 SCEN pin, 0-based 795),
k22SCEN+k23row -> 18c12d75 (k23 SCEN pin, 0-based 1134, all matching
the published scratch 01821f24), and the NEW step: k23SCEN + the
measured k24 LOSS row `s5verdict,1153062242095203361,0,5,2,5503236`
gives the **k24 SCEN candidate
f2db44e25923bc4ee13d2fa9ecd65a18e83c2fe077a79c5f2d7eb23cc182c145
(6,932 rows WIN 234 / LOSS 6,698, insert row-pos 0-based 1250)**.

## k22 refresh + k23 premeasure reproductions (fifth host)

- The published k22 refresh script f306885e re-run UNCHANGED 1x
  against the reconstructed k22 SCEN: ALL FOUR published output pins
  reproduced BYTE-IDENTICALLY (summary d3f05554..., closure-classes
  647b790d..., per-root-coverage be1b75cf..., probe-worklist
  d2698a1f..., 3,712,907 B).  Fifth independent host confirmation of
  the k22 premeasure.
- k23 premeasure reconstruction: a fresh three-region clone of the
  published k22 refresh (docstring, CACHE path ->
  n11-k23-415111-15m-adoption-premeasure-20261129/scen/...,
  expected cache sha -> 18c12d75...; computation region
  machine-verified byte-identical by reverting the three regions;
  script sha256 cf6e697b... on this host - NOT byte-identical to the
  unpublished fourth-host clone 30cacbc6 because the docstring text
  is newly written, DISCLOSED; the reconstructed CACHE path string
  was inferred from the k22 naming template and CONFIRMED by the
  byte-identical summary pin) run 3x against the reconstructed k23
  SCEN: all three runs BYTE-IDENTICAL and reproduce ALL FOUR
  published k23 premeasure pins: summary 84a650aa...,
  closure-classes f4753364..., per-root-coverage c71d8532...,
  probe-worklist 2beaef33... (3,712,854 B).  Fifth independent host
  confirmation of the k23 premeasure.

## k24 premeasure clone (three regions, pre-registered measurements)

- Clone refresh-premeasure-k24-415112.py (sha256
  b55b29d5fb9a2cd910131a0c835eecff1e828b5520cc41768aca6d332ba2732a)
  = machine byte-clone of the published k22 refresh f306885e
  differing in EXACTLY the three regions (docstring, CACHE path ->
  n11-k24-415112-15m-adoption-premeasure-20261129/scen/...,
  expected cache sha -> f2db44e2...); the computation region is
  byte-identical (machine-verified by reverting the three regions
  and comparing bytes).  Run 3x against the k24 SCEN candidate:
  all three runs BYTE-IDENTICAL:
  summary 7f243a5afcd254b4dfaeb351f92d2f1df497fb3ed1ebaa45af7416a25a4ec35d,
  closure-classes d72365a9749cd50d5294db18295f68148bcf3df21638bb7b2f199c53f676ad0d,
  per-root-coverage 058be7800da53e61be711805734440758d225b3f1ff8bd69ed7c0a22185f3a45,
  probe-worklist d1e1c6b0129e64223a1c079e8eadbc6cb24a5ce5c0a502021bde6e2ebbf8c489
  (3,712,801 B; size-policy non-public, regenerable).
- MEASURED k24 premeasure deltas (pre-registration for the later k24
  adoption premeasure/reaudit, all measured at the k24 SCEN
  candidate against the fifth-host k23 premeasure baseline):
  - census: ZERO flips (unknown 34,334 / excluded_now 186 /
    free_now 39 / excluded 390 identical on both sides).
  - ladder: 796 rows STAY, membership churn ZERO, and like k23 (and
    unlike k22's tie-crossing) the ONLY changed cell is the serving
    class 12264 rank 1 unknown_now 18 -> 17 via its OWN row; NO rank
    churn anywhere else.
  - **MEASURED owner union of s5 415112 = [12264, 12299, 12300,
    17169]** - all four are immediate direct-superset owner
    descendants of the adopted row (the k20/k21/k22/k23 pattern);
    co-owners 12299, 12300, 17169 are ALL OFF-LADDER (absent from
    closure-classes.csv).  Method: graph s4_cost membership of the
    adopted s5 index, calibrated by reproducing the published k20
    union [12264, 12284, 12285, 33304], k21 union [12264, 12288,
    12289, 30683], k22 union [12264, 12290, 12291, 29734] AND k23
    union [12264, 12293, 12294, 27518] exactly, together with all
    their published dual frames (cost and direct, 16 frame pairs).
  - dual frame (is_direct = mask-contained, cbits+1 stones, the
    published k20 measurer e4a38925 definition): cost frames 12264
    18 -> 17, 12299 106 -> 105, 12300 107 -> 106, 17169 110 -> 109;
    direct frames 12264 18 -> 17, 12299 42 -> 41, 12300 66 -> 65,
    17169 73 -> 72.  ALL FOUR owners are immediate direct-superset
    descendants, so ALL FOUR direct frames drop (the k20 pattern).
  - update8 resolved 317 -> 318.
  - joint greedy 43,163 UNCHANGED - the NINTH consecutive
    zero-change joint-greedy step of the chain (unique_groups
    2,115 unchanged).
  - root 5 single reroute 2,850 -> 2,849 (the only per-root greedy
    churn; free_thirds_now churn ZERO on all 20 roots).
  - group_best_options_nonfree 2,076 unchanged; win_hit_groups 40
    unchanged (a LOSS row never win-hits).
  - worklist 64,222 -> 64,221 (-1, the adopted row 415112 is
    consumed): new head **k25 = s5 415113, key
    1153202979583558689:0, legal 76, serving class 12264
    unknown_now 17**; second s5 415114 key
    1152956688978936865:0 legal 85; third s5 415115 key
    1152921504606848033:64 legal 77.
  - inputs 6,931 -> 6,932; cache_rows_in_universe 1,087 -> 1,088;
    known_universe_indices 1,110 -> 1,111.

## VOID clause

The gate replay rows are self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21 adoption merged head will be byte-identical
to 30db3ff3..., the k22 adoption merged head byte-identical to
f8691176..., the k23 adoption merged head byte-identical to
18c12d75..., and the worklist head at the k24 selection equal to s5
415112.  If any adoption Part produces a different merged head, or
if the worklist head at the actual k24 selection differs, this
scratch is VOID as a pre-registration and the formal k24
reescalation and premeasure must re-derive and re-run everything
fresh (the gate row result stands as an experiment fact about one s5
position either way; the hand-merge, clone-construction and
measurement procedures remain reusable).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT a
verdict for the serving class 12264, NOT a win-hit, NOT a coverage
event, and NOT an adoption.  Nothing was adopted in this scratch and
no canonical adoption effect is asserted; the deltas above are
MEASUREMENTS of the premeasure mechanism at the SCEN candidate,
pre-registered for the later fail-closed reaudit.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264, 12290, 12291, 29734, 12293, 12294, 27518, 12299,
12300, 17169 and all co-owners): UNKNOWN.  Nodes and wall_s are
bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The premeasure clone needs ONLY the five pinned refresh inputs +
  the k24 SCEN (= the published k20 head of record a6dfdd15... +
  the k21/k22/k23/k24 verdict rows, hand-merge calibrated as above;
  the k24 row is pinned by the published k24 reescalation scratch
  1663335d).
- Working tree /home/user/lane65/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log plus scratches 01821f24 and 1663335d (gate sources 154f3b7a
  trio, zig d45312e6, the k16..k20 head caches and k17..k20
  increments from the adoption kits, the k21/k22/k23/k24 verdict
  rows, the k22 refresh script f306885e, the five pinned refresh
  inputs, the k20 measurer e4a38925 for the dual-frame definition).
- Re-fetch latest main before any further step (hourly parallel
  runs; the fast lane is actively pushing K-items and this lane's
  k22 adoption Part is gated on the owner's k21 adoption Part).
