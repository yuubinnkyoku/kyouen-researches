# 26226 battery log (0305z session, 2026-12-27)

- 03:38Z stake a68f2157 (kit + claim + k18cal START evidence in
  one commit): u62-band viable_rank 191, keys from the 2045z
  prestage (sha256 e45193b0...), serves-closure {16957, 26226,
  26881}, 2 dual-service keys (561426/16957, 820235/26881),
  registry 0 hits (86-row baseline + addendum-9 draft 29 + the
  20117 closure WINs 556600/655219), kit sed 20117 -> 26226
  (inverse roundtrip 8/8, engine pins unchanged).
- 03:38:26Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 03:38:52Z runner r0 up (maxpar 2, STOP_AT_WIN, budget 100000s,
  first keys 561426 + 820235, legal probes 82/106 PASS).
- 03:41:07Z STOP_FIRST_WIN 561426: WIN(1) @15M two-impl (gate
  pp1-pp4 node-exact 2,256,678 4/4 result=1, third A/B
  pair-identical 2,570,960 / ttHits 1,464,840 clean, legal 82).
  Runner stops new launches; 820235 (running) and 397575
  (launched the same second, in the launch race window) run to
  completion in-flight.
- 03:44Z ck1 54ff0a99: 561426 complete raws + stop marker
  (keys 1/62).
- 03:47:35Z 820235 KEY_DONE LOSS(2) @15M standard clean (gate
  7,874,508 4/4 node-exact, third A/B pair-identical 9,183,330,
  legal 106; dual-service {26226, 26881}).
- 03:49:14Z 397575 KEY_DONE LOSS(2) @15M standard clean (gate
  9,186,447 4/4 node-exact, third A/B pair-identical 10,827,299,
  legal 114). P26226_SLICE_END done=3/62 elapsed=622.
- 03:52Z ck2 014644ba: 820235 + 397575 complete raws + terminal
  runner log (keys 3/62).
- 03:51:30Z k18cal END PASS (gate 2,794,769 node-exact, third
  3,206,199 / ttOv 66,792 clean).
- Closure: merge_raw 12 gate / 6 third rows, build_verdict 3
  rows 0 mismatch (costchild-verdict-26226.csv CRLF 332 bytes
  md5 bb95a2deaf8bb62c226d851b31c79cdc), fixed audit 2 PASS + 1
  known-limit FAIL (561426 WIN rows, manually verified and
  disclosed per the 145020/436506/529355 precedent).

Terminal verdict distribution: 1 WIN(1) + 2 LOSS(2); 59 keys
unmeasured. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch.
