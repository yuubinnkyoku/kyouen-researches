# Declaration: n11 k12 415100 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `c57089069fa97be442cd6bee65c82d2a9ede4a54`
(the k12 415100 LOSS-row adoption premeasure; k12 15M reescalation kit
`9b652393`, declaration `dc4347ed`, completion `06907de3`; k11
415099 15M adoption kit `c5d75b85`, reaudit kit `2c261504`, premeasure
`682ab904`).

## What is adopted

Exactly ONE row: k12 `1152921504606852129:0` (s5 index 415100,
legal 78, serving class 12264), LOSS(2) nodes 2,367,729 = 15.8% of
the 15M budget - the FOURTH worklist-head LOSS row of the k01-k12
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k12 15M reescalation kit `9b652393`: fresh C++ scrutiny-gate cold
  pair node-identical LOSS(2) nodes 2,367,729; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`e317c1e0`, single df-pn implementation, disclosed); batch-summary
  cross-check (G2b); scratch-disclosed-pair byte-identity (G2c, sha
  `e317c1e0`, p1/p2 both byte-identical to the fresh pair).
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/), fresh
  pair LOSS(2) nodes 2,697,131 / expansions 1,618,196 /
  ttOverwrites 15,303 / quads 95,670, pair identical on all
  node-level fields, legalDerived 78 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main
  and not reconstructible in this environment; node-exact
  jsreplay agreement is NOT available for k12 (amendment, kit
  `9b652393`; supersede if a later lane republishes the runner).
- G1 live gate re-run expected `78,15000000,2,2367729` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `bfc2ebeb` bookkeeping; pre-declaration scratch re-run already
  GATE-PASS with raws byte-identical `e317c1e0` - cold passes on
  this host in total: 2 maker runs x 1 pair + battery clean
  control x 1 pair).

## AMENDMENT inherited from the k10/k11 adoptions: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated
byte-exact against published bytes twice on this host BEFORE this
declaration: (a) k09 head `f532e6ed` + k10 increment -> the
published k10 merged cache `4dced109` (byte-exact), and (b) k10
head `4dced109` + k11 increment -> the published k11 head of
record `dd36b1df` (byte-exact, published in adoption kit
`c5d75b85`; both calibrations re-verified live on this host before
this Part).  The maker emits hand-merge audit JSONs (schema
n11-hand-merge-audit-runN-v1) carrying the calibration lineage;
this amendment is superseded if a later lane republishes the
pinned merger.

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `dd36b1dff81429c02659b29866e850e026e18edd99eb937e1c30a2d6408cfeba`
  (merged-exact-s5-chain-plus-k11-415099-15m-20261129.cache,
  6,919 rows WIN 234 / LOSS 6,685, published in adoption kit
  `c5d75b85`, fetched from main and sha-verified on this host).
- Increment `increment-k12-415100-15m-adoption-20261129.cache`
  sha256 `32ad8aee09f859577b94de500a2c27335444da8b738dbb021dc2c6d9d67f8c95`
  (comment block + exactly 1 row
  `s5verdict,1152921504606852129,0,5,2,2367729`).
- NEW head of record
  `merged-exact-s5-chain-plus-k12-415100-15m-20261129.cache`
  sha256 `ad76f55218f8556f56f972fa568e983cd51dc35543295d6e9f467d51e1a27864`,
  6,920 rows WIN 234 / LOSS 6,686 - byte-identical to the published
  premeasure SCEN scratch cache (commit `c5708906`), enforced by
  the G6-expected-sha maker gate (hand-merge amendment above).
- adoption-manifest.json sha256
  `3a9beab67836a726a910ddf0926d4302c949e2d09d66773ab6cb48337a06720d`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `9d35ce97dfb7c06f7af36e190b637eabc644c31a8147f306b2d472892b69ce67`
  (run1) / `7307f810f72f553fe2484b1e4a3c61eba07984a7e2ed53080507505435ec2531`
  (run2) / `f159e1cf47c83a646659371f24cac1ca73b54684bea89db6f7e2d8aeab182ba7`
  (run3).
- Maker `make_adoption_k12_415100.py` (adapted from the published
  k11 adoption maker `c5d75b85`; single-kit layout, third-impl G2d
  corroboration gate, hand-merge G6 amendment) sha256
  `ac937239f8625c6e1f6d5563fbdbd5666e8f4d6f549d6033c431b526f9a7159f`;
  scratch maker executed in-place x2: MAKER-PASS every time,
  identical increment/merged/manifest shas, disclosed.
- Battery `battery_k12.py` sha256
  `bf7f9e002eb1b87d07802501b35ad76e803dff82ede14fcb692c50f5ca77e909`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k12 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed pre-declaration (scratch,
  scripts/tamper-battery-stdout.log sha256
  `d637a4a2d0ba6d7d8cd931063d5a675149bf6062dd08696fddc71f8e74ef108f`).

## Census-side expectations (inherited from premeasure c5708906,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head dd36b1df).
- serving class 12264 rank-1 unknown_now 30 -> 29 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415100 is [12264, 12267, 12268,
  34880] (graph-measured fresh at head dd36b1df in premeasure
  c5708906); only 12264 is inside the current 796-row closure
  ladder; co-owner unknown counters drop by 1 each (12267 96->95,
  12268 103->102, 34880 99->98).
- worklist 64,235 -> 64,234 (new head s5 415101, key
  `1152921504611042337:0`, legal 87; second s5 415102, key
  `1152921504615236641:0`, legal 92); update8 resolved 305 -> 306
  at index 121 (between 415099 and 423887) inside baseline; joint
  greedy 43,172 -> 43,171; exactly 1 per-root reroute (root 5).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
