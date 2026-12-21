# Declaration: n11 k08 958143 C++ scrutiny gate evidence kit (2026-11-29)

Single-owner publish-then-execute.  HEAD pin `8fca775a`
(the k08 958143 15M WIN-stop reescalation completion log; kit
`54f12612`, declaration `ce9f0b97`, premeasure `3a72c647`).

## Purpose

The published k08 958143 15M reescalation kit discloses the C++
scrutiny gate cross-check as a batch-summary disclosure (4 passes:
pre-declaration scratch pair AND fresh post-publication pair, p1 =
p2 = WIN(1) nodes 2,236,690, raws byte-identical `40cb2665`), but
does not publish the gate raws and runner.  A canonical adoption
maker must re-verify every source-of-record against PUBLISHED bytes,
so this Part publishes the gate evidence kit
research/experiments/n11-k08-958143-win-cppgate-20261129/ before any
k08 adoption declaration.

## Pre-registered expectations (fail-closed)

- Input `input/k08.input.csv` byte-identical to the published
  reescalation kit input (sha256 `9413c81e`).
- Runner `scripts/gate_runner.sh`: machine-identical to the
  published k07 cppgate kit runner (`4059a64e`) except the comment
  block (k07 -> k08 naming), same as the k07 adoption G1 live
  runner lineage.
- Fresh post-declaration live re-run: TWO fresh-cold passes at
  budget 15000000 with GATE_BIN built from the pinned gate source
  trio; acceptance p1 == p2 == expected quad
  `76,15000000,1,2236690` (key
  `1152921504607899648:73014444032`), and raws byte-identical to
  the disclosed sha256 `40cb2665` on BOTH passes (as already
  measured 4 times in the reescalation Part).
- The kit publishes the fresh raws, the gate-status log, a
  cppgate-summary.json, README and MANIFEST-sha256.txt
  (path-first format).
- NO anchors, NO tamper battery this Part (the k08 gate shares the
  k07-validated battery lineage; disclosed).

## Status guard

Escalation bookkeeping and evidence archival only; NO root verdict
claimed or consumed.  The standard 11x11 empty board: UNKNOWN.
All 19 central-reply roots: UNKNOWN.  Two-stone root {60,27}:
UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure class
(34269, 34912 included): UNKNOWN.  Nodes and wall_s are
bookkeeping.  This lane runs without access to the user's computer
(scheduled task); publication is via the GitHub API only.
