# n11-23766 battery log (1845z stake -> 0215z takeover -> closure)

- 2026-12-26 20:30Z (1845z): stake 6244c831 + evidence 9b2341fd,
  k18cal START PASS 20:30:08Z, runner r1 20:30:13Z (maxpar 2,
  STOP_AT_WIN, budget 100000s).
- 1845z r1: ck1 609e08bf (2/62) -> ck2 31af1187 (4/62) -> ck3
  41f03a5a (7/62) -> ck4 c6b42985 (9/62) -> ck5 32ed535f (12/62)
  -> ck6 a88cf082 (14/62) -> ck7 57dd7822 (18/62) -> ck8 66344ff6
  (25/62) -> ck9 8555590f (30/62) -> ck10 861ff1d0 (34/62) -> ck11
  5d00ddb7 (published 38 complete key sets; message said 39/62 - one
  local completion lost/crashed on the r1 host, 760128 had no
  published raws). All LOSS(2). r1 died with the 1845z host env
  (last log line LAUNCH 743509 22:09:15Z; in-flight 745048/743509).
- 2026-12-27 02:15Z (0215z): orphan takeover. 4h+ silence vs ~6-10
  min/ck cadence, 0 battery commits since 22:11:30Z. Bridge: kit
  13/13 sha256-exact, 192 published raw files 192/192 blob-exact.
  k18cal START PASS 02:26:09Z (3rd bracket). Fixed audit 38/38 PASS.
  stake db883c2d + evidence 63cfb20e (k18cal raws).
- 0215z runner r2 02:27:40Z: ck12 146d657a (40/62: +760128 +745048,
  both cold re-measures of r1-lost keys) -> ck13 d6c60490 (42/62:
  +743509 +742296) -> ck14 41266ce1 (44/62: +70238 +741091) -> ck15
  6e284621 (47/62: +757358 +756353 +755304) -> ck16 4198de5c (49/62:
  +754205 +640685) -> ck17 b3fa414a (51/62: +287989 +638693) -> ck18
  23c8c341 (54/62: +760000 +760023 +745523). All LOSS(2) @15M
  two-impl, gate 4/4 node-exact, third A/B pair-identical.
- ~03:15Z env reset: r2 died at 54/62 published. In-flight 644829 +
  550806 lost (resume-safe cold re-measure, 474374 precedent).
- 0215z recovery: kit re-bridge 13/13 sha256-exact, 54 done markers
  re-fetched, k18cal START PASS 03:19:08Z (4th bracket), recovery
  commit f2399644, runner r3 03:19:11Z.
- 0215z runner r3: ck19 5a27895c (56/62: +644829 +550806 cold
  re-measures) -> ck20 71e36781 (58/62: +183308 +461271) -> ck21
  b930394f (59/62: +377662; post-recovery full bridge complete,
  fixed audit 59/59 PASS) -> ck22 baa30c0a (61/62: +65415 +283790)
  -> ck23 23638a07 (62/62: +178894). P23766_SLICE_END 03:36:50Z
  done=62/62 elapsed=1059.
- Closure: k18cal END PASS 03:41:05Z, merge_raw 248 gate / 124
  third rows, build_verdict 62 rows 0 mismatch (CSV CRLF md5
  9d21fdaf2cbab1e3a7da42e9268a31ac), fixed audit 62/62 PASS 0 FAIL.
  Distribution: 62 LOSS(2), 0 WIN, 0 INDET; all resolved at the 15M
  cap two-impl. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
