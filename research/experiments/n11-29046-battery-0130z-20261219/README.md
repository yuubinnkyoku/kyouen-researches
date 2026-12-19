# n11 class-29046 battery (0130z, 2026-12-19): COMPLETE — WIN child 668293 at
# the 4th key, two-impl confirmed; class 29046 excluded_now under
# measurement adoption (projection, adoption-pending)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. "29046 excluded_now" is a measurement-
  adoption projection, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 29046 (viable_rank
14 under ifadopted_r6/r6w, unknown_now 56, groups_served 4) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue after the
WIN-excluded 5343/13342/15601/5473/16957/11566/11602/23426 and 8816
(r6w-excluded), with the in-flight 3392 (2050z+2335z) / 6547 (1915z+2230z) /
9211 (2130z+0050z) / 25487+26776 (2010z) / 17061 (0015z). Claim pushed
before the battery
(`research/claims/2026-12-19-0130z-29046-battery-claim.md`, commit d7f337d4).

Targets: the 56 class-29046 rows of the published r6 worklist
(`n11-next-bracket-r6-worklist-1700z-20261218`,
next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38).
All 56 keys are serves_count 1 (no dual-service keys); machine cross-checked
at staging against the published key files of every in-flight battery
(3392/6547/9211/25487/26776/17061) and the 0115z 23426 keys: key-level
overlap 0, kid-level overlap 0. Worklist priorities 248..1195, mean legal
92.5 (min 76, max 101).

## Result: 3 LOSS keys then a WIN child at the 4th key (01:31-01:39Z)

- k18cal START bracket: both pins byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792).
- Key 1 (priority 248): 396005 `1152921573326323776:5` legal 99 —
  **LOSS(2) two-impl** (gate 4/4 fresh-cold node-exact @3,337,169 @15M;
  third A/B pair-identical @3,779,527, ttOverwrites=213,831, clean).
- Key 2 (priority 249): 477672 `1152921573326323776:6` legal 99 —
  **LOSS(2) two-impl** (gate @3,598,713; third @4,122,220,
  ttOverwrites=365,940, clean).
- Key 3 (priority 250): 561738 `1152921573326323776:260` legal 88 —
  **LOSS(2) two-impl** (gate @2,830,165; third @3,224,249,
  ttOverwrites=76,198, clean).
- Key 4 (priority 251): 668293 `1152921573326323776:516` legal 83 —
  **WIN(1) two-impl confirmed.** Legal probe matched the worklist legal
  (fail-closed). Gate 4/4 fresh-cold passes @15M node-exact, all result 1
  @9,558,991 nodes. Third A/B pair @15M node-identical, both result 1
  @11,149,639 nodes / 6,236,086 expansions (ttOverwrites=6,955,335 both,
  clean).
- Stop-at-first-WIN halt as claimed (STOP_AT_WIN=1 only). The remaining
  52 keys are 29046-exclusive (serves_count 1): no stranded value.
- k18cal END bracket run manually after the halt (2315z/2330z/0115z
  lesson: the stop-at-first-WIN exit bypasses the driver's END block):
  both pins byte-exact again. 10 gate runs + 5 third runs total, all
  pin-exact (2 k18cal gate pairs + 4 key gate quads; 2 k18cal thirds + 4
  key third pairs + 4 legal probes).
- Structural observation (no guarantee): the 4 measured keys (3 LOSS + 1
  WIN) all share lo=1152921573326323776 — the top-priority cohort of the
  worklist rows (7 of the 56 keys share this lo; the 56 keys span 41
  distinct lo values). The WIN child shares the cohort lo here, unlike
  the 0115z 23426 pair (WIN/LOSS siblings sharing hi, differing lo);
  both observations are cohort-specific, no lane-wide lift.

## Projection (adoption-pending)

Class 29046: **excluded_now under measurement adoption** (1 WIN cost
child, two-impl). Not a class-level closure; verdicts NOT consumed;
WIN/LOSS adjudication chain-owner only. **11x11 empty board UNKNOWN.**

r6 fail-closed queue after this session: WIN-excluded
5343/13342/15601/5473/16957/11566/11602/23426/29046 + 8816 (r6w);
in-flight 3392 (23/55) / 6547 (49/55) / 9211 (12/56) / 25487+26776 /
17061 (5/56); next unclaimed = the next viable_rank item below 29046.

## Driver note (0015z protocol note mechanized)

measure_29046.sh carries the 0015z third-INDET-at-cap escalation inline
(third A/B pair re-run at 30M as A30/B30 rows when the third hits
runlimit:cap at the gate's resolving cap); it did not trigger on any of
the 4 measured keys (all third pairs resolved clean at 15M).

## Reproduction

- Engines: jsreplay.js sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (both staged from the published 0115z 23426 kit, 4d847bca, itself from
  the 0015z 17061 kit c4269903c6, sha-verified byte-exact before any
  measurement).
- `bash scripts/measure_29046.sh [budget_seconds]` is resume-safe (per-key
  done markers; per-pass grep skip; append-only raw). Re-running it after
  the halt skips everything (done markers + stop marker present).
- `python3 scripts/build_verdict_29046.py` rebuilds
  output/costchild-verdict-29046.csv from raw; deterministic (2 re-runs
  byte-identical).
- Verdict CSV (gate/third nodes): 396005 LOSS 3,337,169 / 3,779,527;
  477672 LOSS 3,598,713 / 4,122,220; 561738 LOSS 2,830,165 / 3,224,249;
  668293 WIN 9,558,991 / 11,149,639. rows=4, gate==third verdict
  mismatches or pair mismatches: 0.
