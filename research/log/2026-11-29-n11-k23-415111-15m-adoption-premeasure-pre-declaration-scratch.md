# n11 k23 415111 15M adoption-premeasure PRE-DECLARATION SCRATCH (2026-11-29)

Fourth-host pre-declaration scratch for the k23 415111 15M
canonical LOSS-row ADOPTION PREMEASURE (and k23 reescalation kit
evidence), prepared while the k21 adoption Part is still unpublished
by its owner (single-owner sequencing holds: the k22 adoption Part
belongs to this lane and remains gated on the owner's k21 adoption
Part; NOTHING here adopts a row, consumes a verdict, or claims a
board outcome). This scratch extends the published k23 reescalation
pre-declaration scratch 1792f057 with: (a) a fourth-host
confirmation of the k23 15M gate and third_impl results, (b) a
machine-adapted k23 gate_runner.sh (GATE-PASS on this host), (c) the
k23 SCEN candidate construction with a SIX-step hand-merge
calibration, and (d) the FULL k23 adoption-premeasure measurement
(clone of the published k22 refresh, three byte-identical runs),
pre-registering every delta for the later k23 premeasure/reaudit.

## Situation at HEAD

Latest main re-fetched before and during this scratch (HEAD moved
5e63ac33 -> 49d6a78f, fast-lane K1437/K1438 items only, paths
non-overlapping). The k21 415109 15M adoption Part (declaration ->
kit -> completion log) is NOT yet published by the k21 premeasure
owner. The k22 415110 15M adoption Part is this lane's assignment
and stays unstarted. This scratch therefore only PRE-MEASURES the
NEXT-next worklist head k23 as a pre-validated candidate.

## Environment reconstruction (all from published bytes, sha-verified)

- gate sources trio pinned at commit 154f3b7a67b97e13acbaee8b04dc74ddca728d19
  fetched and sha256-verified: root kyouen_dfpn_root.cpp
  9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e,
  micro kyouen_residual_micro.hpp
  5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5,
  quarantine n11_s5_quarantine.hpp
  2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5.
- zig 0.13.0 tarball
  d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea
  verified; gate built with `zig c++ -std=c++20 -O2`; host binary
  sha256 745bf1406ff7bfb7c2678982f5639dd013b2adbbbe66efaeb30f9ccbabc9c0ab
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

## k23 input row (machine-typed, published-pin-verified)

The scratch input csv `target,0,5,1152939096792892449,0,87,0,0,0,0,0`
(sha256 ad8149354117da5aa8b622a324544ac3d90b0fa112647bac9b6731d39afb320f)
was typed from the published k23 scratch log 1792f057 row and
verified sha-exact against the pin published there (zero deviation;
this row is also the mechanically reconstructed worklist head of
the published k22 premeasure adb40c36).

## k23 15M gate + third_impl (fourth-host confirmation)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four
  **LOSS(2), nodes 4,001,807 = 26.7% of the 15M budget**, wall_s
  7/7/7/7, raws all BYTE-IDENTICAL sha256
  67a5fd8e52ba0194ccee3fdfc34f0317bbe28cd2dfd162efc49e2ba2aa82a1fb
  (the wall_s-7 variant already observed as the third-host p3/p4
  pair; the wall_s-8 variant 0b3e1421... of the third-host p1/p2
  pair differs ONLY in that bookkeeping field - k16 straddling
  precedent; node fields identical across hosts and variants).
- k23 gate_runner.sh machine-adaptation (sha256
  e4ee219c8d4b59710af2c7e8a3b7f0b0e824fff20569727a79860cbd6493556e):
  comment-block-only adaptation of the published k22 reescalation
  kit runner 2f69483d (exactly two comment lines changed: the k22
  key wording -> k23 key wording in line 1, and the stale k20-era
  template wording -> k22 template wording in line 5; the
  computation region is byte-identical, machine-verified). Run
  live on this host: **GATE-PASS 87,15000000,2,4001807**
  (fail-closed 2-pass determinism + node-exact vs the published
  scratch measurement).
