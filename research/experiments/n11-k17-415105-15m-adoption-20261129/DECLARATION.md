# Declaration: n11 k17 415105 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `52da97d22769023b341c762da18acf699c50e7c7`
(n11 k17 415105 15M adoption premeasure lineage, the direct parent of
this Part; the k17 415105 LOSS-row adoption premeasure commit
`52da97d2`; k17 15M reescalation kit `a86f6c64`, declaration
`98663118`, completion log `8d3cea4a`; k16 415104 15M adoption kit
`4373d013`, completion `2317c929`, reaudit kit parts
`af9a15d7`..`5d4a3254`, reaudit completion log `57e4b7b4`).

## What is adopted

Exactly ONE row: k17 `1152921504606848033:8192` (s5 index 415105,
legal 88, serving class 12264), LOSS(2) nodes 3,052,694 = 20.4% of
the 15M budget - the NINTH worklist-head LOSS row of the k01-k17
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k17 15M reescalation kit `a86f6c64`: fresh C++ scrutiny-gate cold
  pair node-identical LOSS(2) nodes 3,052,694; the kit's
  raws-at15m pair AND the scratch-disclosed pair are ALL
  byte-identical to the gate fresh pair (all four cold passes
  `f9fbc1cc`, single df-pn implementation, disclosed - like
  k15's scratch pair and unlike k16's wall_s-straddling pair),
  so the G2c scratch check is the STRICT byte-identity version
  (no wall_s adaptation needed, no verdict gate weakened);
  batch-summary cross-check (G2b).
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/), fresh
  pair LOSS(2) nodes 3,513,901 / expansions 1,980,524 /
  ttOverwrites 127,587 / quads 95,670, pair identical on all
  node-level fields, legalDerived 88 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main
  and not reconstructible in this environment; node-exact
  jsreplay agreement is NOT available for k17 (amendment, kit
  `926572e6` lineage; supersede if a later lane republishes the
  runner).
- G1 live gate re-run expected `88,15000000,2,3052694` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `d8718025` bookkeeping; pre-declaration scratch re-run already
  GATE-PASS with the live raw node-exact vs the published raw,
  wall_s 5 vs 6 host-dependent bookkeeping excluded - cold passes
  on this host in total: 2 maker runs x 1 pair + battery clean
  control x 1 pair).

## AMENDMENT inherited from the k10-k16 adoptions: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated
byte-exact against published bytes five times on this host
BEFORE this declaration: (a) k10 head `4dced109` + k11 increment
-> the published k11 head of record `dd36b1df` (byte-exact,
published in adoption kit `c5d75b85` lineage), (b) k12 head
`ad76f552` + k13 increment -> the published k13 head of record
`a53b5863` (byte-exact, published in adoption kit `0362ef27`
lineage), (c) k13 head `a53b5863` + k14 increment -> the
published k14 head of record `2aa66d04` (byte-exact, published in
adoption kit `5785b832`), (d) k14 head `2aa66d04` + k15 increment
-> the published k15 head of record `54aaa796` (byte-exact,
published in adoption kit `65c165a0`), and (e) k15 head
`54aaa796` + k16 increment -> the published k16 head of record
`a0aeb868` (byte-exact, published in adoption kit `4373d013`;
all five calibrations re-verified live on this host before this
Part).  The maker emits hand-merge audit JSONs (schema
n11-hand-merge-audit-runN-v1) carrying the calibration lineage;
this amendment is superseded if a later lane republishes the
pinned merger.

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `a0aeb868bc69809095ea4c66843fe9c6b1b4b42c906b72a015bda4b9e5fecca4`
  (merged-exact-s5-chain-plus-k16-415104-15m-20261129.cache,
  6,924 rows WIN 234 / LOSS 6,690, published in adoption kit
  `4373d013`, fetched from main and sha-verified on this host).
- Increment `increment-k17-415105-15m-adoption-20261129.cache`
  sha256 `73135c8ce120fd318db35acfc04a3f87594fb952f36a5284911f5ee01a2495cf`
  (comment block + exactly 1 row
  `s5verdict,1152921504606848033,8192,5,2,3052694`).
- NEW head of record
  `merged-exact-s5-chain-plus-k17-415105-15m-20261129.cache`
  sha256 `5d4106a5bce33894eb74399d7706a041271765690f240b83c184838606bfe509`,
  6,925 rows WIN 234 / LOSS 6,691 - byte-identical to the published
  premeasure SCEN scratch cache (commit `52da97d2`), enforced by
  the G6-expected-sha maker gate (hand-merge amendment above).
- adoption-manifest.json sha256
  `da7abe0c6da4f3fc194cbb58af510df76295bce83e68873a9c9e1db1632f1c41`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `9dfeba808314154666bad3e29d8824034dfdb1f46a675a3102d03bc0492a993a`
  (run1) / `497ff4ea476e11da584f070b6d3bfcc2a466ba2c9afa41dcb308f76979bf43f3`
  (run2) / `0f6492e13e8d8ef4e16b586e07727b103c1810d29a8b4952e459ffab13fef7fd`
  (run3).
- Maker `make_adoption_k17_415105.py` (adapted from the published
  k16 adoption maker `b4dd0c30`; single-kit layout, third-impl G2d
  corroboration gate, STRICT byte-identity G2c scratch-pair check
  (the k17 scratch pair is byte-identical to the fresh pair, all
  four cold passes `f9fbc1cc`, unlike k16's wall_s-straddling
  pair - disclosed), hand-merge G6 amendment with the
  five-calibration lineage) sha256
  `3075c705f44c27394d6d77538b44c1aa88d1cc2b702e9bddbaf3bc191869f023`;
  scratch maker executed in-place x2: MAKER-PASS every time,
  identical increment/merged/manifest shas, kitout
  byte-identical, disclosed.
- Battery `battery_k17_415105.py` sha256
  `347834313921ecea33a6141b31a085dde34a460e8b5e0c9583b13f16d22c84ee`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k17 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed pre-declaration (scratch,
  scripts/tamper-battery-stdout.log sha256
  `abd874c8c8056e6357423876f4460bef6311cd81b63d40a3473d655c925a5ee6`).

## Census-side expectations (inherited from premeasure 52da97d2,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head a0aeb868).
- serving class 12264 rank-1 unknown_now 25 -> 24 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415105 is [12264, 12304, 12337,
  33514] (graph-measured fresh at head a0aeb868 in premeasure
  `52da97d2`, method calibrated on the published k16 union
  [12264, 12281, 12282, 30660] for s5 415104 exactly, including
  the cost-frame drops; only 12264 is inside the current 796-row
  closure ladder); co-owner unknown counters drop by 1 each
  (12304 106->105, 12337 112->111, 33514 109->108, cost-frame
  AND direct-superset counts coincide), all off-ladder and none
  crossing a ladder tie, hence ZERO ladder membership churn and
  exactly ONE cell churn (the rank-1 cell via its own row; second
  consecutive completely-quiet ladder after k16).
- worklist 64,230 -> 64,229 (new head s5 415106, key
  `1152921504606848033:268435456`, legal 88; second s5 415107,
  key `1152921504606848033:4`, legal 87; third s5 415108, key
  `1152921513196782625:0`, legal 87); update8 resolved 310 -> 311
  inside baseline; joint greedy 43,163 -> 43,163 UNCHANGED (the
  SECOND zero-change joint-greedy step of the chain); exactly 1
  per-root reroute (root 5, 2,857 -> 2,856).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
