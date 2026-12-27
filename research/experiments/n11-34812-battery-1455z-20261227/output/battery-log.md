# battery-log (34812, 1455z session)

- 15:22:06Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean). Kit sed 34070 ->
  34812, inverse roundtrip 6/6 byte-exact, engine pins
  unchanged. 0/62 done.
- 15:23:24Z runner r1 launched (parallel_slice_34812.sh, maxpar
  2, STOP_AT_WIN, budget 100000s, setsid detached); 902977 +
  962220 cold first (dual keys priority 1-2).
- 15:31:17Z KEY_DONE 902977: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,815,924 4/4 result=2; third A/B
  pair-identical 6,907,270 / ttHits 3,664,370 clean; legal
  108=108. Dual {30541, 34812} priority 1. CROSS-KIT NODE-EXACT
  reproduction of the 30541 kit published raws (gate 5,815,924
  4/4, third 6,907,270 / ttHits 3,664,370, done 07:51:24Z) -
  same-engine cross-kit record. 1/62 done, 1 LOSS(2), WIN 0.
- 15:38:39Z KEY_DONE 962222: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,728,110 4/4 result=2; third A/B
  pair-identical 6,764,373 / ttHits 3,566,817 clean; legal
  108=108. Dual {34812, 34849} priority 3, cold (partner
  unclaimed). 2/62 done, 2 LOSS(2), WIN 0.
- 15:46:27Z KEY_DONE 962220: LOSS(2) @15M with third
  escalation. Gate pp1-pp4 node-exact 14,549,685 4/4
  result=2 (heaviest key so far, 215-228s/pass); third A/B
  @15M INDET runlimit:cap pair-identical 15,000,001 nodes ->
  A30/B30 @30M pair-identical 17,119,685 result=2 (the
  218829/660015/185861 accepted escalation pattern); legal
  106=106. Dual {34812, 34848} priority 2, cold (partner
  unclaimed). 3/62 done, 3 LOSS(2), WIN 0.
- 15:46:34Z KEY_DONE 956917: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 5,925,020 4/4 result=2; third A/B
  pair-identical 6,923,511 / ttHits 3,790,493 clean; legal
  106=106. Dual {34138, 34812} priority 4, cold (absent from
  the 34138 kit published raws). 4/62 done, 4 LOSS(2), WIN 0;
  fixed audit 4/4 PASS 0 FAIL; all four dual-service keys
  complete, all LOSS(2); 371126 + 455201 in flight.
