# Session log: n11 coverage census 1445Z (8th edition) - 2026-12-09

## Context at session start (13:43Z)

- Latest main at session start: 27cd6063 (13:42:54Z). Both remaining
  active lanes complete: LANE14170_DONE 12:55:58Z (closeout kit
  919dda7f), LANE14165_DONE 13:35:31Z (closeout kit ce00c8fe).
  Consolidated dup-obligation ledger closed PENDING 4 -> 0 (b05948a7).
  The r5849 / r5853 third-60M batteries launched ~13:40Z by their
  owner session (verify scripts script-first at 341c9174), in flight
  during the gather.
- POST-GATHER observations (before publish, disclosed in the kit
  README): the r5849/r5853 batteries completed ~14:0xZ, CLOSED kits
  published (fbbb3d7d - 14165 full-class 58/58 two-impl closure
  evidence complete; third-party bash verifier 16fa4cee OK=30 BAD=0),
  and class 5746 was reclaimed as the next closeout-queue head (claim
  84402257, 14:09:07Z, dup predictions pinned before relaunch).
- The 1230Z census staging dir (prepared 12:16Z, never gathered) was
  discovered in the knowledge mount; its scripts and inputs were
  sha256-verified against the published 1130Z kit pins and taken over
  as this edition's base.

## Work performed

1. Staging: `_coverage-census-20261209-1445z` created; parser v4 +
   integrity script + 5 pinned inputs copied from the 1230Z staging
   (hash-verified); gather v3 re-extended +3 DIRS (r5966 / r5849 /
   r5853 third-60M battery dirs) on top of the 1230Z staging's +2.
2. Fresh gather (5 resume invocations, atomic sections): 12,726
   lines, 59 sections - the same 59 sections as the 1130Z census,
   +99 marker lines from the two lane completions. Stale .tmp.*
   leftovers from killed runs removed (never read by the assembler).
3. Snapshot split into 5 parts (rejoin cmp byte-exact); parser v4
   run x2 and planner v4 run x2 - all outputs byte-identical.
4. Snapshot integrity: 59/59 sections OK, bad=0 (chunked execution,
   then a full warm-cache run captured as verify/integrity-run.log).

## Results (vs 1130Z census)

- measured keys 2,635 -> **2,645** (+10 = the two lanes' remaining
  rows at the 1130Z gather: 14165: 8, 14170: 2).
- row-secured classes 48 -> **50**: 14165 (58/58) and 14170 (58/58);
  key-secured-but-not-row-secured 0.
- closed dup groups 43 -> **49** (48 PASS node-exact + 1 PASS
  verdict-only, 0 FAIL): r5791==r5844, r5850==r5906, r2775==r5851,
  r5910==r5967, r2779==r5969 (all node-exact, matching the published
  dup-closure kits byte-for-byte) and r5853==r5964 (gate node-exact
  @30M; marker-level verdict-only because both in-lane third records
  are identical 30M runlimits; full two-impl closure in kits 5228ca2f
  + e05420c4).
- same-row gate true conflicts: 0. csv-format markers: 11 (unchanged).
- closeout-queue head moves to class 5746 (30 remaining keys), then
  1016 (45).

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; every row
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. nodes figures are df-pn bookkeeping. check.py / build.py not
run (no repo checkout on this host; standing disclosure). User's
computer unreachable (scheduled task run).
