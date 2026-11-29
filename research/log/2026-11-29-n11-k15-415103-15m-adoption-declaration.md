# Declaration: n11 k15 415103 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `3606a1df329f7ff36aa580aff2cceadec32aa116`
(the k15 415103 LOSS-row adoption premeasure; k15 15M reescalation kit
`f3309e02`, declaration `1786518f` (canonical copy relocated by
`fe06d467`), completion log `fe06d467`; k14 415102 15M adoption kit `5785b832`+`6778fc57`,
completion `1c3ecf6e`, reaudit kit `4d58ff6c`, completion
`2c57dcdf`).

## What is adopted

Exactly ONE row: k15 `1152921504623625249:0` (s5 index 415103,
legal 78, serving class 12264), LOSS(2) nodes 2,042,919 = 13.6% of
the 15M budget - the SEVENTH worklist-head LOSS row of the k01-k15
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k15 15M reescalation kit `f3309e02`: fresh C++ scrutiny-gate cold
  pair node-identical LOSS(2) nodes 2,042,919; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`e12483ed`, single df-pn implementation, disclosed); batch-summary
  cross-check (G2b); scratch-disclosed-pair byte-identity (G2c, sha
  `e12483ed`, p1/p2 both byte-identical to the fresh pair).
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/), fresh
  pair LOSS(2) nodes 2,308,800 / expansions 1,417,116 /
  ttOverwrites 3,855 / quads 95,670, pair identical on all
  node-level fields, legalDerived 78 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main
  and not reconstructible in this environment; node-exact
  jsreplay agreement is NOT available for k15 (amendment, kit
  `f3309e02`; supersede if a later lane republishes the runner).
- G1 live gate re-run expected `78,15000000,2,2042919` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `2a36a50b` bookkeeping, calibrated before the k15 scratch on the
  published k14 raw `46094590` byte-exact; pre-declaration scratch
  re-run already GATE-PASS with raws byte-identical `e12483ed` -
  cold passes on this host in total: 2 maker runs x 1 pair +
  battery clean control x 1 pair).

## AMENDMENT inherited from the k10-k14 adoptions: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated
byte-exact against published bytes three times on this host
BEFORE this declaration: (a) k10 head `4dced109` + k11 increment
-> the published k11 head of record `dd36b1df` (byte-exact,
published in adoption kit `c5d75b85` lineage), (b) k12 head
`ad76f552` + k13 increment -> the published k13 head of record
`a53b5863` (byte-exact, published in adoption kit `0362ef27`
lineage), and (c) k13 head `a53b5863` + k14 increment -> the
published k14 head of record `2aa66d04` (byte-exact, published in
adoption kit `5785b832`; all three calibrations re-verified live
on this host before this Part).  The maker emits hand-merge audit
JSONs (schema n11-hand-merge-audit-runN-v1) carrying the
calibration lineage; this amendment is superseded if a later lane
republishes the pinned merger.

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `2aa66d044d71ac018d0a0afb0427e0cebbb9484d1caf0fc23fb61de5f5f1db28`
  (merged-exact-s5-chain-plus-k14-415102-15m-20261129.cache,
  6,922 rows WIN 234 / LOSS 6,688, published in adoption kit
  `5785b832`, fetched from main and sha-verified on this host).
- Increment `increment-k15-415103-15m-adoption-20261129.cache`
  sha256 `d6aa2a1b213c7cb2fdb8a69941bd34ad952f5f259a6c0a3c94ef5a6025bb075a`
  (comment block + exactly 1 row
  `s5verdict,1152921504623625249,0,5,2,2042919`).
- NEW head of record
  `merged-exact-s5-chain-plus-k15-415103-15m-20261129.cache`
  sha256 `54aaa7968c1855d7c3be1908dca7aa6262d1f4e79834c94ec7ddbe09a4f03df0`,
  6,923 rows WIN 234 / LOSS 6,689 - byte-identical to the published
  premeasure SCEN scratch cache (commit `3606a1df`), enforced by
  the G6-expected-sha maker gate (hand-merge amendment above).
- adoption-manifest.json sha256
  `212418584476bb7b734127f39a2635e102ca94d51f88c822c7d7abdb239e5ccb`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `09519fd15d542ed2637af348c76e7926e8baf0b1cf8b3b5aaf57c5f0db93cc95`
  (run1) / `7ad79edc5ffcd00fe6272b7a62e4b65d5ac8b27274109cdfbe0a138c23ece432`
  (run2) / `4dc38a43689755f10ab8a23dadf57dd32c6c7ef61bc293fd9dc96ecf832fa4e9`
  (run3).
- Maker `make_adoption_k15_415103.py` (adapted from the published
  k14 adoption maker `bb0f930e`; single-kit layout, third-impl G2d
  corroboration gate, hand-merge G6 amendment) sha256
  `ae9435434500dec31e69be79b0fe05e5bed9bb0196f62d41a1ae77e2532c8b41`;
  scratch maker executed in-place x2: MAKER-PASS every time,
  identical increment/merged/manifest shas, disclosed.
- Battery `battery_k15_415103.py` sha256
  `a3ae4a219773f0a935dd42c118f65e7043a9f13c73851c415dbe94552eb58e7e`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k15 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed pre-declaration (scratch,
  scripts/tamper-battery-stdout.log sha256
  `871c8b973230f263168cb750a8c9f95fb96b0e89d4ae1645da8e3ea081046aab`).

## Census-side expectations (inherited from premeasure 3606a1df,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head 2aa66d04).
- serving class 12264 rank-1 unknown_now 27 -> 26 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415103 is [12264, 12279, 12280,
  34055] (graph-measured fresh at head 2aa66d04 in premeasure
  `3606a1df`; only 12264 is inside the current 796-row closure
  ladder; NOTE only 12264 is shared with the k14 row's union
  [12264, 12277, 12278, 34336]); co-owner unknown counters drop
  by 1 each (12279 98->97, 12280 103->102, 34055 101->100); the
  12279 drop crosses the unknown-97 tie at ladder rank 471 and
  drives ONE membership swap: 32191 OUT, 12279 IN (the first
  ladder membership churn since the k06 reaudit).
- worklist 64,232 -> 64,231 (new head s5 415104, key
  `1152921504640402465:0`, legal 85; second s5 415105, key
  `1152921504606848033:8192`, legal 88); update8 resolved 308 -> 309
  at index 124 (between 415102 and 423887, baseline position
  12022) inside baseline; joint greedy 43,169 -> 43,163 (the
  FIRST multi-item joint-greedy drop of the chain, -6);
  exactly 1 per-root reroute (root 5, 2,859 -> 2,858).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
