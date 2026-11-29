# Declaration: n11 k11 415099 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `682ab9041e1c8a93efa4c7ced4f6fcf075cbdbce`
(the k11 415099 LOSS-row adoption premeasure; k11 15M reescalation kit
`49621ffa`, declaration `e0b4c728`, completion log `0e6f2203`; k10
415098 15M adoption kit `57b1a7fa`, reaudit kit `fef94632`, completion
`a166d087`).

## What is adopted

Exactly ONE row: k11 `1152921504606856225:0` (s5 index 415099,
legal 91, serving class 12264), LOSS(2) nodes 3,288,564 = 21.9% of
the 15M budget - the THIRD worklist-head LOSS row of the k01-k11
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k11 15M reescalation kit `49621ffa`: fresh C++ scrutiny-gate cold
  pair node-identical LOSS(2) nodes 3,288,564; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`af90905e`, single df-pn implementation, disclosed); batch-summary
  cross-check (G2b); scratch-disclosed-pair byte-identity (G2c, sha
  `af90905e`, p1/p2 both byte-identical to the fresh pair).
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/), fresh
  pair LOSS(2) nodes 3,811,931 / expansions 2,131,491 /
  ttOverwrites 211,267 / quads 95,670, pair identical on all
  node-level fields, legalDerived 91 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main
  and not reconstructible in this environment; node-exact
  jsreplay agreement is NOT available for k11 (amendment, kit
  `49621ffa`; supersede if a later lane republishes the runner).
- G1 live gate re-run expected `91,15000000,2,3288564` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `451ab641` bookkeeping; pre-declaration scratch re-run already
  GATE-PASS with raws byte-identical `af90905e` - 8 cold passes on
  this host in total).

## AMENDMENT vs the k10 adoption: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated
byte-exact against published bytes twice on this host BEFORE this
declaration: (a) k09 head `f532e6ed` + k10 increment -> the
published k10 merged cache `4dced109` (byte-exact), and (b) k10
head `4dced109` + k11 increment -> the published premeasure SCEN
scratch cache `dd36b1df` (byte-exact, commit `682ab904`).  The
maker emits hand-merge audit JSONs (schema
n11-hand-merge-audit-runN-v1) carrying the calibration lineage;
this amendment is superseded if a later lane republishes the
pinned merger.

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `4dced10906a0600546cc83d351d87718f9237cd62efb4b08100378cf02afa37f`
  (merged-exact-s5-chain-plus-k10-415098-15m-20261129.cache,
  6,918 rows WIN 234 / LOSS 6,684, published in adoption kit
  `57b1a7fa`, fetched from main and sha-verified on this host).
- Increment `increment-k11-415099-15m-adoption-20261129.cache`
  sha256 `1b6cb08756a4cbc6a7b852b59722d14850b86374ddea5e8aaf8c0557d06c04b4`
  (comment block + exactly 1 row
  `s5verdict,1152921504606856225,0,5,2,3288564`).
- NEW head of record
  `merged-exact-s5-chain-plus-k11-415099-15m-20261129.cache`
  sha256 `dd36b1dff81429c02659b29866e850e026e18edd99eb937e1c30a2d6408cfeba`,
  6,919 rows WIN 234 / LOSS 6,685 - byte-identical to the published
  premeasure SCEN scratch cache (commit `682ab904`), enforced by
  the G6-expected-sha maker gate (hand-merge amendment above).
- adoption-manifest.json sha256
  `3924ac43fe929b1e265548d05e0047b5fb6aa4058cffcccf3e29d84dffb376e6`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `3062e9b8c2171fc4dfaf12cb43967984b5a1385851bc7de2085eff904288c30c`
  (run1) / `d8249b09f9100712f0bb160b31b166cc2d32bdf17d361bd12568e866976d9de0`
  (run2) / `eeb884dded24fc9db518507068de80b85a283b8382be568184de6c6b7807778e`
  (run3).
- Maker `make_adoption_k11_415099.py` (adapted from the published
  k10 adoption maker `57b1a7fa`; single-kit layout, third-impl G2d
  corroboration gate, hand-merge G6 amendment) sha256
  `a12bd1082a75600a83c8f5b88afdce7d30a3a8a720495b294e574bf47a6832de`;
  scratch maker executed in-place x3: MAKER-PASS every time,
  identical increment/merged/manifest shas, disclosed.
- Battery `battery_k11.py` sha256
  `5351289a0b25a0b0334b0d10c345219cda3c54fc04e9706a2889a838de6e6bab`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k11 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed pre-declaration (scratch).

## Census-side expectations (inherited from premeasure 682ab904,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head 4dced109).
- serving class 12264 rank-1 unknown_now 31 -> 30 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415099 is [12264, 12273, 12274,
  24674]; only 12264 is inside the current 796-row closure ladder.
- worklist 64,236 -> 64,235 (new head s5 415100, key
  `1152921504606852129:0`, legal 78; second s5 415101, key
  `1152921504611042337:0`, legal 87); update8 resolved 304 -> 305
  at index 120 (between 415098 and 423887) inside baseline; joint
  greedy 43,173 -> 43,172; exactly 1 per-root reroute (root 5).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
