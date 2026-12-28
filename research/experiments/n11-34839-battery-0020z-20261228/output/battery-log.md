# battery-log (34839, 0020z session)

- 00:25:44Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean). Kit sed 34848 ->
  34839, inverse roundtrip 6/6 byte-exact, engine pins
  unchanged. 0/62 done.
- 00:29:31Z 962146 KEY_DONE **WIN(1) @15M two-impl** (gate
  pp1-pp4 node-exact 2,476,597 4/4 result=1; third A/B
  pair-identical 2,871,729 / ttHits 1,558,777 / ttOv 23,079
  clean result=1 - gate/third verdict concordant two-impl
  WIN; legal 78=78 PASS). **STOP_FIRST_WIN 00:29:31Z**.
  Dual {34796, 34839} keyset priority 85 - **new WIN
  witness for 34796 (adoption-pending)**. Runner launch-race:
  956654 launched in the same second as the marker write
  (566234/536522 precedent), completed in-flight. 1/62 done,
  1 WIN(1), LOSS 0.
- 00:34:32Z 961471 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,865,763 4/4 result=2; third A/B
  pair-identical 6,877,280 clean result=2 - gate/third
  verdict concordant; legal 94=94 PASS). Dual {34700, 34839}
  priority 84 - LOSS witness for 34700. 2/62 done, 1 WIN(1) +
  1 LOSS(2).
- 00:36:32Z 956654 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,838,299 4/4 result=2; third A/B
  pair-identical 8,130,676 clean result=2 - gate/third
  verdict concordant; legal 96=96 PASS). Dual {34106, 34839}
  priority 89 - LOSS witness for 34106. 3/62 done, 1 WIN(1) +
  2 LOSS(2); P34839_SLICE_END 00:36:32Z done=3/62 elapsed=579.
- **CLOSURE (STOP_AT_WIN terminal 3/62)**: 1 WIN(1) + 2
  LOSS(2), 59 keys unmeasured - terminal partial sweep, NOT
  full-LOSS. merge_raw 12 gate / 6 third rows; build_verdict
  3 rows, 0 gate==third mismatches, 0 pair mismatches (CSV
  CRLF 353B); fixed audit 2 PASS + 1 known-limit FAIL (962146
  WIN row - manual verification: gate 4/4 node-exact
  result=1, third A/B pair-identical result=1, two-impl
  concordant WIN); k18cal END PASS 00:39:20Z (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOv 66,792 clean; one duplicate-END invocation appended an
  extra identical bracket - removed, canonical START+END
  2-bracket state restored and disclosed). 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.
