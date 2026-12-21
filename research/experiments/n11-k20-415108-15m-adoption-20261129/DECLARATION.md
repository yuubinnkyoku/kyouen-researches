# Declaration: n11 k20 415108 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute, pre-registration of record =
the published k20 premeasure commit `9834c621`.  HEAD pin
`9834c621...` (n11 k20 415108 15M LOSS-row adoption premeasure
lineage, the direct parent of this Part; the k20 415108 15M
reescalation kit `ab996b8f`, declaration `7104b6be`, completion
log `047c906f`; k19 415107 15M adoption kit `aa2de722` +
full-length fix `e0d8805e`, premeasure `2efe38c6`, declaration
`0c19e288`, completion log `4e209f9b`; k18 415106 15M adoption
kit `1bde31f7`-lineage commit, premeasure `6b64e6d6`, reaudit
completion log `de0d3cf2`, reaudit independent verification
`3df5a9f2`).

## What is adopted

Exactly ONE row: k20 `1152921513196782625:0` (s5 index 415108,
legal 87, serving class 12264), LOSS(2) nodes 4,024,566 = 26.8% of
the 15M budget - the TWELFTH consecutive worklist-head LOSS row
of the k01-k20 chain (WIN-stop did NOT fire; WIN-specific
mechanism).  Sources of record, all published and re-verified live
by the maker against published bytes:

- k20 15M reescalation kit `ab996b8f`: fresh C++ scrutiny-gate
  cold pair node-identical LOSS(2) nodes 4,024,566; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`f59ff9a0`, both passes wall_s 7/7) AND the scratch-disclosed
  pair `f59ff9a0` (wall_s 7/7) is byte-identical to the fresh
  pair - NO wall_s straddling in this Part (unlike k16/k19), so
  the G2c scratch check returns to the k18 maker's STRICT
  byte-identity version (disclosed adaptation vs the k19 maker's
  wall_s-excluded node-identity logic; no verdict gate
  weakened); batch-summary cross-check (G2b).
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/),
  fresh pair LOSS(2) nodes 4,680,570 / expansions 2,580,036 /
  ttOverwrites 688,975 / quads 95,670, pair identical on all
  node-level fields, legalDerived 87 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main
  and not reconstructible in this environment; node-exact
  jsreplay agreement is NOT available for k20 (amendment, kit
  `926572e6` lineage; supersede if a later lane republishes
  the runner).
- G1 live gate re-run expected `87,15000000,2,4024566` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; the live raw
  is node-exact vs the published raw, wall_s host-dependent
  bookkeeping excluded - cold passes on this host in total
  disclosed at kit publication).

## AMENDMENT inherited from the k10-k19 adoptions: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated
byte-exact against published bytes EIGHT times on this host
BEFORE this kit: (a) k10 head `4dced109` + k11 increment -> the
published k11 head of record `dd36b1df`, (b) k12 head `ad76f552`
+ k13 increment -> the published k13 head of record `a53b5863`,
(c) k13 head `a53b5863` + k14 increment -> the published k14 head
of record `2aa66d04`, (d) k14 head `2aa66d04` + k15 increment ->
the published k15 head of record `54aaa796`, (e) k15 head
`54aaa796` + k16 increment -> the published k16 head of record
`a0aeb868`, (f) k16 head `a0aeb868` + k17 increment -> the
published k17 head of record `5d4106a5`, (g) k17 head `5d4106a5`
+ k18 increment -> the published k18 head of record `0efa02ca`,
and (h) k18 head `0efa02ca` + k19 increment -> the published k19
head of record `eb147098`; calibrations (e)-(h) re-verified live
on this host before this Part by the published k20 premeasure
commit `9834c621` (all byte-exact).  The maker emits hand-merge
audit JSONs (schema n11-hand-merge-audit-runN-v1) carrying the
calibration lineage; this amendment is superseded if a later lane
republishes the pinned merger.

## Pre-registered expectations (fail-closed; SCEN-measured in premeasure 9834c621, fresh execution matched with ZERO deviation)

