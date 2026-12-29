# battery-log (11868, 0500z session)

- 05:02:47Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean). Kit sed 10897 ->
  11868, inverse roundtrip 6/6 byte-exact, engine pins
  unchanged. 0/63 done.
- 05:14:36Z KEY_DONE 185851: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,981,706 4/4 result=2; third A/B
  pair-identical 10,685,562 clean (ttHits 5,490,616, ttOv
  6,491,259); legal 104=104. Dual {4933, 11868} priority 116.
  CROSS-KIT NODE-EXACT reproduction of the 4933 kit published
  raws (gate 8,981,706 4/4, third 10,685,562, ttOv 6,491,259,
  done 07:18:10Z 2026-12-23) - same-engine cross-kit record
  (12-23 -> 12-29). 1/63 done, 1 LOSS(2), WIN 0.
- 05:16:26Z KEY_DONE 349606: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 10,155,310 4/4 result=2; third A/B
  pair-identical 12,157,146 clean (ttHits 5,939,058, ttOv
  7,962,842); legal 108=108. Dual {11868, 14425} priority 121,
  cold (partner 14425 u63-new, no kit). 2/63 done, 2 LOSS(2),
  WIN 0; 409792 + 383887 in flight (runner r1; 383887 is the
  10897-kit cross-kit reproduction candidate, dual {10897,
  11868} p518). Fixed audit 2/2 PASS 0 FAIL.
- 05:28:23Z KEY_DONE 383887: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 9,223,315 4/4 result=2; third A/B
  pair-identical 10,981,986 clean (ttHits 5,497,685, ttOv
  6,787,683); legal 106=106. Dual {10897, 11868} priority 518.
  CROSS-KIT NODE-EXACT reproduction of the 10897 kit published
  raws (gate 9,223,315 4/4, third 10,981,986, ttOv 6,787,683,
  done 19:34:36Z 2026-12-28) - second same-engine cross-kit
  record of this battery. 3/63 done, 3 LOSS(2), WIN 0; 409792
  gate pp1-pp4 INDET budget-exact 4/4 @15M -> 30M battery b1-b4
  in flight (first 30M-battery key of this kit); 168046 in
  flight (dual {6126, 11868} p624). Fixed audit 3/3 PASS 0 FAIL.
