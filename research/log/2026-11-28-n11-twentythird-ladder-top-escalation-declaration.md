# 2026-11-28 n11 twenty-third ladder-top escalation declaration

Single-owner declaration (publish-then-execute) for the 15M WIN-stop
escalation of the seven parked keys of the twenty-third ladder-top
selection (class 34269 `1152921504624672768:68719476736`, selection
kit `9091c778`, selection declaration `48ab29fd`), against the
canonical head of record `de640809...` (twenty-second k02 adoption,
6,908 rows WIN 226 / LOSS 6,682, kit `885eed7a`, completion
`a803025a`; measured by the twenty-second k02 adoption reaudit at
`d1c2f02d`, completion `b353335e`, closure ladder `b5a0675b`, 797
rows, serving class 34269 rank 1 unknown_now 8).  Declaration
published at main HEAD `9091c778` before the declared execution;
this lane is the declared owner of this Part.

## Pre-registered plan and predictions

- Keys (all verified fresh/UNCLAIMED/quarantine-free/D4-canonical/
  canonical-safe/dual-legal by the published twenty-third selection
  `9091c778`; the standing stage-1 2M all-UNKNOWN cold pairs of the
  twentieth escalation kit `44290797` remain the stage-1 record for
  all seven; the twenty-second escalation `5191706f` resolved its
  k02 WIN(1) and stopped, and its k01
  `1152921504624738304:68719476736` is 15M-UNKNOWN parked, NOT part
  of this Part; L50M for it only under a future declaration):
  k02 `1152921573344149504:68719476736` (s5 900276, legal 82),
  k03 `1152921504624672768:68720525312` (s5 900687, legal 80),
  k04 `1152921504624689152:68719476736` (s5 941211, legal 83),
  k05 `1152921504624672770:68719476736` (s5 956329, legal 84),
  k06 `1152921504624676864:68719476736` (s5 957713, legal 88),
  k07 `1152921508919640064:68719476736` (s5 958080, legal 76),
  k08 `1152921504607899648:73014444032` (s5 958143, legal 76).
  Input rows: byte-identical copies of the published twenty-third
  selection kit's `k02..k08.input.csv` (shas in the selection kit
  MANIFEST at `9091c778`).
- Stage-1 is NOT repeated: the published stage-1 2M cold pairs of
  `44290797` remain the standing stage-1 record for all seven keys.
- Runner: jsreplay replica sha256 `84585617...` (the published
  pinned replica of the C++ standalone exact-replay path at commit
  154f3b7a; sha-verified on this host), fresh cold solver per row,
  budget-pinned (`--only=5 --memo=22`).
- Calibration (after this declaration, before the 15M runs): u01
  `1153485622925590528:0` at 2M must reproduce the published
  sixteenth escalation kit's calibration raw VALUES (result 0,
  nodes 2,000,000, forbidden quadruples 95,670); the published
  calibration raw `05ce2090...` (byte-exact cross-host in the
  twentieth and twenty-first escalation kits) is the reference
  (wall_s is host-dependent bookkeeping).
- 15M escalation in the declared order k02 -> k03 -> ... -> k08,
  cold pair each (two independent fresh runs).  **WIN-stop rule**:
  the first key that resolves WIN(1) stops the escalation (later
  keys stay parked at the published stage-1 2M UNKNOWN); a LOSS(2)
  resolution completes that key's own pair and the order continues
  to the next key; a 15M UNKNOWN parks that key (L50M only under a
  future declaration).  Prediction (not a gate): given the
  twentieth/twenty-first/twenty-second k01/k02/k02 resolution
  pattern (WIN at 5.3M / 8.0M / 9.8M nodes of the 15M budget) and
  the uniform 2M exhaustion, the early keys may resolve within the
  budget and the tail keys may park.
- Owner-union precheck (recomputed on this host from the frozen
  graph `54f9c364` and identical to the values inherited from the
  twentieth/twenty-first/twenty-second escalation declarations;
  owner unions are graph-invariant and unaffected by the head move
  `b6defe10` -> `de640809`), disclosed:
  k02 [30322, 34269] / k03 [30341, 34269] /
  k04 [32720, 32748, 32861, 34269] / k05 [34080, 34081, 34269, 34903] /
  k06 [34207, 34269, 34912] / k07 [34255, 34266, 34269] /
  k08 [34269, 34912]; serving class 34269 is ladder rank 1
  (unknown_now 8, closure ladder `b5a0675b`, 797 rows).
  Shared-owner pre-exclusion caveat applies to any adoption-side
  flip census: the owner union is a supertype of the eventual flip
  list (k06/k08 share non-serving owner 34912; k08's owner union is
  [34269, 34912]).
- Outputs: raws for every run (calibration, 15M pairs) +
  batch-summary (schema `n11-twentythird-ladder-top-escalation-summary-v1`)
  published as a kit with MANIFEST + fetch-back, then a completion
  log.  If this lane's execution window ends before all seven keys
  are processed, the executed prefix is published with the
  remainder explicitly recorded as still parked (no silent
  truncation).

## Claim status

Escalation bookkeeping only: NO verdict is claimed or consumed.  Any
WIN/LOSS row produced here is single-implementation (jsreplay
replica) and requires the C++ second-implementation scrutiny gate
plus a third-implementation corroboration before any adoption Part.
The standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (including 34269) stay UNKNOWN.  Nodes, expansions
and wall_s are bookkeeping, never verdicts.
