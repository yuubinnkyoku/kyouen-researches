# n11 class-23426 battery (0115z, 2026-12-19): COMPLETE — WIN child 753379 at
# the SECOND key, two-impl confirmed; class 23426 excluded_now under
# measurement adoption (projection, adoption-pending)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. "23426 excluded_now" is a measurement-
  adoption projection, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 23426 (viable_rank
13 under ifadopted_r6/r6w, unknown_now 56, groups_served 4) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue after the
WIN-excluded 5343/13342/15601/5473/16957/11566/11602 (11566 at the FIRST key
2315z; 11602 at the 13th key 2330z), 8816 (r6w-excluded), and the in-flight
3392 (2050z+2335z) / 6547 (1915z+2230z) / 25487+26776 (2010z) / 9211
(2130z+0050z) / 17061 (0015z). Claim pushed before the battery
(`research/claims/2026-12-19-0115z-23426-battery-claim.md`, commit 329f901a).

Targets: the 56 class-23426 rows of the published r6 worklist
(`n11-next-bracket-r6-worklist-1700z-20261218`, next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38).
All 56 keys are serves_count 1 (no dual-service keys); machine cross-checked
at staging against the published key files of every in-flight battery
(3392/6547/9211/25487/26776/17061): key-level overlap 0, kid-level overlap 0.
Worklist priorities 15..1068, mean legal 90.7 (min 77, max 101).

## Result: 1 LOSS key then a WIN child at the 2nd key (01:15-01:21Z)

- k18cal START bracket: both pins byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792).
- Key 1 (priority 15): 753385 `1152921504606847488:268501008` legal 101 —
  **LOSS(2) two-impl** (gate 4/4 fresh-cold node-exact @4,573,933 @15M;
  third A/B pair-identical @5,277,595, ttOverwrites=1,156,102, clean).
- Key 2 (priority 16): 753379 `1152921504606848000:268501008` legal 84 —
  **WIN(1) two-impl confirmed.** Legal probe matched the worklist legal
  (fail-closed). Gate 4/4 fresh-cold passes @15M node-exact, all result 1
  @6,335,836 nodes. Third A/B pair @15M node-identical, both result 1
  @7,346,446 expansions (ttOverwrites=3,153,317 both, clean).
- Stop-at-first-WIN halt as claimed (STOP_AT_WIN=1 only). The remaining 54
  keys are 23426-exclusive (serves_count 1): no stranded value.
- k18cal END bracket run manually after the halt (2315z/2330z lesson: the
  stop-at-first-WIN exit bypasses the driver's END block): both pins
  byte-exact again. 6 gate runs + 3 third runs total, all pin-exact
  (2 k18cal gate pairs + 2 key gate quads; 3 k18cal thirds... i.e. every
  k18cal line reproduces the pin values exactly).
- Structural observation (no guarantee): the WIN child and the LOSS key
  share hi=268501008 (lo differs: ...7488 LOSS vs ...8000 WIN). The
  lane-wide "WIN children share the class lo" pattern (13342/15601/11602
  observations) does NOT extend to this pair; 23426's worklist keys span
  many lo values, so the observation remains class-lo-cohort-specific.

## Projection (adoption-pending)

Class 23426: **excluded_now under measurement adoption** (1 WIN cost child,
two-impl). Not a class-level closure; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only. **11x11 empty board UNKNOWN.**
r6 fail-closed queue after this session: WIN-excluded
5343/13342/15601/5473/16957/11566/11602/23426 + 8816 (r6w); in-flight 3392
(2050z+2335z) / 6547 (1915z+2230z) / 25487+26776 (2010z) / 9211 (2130z+0050z)
/ 17061 (0015z); next unclaimed = 29046@56 (viable_rank 14).

## Driver note (0015z protocol mechanized)

measure_23426.sh carries the 0015z third-INDET-at-cap escalation inline
(third A/B pair re-run at 30M as A30/B30 rows when the third hits
runlimit:cap at the gate's resolving cap); it did not trigger on either
measured key (both third pairs resolved clean at 15M).

## Reproduction

- Engines: jsreplay.js sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (both staged from the published 0015z 17061 kit, c4269903c6, sha-verified
  byte-exact before any measurement).
- `bash scripts/measure_23426.sh [budget_seconds]` is resume-safe (per-key
  done markers; per-pass grep skip; append-only raw). Re-running it after
  the halt skips everything (done markers + stop marker present).
- `python3 scripts/build_verdict_23426.py` rebuilds
  output/costchild-verdict-23426.csv from raw; deterministic (2 reruns
  byte-identical).
- Verdict CSV (gate/third nodes): 753379 WIN 6,335,836 / 7,346,446;
  753385 LOSS 4,573,933 / 5,277,595. rows=2, gate==third verdict
  mismatches or pair mismatches: 0.
