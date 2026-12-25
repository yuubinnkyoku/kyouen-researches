claim (1235z): class-13170 WIN xcheck - independent cross-host
re-measurement of key 321936 (first WIN witness for class 13170,
1125z closure STOP_AT_WIN terminal 7/62).

- Scope: verification only. The 13170 battery kit, closure docs and
  published raws are untouched; no battery measurement is claimed by
  this host; no other lane's kit is modified.
- Bridge: 13170 kit files fetched from main with git blob sha1
  verified on every file; engine sha256 pins
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
  (jsreplay.js) / 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (third_impl.js) verified; keys-13170.txt sha256 pin verified.
- k18cal START PASS 12:43:47Z: gate 2,794,769 node-exact x2, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean.
- Fresh-cold re-measurement of 321936 (legal 86): gate pp1-pp4 @15M
  WIN(1) node-exact 8,108,252 (4/4), third A/B @15M WIN(1) 9,633,110
  pair-identical (ttHits 5,103,978, ttOv 5,438,808, quads 95,670,
  clean), done capres=15000000 res15=1, STOP_FIRST_WIN recorded.
- Comparison vs the published raws: 17/17 checks PASS, 0 FAIL
  (output/compare-321936.json); audit re-run shows WIN-flags only
  (WIN-gate-row; WIN-third-row, 8910 closure convention), zero
  structural problems.
- Result: the first WIN witness for class 13170 is reproduced
  node-exact cross-host on both engines. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is chain-owner-only.
