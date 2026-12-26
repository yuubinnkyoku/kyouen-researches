# 20111 battery log (1845z session, 2026-12-26)

- 19:39:20Z stake 0bb07feb (u62-band viable_rank 187, 53rd
  consecutive keys extraction, sha256 981d12d6..., serves-closure
  8 classes, 7 dual-service keys, registry 0 hits, no partner
  kits).
- 19:39:45Z evidence 6fae4f26: k18cal START PASS 19:38:07Z (gate
  2,794,769 node-exact, third 3,206,199/ttOv 66,792 clean),
  runner r1 up 19:39:23Z (maxpar 2, STOP_AT_WIN, first keys
  665373+556378).
- ~19:45Z sandbox env reset killed runner r1: 0 done keys, 665373
  and 556378 in gate/third phases only, no per-key raws
  published, no measurement lost.
- 19:52:29Z k18cal START PASS (second START) after full kit
  re-bridge: 16/16 files git blob sha1 verified on the bridged
  copies, engine sha256 pins byte-exact.
- 19:52:34Z runner r2 up (maxpar 2, STOP_AT_WIN, keys
  665373+556378 first, legal probes 104/98 PASS).
- 19:54:09Z env-reset re-bridge evidence 1af8144e.
- 19:58:33Z STOP_FIRST_WIN 556378: WIN(1) @15M two-impl (gate
  pp1-pp4 node-exact 5,612,674 4/4 result=1, third A/B
  pair-identical 6,569,309 clean, legal 98). Runner stops new
  launches; 665373 (already running) and 566234 (launched at the
  same second, in the launch race window) run to completion.
- 19:59:08Z ck1 0fdafa9e: 556378 complete raws (keys 1/62).
- 20:11:22Z 566234 KEY_DONE LOSS(2) @15M standard clean (gate
  11,453,227 4/4, third 13,665,041 pair-identical, legal 102).
- 20:13:15Z ck2 5f779d8e: 566234 complete raws (keys 2/62).
- 20:18:40Z 665373 KEY_DONE LOSS(2) @30M battery (gate @15M INDET
  budget-exhausted, b1-b4 @30M node-exact 20,099,395 4/4, third
  A/B @30M pair-identical 24,284,372, legal 104).
  P20111_SLICE_END done=3/62 elapsed=1566.
- ck3 765590ca: 665373 complete raws + terminal runner log
  (keys 3/62).
- 20:23:58Z k18cal END PASS (gate 2,794,769 node-exact, third
  3,206,199/ttOv 66,792 clean).
- Closure: merge_raw 16 gate / 6 third rows, build_verdict 3 rows
  0 mismatch (costchild-verdict-20111.csv CRLF 342 bytes md5
  88a5046ca7063ad9e5c5a78de8a112f3), fixed audit 2 PASS + 1
  known-limit FAIL (556378 WIN rows, disclosed per the
  145020/436506/529355 precedent).

Terminal verdict distribution: 1 WIN(1) + 2 LOSS(2); 59 keys
unmeasured. 11x11 empty board UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch.
