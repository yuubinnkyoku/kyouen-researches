# n11 k08 958143 C++ scrutiny gate evidence kit (2026-11-29)

Declaration: commit 8749d5dc (research/log/2026-11-29-n11-k08-958143-cppgate-declaration.md),
HEAD pin 8fca775a (the k08 958143 15M WIN-stop reescalation completion log; kit 54f12612,
declaration ce9f0b97, premeasure 3a72c647).

## What this kit is

The published k08 958143 15M reescalation kit discloses the C++ scrutiny gate
cross-check (2-implementation node-exact WIN agreement with the jsreplay replica)
as a batch-summary disclosure only: 4 passes (pre-declaration scratch pair AND
fresh post-publication pair), p1 = p2 = WIN(1) nodes 2,236,690, raws byte-identical
sha256 40cb2665.  The gate raws and runner were NOT republished there.  A canonical
adoption maker must re-verify every source-of-record against published bytes, so
this kit publishes them.

## Contents

- input/k08.input.csv: byte-identical to the published reescalation kit input (9413c81e).
- scripts/gate_runner.sh: comment-block adaptation of the published k07 cppgate kit
  runner (4059a64e); body machine-identical (diff-verified, tail -n +7 equal).
  Runner sha256 9e483210.
- output/raw/k08.p1.out, k08.p2.out: fresh post-declaration live re-run (2 fresh-cold
  passes, GATE_BIN built from the pinned gate source trio).  Both byte-identical
  sha256 40cb2665 = the 4 reescalation-Part passes.  ZERO deviation from the
  pre-registered expectations.
- output/gate-status.log: the runner's own log of the live re-run.
- output/cppgate-summary.json: machine-readable summary.
- DECLARATION.md: byte-copy of the declaration log.

## Measured result

k08 GATE-PASS 76,15000000,1,2236690 (key 1152921504607899648:73014444032, legal 76,
budget 15000000, result WIN(1), nodes 2,236,690 = 14.9% of budget).  Two-implementation
(jsreplay + C++ gate) node-exact WIN agreement, matching the k06 adoption precedent
(2 pillars); no third implementation exists for k08 (disclosed).

## Status guard

Pillar bookkeeping only; NO root verdict claimed or consumed.  The standard 11x11
empty board: UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root {60,27}:
UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure class (34269, 34912
included): UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs without access
to the user's computer (scheduled task); publication is via the GitHub API only.
