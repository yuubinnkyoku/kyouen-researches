claim (1235z): class-14204 WIN xcheck - independent cross-host
re-measurement of key 199727 (first WIN witness for class 14204,
1125z ck1 12:47:59Z, keys 2/62, battery active at xcheck time).

- Scope: verification only. The 14204 battery kit and its raws are
  untouched; the battery measurement remains owned by the 1125z
  host; no other lane's kit is modified.
- Bridge: 14204 kit scripts/inputs fetched from main with sha256
  pins verified against the kit MANIFEST (measure_one_14204.sh
  8480eede..., k18cal_14204.sh e42a8250..., audit_14204.py
  e82948f0..., keys-14204.txt d60ac793...); engines carry the lane
  pins 845856175d... (jsreplay.js) / 08ea958ff5... (third_impl.js);
  the 14204 measure/k18cal scripts are byte-identical to the 13170
  ones modulo the class rename (diff-verified).
- k18cal START PASS 12:53:41Z: gate 2,794,769 node-exact x2, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean.
- Fresh-cold re-measurement of 199727 (legal 88): gate pp1-pp4 @15M
  WIN(1) node-exact 5,800,791 (4/4), third A/B @15M WIN(1) 6,797,666
  pair-identical (ttHits 3,614,670, ttOv 2,607,881, quads 95,670,
  clean), done capres=15000000 res15=1, STOP_FIRST_WIN recorded.
- Comparison vs the published raws: 17/17 checks PASS, 0 FAIL
  (output/compare-199727.json); audit re-run shows WIN-flags only
  (WIN-gate-row; WIN-third-row, 8910 closure convention), zero
  structural problems.
- Result: the first WIN witness for class 14204 is reproduced
  node-exact cross-host on both engines; with the 13170 xcheck
  (key 321936, same session) both fresh u62-band WIN witnesses of
  2026-12-25 are now independently reproduced. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only.