- BASE `eb147098cd7a18a06889d630119e2caa4be5c565bd444db406728853a7f2d966`
  (merged-exact-s5-chain-plus-k19-415107-15m-20261129.cache,
  6,927 rows WIN 234 / LOSS 6,693, published in the k19 adoption
  kit lineage, fetched from main and sha-verified on this host).
- Increment `increment-k20-415108-15m-adoption-20261129.cache`
  sha256 `3a29d80e5dacd8fc24a25d9432c2fecef3d8d4ca30c48fbc7f930a860a30119a`
  (comment block + exactly 1 row
  `s5verdict,1152921513196782625,0,5,2,4024566`).
- NEW head of record
  `merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache`
  sha256 `a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5`,
  6,928 rows WIN 234 / LOSS 6,694 - byte-identical to the published
  premeasure SCEN cache (commit `9834c621`), enforced by
  the G6-expected-sha maker gate (hand-merge amendment above).
- adoption-manifest.json sha256
  `49b5337430ad181696c4943102c3dafcab5ca28798f3439e07ed746d3d336da9`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `409d358f6661c944839bece1654164b556be3deb173da09bddfb0214812bd718`
  (run1) / `252575db4b414c431056637820bbcda48732366252640fb59276fe721c866503`
  (run2) / `da95588c0a24f90f05aaaa84701352b8e0f1b2f7e1f4fc52949321e29a03c424`
  (run3).
- Maker `make_adoption_k20_415108.py` (adapted from the published
  k19 adoption maker `f425e084`; single-kit layout, third-impl G2d
  corroboration gate, STRICT byte-identity G2c scratch-pair check
  (the k20 scratch pair `f59ff9a0` does NOT wall_s-straddle the
  fresh pair `f59ff9a0` - disclosed), hand-merge G6 amendment with
  the eight-calibration lineage) sha256
  `02de81fc659df380f79fd83fb593c0b97a71d54cac0b48b1b70773714858eef1`;
  scratch maker executed in two independent fresh trees x2:
  MAKER-PASS every time, identical increment/merged/manifest
  shas, kitout byte-identical (diff -r clean), disclosed.
- Battery `battery_k20_415108.py` sha256
  `9cd435050ce5254df7389f407ea03a73d17a17cffc4e466604684a496126e52e`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k20 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed (scratch,
  scripts/tamper-battery-stdout.log sha256 pinned at kit
  publication).

## Census-side expectations (inherited from premeasure 9834c621,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head eb147098).
- serving class 12264 rank-1 unknown_now 22 -> 21 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery); the fifth consecutive
  completely-quiet ladder step (rank-1 single-cell churn only).
- graph-level owner union of s5 415108 is [12264, 12284, 12285,
  33304] (measured at the frozen dependency graph `54f9c364` in
  premeasure `9834c621` - a NEW union, sharing only 12264 with the
  k19 union [12264, 12303, 12328, 28007]); ALL FOUR owner classes
  are IMMEDIATE
  descendants of the adopted row (cost frames 22 -> 21 /
  105 -> 104 / 111 -> 110 / 109 -> 108; direct-superset frames
  22 -> 21 / 39 -> 38 / 73 -> 72 / 69 -> 68), all co-owners
  off-ladder, hence ZERO ladder membership churn and exactly ONE
  cell churn (the rank-1 cell via its own row).
- worklist 64,227 -> 64,226 (new head s5 415109, key
  `1152921538966586401:0`, legal 85, serving class 12264,
  class_unknown_now 21; second s5 415110, key
  `1152921573326324769:0`, legal 76; third s5 415111, key
  `1152939096792892449:0`, legal 87); update8 resolved 313 -> 314
  inside baseline; joint greedy 43,163 -> 43,163 UNCHANGED (the
  FIFTH zero-change joint-greedy step of the chain); exactly 2
  per-root reroutes (root 5, 2,854 -> 2,853; root 3,
  5,432 -> 5,431).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
