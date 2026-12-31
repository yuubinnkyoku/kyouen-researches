# n11-903423 cross-lane fresh-cold re-measure - full concordance

Independent re-verification of the 33673 battery ck1 WIN(1) candidate
903423 {30599,33673} p95 legal 92 (published 4632f69c), the only
published u63 WIN candidate that had no cross-lane re-verification.
2230z long-term lane, fresh sandbox session (different process from
both the 2230z ck1 measurement and all prior sessions).

## Method

- Engines and protocol scripts fetched from main
  (research/experiments/n11-33673-battery-2230z-20261231/, commit
  8891e705 tree): jsreplay.js sha256 845856175d..., third_impl.js
  sha256 08ea958ff5... - both pins verified byte-exact after fetch.
- measure_one_33673.sh re-run fresh-cold on 903423
  (key 1152921504606851200:1056768, legal 92): legal probe, gate
  pp1..pp4 @15M fresh-cold, third A/B @15M, STOP_AT_WIN honored.
- Published audit_33673.py re-run on the published raws first: output
  byte-identical to the published audit-ck1-2245z.log (expected FAIL
  903423: WIN-gate-row; WIN-third-row - the WIN tripwire, by design).

## Results - full concordance, node-exact

- Legal probe: derived 92 == expected 92 (quads 95,670).
- Gate pp1/pp2/pp3/pp4 @15M: node-exact 4,647,605 result=1 on all 4
  passes, identical to the published raw rows (walls 83/68/73/77s under
  3-way concurrent engine load vs 55/55/52/53s published).
- Third A/B @15M: pair-identical WIN(1) 5,405,195 / 2,901,480 clean,
  ttOverwrites=1,282,925, memoPower=22 - identical to the published
  A/B rows (walls 57.02/64.71s vs 38.41/38.11s).
- KEY_DONE capres=15000000 res15=1; STOP_FIRST_WIN reproduced
  (23:10:10Z).
- Normalized diffs (wall_s stripped): gate 4/4 IDENTICAL, third A/B
  IDENTICAL, legal IDENTICAL, done marker IDENTICAL except timestamp.

Every replay/third field of the fresh-cold re-measurement is
byte-identical to the published ck1 raws. This is the 11th u63 WIN
candidate and, with this re-measure, ALL 11 published u63 WIN
candidates now have independent cross-lane verification.

## Epistemic state

- 11x11 empty board: UNKNOWN. Nothing here changes that.
- The WIN(1) verdict is NOT consumed. This re-measure strengthens the
  candidate's evidential standing but does NOT adjudicate it: WIN/LOSS
  adjudication remains the chain owner's exclusive right.
- All rows are adoption-pending scratch.
