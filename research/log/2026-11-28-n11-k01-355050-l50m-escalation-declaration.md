# 2026-11-28 n11 k01 355050 L50M escalation declaration

Single-owner declaration (publish-then-execute) for the L50M
escalation of the single 15M-UNKNOWN parked key k01
`1152921504624738304:68719476736` (s5 355050, legal 85) of the
twenty-second ladder-top escalation (kit `5191706f`, declaration
`795cc7fd`), against the canonical head of record `de640809...`
(6,908 rows WIN 226 / LOSS 6,682, measured by the twenty-second k02
adoption reaudit `d1c2f02d`).  The twenty-third escalation
declaration `d0e27719` explicitly left this key out ("L50M for it
only under a future declaration"); this declaration is that future
declaration.  Declaration published at the then-current main HEAD
before the declared execution; this lane is the declared owner of
this Part.  Path-independent of the concurrently-owned twenty-third
k02 adoption lane (declaration `9e5ca1dd`, single-owner elsewhere).

## Pre-registered plan and predictions

- Key: k01 `1152921504624738304:68719476736` (s5 355050, legal 85),
  fresh/UNCLAIMED/quarantine-free/D4-canonical/canonical-safe/
  dual-legal per the published twenty-second escalation kit
  `5191706f` (input row byte-identical copy of that kit's
  `k01.input.csv`).  Standing records: stage-1 2M UNKNOWN cold
  pair (twentieth escalation kit `44290797`) and 15M UNKNOWN
  cold pair node-identical at budget exhaustion (nodes 15,000,000,
  wall_s 84/82, kit `5191706f`).
- Runner: jsreplay replica sha256 `84585617...` fetched fresh from
  main (path research/experiments/n11-s4bd-fresh-corpus-regen-20261121/
  scripts/jsreplay.js), sha-verified on this host; fresh cold solver
  per row, budget-pinned (`--only=5 --memo=22`).
- Pre-declaration scratch calibration (disclosed): u01
  `1153485622925590528:0` @2M run BEFORE this declaration
  reproduced the published calibration raw VALUES exactly
  (result 0, nodes 2,000,000, forbidden quadruples 95,670);
  wall_s 10 on this host vs 9 in the published raw (host-dependent
  bookkeeping; raw sha differs only in wall_s).
- L50M escalation: cold pair (two independent fresh runs) at
  budget 50,000,000.  Outcomes: WIN(1) or LOSS(2) resolves the
  pair and this Part's escalation; a 50M UNKNOWN parks the key
  (L200M only under a future declaration).  Prediction (not a
  gate): the key already exhausted 15M without resolution, so it
  is harder than the k01/k02 keys that resolved at 5.3M/8.0M/9.8M
  nodes; a 50M UNKNOWN park is plausible and either outcome is an
  experiment fact.
- Owner union: [10153, 10691, 34269], inherited from the published
  twenty-second escalation batch-summary (graph-invariant,
  recomputed from the frozen graph `54f9c364` by the twenty-second
  lane; not recomputed on this host).  Serving class 34269 is
  ladder rank 1; the shared-owner pre-exclusion caveat applies to
  any future adoption-side flip census.  No flip census is part of
  this Part (escalation bookkeeping only; any WIN requires the
  C++ gate + third_impl pillars plus a separate adoption Part).
- Outputs: raws for both 50M runs + batch-summary (schema
  `n11-k01-355050-l50m-escalation-summary-v1`) published as a kit
  with MANIFEST + fetch-back, then a completion log.

## Claim status

Escalation bookkeeping only: NO verdict is claimed or consumed.
Any WIN/LOSS row produced here is single-implementation (jsreplay
replica) and requires the C++ second-implementation scrutiny gate
plus a third-implementation corroboration before any adoption Part.
The standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (including 34269) stay UNKNOWN.  Nodes and wall_s
are bookkeeping, never verdicts.
