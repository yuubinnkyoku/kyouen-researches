# Declaration: n11 k19 415107 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute, pre-registration of record =
the published k19 premeasure commit `2efe38c6`.  HEAD pin
`2efe38c6...` (n11 k19 415107 15M adoption premeasure lineage, the
direct parent of this Part; the k19 415107 LOSS-row adoption
premeasure commit `2efe38c6`; k19 15M reescalation kit `c7329b1a`,
declaration `a3c53165`, completion log `0939fb5d`, independent
verification log `05d1f800`; k18 415106 15M adoption kit
`1bde31f7`-lineage commit, premeasure `6b64e6d6`, reaudit
completion log `de0d3cf2`, reaudit independent verification
`3df5a9f2`; k17 415105 15M adoption kit `3107e06d`).

## What is adopted

Exactly ONE row: k19 `1152921504606848033:4` (s5 index 415107,
legal 87, serving class 12264), LOSS(2) nodes 2,543,598 = 17.0% of
the 15M budget - the ELEVENTH consecutive worklist-head LOSS row
of the k01-k19 chain (WIN-stop did NOT fire; WIN-specific
mechanism).  Sources of record, all published and re-verified live
by the maker against published bytes:

- k19 15M reescalation kit `c7329b1a`: fresh C++ scrutiny-gate
  cold pair node-identical LOSS(2) nodes 2,543,598; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`dbe1d3dd`, both passes wall_s 4/4) and the scratch-disclosed
  pair `d4ffb682` (wall_s 5/5) differs from the fresh pair ONLY in
  the wall_s bookkeeping field (a wall_s-straddling pair like
  k16's, disclosed in the kit), so the G2c scratch check is the
  wall_s-excluded node-identity version (disclosed adaptation vs
  the k18 maker's strict byte-identity logic; no verdict gate
  weakened); batch-summary cross-check (G2b).
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/),
  fresh pair LOSS(2) nodes 2,889,644 / expansions 1,727,390 /
  ttOverwrites 29,038 / quads 95,670, pair identical on all
  node-level fields, legalDerived 87 == legalIn (G2d; independently
  re-verified cross-host in log `05d1f800`).  The jsreplay replica
  runner `84585617` is NOT republished in main and not
  reconstructible in this environment; node-exact jsreplay
  agreement is NOT available for k19 (amendment, kit `926572e6`
  lineage; supersede if a later lane republishes the runner).
- G1 live gate re-run expected `87,15000000,2,2543598` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `b8690de0` bookkeeping, calibrated on the published k18 raw
  byte-exactly before the k19 scratch per log `05d1f800`; the
  live raw is node-exact vs the published raw, wall_s
  host-dependent bookkeeping excluded - cold passes on this host
  in total: 2 maker runs x 1 pair + battery clean control x 1
  pair).

## AMENDMENT inherited from the k10-k18 adoptions: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated
byte-exact against published bytes seven times on this host
BEFORE this kit: (a) k10 head `4dced109` + k11 increment -> the
published k11 head of record `dd36b1df`, (b) k12 head `ad76f552`
+ k13 increment -> the published k13 head of record `a53b5863`,
(c) k13 head `a53b5863` + k14 increment -> the published k14 head
of record `2aa66d04`, (d) k14 head `2aa66d04` + k15 increment ->
the published k15 head of record `54aaa796`, (e) k15 head
`54aaa796` + k16 increment -> the published k16 head of record
`a0aeb868`, (f) k16 head `a0aeb868` + k17 increment -> the
published k17 head of record `5d4106a5`, and (g) k17 head
`5d4106a5` + k18 increment -> the published k18 head of record
`0efa02ca`; calibrations (e), (f) and (g) re-verified live on
this host before this Part by the published k19 premeasure
commit `2efe38c6` (all byte-exact).  The maker emits hand-merge
audit JSONs (schema n11-hand-merge-audit-runN-v1) carrying the
calibration lineage; this amendment is superseded if a later lane
republishes the pinned merger.

## Pre-registered expectations (fail-closed; SCEN-measured in premeasure 2efe38c6, fresh execution matched with ZERO deviation)

