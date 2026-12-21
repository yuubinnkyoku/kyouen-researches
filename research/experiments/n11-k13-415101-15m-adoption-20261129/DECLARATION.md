# Declaration: n11 k13 415101 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `548d959f0b7aeaa971aadf3f1bf99a7e10b92e7d`
(the k13 415101 LOSS-row adoption premeasure; k13 15M reescalation kit
`ed1ac668`, declaration `99adbc35`, completion `a5bf3743`; k12
415100 15M adoption kit `4dce7a04`, reaudit kit `5b6307d9`, premeasure
`c5708906`).

## What is adopted

Exactly ONE row: k13 `1152921504611042337:0` (s5 index 415101,
legal 87, serving class 12264), LOSS(2) nodes 3,565,863 = 23.8% of
the 15M budget - the FIFTH worklist-head LOSS row of the k01-k13
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k13 15M reescalation kit `ed1ac668`: fresh C++ scrutiny-gate cold
  pair node-identical LOSS(2) nodes 3,565,863; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`dddafcc2`, single df-pn implementation, disclosed); batch-summary
  cross-check (G2b); scratch-disclosed-pair byte-identity (G2c, sha
  `dddafcc2`, p1/p2 both byte-identical to the fresh pair).
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/), fresh
  pair LOSS(2) nodes 4,131,156 / expansions 2,271,027 /
  ttOverwrites 355,215 / quads 95,670, pair identical on all
  node-level fields, legalDerived 87 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main
  and not reconstructible in this environment; node-exact
  jsreplay agreement is NOT available for k13 (amendment, kit
  `ed1ac668`; supersede if a later lane republishes the runner).
- G1 live gate re-run expected `87,15000000,2,3565863` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `1529307f` bookkeeping; pre-declaration scratch re-run already
  GATE-PASS with raws byte-identical `dddafcc2` - cold passes on
  this host in total: 2 maker runs x 1 pair + battery clean
  control x 1 pair).

## AMENDMENT inherited from the k10/k11/k12 adoptions: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated
byte-exact against published bytes twice on this host BEFORE this
declaration: (a) k10 head `4dced109` + k11 increment -> the
published k11 head of record `dd36b1df` (byte-exact, published in
adoption kit `c5d75b85`), and (b) k11 head `dd36b1df` + k12
increment -> the published k12 head of record `ad76f552`
(byte-exact, published in adoption kit `4dce7a04`; both
calibrations re-verified live on this host before this Part).  The
maker emits hand-merge audit JSONs (schema
n11-hand-merge-audit-runN-v1) carrying the calibration lineage;
this amendment is superseded if a later lane republishes the
pinned merger.

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `ad76f55218f8556f56f972fa568e983cd51dc35543295d6e9f467d51e1a27864`
  (merged-exact-s5-chain-plus-k12-415100-15m-20261129.cache,
  6,920 rows WIN 234 / LOSS 6,686, published in adoption kit
  `4dce7a04`, fetched from main and sha-verified on this host).
- Increment `increment-k13-415101-15m-adoption-20261129.cache`
  sha256 `5388a8283a4df2236ccab0d68885ace35daf5425da567faf5bb392d927372bca`
  (comment block + exactly 1 row
  `s5verdict,1152921504611042337,0,5,2,3565863`).
- NEW head of record
  `merged-exact-s5-chain-plus-k13-415101-15m-20261129.cache`
  sha256 `a53b5863975bca1a0704d0f02852ba8fd3ab14fa0839ea3732534b4308fbd939`,
  6,921 rows WIN 234 / LOSS 6,687 - byte-identical to the published
  premeasure SCEN scratch cache (commit `548d959f`), enforced by
  the G6-expected-sha maker gate (hand-merge amendment above).
- adoption-manifest.json sha256
  `f053c96787eec63dc060a37436c816eca43aaf63e815132d08dc54c31ffe75e4`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `caa5ba82c34c4c516d18f3c7e9824ade3c4b04a92c3303af86d7adee964355a6`
  (run1) / `aab4493db903c4ad2580b410f1a8c840c42691d815b1f6c9a4bf819acb3eb931`
  (run2) / `1eaafdda37aab1a2ac790ae625f95d91ce9591a976bbf3d6c4ddbae8a24cd7a5`
  (run3).
- Maker `make_adoption_k13_415101.py` (adapted from the published
  k12 adoption maker `4dce7a04`; single-kit layout, third-impl G2d
  corroboration gate, hand-merge G6 amendment) sha256
  `7170fc3bb9712d50affef5e98da9c4a258d1adf1ab6add8c25e049dd2989cfa6`;
  scratch maker executed in-place x2: MAKER-PASS every time,
  identical increment/merged/manifest shas, disclosed.
- Battery `battery_k13_415101.py` sha256
  `eb4ab2dc82202aea486930d1083fb03005338ddfa7694072631c8af42648f88e`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k13 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed pre-declaration (scratch,
  scripts/tamper-battery-stdout.log sha256
  `8d1a4ebad4a86fc05c1bfc76de64f74c27a7011fc35d6e1012131e86ad013461`).

## Census-side expectations (inherited from premeasure 548d959f,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head ad76f552).
- serving class 12264 rank-1 unknown_now 29 -> 28 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415101 is [12264, 12275, 12276,
  34702] (graph-measured fresh at head ad76f552 in premeasure
  548d959f); only 12264 is inside the current 796-row closure
  ladder; co-owner unknown counters drop by 1 each (12275
  107->106, 12276 111->110, 34702 107->106).
- worklist 64,234 -> 64,233 (new head s5 415102, key
  `1152921504615236641:0`, legal 92; second s5 415103, key
  `1152921504623625249:0`, legal 78); update8 resolved 306 -> 307
  at index 122 (between 415100 and 423887) inside baseline; joint
  greedy 43,171 -> 43,170; exactly 1 per-root reroute (root 5).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
