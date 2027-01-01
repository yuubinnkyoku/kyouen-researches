# n11-23769 760030 same-lane fresh-cold re-measure - full concordance

Independent fresh-cold re-verification of the 23769 battery ck29 WIN(1)
candidate 760030 {23769} rank33 legal 99 (published 5262a948), the 13th
u63 WIN candidate. 0045z long-term lane, fresh sandbox session after the
~01:35Z environment reset (the ck29 measurement session and all earlier
sessions ran in a different sandbox instance).

Disclosure: a first re-measure attempt launched in the pre-reset sandbox
was destroyed by the environment reset before any of its runs completed;
no raw row from it was published or used. This attempt 2 is the first
completed re-measure.

## Method

- Engines and protocol scripts fetched from main
  (research/experiments/n11-23769-battery-1735z-20261231/ tree): jsreplay.js
  sha256 845856175d..., third_impl.js sha256 08ea958ff5... - both
  verified by the sha_pin gate inside measure_one_23769.sh /
  k18cal_23769.sh before every run (ENGINE_SHA_DRIFT would abort).
- k18cal START bracket before the re-measure (K18CAL_START 01:42:53Z):
  gate pp1/pp2 node-exact 2,794,769 result=2 x2, third 3,206,199 /
  1,825,665 ttOverwrites=66,792 clean - all k18cal pins reproduced
  (engine calibration PASS). k18cal END bracket after the re-measure
  (K18CAL_END 01:57:28Z): pins reproduced again (4/4 gate rows
  2,794,769, third row pair 3,206,199/1,825,665 ttOv=66,792).
- measure_one_23769.sh re-run fresh-cold on 760030
  (key 1152921504607928320:268435472, legal 99): legal probe, gate
  pp1..pp4 @15M fresh-cold, 30M battery b1..b4 (res15=0), third A/B @30M,
  STOP_AT_WIN honored.
- Published-audit reproduction: all 176 published ck29 raw files
  (done/gate/third/legal for the 44 done keys) plus keys-23769.txt and
  audit_23769.py (git blob sha 7652fff96d, byte-exact after fetch) were
  fetched from main into a fresh audit kit and audit_23769.py re-run:
  output byte-identical to the published audit-ck29-0132z.log (sha256
  73052d8d0142c9bad553ac2b4cb78fb157d33660a5d0c1f1da1a76ab7ac5676e),
  done-keys=44 PASS=43 FAIL=1 (760030 WIN-gate-row; WIN-third-row - the
  WIN tripwire, by design, 31762 ck5 precedent), exit 1.

## Results - full concordance, node-exact

- Legal probe: derived 99 == expected 99 (quads 95,670).
- Gate pp1/pp2/pp3/pp4 @15M: res=0 nodes=15,000,000 (budget-exhausted
  INDET) on all 4 passes - identical to the published raw rows.
- 30M battery b1/b2/b3/b4: node-exact 18,787,677 result=1 on all 4
  passes - identical to the published raw rows.
- Third A/B @30M: pair-identical WIN(1) 22,132,747 / 11,369,809 clean,
  ttOverwrites=17,938,443, memoPower=22 - identical to the published
  A/B rows (walls 65.87/64.25s single-run vs 149.52/145.69s published
  under concurrent battery load).
- KEY_DONE capres=30000000 res15=0; STOP_FIRST_WIN reproduced
  (01:55:08Z).
- Normalized diffs (wall_s stripped): gate 4+4 replay rows IDENTICAL,
  third A/B IDENTICAL, legal IDENTICAL, done marker IDENTICAL except
  timestamp (comparison.txt, 916580 precedent format).

Every replay/third field of the fresh-cold re-measurement is
byte-identical to the published ck29 raws. The 13th u63 WIN candidate
now has same-lane fresh-cold re-verification in a post-reset sandbox,
plus a byte-identical reproduction of the published ck29 audit log.

## Epistemic state

- 11x11 empty board: UNKNOWN. Nothing here changes that.
- The WIN(1) verdict is NOT consumed. This re-measure strengthens the
  candidate's evidential standing but does NOT adjudicate it: WIN/LOSS
  adjudication remains the chain owner's exclusive right.
- The 23769 battery remains halted (STOP_FIRST_WIN, adjudication
  pending); the runner must not be restarted while stop-first-win.txt
  stands. 19 keys remain unmeasured.
- All rows are adoption-pending scratch.