- BASE `0efa02cab39d27101043291692bed265d22fdf5fecacd4fb999cc017ebfc2d56`
  (merged-exact-s5-chain-plus-k18-415106-15m-20261129.cache,
  6,926 rows WIN 234 / LOSS 6,692, published in the k18 adoption
  kit lineage, fetched from main and sha-verified on this host).
- Increment `increment-k19-415107-15m-adoption-20261129.cache`
  sha256 `322ca7293c6b995680ba23da9047f06e3b4e8541c86b8addd954f809fdb70064`
  (comment block + exactly 1 row
  `s5verdict,1152921504606848033,4,5,2,2543598`).
- NEW head of record
  `merged-exact-s5-chain-plus-k19-415107-15m-20261129.cache`
  sha256 `eb147098cd7a18a06889d630119e2caa4be5c565bd444db406728853a7f2d966`,
  6,927 rows WIN 234 / LOSS 6,693 - byte-identical to the published
  premeasure SCEN scratch cache (commit `2efe38c6`), enforced by
  the G6-expected-sha maker gate (hand-merge amendment above).
- adoption-manifest.json sha256
  `304c81af18088d4924fdff14ef9adee246d3467aaf65ae38bb26d65a4bb9e73f`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `64bf2afba7acc17ae494f47759f884ccac49403dd599ac2aa2925e52c4ff118f`
  (run1) / `307eddf6f27cef0e92067ddb2808dfaab708ff80d52424dcc2beea0d460924f2`
  (run2) / `a4b097c130b5d37209da182ab52a1118664b99d94017291af8b8334a22a398f3`
  (run3).
- Maker `make_adoption_k19_415107.py` (adapted from the published
  k18 adoption maker `45046683`; single-kit layout, third-impl G2d
  corroboration gate, wall_s-excluded node-identity G2c
  scratch-pair check (the k19 scratch pair `d4ffb682`
  wall_s-straddles the fresh pair `dbe1d3dd` like k16's -
  disclosed), hand-merge G6 amendment with the seven-calibration
  lineage) sha256
  `f425e084956b9375ca4fe0ea174826f98a01d1eaaf55ab0d87dc5e7cf8dd282d`;
  scratch maker executed in two independent fresh trees x2:
  MAKER-PASS every time, identical increment/merged/manifest
  shas, kitout byte-identical (diff -r clean), disclosed.
- Battery `battery_k19_415107.py` sha256
  `31460468f1aa8c8a4b2d7d2cb200fa59500b8721f4dd49c0fae2c89f585781c7`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k19 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed (scratch,
  scripts/tamper-battery-stdout.log sha256
  `d413138a332222e58e1a5fd426b9ecc7fb0ec2faeecdce4f323eec00482f61c5`).

## Census-side expectations (inherited from premeasure 2efe38c6,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head 0efa02ca).
- serving class 12264 rank-1 unknown_now 23 -> 22 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery); the fourth consecutive
  completely-quiet ladder step (rank-1 single-cell churn only).
- graph-level owner union of s5 415107 is [12264, 12303, 12328,
  28007] (graph-measured fresh at head 0efa02ca in premeasure
  `2efe38c6`, method calibrated by reproducing the published k16
  and k18 unions exactly; only 12264 is inside the current
  796-row closure ladder); co-owner unknown counters drop by 1
  each (12303 108->107, 12328 111->110, 28007 106->105, in the
  full s4_cost frame; the dual-frame direct-superset arithmetic -
  which coincided in every previous reaudit - is disclosed and
  re-measured at the follow-up reaudit per the k17 precedent),
  all off-ladder and none crossing a ladder tie, hence ZERO
  ladder membership churn and exactly ONE cell churn (the rank-1
  cell via its own row).
- worklist 64,228 -> 64,227 (new head s5 415108, key
  `1152921513196782625:0`, legal 87; second s5 415109, key
  `1152921538966586401:0`, legal 85; third s5 415110, key
  `1152921573326324769:0`, legal 76); update8 resolved 312 -> 313
  inside baseline; joint greedy 43,163 -> 43,163 UNCHANGED (the
  FOURTH zero-change joint-greedy step of the chain); exactly 1
  per-root reroute (root 5, 2,855 -> 2,854).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
