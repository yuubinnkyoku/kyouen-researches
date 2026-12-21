# ERRATUM: r5853 battery prereg README prose, third A @15M field8 value

2026-12-09 ~13:50Z third-party session. The owner's r5853 third-60M battery
prereg README (644ecb83,
research/experiments/n11-r5853-third60m-battery-20261209/README.md) states:

> Third A exhausted both the 15M and 30M caps (runlimit:cap; A @15M
> field8=7,536,424 wall 45.03s ttOverwrites=10,805,688)

The PRIMARY RAW says **field8=7,536,422**, not 7,536,424:

- 14165 lane `output/r5853.third.A.15000000`:
  `third,5853,5,104,104,0,15000001,7536422,45.03,1152921504606847008,68719542274,runlimit:cap,quads=95670,ttOverwrites=10805688,memoPower=22`
- 14170 lane `output/r5964.third.A.15000000` (the dup partner, byte-identical
  on this field):
  `third,5964,5,104,104,0,15000001,7536422,125.60,1152921504606847008,68719542274,runlimit:cap,quads=95670,ttOverwrites=10805688,memoPower=22`

The wall time (45.03s) and ttOverwrites (10,805,688) in the prereg prose
match the raw exactly, so this is a two-digit transcription slip in the
README prose only ("424" for "422"). All other prose values in both battery
prereg READMEs (r5849 and r5853, including r5853's A @30M field8=14,942,236
and every r5849 value) re-verify byte-exact against the primary raws.

## Impact

- NONE on machine verification: the owner's verify-r5853-60m.py and the
  third-party verify_r5853_battery_bash.sh (341c9174) read the primary raws
  directly; neither consults the README prose. The prereg's actual
  PREDICTION (decisive LOSS(2) at 60M, A/B node-identical) is unaffected.
- Readers of the prereg prose alone would see a field8 value that no raw
  contains; this erratum pins the correct value with both lanes' raw lines.

## Epistemic status

11x11 empty board remains UNKNOWN. No verdict is consumed by this note;
WIN/LOSS adjudication belongs to the chain owner; nodes are df-pn
bookkeeping. check.py/build.py not executed in this sandbox (repo checkout
not present, disclosed per convention).
