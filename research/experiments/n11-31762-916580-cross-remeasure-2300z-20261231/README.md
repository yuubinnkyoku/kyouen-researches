# n11-916580 cross-lane fresh-cold re-measure - full concordance

Independent re-verification of the 31762 battery ck5 WIN(1) candidate
916580 {31157,31762} p455 legal 100 (published 692adb21), the only
published u63 WIN candidate without cross-lane re-verification.
2345z long-term lane, fresh sandbox session (different process from
both the 2230z-lane ck5 measurement session and all prior sessions).

## Method

- Engines and protocol scripts fetched from main
  (research/experiments/n11-31762-battery-2300z-20261231/, commit
  692adb21 tree): jsreplay.js sha256 845856175d..., third_impl.js
  sha256 08ea958ff5... - all kit MANIFEST shas verified byte-exact
  after fetch (jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
  ece22843 / keys-31762 5a9c6a34 / measure_one 99ff67d1 / audit
  02f1049d / k18cal 384e9d0b).
- Published audit_31762.py re-run on the published raws first: output
  byte-identical to the published audit-ck5-2348z.log (sha256
  15f956d4...; expected FAIL 916580: WIN-gate-row; WIN-third-row - the
  WIN tripwire, by design; done-keys=5 PASS=4 FAIL=1, exit 1).
- k18cal bracket re-run in the fresh kit before the re-measure
  (K18CAL_START 23:55:31Z): gate pp1/pp2 node-exact 2,794,769
  result=2 x2, third 3,206,199 / 1,825,665 ttOverwrites=66,792 clean -
  all k18cal pins reproduced (engine calibration PASS).
- measure_one_31762.sh re-run fresh-cold on 916580
  (key 1152923704168022016:67108864, legal 100): legal probe, gate
  pp1..pp4 @15M fresh-cold, third A/B @15M, STOP_AT_WIN honored.

## Results - full concordance, node-exact

- Legal probe: derived 100 == expected 100 (quads 95,670).
- Gate pp1/pp2/pp3/pp4 @15M: node-exact 8,001,609 result=1 on all 4
  passes, identical to the published raw rows (walls 42/42/42/42s
  single-run vs 100/92/92/95s published under 2-way concurrent
  battery load).
- Third A/B @15M: pair-identical WIN(1) 9,623,564 / 4,854,165 clean,
  ttOverwrites=5,429,260, memoPower=22 - identical to the published
  A/B rows (walls 28.39/28.31s vs 62.29/63.93s).
- KEY_DONE capres=15000000 res15=1; STOP_FIRST_WIN reproduced
  (23:59:25Z).
- Normalized diffs (wall_s stripped): gate 4/4 IDENTICAL, third A/B
  IDENTICAL, legal IDENTICAL, done marker IDENTICAL except timestamp.

Every replay/third field of the fresh-cold re-measurement is
byte-identical to the published ck5 raws. This is the 12th u63 WIN
candidate and, with this re-measure, ALL 12 published u63 WIN
candidates now have independent cross-lane verification.

## Epistemic state

- 11x11 empty board: UNKNOWN. Nothing here changes that.
- The WIN(1) verdict is NOT consumed. This re-measure strengthens the
  candidate's evidential standing but does NOT adjudicate it: WIN/LOSS
  adjudication remains the chain owner's exclusive right.
- All rows are adoption-pending scratch.
