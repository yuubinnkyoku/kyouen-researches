# Declaration: n11 k08 958143 15M canonical adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `86b044a0`
(the k08 cppgate evidence kit runner-newline fix; kit `d7923a04`,
declaration `8749d5dc`; k08 15M reescalation kit `54f12612`,
declaration `ce9f0b97`, completion `8fca775a`, premeasure
`3a72c647`).

## What is adopted

Exactly ONE row: k08 `1152921504607899648:73014444032` (s5
index 958143, legal 76, serving class 34269), WIN(1) nodes
2,236,690 = 14.9% of the 15M budget.  Sources of record, all
published and re-verified live by the maker against published
bytes:

- k08 15M reescalation kit `54f12612`: fresh cold replica pair
  node-identical WIN(1) nodes 2,236,690; batch-summary
  cross-check (G2b) and scratch-disclosed-pair byte-identity
  (G2c, sha `14cd763e`) are NEW maker gates this Part.
- k08 cppgate evidence kit `d7923a04` (declaration `8749d5dc`):
  fresh live 2-pass GATE-PASS `76,15000000,1,2236690`, raws
  byte-identical `40cb2665`.  TWO-implementation node-exact
  WIN agreement (jsreplay + C++ gate); NO third implementation
  exists for k08 - the k06 adoption precedent (2 pillars)
  applies, disclosed.

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `5a4234a1a42f1d364100a6e50b38dca9908657d568fc9b7b5fdf214883bb4396`
  (merged-exact-s5-chain-plus-k07-958080-15m-20261129.cache,
  6,915 rows WIN 233 / LOSS 6,682, published in adoption kit
  `4a56c4ea`, fetched from main and sha-verified on this host).
- Increment `increment-k08-958143-15m-adoption-20261129.cache`
  sha256 `6a96271b17983e777c26cd3b3234e55ce0666f562fd0c7c174dca577cf7d2139`
  (comment block + exactly 1 row
  `s5verdict,1152921504607899648,73014444032,5,1,2236690`).
- New head of record
  `merged-exact-s5-chain-plus-k08-958143-15m-20261129.cache`
  sha256 `420644bea094a2ebcfb6ec7fd629bba4b3b592a85a0667a5cea603640cc3126e`,
  6,916 rows WIN 234 / LOSS 6,682.
- adoption-manifest.json sha256
  `52802f957c326746c529ce6c0136d02d4f0dd205aa41827615a026542227458b`;
  merge-audit x3 byte-identical sha256
  `b797445c750a381f6530f1ce01c36fbcd7421ed9b91f96da45d262f56459e144`.
- Maker `make_adoption_k08_958143.py` (adapted from the published
  k07 maker `d183cd70`; TI kit handling removed, G2b/G2c added)
  sha256 `4e43144cb817043ec94f11078fd6d4edce03ee37c3aeb1442f2486f5df9fad46`;
  scratch maker x2 kitout byte-identical (MAKER-PASS), disclosed.
- G1 live gate re-run expected `76,15000000,1,2236690`.
- Battery `battery_k08.py` sha256
  `4c727bbc0ab6a61f2c4bd7ad2e6af007677e875e625075a072c178263ed355f5f`:
  8 cases (N1 replica-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 cppgate-summary tamper no-repin, T1 replica-pair
  tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k08 LOSS row in BASE, BASE + batch-
  summary head-basis repinned coherently) ALL fail-closed +
  clean control re-PASS with kitout byte-identical; disclosed
  pre-declaration (scratch).

## Census-side expectations (inherited from premeasure 3a72c647,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT
claimed here)

- naive ZERO status flips (owner union [34269, 34912] both
  pre-excluded at head 5a4234a1).
- k08 IS the LAST cost-unknown of the serving class 34269:
  unknown_now 1 -> 0 -> the FIRST serving-class closure ladder
  EXIT, triggering the 25th fresh closure-ladder-top selection.
- 34912 unknown_now 55 -> 54 via its OWN row (k06-precedent
  rank-region churn watch).
- update8 resolved 301 -> 302 (k08 within baseline requirements).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (34269, 34912
included): UNKNOWN.  Nodes and wall_s are bookkeeping.  This
lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.
