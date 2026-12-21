# Declaration: n11 k16 415104 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `3e10a20fbfa0e17d7d5b3bf9e61bdf8c1dffa84b`
(ag2q even-char K1419 completion lineage, path-independent of this Part;
the k16 415104 LOSS-row adoption premeasure commits `9990afa6` + `528a851e`;
k16 15M reescalation kit `200dca81`, declaration `3996962e` (canonical copy
relocated by `b23a8e9a`), completion log `b23a8e9a`; k15 415103 15M
adoption kit `65c165a0`, completion `fe8bf42d`, reaudit kit `4a5ebc40`,
completion `4a5dd682`).

## What is adopted

Exactly ONE row: k16 `1152921504640402465:0` (s5 index 415104,
legal 85, serving class 12264), LOSS(2) nodes 3,816,042 = 25.4% of
the 15M budget - the EIGHTH worklist-head LOSS row of the k01-k16
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k16 15M reescalation kit `200dca81`: fresh C++ scrutiny-gate cold
  pair node-identical LOSS(2) nodes 3,816,042; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`63b0b011`, single df-pn implementation, disclosed); batch-summary
  cross-check (G2b).  DISCLOSED G2c adaptation (pre-measured and
  disclosed in the premeasure resume, commits `9990afa6`/`528a851e`):
  the k16 scratch-disclosed pair is NOT byte-identical - p1
  `63b0b011` is byte-identical to the fresh pair, p2 `38029b31`
  differs ONLY in the wall_s bookkeeping field 8/7 (the k15
  scratch pair was byte-identical), so the scratch check pins the
  (legal,budget,result,nodes,key) quad plus the wall_s-only
  difference instead of raw byte equality; node fields remain
  pinned, no verdict gate weakened.
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/), fresh
  pair LOSS(2) nodes 4,434,972 / expansions 2,422,178 /
  ttOverwrites 522,118 / quads 95,670, pair identical on all
  node-level fields, legalDerived 85 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main
  and not reconstructible in this environment; node-exact
  jsreplay agreement is NOT available for k16 (amendment, kit
  `926572e6` lineage; supersede if a later lane republishes the
  runner).
- G1 live gate re-run expected `85,15000000,2,3816042` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `5d1737bf` bookkeeping; pre-declaration scratch re-run already
  GATE-PASS with the live raw node-exact vs the published raw,
  wall_s 7 vs 8 host-dependent bookkeeping excluded - cold passes
  on this host in total: 2 maker runs x 1 pair + battery clean
  control x 1 pair).

## AMENDMENT inherited from the k10-k15 adoptions: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated
byte-exact against published bytes four times on this host
BEFORE this declaration: (a) k10 head `4dced109` + k11 increment
-> the published k11 head of record `dd36b1df` (byte-exact,
published in adoption kit `c5d75b85` lineage), (b) k12 head
`ad76f552` + k13 increment -> the published k13 head of record
`a53b5863` (byte-exact, published in adoption kit `0362ef27`
lineage), (c) k13 head `a53b5863` + k14 increment -> the
published k14 head of record `2aa66d04` (byte-exact, published in
adoption kit `5785b832`), and (d) k14 head `2aa66d04` + k15
increment -> the published k15 head of record `54aaa796`
(byte-exact, published in adoption kit `65c165a0`; all four
calibrations re-verified live on this host before this Part).
The maker emits hand-merge audit JSONs (schema
n11-hand-merge-audit-runN-v1) carrying the calibration lineage;
this amendment is superseded if a later lane republishes the
pinned merger.

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `54aaa7968c1855d7c3be1908dca7aa6262d1f4e79834c94ec7ddbe09a4f03df0`
  (merged-exact-s5-chain-plus-k15-415103-15m-20261129.cache,
  6,923 rows WIN 234 / LOSS 6,689, published in adoption kit
  `65c165a0`, fetched from main and sha-verified on this host).
- Increment `increment-k16-415104-15m-adoption-20261129.cache`
  sha256 `182f805b94ac9c9699a0425aa9fbfb1ceed0072db3a41d41d8d34850dbd33c93`
  (comment block + exactly 1 row
  `s5verdict,1152921504640402465,0,5,2,3816042`).
- NEW head of record
  `merged-exact-s5-chain-plus-k16-415104-15m-20261129.cache`
  sha256 `a0aeb868bc69809095ea4c66843fe9c6b1b4b42c906b72a015bda4b9e5fecca4`,
  6,924 rows WIN 234 / LOSS 6,690 - byte-identical to the published
  premeasure SCEN scratch cache (commits `9990afa6` + `528a851e`),
  enforced by the G6-expected-sha maker gate (hand-merge amendment
  above).
- adoption-manifest.json sha256
  `06fac52185ccd306a3b24199206d6a3cca9104de5c14e3d05396c73300ef1758`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `53d36455f3e9046ed318ae7b99caed606751e4645b53315afa2a7fd92cf6087e`
  (run1) / `355f2acb6a71df7ce06d236a9fefd5ca97c0163ca38634a8f70fdc452d0be306`
  (run2) / `8f768f6a9a5bf56d4a35042792a49ff809eb4ae92930b6c80e7e8a1533509bd3`
  (run3).
- Maker `make_adoption_k16_415104.py` (adapted from the published
  k15 adoption maker `ae943543`; single-kit layout, third-impl G2d
  corroboration gate, disclosed G2c wall_s-only scratch-pair
  adaptation, hand-merge G6 amendment with the four-calibration
  lineage) sha256
  `b4dd0c3038f2d4ad5b984ef6917acf0a09b97454d03cc4c5596900185d27c59e`;
  scratch maker executed in-place x2: MAKER-PASS every time,
  identical increment/merged/manifest shas, disclosed.
- Battery `battery_k16_415104.py` sha256
  `cb93390306619f6b54b9a6ebb66a6105ac99126d5534c9fd2da99eab66720bf2`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k16 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed pre-declaration (scratch,
  scripts/tamper-battery-stdout.log sha256
  `62bf1605799f477fc9e0582ab9c231ee20e9fdd29023dcbbf470a9d586c2b928`).

## Census-side expectations (inherited from premeasure 9990afa6 + 528a851e,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head 54aaa796).
- serving class 12264 rank-1 unknown_now 26 -> 25 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415104 is [12264, 12281, 12282,
  30660] (graph-measured fresh at head 54aaa796 in premeasure
  `9990afa6`, method calibrated on the published k15 union
  [12264, 12279, 12280, 34055]; only 12264 is inside the current
  796-row closure ladder; only 12264 is shared with the k15 row's
  union); co-owner unknown counters drop by 1 each (12281 35->34,
  12282 54->53, 30660 66->65), all off-ladder and none crossing a
  ladder tie, hence ZERO ladder membership churn and ZERO rank
  churn (the k15 premeasure had the rank-471 swap; k16 does not).
- worklist 64,231 -> 64,230 (new head s5 415105, key
  `1152921504606848033:8192`, legal 88; second s5 415106, key
  `1152921504606848033:268435456`, legal 88; third s5 415107, key
  `1152921504606848033:4`, legal 87); update8 resolved 309 -> 310
  at index 125 (between 415103 and 423887) inside baseline;
  joint greedy 43,163 -> 43,163 UNCHANGED (the FIRST zero-change
  joint-greedy step of the chain; k09-k14 were -1 each, k15 was
  -6); exactly 1 per-root reroute (root 5, 2,858 -> 2,857).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