- third_impl.js (published canonical second implementation,
  08ea958f...) fresh pair:
  LOSS(2), nodes 4,636,586, expansions 2,571,905, ttOverwrites
  659,034, quads 95,670, legalDerived 87 == legalIn, reason clean,
  wall 13.47 / 14.08 s - all node-level fields identical to the
  third-host triple of scratch 1792f057. Result-level agreement
  with the C++ gate.
- If sustained through the formal reescalation, this would be the
  FIFTEENTH consecutive worklist-head LOSS of the chain (k09..k22
  are the first fourteen); WIN-stop did not fire (WIN-specific).

## k23 SCEN construction (six-step hand-merge calibration, all byte-exact)

Published head caches fetched from the adoption kits and
sha-verified: k16 a0aeb868 (6,924), k17 5d4106a5 (6,925), k18
0efa02ca (6,926), k19 eb147098 (6,927), k20 a6dfdd15 (6,928). The
sorted-insert hand-merge procedure reproduces LIVE on this host,
byte-exactly, all six consecutive steps:
k16+k17row -> 5d4106a5, k17+k18row -> 0efa02ca, k18+k19row ->
eb147098, k19+k20row -> a6dfdd15, k20+k21row -> 30db3ff3 (k21
SCEN pin, insert row-pos 0-based 767), k21SCEN+k22row -> f8691176
(k22 SCEN pin, insert row-pos 0-based 795). Then the measured k23
LOSS row `s5verdict,1152939096792892449,0,5,2,4001807` merged into
the k22 SCEN gives the **k23 SCEN candidate
18c12d7512700bac01994a899755e1a340cdcbad46d6a92735394db31aa67fc8**
(6,931 rows WIN 234 / LOSS 6,697, insert row-pos 0-based 1134).

## k22 premeasure reproduction (fourth host)

The published k22 refresh script f306885e (refresh-premeasure-k22-415110.py,
fetched sha-exact) re-run UNCHANGED 3x against the reconstructed
k22 SCEN: ALL FOUR published output pins reproduced
BYTE-IDENTICALLY on every run: summary d3f05554...,
closure-classes 647b790d..., per-root-coverage be1b75cf...,
probe-worklist d2698a1f... (3,712,907 B). Fourth independent host
confirmation of the k22 premeasure (after the owner host, the
second host of 44b1572c, and the third host of 1792f057).

## k23 premeasure clone (three regions, pre-registered measurements)

- Clone refresh-premeasure-k23-415111.py (sha256
  30cacbc63d2de76b3af842f4ecfbb50cc2edb27a23961977b54c7984702ba08b)
  = machine byte-clone of the published k22 refresh f306885e
  differing in EXACTLY the three regions (docstring, CACHE path ->
  n11-k23-415111-15m-adoption-premeasure-20261129/scen/...,
  expected cache sha -> 18c12d75...); the computation region is
  byte-identical (machine-verified by reverting the three regions
  and comparing bytes). Run 3x against the k23 SCEN candidate:
  all three runs BYTE-IDENTICAL:
  summary 84a650aa18151c08d0880573947f9c634d2b9dbd2929ec3c7ea71539315f6fb7,
  closure-classes f4753364c203837f25790570628b12e910b1d81d456fa8842ec005a03696d6af,
  per-root-coverage c71d8532a0cc8cbfeb1e23b0c72981d689ff79c4565e0fd38d97d129efbb7f25,
  probe-worklist 2beaef331277c8c4b948e7b5eaf87b29d22b670716ea0495a68586ca8f8f7ee8
  (3,712,854 B; size-policy non-public, regenerable).
