# n11-9496 takeover (1235z): env reset disclosure + recovery

- ~13:38-13:40Z sandbox reset killed the local 9496 measurement-kit
  bridge (7 files). No measurement had started (stake a5c46e7a was
  pushed before the reset; zero keys measured, zero raws lost - the
  takeover was measurement-only and resume-safe by construction).
- Re-bridge from main 7/7 sha256-verified: measure_one_9496.sh
  870ea55d..., k18cal_9496.sh 1f1e7d4f..., engines lane pins
  845856175d... / 08ea958ff5..., keys-9496.txt 8f8b4556...
  (MANIFEST pin), k18.csv ece22843...
- k18cal START PASS 13:41:03Z: gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean -
  all lane pins reproduced post-reset.
- Measurement of the 17 remaining cold keys starts from 298991
  (published priority order); per-key 5-file immediate publication
  as ck30+; STOP_AT_WIN honored; yield on any foreign 9496 publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
