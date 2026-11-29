# Declaration: n11 k18 415106 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `6b64e6d638b4cefb450465872bb1b0f5855710d2`
(n11 k18 415106 15M adoption premeasure lineage, the direct parent of
this Part; the k18 415106 LOSS-row adoption premeasure commit
`6b64e6d6`; k18 15M reescalation kit `238e3664`, declaration
`0dfd47f9`, completion log `40483b16`; k17 415105 15M adoption kit
`3107e06d`, completion `5f534dad`, fetch-back verification
`d8397d1e`, reaudit kit parts `1ad90396`..`426cb884`, reaudit
completion log `86883d63`; k16 415104 15M adoption reaudit completion
`57e4b7b4`).

## What is adopted

Exactly ONE row: k18 `1152921504606848033:268435456` (s5 index 415106,
legal 88, serving class 12264), LOSS(2) nodes 2,794,769 = 18.6% of
the 15M budget - the TENTH worklist-head LOSS row of the k01-k18
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k18 15M reescalation kit `238e3664`: fresh C++ scrutiny-gate cold
  pair node-identical LOSS(2) nodes 2,794,769; the kit's
  raws-at15m pair AND the scratch-disclosed pair are ALL
  byte-identical to the gate fresh pair (all four cold passes
  `04975a19`, single df-pn implementation, disclosed - like
  k15's and k17's scratch pairs and unlike k16's
  wall_s-straddling pair), so the G2c scratch check is the
  STRICT byte-identity version (no wall_s adaptation needed, no
  verdict gate weakened); batch-summary cross-check (G2b).
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/), fresh
  pair LOSS(2) nodes 3,206,199 / expansions 1,825,665 /
  ttOverwrites 66,792 / quads 95,670, pair identical on all
  node-level fields, legalDerived 88 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main
  and not reconstructible in this environment; node-exact
  jsreplay agreement is NOT available for k18 (amendment, kit
  `926572e6` lineage; supersede if a later lane republishes the
  runner).
- G1 live gate re-run expected `88,15000000,2,2794769` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `5a79747c` bookkeeping; pre-declaration scratch re-run already
  GATE-PASS with the live raw node-exact vs the published raw,
  wall_s host-dependent bookkeeping excluded - cold passes on this
  host in total: 2 maker runs x 1 pair + battery clean control
  x 1 pair).

## AMENDMENT inherited from the k10-k17 adoptions: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated
byte-exact against published bytes six times on this host
BEFORE this declaration: (a) k10 head `4dced109` + k11 increment
-> the published k11 head of record `dd36b1df` (byte-exact,
published in adoption kit `c5d75b85` lineage), (b) k12 head
`ad76f552` + k13 increment -> the published k13 head of record
`a53b5863` (byte-exact, published in adoption kit `0362ef27`
lineage), (c) k13 head `a53b5863` + k14 increment -> the
published k14 head of record `2aa66d04` (byte-exact, published in
adoption kit `5785b832`), (d) k14 head `2aa66d04` + k15 increment
-> the published k15 head of record `54aaa796` (byte-exact,
published in adoption kit `65c165a0`), (e) k15 head `54aaa796` +
k16 increment -> the published k16 head of record `a0aeb868`
(byte-exact, published in adoption kit `4373d013`), and (f) k16
head `a0aeb868` + k17 increment -> the published k17 head of
record `5d4106a5` (byte-exact, published in adoption kit
`3107e06d`; all six calibrations re-verified live on this host
before this Part).  The maker emits hand-merge audit JSONs (schema
n11-hand-merge-audit-runN-v1) carrying the calibration lineage;
this amendment is superseded if a later lane republishes the
pinned merger.

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `5d4106a5bce33894eb74399d7706a041271765690f240b83c184838606bfe509`
  (merged-exact-s5-chain-plus-k17-415105-15m-20261129.cache,
  6,925 rows WIN 234 / LOSS 6,691, published in adoption kit
  `3107e06d`, fetched from main and sha-verified on this host).