- MEASURED k23 premeasure deltas (pre-registration for the later
  k23 adoption premeasure/reaudit, all measured at the k23 SCEN
  candidate against the k22 premeasure baseline):
  - census: ZERO flips (unknown 34,334 / excluded_now 186 /
    free_now 39 / excluded 390 identical on both sides).
  - ladder: 796 rows STAY, membership churn ZERO, and UNLIKE k22
    (which had the first tie-crossing rank churn since k15) the
    ONLY changed cell is the serving class 12264 rank 1
    unknown_now 19 -> 18 via its OWN row; NO rank churn anywhere
    else (12290 stays 95 at rank 430).
  - **MEASURED owner union of s5 415111 = [12264, 12293, 12294,
    27518]** - all four are immediate direct-superset owner
    descendants of the adopted row (the k20/k21/k22 pattern);
    co-owners 12293, 12294, 27518 are ALL OFF-LADDER (absent from
    closure-classes.csv). Method: graph s4_cost membership of the
    adopted s5 index, calibrated by reproducing the published k20
    union [12264, 12284, 12285, 33304], k21 union [12264, 12288,
    12289, 30683] and k22 union [12264, 12290, 12291, 29734]
    exactly.
  - dual frame (disclosed per the k17 reaudit precedent, measured
    with the k20 measurer e4a38925 is_direct definition
    (mask-contained, cbits+1 stones), calibrated on the published
    k22 frames 20->19 / 33->32 / 58->57 / 67->66 exactly):
    cost frames 12264 19->18, 12293 107->106, 12294 111->110,
    27518 107->106; direct frames 12264 19->18, 12293 46->45,
    12294 78->77, 27518 72->71. ALL FOUR owners are immediate
    direct-superset descendants, so ALL FOUR direct frames drop
    (the k20 pattern, not the k19 partial pattern).
  - update8 resolved 316 -> 317.
  - joint greedy 43,163 UNCHANGED - the EIGHTH consecutive
    zero-change joint-greedy step of the chain (unique_groups
    2,115 unchanged).
  - root 5 single reroute 2,851 -> 2,850 (the only per-root greedy
    churn; free_thirds_now churn ZERO on all 20 roots).
  - group_best_options_nonfree 2,076 unchanged; win_hit_groups 40
    unchanged (a LOSS row never win-hits).
  - worklist 64,223 -> 64,222 (-1, the adopted row 415111 is
    consumed): new head **k24 = s5 415112, key
    1153062242095203361:0, legal 88, serving class 12264
    unknown_now 18**; second s5 415113 key
    1153202979583558689:0 legal 76; third s5 415114 key
    1152956688978936865:0 legal 85.

## VOID clause

The gate replay rows are self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21 adoption merged head will be byte-identical
to 30db3ff3..., the k22 adoption merged head byte-identical to the
k22 SCEN pin f8691176..., and the worklist head at the k23
selection equal to s5 415111. If the owner's k21 adoption Part or
this lane's k22 adoption Part produces a different merged head, or
if the worklist head at the actual k23 selection differs, this
scratch is VOID as a pre-registration and the formal k23
reescalation and premeasure must re-derive and re-run everything
fresh (the gate row result stands as an experiment fact about one
s5 position either way; the k23 reescalation kit gate_runner.sh
comment adaptation and the clone construction procedure remain
reusable).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position. It is NOT a
verdict for the serving class 12264, NOT a win-hit, NOT a coverage
event, and NOT an adoption. Nothing was adopted in this scratch
and no canonical adoption effect (census, ladder, owner union,
update8, worklist) is asserted; the deltas above are MEASUREMENTS
of the premeasure mechanism at the SCEN candidate, pre-registered
for the later fail-closed reaudit.

## Claim status

NO verdict claimed or consumed. The standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure
class (12264, 12290, 12291, 29734, 12293, 12294, 27518 and all
co-owners): UNKNOWN. Nodes and wall_s are bookkeeping, never
verdicts.

## Reproducibility notes for the next session

- The gate run needs ONLY the pinned sources + zig 0.13.0 + the
  input csv; it does NOT read the merged cache. The premeasure
  clone needs the five pinned refresh inputs + the k23 SCEN
  (= any published k22 head of record + the single k23 row,
  hand-merge calibrated as above).
- Working tree /home/user/lane64/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using
  this log plus scratch 1792f057 (gate sources 154f3b7a trio, zig
  d45312e6, the k16..k20 head caches from the adoption kits, the
  k21/k22 verdict rows, the k22 refresh script f306885e, the five
  pinned refresh inputs, the k20 measurer e4a38925 for the
  dual-frame definition).
- Re-fetch latest main before any further step (hourly parallel
  runs; the fast lane is actively pushing K-items and this lane's
  k22 adoption Part is gated on the owner's k21 adoption Part).
