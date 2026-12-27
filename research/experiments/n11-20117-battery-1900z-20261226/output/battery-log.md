# 20117 battery log (0305z session, 2026-12-27)

- 19:47:34Z stake 98800c67 + 19:47:42Z stake evidence f05bd1df
  (1900z sandbox lane: u62-band viable_rank 188 = 20117@62, 62
  unknown children, k18cal START PASS 19:47:12Z, fixed audit 0/0
  PASS 0 FAIL).
- The 1900z runner (setsid detached in that sandbox) died with its
  sandbox session: 0 keys measured, no per-key raws ever published.
- 03:05Z takeover bridge: kit 11/11 sha256-exact vs MANIFEST-sha256
  (8 scripts + 2 inputs + claim; engine pins 845856175d... /
  08ea958ff59c... / k18.csv ece228430fce... unchanged).
- 03:08:29Z k18cal START PASS (3rd bracket): gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665
  / ttOv 66,792 clean. Fixed audit 0/0 PASS 0 FAIL.
- 03:09Z takeover stake e4b0f9f7 + evidence 7942cd8d (k18cal 3rd
  bracket raws, 1900z bracket rows preserved); runner r0 up
  03:09:40Z (maxpar 2, STOP_AT_WIN, budget 100000s, first keys
  556600 + 655219, legal probes 94/94 PASS).
- 03:13:34Z STOP_FIRST_WIN 655219: WIN(1) @15M two-impl (gate
  pp1-pp4 node-exact 3,883,305 4/4 result=1, third A/B
  pair-identical 4,493,144 / ttHits 2,433,898 clean, legal 94).
  03:13:41Z 556600 KEY_DONE WIN(1) @15M two-impl (gate pp1-pp4
  node-exact 4,008,846 4/4 result=1, third A/B pair-identical
  4,695,724 / ttHits 2,424,407 clean, legal 94). Runner stops new
  launches; 665373 (launched the same second, in the launch race
  window) runs to completion in-flight.
- 03:15:41Z ck1 a6152bfe: 556600 + 655219 complete raws + stop
  marker (keys 2/62).
- 03:29:21Z 665373 KEY_DONE LOSS(2) @30M battery (gate pp1-pp4 @15M
  INDET budget-exact 15,000,000, b1-b4 @30M node-exact 20,099,395
  4/4 result=2, third A/B @30M pair-identical 24,284,372, legal
  104) - cross-kit node-exact reproduction of the 20111 kit's
  665373 (all fields equal except wall_s; 562112/562139 same-engine
  precedent). P20117_SLICE_END done=3/62 elapsed=1181.
- 03:33Z ck2 0732d60d: 665373 complete raws + terminal runner log
  (keys 3/62).
- 03:32:10Z k18cal END PASS (gate 2,794,769 node-exact, third
  3,206,199 / ttOv 66,792 clean).
- Closure: merge_raw 16 gate / 6 third rows, build_verdict 3 rows 0
  mismatch (costchild-verdict-20117.csv CRLF 341 bytes md5
  d6b265fea57a1517c213409e94e7fb28), fixed audit 1 PASS + 2
  known-limit FAIL (556600/655219 WIN rows, manually verified and
  disclosed per the 145020/436506/529355 precedent).

Terminal verdict distribution: 2 WIN(1) + 1 LOSS(2); 59 keys
unmeasured. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch.
