# n11-28405 battery kit (1745z long-term lane, 2026-12-31)

## Status

- rank 238 (u63-band viable_rank, 1450z band scan), 63 keys
  (sha256 0b9ac7ec796c4ded70e94906df555081978be8f7cfc67827c5c8b00e77a57609,
  byte-exact from the 1717z queue prep 3ebb2134 staging), legal
  84..115 mean 106.428571, published priority range 92..15938.
- prep re-verified this session (scripts/prep_28405.py, full
  PASS): 63 serving rows, 0 dup, 0 winchild, 0 WIN-key overlap
  (incl. pending WIN candidates), citation-closable CSV
  cross-check (not listed, 0 witness overlap), 0 kid overlap with
  all 10 in-flight batteries (12016, 14711, 12243, 12166, 14783,
  15540, 16081, 17118, 20116, 23769), 9 duals disclosed
  (claim.md): 8 fresh-cold + 1 same-engine prior LOSS(2)
  (854577 in the completed 28003 kit, engine pins
  MANIFEST-verified identical - cold re-measurement + cross-kit
  reproducibility check per the 17025 precedent).
- k18cal START PASS 18:03:26Z (gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / 1,825,665 / ttOv 66,792
  clean).
- runner r1 (maxpar 2, budget 100000s, STOP_AT_WIN, first wave
  561681 + 854577 cold).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
  adoption-pending scratch. WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Contents

- `claim.md` - claim-first ownership publish (queue position,
  not-citation-closable verification, in-flight overlap 0x10,
  duals disclosure with prior-measurement status, kit lineage,
  k18cal, runner).
- `input/k18.csv` - frozen k18 calibration input (ece228430f).
- `input/keys-28405.txt` - 63 keys.
- `scripts/` - prep_28405.py, k18cal_28405.sh,
  parallel_slice_28405.sh, measure_one_28405.sh, third_impl.js,
  jsreplay.js, build_verdict_28405.py, merge_raw_28405.sh,
  audit_28405.py (sed 23769 -> 28405 lineage, engine pins
  unchanged: jsreplay 845856175d / third_impl 08ea958ff5).
- `output/raw/` - k18cal START logs, runner r1 log, per-key
  gate/third/legal/done raws (publish-as-you-go).
- `log-2026-12-31-1810z-28405-battery.md` - kit log.

## Engine pins

- jsreplay 845856175d, third_impl 08ea958ff5, k18.csv ece228430f
  (same as the 23769 kit 42491063, the 20116 kit d5f97cd0 and the
  17118 kit 5faa9d94).