- Increment `increment-k18-415106-15m-adoption-20261129.cache`
  sha256 `4a09696a1097e4c9089ad604fd723883ee0aa723f2e0cc34931e221fd3f7ae49`
  (comment block + exactly 1 row
  `s5verdict,1152921504606848033,268435456,5,2,2794769`).
- NEW head of record
  `merged-exact-s5-chain-plus-k18-415106-15m-20261129.cache`
  sha256 `0efa02cab39d27101043291692bed265d22fdf5fecacd4fb999cc017ebfc2d56`,
  6,926 rows WIN 234 / LOSS 6,692 - byte-identical to the published
  premeasure SCEN scratch cache (commit `6b64e6d6`), enforced by
  the G6-expected-sha maker gate (hand-merge amendment above).
- adoption-manifest.json sha256
  `1b43423b356d0f42b1daa6aaa9cdb184c6f888b29b11612e7c2b40196924b859`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `ff917001d5749b43e2c11d29bfd433205cffcddbc68852fbe7a3d280414b75cf`
  (run1) / `5816ced8e78cf451779cf39bfcbe21eba6b4af87598a8ae377cdbcba5f83c962`
  (run2) / `5fd54b86b154f697f190d56da9b3c41790ec424900c8c81af5b4a60bd52839cf`
  (run3).
- Maker `make_adoption_k18_415106.py` (adapted from the published
  k17 adoption maker `3075c705`; single-kit layout, third-impl G2d
  corroboration gate, STRICT byte-identity G2c scratch-pair check
  (the k18 scratch pair is byte-identical to the fresh pair, all
  four cold passes `04975a19`, like k17's and unlike k16's
  wall_s-straddling pair - disclosed), hand-merge G6 amendment with
  the six-calibration lineage) sha256
  `45046683f416b7659fe4f974fa4410acfda8ba7592f8eadca2faa5683504de9c`;
  scratch maker executed in-place x2: MAKER-PASS every time,
  identical increment/merged/manifest shas, kitout
  byte-identical, disclosed.
- Battery `battery_k18_415106.py` sha256
  `9f02a1783ff6819a077934f0b79e1e42162506ed5a028c205f7349f32b5ff2cb`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k18 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed pre-declaration (scratch,
  scripts/tamper-battery-stdout.log sha256
  `657520348e254a4f1ae858a95da06e859ae62dddea94e3016feda65ce2982b5b`).

## Census-side expectations (inherited from premeasure 6b64e6d6,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head 5d4106a5).
- serving class 12264 rank-1 unknown_now 24 -> 23 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415106 is [12264, 12324, 12333,
  24629] (graph-measured fresh at head 5d4106a5 in premeasure
  `6b64e6d6`, method calibrated on the published k17 union
  [12264, 12304, 12337, 33514] for s5 415105 exactly; only 12264
  is inside the current 796-row closure ladder); co-owner unknown
  counters drop by 1 each (12324 106->105, 12333 112->111, 24629
  106->105, in the full s4_cost frame; the dual-frame
  direct-superset arithmetic - which coincided in every previous
  reaudit - is disclosed and re-measured at the follow-up reaudit
  per the k17 precedent), all off-ladder and none crossing a
  ladder tie, hence ZERO ladder membership churn and exactly ONE
  cell churn (the rank-1 cell via its own row; third consecutive
  completely-quiet ladder after k16).
- worklist 64,229 -> 64,228 (new head s5 415107, key
  `1152921504606848033:4`, legal 87; second s5 415108, key
  `1152921513196782625:0`, legal 87; third s5 415109, key
  `1152921538966586401:0`, legal 85); update8 resolved 311 -> 312
  inside baseline; joint greedy 43,163 -> 43,163 UNCHANGED (the
  THIRD zero-change joint-greedy step of the chain); exactly 1
  per-root reroute (root 5, 2,856 -> 2,855).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
