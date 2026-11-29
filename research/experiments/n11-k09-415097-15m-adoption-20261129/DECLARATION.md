# Declaration: n11 k09 415097 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `a522abe5ad4038cd8b8d5753b713f9be03a63c75`
(the k09 415097 LOSS-row adoption premeasure; k09 15M reescalation kit
`86d329b2`, declaration `ab038dd2`, completion log `48407641`; k08
958143 15M adoption kit `33d7f16d`, reaudit kit `5762112e`, completion
`690d3a1f`).

## What is adopted

Exactly ONE row: k09 `1152921504606864417:0` (s5 index 415097,
legal 87, serving class 12264), LOSS(2) nodes 2,373,383 = 15.8% of
the 15M budget - the FIRST worklist-head LOSS row of the k01-k09
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k09 15M reescalation kit `86d329b2`: fresh cold replica pair
  node-identical LOSS(2) nodes 2,373,383; batch-summary cross-check
  (G2b); scratch-disclosed-pair byte-identity (G2c, sha `6deed7ba`,
  p1/p2 both byte-identical to the fresh p2 raw).
- C++ scrutiny gate evidence carried in the SAME kit (raws
  `11ce1897`): fresh live 2-pass GATE-PASS `87,15000000,2,2373383`.
  TWO-implementation node-exact LOSS agreement (jsreplay + C++
  gate); NO third implementation exists for k09 (k06 adoption
  precedent, 2 pillars, disclosed).

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `420644bea094a2ebcfb6ec7fd629bba4b3b592a85a0667a5cea603640cc3126e`
  (merged-exact-s5-chain-plus-k08-958143-15m-20261129.cache,
  6,916 rows WIN 234 / LOSS 6,682, published in adoption kit
  `33d7f16d`, fetched from main and sha-verified on this host).
- Increment `increment-k09-415097-15m-adoption-20261129.cache`
  sha256 `5f34be8610dd4105027cab8d97e215e2008f4f24d7eb301d45936fd96fc12a22`
  (comment block + exactly 1 row
  `s5verdict,1152921504606864417,0,5,2,2373383`).
- NEW head of record
  `merged-exact-s5-chain-plus-k09-415097-15m-20261129.cache`
  sha256 `f532e6ed40b3983d1e0bed9942f975bdd05849c28a680b46696cd60204aaafcb`,
  6,917 rows WIN 234 / LOSS 6,683 - byte-identical to the published
  premeasure SCEN scratch cache (commit `a522abe5`), independently
  reproduced pre-declaration by the pinned merger itself (a NEW
  maker gate G6-expected-sha this Part).
- adoption-manifest.json sha256
  `40d0ac5a8288d8f377092f3ecbcd06b568833f362ece8157d2c7c2849b0dd1f5`;
  merge-audit x3 byte-identical sha256
  `747ac9d3858f1b7d32005b1d4276ac8b08d1cb4fe0d94f48cbb60af666982049`.
- Maker `make_adoption_k09_415097.py` (adapted from the published
  k08 adoption maker `4e43144c`; single-kit layout, LOSS-row
  handling, gate-raws-in-kit paths, merged-sha-vs-premeasure gate
  added) sha256
  `671bbc0c0897240c472e6f4584bb6a9244ad7fa69b60deb51be2b238a0eaa466`;
  scratch maker executed in-place x2 plus a battery clean-control
  third run from a fresh copy: MAKER-PASS every time, kitout
  byte-identical across runs, disclosed.
- G1 live gate re-run expected `87,15000000,2,2373383`.
- Battery `battery_k09.py` sha256
  `7f8e99c5444f3ad788da731c0fa3d2924406d1a37185319a6b7160ee08c1cf4a`:
  9 cases (N1 replica-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 replica-pair
  tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k09 row in BASE, BASE + batch-summary
  head-basis repinned coherently) ALL fail-closed + clean control
  re-PASS with kitout byte-identical; disclosed pre-declaration
  (scratch).

## Census-side expectations (inherited from premeasure a522abe5,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head 420644be).
- serving class 12264 rank-1 unknown_now 33 -> 32 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415097 is [12264, 12271, 12272,
  32179]; only 12264 is inside the current 796-row closure ladder.
- worklist 64,238 -> 64,237 (new head s5 415098, key
  1152921504606880801:0, legal 85); update8 resolved 302 -> 303
  inside baseline; joint greedy 43,175 -> 43,174; exactly 1
  per-root reroute.

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
