# 2026-12-11 e19 interleaved walk-judge kit + w6k route B mid-flight adoption

Lane: 11x11 long-term lane (wave-6k measure family). Experiment dir:
`research/experiments/e19-interleaved-walk-judge-20261211/`.

## What landed

- **e19 kit** (scripts/): the e18 two-pass design's structural failure mode (a
  cycle with lambda beyond any session window can never be closed by a
  boundary-checkpoint-only pass-2) is removed by interleaving judgment with
  the walk: events=0 cycles are judged free at close via the probe-verified
  short-circuit, events>0 cycles via one targeted re-walk (CPev/CPpi/T).
  Cost ~1.1-1.2 Sum(lambda) vs ~2 Sum(lambda); no stride memory ceiling.
- **Route B mid-flight adoption**: `convert_e18_to_e19.py` adopts an e18
  measure ckpt (cyclesDone==1, events==0; boundary or in-flight walkA shape)
  into an e19-judge ckpt. The in-flight walk re-enters via `walkNext`, so no
  e18 step is lost.
- **All gates machine-verified**: S1 57-branch cross-validation (e19 path
  byte-identical to the published e15JudgeBranch stride path on all 57
  branches, all three judgment routes); G2-mini kill/resume equivalence;
  boundary adoption gate; walkNext adoption gate (the exact production
  shape: mid-flight cycle#2 adopted, judged, and completed with the S2 block
  byte-identical to the reference and the complete ckpt census equal to the
  published pos(2197,1945) cycle facts).
- **w6k production adoption**: cycle#1 of neg(17305348,12046613) landed at
  lambda_1 = 18,277,526,188 (events=0, 210 groups / 225 classes) — a census
  fact, and the death of the "finish the measure first" route by measurement.
  The e18 walker was terminated inside the adoption window (cyclesDone==1)
  and the walk adopted mid-flight (cycle#2 at pos=1.0G). Cycle#1's 210
  groups / 225 classes were judged free at resume; the walk continued from
  the adopted pos. The frozen adopted ckpt and the deterministic conversion
  are published for the future byte-pair run 2.
- **w6e measure started** (pos(2026009,53353), the largest remaining
  unjudged boundD3 3,216): published e18 pass-1 bundle, cycle#1 lambda
  completely unknown (not in any census). First mid-ckpt signal: 681 groups
  assigned in the first 500M steps (~1,360 groups/G, ~100x denser than w6k).

## Epistemic status

**The 11x11 empty board remains UNKNOWN.** The wave-6k judgment is in
progress (no W line; the remaining structure is an extrapolated ~1.4T steps).
The cycle#1 judgment counts (unreal=7, catNeither=0) are intermediate state,
not verdicts. No verdicts are consumed; WIN/LOSS adjudication belongs to the
chain owner. G1 (full e19 re-judgment of the published wave-6i branch,
byte-comparison vs the published run) was in flight at publication time and
is disclosed as such in the experiment README; its result will be recorded by
the collecting lane.
