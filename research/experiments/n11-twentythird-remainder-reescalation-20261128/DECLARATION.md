# 2026-11-28 n11 twenty-third remainder re-escalation declaration

Single-owner declaration (publish-then-execute) for the 15M
WIN-stop re-escalation of the six not-yet-escalated parked keys
k03-k08 of the twenty-third ladder-top selection (class 34269):

- k03 `1152921504624672768:68720525312` (s5 900687, legal 80)
- k04 `1152921504624689152:68719476736` (s5 941211, legal 83)
- k05 `1152921504624672770:68719476736` (s5 956329, legal 84)
- k06 `1152921504624676864:68719476736` (s5 957713, legal 88)
- k07 `1152921508919640064:68719476736` (s5 958080, legal 76)
- k08 `1152921504607899648:73014444032` (s5 958143, legal 76)

This is the registered next task of the published twenty-third
escalation kit README (`9aeaa74c`): "k03-k08 remain parked (15M
under a fresh declaration, continuing the WIN-stop order k03 ->
k08)".  This declaration is that fresh declaration.  Declared
against the canonical head of record
`merged-exact-s5-chain-plus-twenty-third-k02-20261128.cache` sha256
`56586289...` (6,909 rows WIN 227 / LOSS 6,682, twenty-third k02
adoption kit `4201aaf3`); path-independent of the concurrently-owned
twenty-third k02 reaudit, twenty-fourth selection, and k01 355050
adoption lanes (fresh cold solver per row, no cache dependency).
Declaration published at the then-current main HEAD `ef9d0e57`
before the declared execution; this lane is the declared owner of
this Part.

## Pre-registered plan and predictions

- Standing records: stage-1 2M UNKNOWN cold pairs for all six keys
  (published twentieth escalation kit `44290797`); never run at 15M
  (WIN-stop fired at k02 in the twenty-third escalation kit
  `9aeaa74c`).  Stage-1 is not repeated; that record stands.
- Input rows: byte-identical copies of the published twenty-third
  escalation kit `input/k03.input.csv` .. `input/k08.input.csv`
  (MANIFEST sha256 match, verified on this host before execution).
- Runner: jsreplay replica sha256 `84585617...` fetched fresh from
  main (path research/experiments/n11-s4bd-fresh-corpus-regen-20261121/
  scripts/jsreplay.js), sha-verified on this host; fresh cold solver
  per row, budget-pinned (`--only=5 --memo=22`).
- Pre-declaration scratch calibration (disclosed): u01
  `1153485622925590528:0` @2M run BEFORE this declaration
  reproduced the published calibration raw VALUES exactly (result 0,
  nodes 2,000,000, forbidden quadruples 95,670); wall_s 10 on this
  host vs 9 in the published raw (host-dependent bookkeeping; raw
  sha differs only in wall_s).
- 15M WIN-stop escalation: cold pair (two independent fresh runs) at
  budget 15,000,000 per key, in the registered WIN-stop order
  k03 -> k08.  The first WIN(1) fires the WIN-stop: that key's pair
  resolves, all later keys stay parked at their standing stage-1 2M
  record.  LOSS(2) also resolves the pair and escalation continues
  with the next key (no LOSS-stop: a LOSS row is a publishable
  bookkeeping fact; without a LOSS-stop the batch continues to the
  next key).  A 15M UNKNOWN parks that key (L50M only under a future
  declaration) and escalation continues with the next key.
- Prediction (not a gate): the escalated k01/k02 keys of recent
  ladder-top batches resolved between 3.0M and 18.2M nodes, so a
  15M resolution is plausible for several of these keys and 15M
  UNKNOWN parks are plausible too; either outcome is an experiment
  fact.
- Owner unions (inherited from the published twenty-third escalation
  batch-summary, graph-invariant, recomputed there from the frozen
  graph `54f9c364`; not recomputed on this host): k03 [30341, 34269] /
  k04 [32720, 32748, 32861, 34269] / k05 [34080, 34081, 34269, 34903] /
  k06 [34207, 34269, 34912] / k07 [34255, 34266, 34269] /
  k08 [34269, 34912].  Serving class 34269; the shared-owner
  pre-exclusion caveat applies to any future adoption-side flip
  census.  No flip census is part of this Part (escalation
  bookkeeping only; any WIN requires the C++ gate + third_impl
  pillars plus a separate adoption Part).
- Outputs: raws for both 15M runs of every escalated key +
  batch-summary (schema `n11-twentythird-remainder-reescalation-summary-v1`)
  published as a kit with MANIFEST + fetch-back, then a completion
  log.

## Claim status

Escalation bookkeeping only: NO verdict is claimed or consumed.
Any WIN/LOSS row produced here is single-implementation (jsreplay
replica) and requires the C++ second-implementation scrutiny gate
plus a third-implementation corroboration before any adoption Part.
The standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (including 34269) stay UNKNOWN.  Nodes and wall_s
are bookkeeping, never verdicts.
