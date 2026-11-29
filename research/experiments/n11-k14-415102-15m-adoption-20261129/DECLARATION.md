# Declaration: n11 k14 415102 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `51075bfcfce3ece8f7c64542a8420ace4593b1ea`
(the k14 415102 LOSS-row adoption premeasure; k14 15M reescalation kit
`926572e6`, declaration `87f0b47b`/canonical `f06249a4`, completion
`7eebeff9`; k13 415101 15M adoption kit `eee95d36`+`601f73f6`+`0362ef27`,
completion `b6dfd24d`, reaudit kit `c21f2a67`, completion `2aba4a10`).

## What is adopted

Exactly ONE row: k14 `1152921504615236641:0` (s5 index 415102,
legal 92, serving class 12264), LOSS(2) nodes 4,440,435 = 29.6% of
the 15M budget - the SIXTH worklist-head LOSS row of the k01-k14
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k14 15M reescalation kit `926572e6`: fresh C++ scrutiny-gate cold
  pair node-identical LOSS(2) nodes 4,440,435; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`46094590`, single df-pn implementation, disclosed); batch-summary
  cross-check (G2b); scratch-disclosed-pair byte-identity (G2c, sha
  `46094590`, p1/p2 both byte-identical to the fresh pair).
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/), fresh
  pair LOSS(2) nodes 5,168,826 / expansions 2,897,660 /
  ttOverwrites 1,064,701 / quads 95,670, pair identical on all
  node-level fields, legalDerived 92 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main
  and not reconstructible in this environment; node-exact
  jsreplay agreement is NOT available for k14 (amendment, kit
  `926572e6`; supersede if a later lane republishes the runner).
- G1 live gate re-run expected `92,15000000,2,4440435` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `efc4f079` bookkeeping; pre-declaration scratch re-run already
  GATE-PASS with raws byte-identical `46094590` - cold passes on
  this host in total: 2 maker runs x 1 pair + battery clean
  control x 1 pair).

## AMENDMENT inherited from the k10-k13 adoptions: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated
byte-exact against published bytes three times on this host
BEFORE this declaration: (a) k10 head `4dced109` + k11 increment
-> the published k11 head of record `dd36b1df` (byte-exact,
published in adoption kit `c5d75b85`), (b) k11 head `dd36b1df` +
k12 increment -> the published k12 head of record `ad76f552`
(byte-exact, published in adoption kit `4dce7a04`), and (c) k12
head `ad76f552` + k13 increment -> the published k13 head of
record `a53b5863` (byte-exact, published in adoption kit
`0362ef27` lineage; all three calibrations re-verified live on
this host before this Part).  The maker emits hand-merge audit
JSONs (schema n11-hand-merge-audit-runN-v1) carrying the
calibration lineage; this amendment is superseded if a later lane
republishes the pinned merger.

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `a53b5863975bca1a0704d0f02852ba8fd3ab14fa0839ea3732534b4308fbd939`
  (merged-exact-s5-chain-plus-k13-415101-15m-20261129.cache,
  6,921 rows WIN 234 / LOSS 6,687, published in adoption kit
  `0362ef27` lineage, fetched from main and sha-verified on this host).
- Increment `increment-k14-415102-15m-adoption-20261129.cache`
  sha256 `17b2353ff8e76400a938bb3a36cae2aa347ff701beda74e2e224617f19eae052`
  (comment block + exactly 1 row
  `s5verdict,1152921504615236641,0,5,2,4440435`).
- NEW head of record
  `merged-exact-s5-chain-plus-k14-415102-15m-20261129.cache`
  sha256 `2aa66d044d71ac018d0a0afb0427e0cebbb9484d1caf0fc23fb61de5f5f1db28`,
  6,922 rows WIN 234 / LOSS 6,688 - byte-identical to the published
  premeasure SCEN scratch cache (commit `51075bfc`), enforced by
  the G6-expected-sha maker gate (hand-merge amendment above).
- adoption-manifest.json sha256
  `b183f06b15a9b36416ba707b4c6a174a2639ce2b9cffc300ebe6b997652945ed`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `97bc30c1d42128e092e2b4f157602c723ccd6372319af1e13468727d54ea2e44`
  (run1) / `15faafeb0058d543ab1e930a647b545cecde08e0a61b5608bf0396fccc362ae2`
  (run2) / `86c5c13fdbbc926dfe30cf233b08f3e727ac3b5a010bbf4a811f1a97b9024d7d`
  (run3).
- Maker `make_adoption_k14_415102.py` (adapted from the published
  k13 adoption maker `7170fc3b`; single-kit layout, third-impl G2d
  corroboration gate, hand-merge G6 amendment) sha256
  `bb0f930eba7454facb23acca77f9e9a161ba075b04cb41e528fb72d2e6825414`;
  scratch maker executed in-place x2: MAKER-PASS every time,
  identical increment/merged/manifest shas, disclosed.
- Battery `battery_k14_415102.py` sha256
  `b6000cdf040f0381a094d76f30f993efdbc825dfb5a7289e04c223694b963afb`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k14 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed pre-declaration (scratch,
  scripts/tamper-battery-stdout.log sha256
  `5255224a1c83345cc835a8cc5bd4c6ca930c7c5dfed255d39bc23aac8a6e66cb`).

## Census-side expectations (inherited from premeasure 51075bfc,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head a53b5863).
- serving class 12264 rank-1 unknown_now 28 -> 27 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415102 is [12264, 12277, 12278,
  34336] (graph-measured fresh at head a53b5863 in premeasure
  `51075bfc`; only 12264 is inside the current 796-row closure
  ladder; NOTE only 12264 is shared with the k13 row's union
  [12264, 12275, 12276, 34702]); co-owner unknown counters drop
  by 1 each (12277 108->107, 12278 111->110, 34336 110->109).
- worklist 64,233 -> 64,232 (new head s5 415103, key
  `1152921504623625249:0`, legal 78; second s5 415104, key
  `1152921504640402465:0`, legal 85); update8 resolved 307 -> 308
  at index 123 (between 415101 and 423887, baseline position
  12021) inside baseline; joint greedy 43,170 -> 43,169;
  exactly 1 per-root reroute (root 5).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
