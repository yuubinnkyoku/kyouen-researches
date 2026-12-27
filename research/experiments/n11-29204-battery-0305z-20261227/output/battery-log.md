# 29204 battery log (0305z session, 2026-12-27)

- 04:22Z stake 6438ba10 (kit + claim + k18cal START evidence in
  one commit): u62-band viable_rank 196 (ranks 193/195 skipped
  as citation-closable: 26779 via 816226, 29201 via 547154, left
  for chain-owner citation adjudication per the 2045z
  consume-the-registry recommendation), keys from the 2045z
  prestage (sha256 cac2664d...), serves-closure {15151 17061
  27514 28120 28604 29004 29201 29204}, 7 dual-service keys
  (495269/17061, 881502/29201, 840513/27514, 858816/28120,
  870744/28604, 878542/29004, 510082/15151), registry 0 hits,
  kit sed 26881 -> 29204 (inverse roundtrip 8/8, engine pins
  unchanged).
- 04:22:15Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 / ttOv
  66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 04:22:19Z runner r0 up (maxpar 2, STOP_AT_WIN, budget 100000s,
  first keys 495269 + 881502, legal probes 94/104 PASS).
- 04:33:16Z STOP_FIRST_WIN 495269: WIN(1) @15M two-impl (gate
  pp1-pp4 node-exact 9,425,372 4/4 result=1, third A/B
  pair-identical 11,225,420 / ttHits 5,803,855 / ttOv
  7,031,116 clean, legal 94=94; dual-service {17061, 29204}).
  The battery's first WIN child, measured cold on the 1st key;
  a fresh WIN witness for 17061. ck1 164ce37e (keys 1/62).
  840513 launched in the same second (launch-race window);
  881502 continued in flight.
- 04:38:05Z 840513 KEY_DONE LOSS(2) @15M standard clean (gate
  4,384,167 4/4 node-exact result=2, third A/B pair-identical
  5,109,685 / ttHits 2,772,694 clean, legal 98=98; dual-service
  {27514, 29204}).
- 04:39:11Z 881502 KEY_DONE LOSS(2) @15M with third INDET-at-15M
  escalation (gate 12,431,092 4/4 node-exact result=2, third A/B
  runlimit:cap 15,000,001 -> A30/B30 @30M pair-identical
  15,221,126 / ttHits 7,633,998 clean result=2 == gate, legal
  104=104; dual-service {29201, 29204}; the 218829/660015/185861
  escalation pattern). P29204_SLICE_END done=3/62 elapsed=1012.
  ck2 4eea1a69.
- 04:41:25Z k18cal END PASS (gate 2,794,769 node-exact, third
  3,206,199 / ttOv 66,792 clean).
- Closure: merge_raw 12 gate / 8 third rows, build_verdict 3
  rows 0 mismatch (costchild-verdict-29204.csv CRLF 366 bytes
  md5 c25538d0a939c1ac864b6177501c263b; 881502 recorded as
  third-INDET-at-gate-cap-escalated-30M, third_cap=30000000),
  fixed audit 2 PASS + 1 known-limit FAIL (495269 WIN rows,
  manually verified and disclosed per the 145020/436506/529355
  precedent).

Terminal verdict distribution: 1 WIN(1) + 2 LOSS(2); 59 keys
unmeasured. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch.
