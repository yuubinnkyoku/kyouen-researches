# 26881 battery log (0305z session, 2026-12-27)

- 03:55Z stake ed22bcf0 (kit + claim + k18cal START evidence in
  one commit): u62-band viable_rank 192, keys from the 2045z
  prestage (sha256 14520eb0...), serves-closure {16957, 26226,
  26881}, 2 dual-service keys (556254/16957, 820235/26226),
  registry 0 hits (86-row baseline + addendum-9 draft 29 WINs +
  new WINs 556600/655219/561426/507434), kit sed 20117 -> 26881
  (inverse roundtrip 8/8, engine pins unchanged).
- 03:56:05Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 / ttOv
  66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 03:56:08Z runner r0 up (maxpar 2, STOP_AT_WIN, budget 100000s,
  first keys 556254 + 820235, legal probes 88/106 PASS).
- 03:59:50Z r0 STOP_FIRST_WIN 556254: WIN(1) @15M two-impl (gate
  pp1-pp4 node-exact 3,696,197 4/4 result=1, third A/B
  pair-identical 4,294,757 / ttHits 2,321,156 / ttOv 445,263
  clean, legal 88). 832203 launched in the same second
  (launch-race window). RAWs NOT YET PUBLISHED.
- ~04:02Z env reset killed runner r0 and wiped the local kit;
  the 556254 r0 raws were lost pre-publication (observed values
  recorded in the recovery evidence commit 6f1acd36). 820235
  (gate pp3/4) and 832203 (gate pp1/2) also died in flight.
- 04:05Z recovery: kit re-bridged from main 16/16 sha256-exact
  vs MANIFEST-sha256; k18cal recovery START PASS 04:05:13Z
  (pins identical); runner r1 up 04:05:15Z; recovery evidence
  published 6f1acd36.
- 04:09:05Z r1 STOP_FIRST_WIN 556254: WIN(1) @15M two-impl,
  NODE-EXACT COLD REPRODUCTION of the lost r0 observation (gate
  3,696,197 4/4 result=1; third A/B pair-identical 4,294,757 /
  ttHits 2,321,156 / ttOv 445,263 - every counter identical).
  Same-host determinism witness across an env reset. ck1
  d3cf9b0a (keys 1/62). 832203 launched in the race window
  again; 820235 continued in flight.
- 04:13:58Z 820235 KEY_DONE LOSS(2) @15M standard clean (gate
  7,874,508 4/4 node-exact result=2, third A/B pair-identical
  9,183,330 / ttHits 4,745,197 clean, legal 106=106) -
  CROSS-KIT NODE-EXACT REPRODUCTION of the 26226 battery
  measurement (ck2 014644ba: identical gate nodes, identical
  third nodes/ttHits; dual-service {26226, 26881}).
- 04:16:37Z 832203 KEY_DONE LOSS(2) @15M standard clean (gate
  10,022,516 4/4 node-exact result=2, third A/B pair-identical
  11,917,041 / ttHits 6,021,007 clean, legal 108=108;
  launch-race window in-flight completion).
  P26881_SLICE_END done=3/62 elapsed=682. ck2 82946401.
- 04:18:17Z k18cal END PASS (gate 2,794,769 node-exact, third
  3,206,199 / ttOv 66,792 clean).
- Closure: merge_raw 12 gate / 6 third rows, build_verdict 3
  rows 0 mismatch (costchild-verdict-26881.csv CRLF 339 bytes
  md5 4b12d538cbf417cbbe762e1e08fe3140), fixed audit 2 PASS + 1
  known-limit FAIL (556254 WIN rows, manually verified and
  disclosed per the 145020/436506/529355 precedent).

Terminal verdict distribution: 1 WIN(1) + 2 LOSS(2); 59 keys
unmeasured. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch.
