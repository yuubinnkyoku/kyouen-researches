# Declaration: n11 k10 415098 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `49950cd1269531b3fd6cc94f8ac7a4b06b9bea0d`
(the k10 415098 LOSS-row adoption premeasure; k10 15M reescalation kit
`759a839e`, declaration `d2dabdeb`, completion log `680f59db`; k09
415097 15M adoption kit `97390d06`, reaudit kit `2fb0350c`, completion
`9e49f34a`).

## What is adopted

Exactly ONE row: k10 `1152921504606880801:0` (s5 index 415098,
legal 85, serving class 12264), LOSS(2) nodes 3,787,250 = 25.2% of
the 15M budget - the SECOND worklist-head LOSS row of the k01-k10
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k10 15M reescalation kit `759a839e`: fresh cold replica pair
  node-identical LOSS(2) nodes 3,787,250; batch-summary cross-check
  (G2b); scratch-disclosed-pair byte-identity (G2c, sha `9ddb7f44`,
  p1/p2 both byte-identical to the fresh p2 raw).
- C++ scrutiny gate evidence carried in the SAME kit (raws
  `255af8f9`): fresh live 2-pass GATE-PASS `85,15000000,2,3787250`.
  TWO-implementation node-exact LOSS agreement (jsreplay + C++
  gate); NO third implementation exists for k10 (k09 adoption
  precedent, 2 pillars, disclosed).

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `f532e6ed40b3983d1e0bed9942f975bdd05849c28a680b46696cd60204aaafcb`
  (merged-exact-s5-chain-plus-k09-415097-15m-20261129.cache,
  6,917 rows WIN 234 / LOSS 6,683, published in adoption kit
  `97390d06`, fetched from main and sha-verified on this host).
- Increment `increment-k10-415098-15m-adoption-20261129.cache`
  sha256 `0632675a1b84e4370f488c780d51237df3a0de926cf1f9fe395b932402fea670`
  (comment block + exactly 1 row
  `s5verdict,1152921504606880801,0,5,2,3787250`).
- NEW head of record
  `merged-exact-s5-chain-plus-k10-415098-15m-20261129.cache`
  sha256 `4dced10906a0600546cc83d351d87718f9237cd62efb4b08100378cf02afa37f`,
  6,918 rows WIN 234 / LOSS 6,684 - byte-identical to the published
  premeasure SCEN scratch cache (commit `49950cd1`), independently
  reproduced pre-declaration by the pinned merger itself (the
  G6-expected-sha maker gate, inherited from the k09 adoption).
- adoption-manifest.json sha256
  `12e22b8f5fdac5843f50d16343318a5da5c92da703a7ff59c608f6d2719ac11a`;
  merge-audit x3 byte-identical sha256
  `c3e133126e7b307ebecd38197dfb7dc1f28c2dd7d6be80d9c250274aef9beeb9`.
- Maker `make_adoption_k10_415098.py` (adapted from the published
  k09 adoption maker `97390d06`; single-kit layout, LOSS-row
  handling, gate-raws-in-kit paths, merged-sha-vs-premeasure gate)
  sha256
  `8d14efc52b23cc4296d1ff48ce414a505799a832435c2e50e6bb1200b608d8dc`;
  scratch maker executed in-place x3: MAKER-PASS every time,
  kitout byte-identical across runs, disclosed.
- G1 live gate re-run expected `85,15000000,2,3787250` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `bea7cd42` bookkeeping).
- Battery `battery_k10.py` sha256
  `d11a888eafc6707345cc4f9273a8e3ca5cd0c722fb4eff1c5fdc9ad8f521770f`:
  9 cases (N1 replica-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 replica-pair
  tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k10 row in BASE, BASE + batch-summary
  head-basis repinned coherently) ALL fail-closed + clean control
  re-PASS with kitout byte-identical; disclosed pre-declaration
  (scratch).

## Census-side expectations (inherited from premeasure 49950cd1,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head f532e6ed).
- serving class 12264 rank-1 unknown_now 32 -> 31 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415098 is [12264, 12273, 12274,
  24674]; only 12264 is inside the current 796-row closure ladder.
- worklist 64,237 -> 64,236 (new head s5 415099, key
  `1152921504606856225:0`, legal 91); update8 resolved 303 -> 304
  inside baseline (index 119, between 415097 and 423887); joint
  greedy 43,174 -> 43,173; exactly 1 per-root reroute (root 5).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
