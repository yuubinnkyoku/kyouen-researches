# n11-23769 battery kit (1700z long-term lane, 2026-12-31)

## Status

- rank 236 (u63-band viable_rank, 1450z band scan), 63 keys
  (sha256 5edd95f41df2adbb2b0a9bbfbbd82f450a7e83e15518f499955bc7689cf3569d,
  byte-exact from the 1717z queue prep 3ebb2134 staging), legal
  84..115 mean 106.285714, published priority range 149..14704.
- prep re-verified this session (scripts/prep_23769.py, full
  PASS): 63 serving rows, 0 dup, 0 winchild, 0 WIN-key overlap,
  citation-closable CSV cross-check (not listed, 0 witness
  overlap), 0 kid overlap with all 9 in-flight batteries
  (12016, 14711, 12243, 12166, 14783, 15540, 16081, 17118,
  20116), 9 duals disclosed (claim.md): 5 fresh-cold, 4
  same-engine prior LOSS(2) measurements in completed partner
  kits (22886/22150/23763/23766 - cold re-measurement +
  cross-kit reproducibility check per the 17025 precedent).
- k18cal START PASS 17:20:51Z (gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / 1,825,665 / ttOv 66,792
  clean).
- runner r1 ~17:20:54Z (maxpar 2, budget 100000s, STOP_AT_WIN,
  first wave 549337 + 753381 cold).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
  adoption-pending scratch. WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Contents

- `claim.md` - claim-first ownership publish (queue position,
  not-citation-closable verification, in-flight overlap 0x9,
  duals disclosure with prior-measurement status, kit lineage,
  k18cal, runner).
- `input/k18.csv` - frozen k18 calibration input (ece228430f).
- `input/keys-23769.txt` - 63 keys.
- `scripts/` - prep_23769.py, k18cal_23769.sh,
  parallel_slice_23769.sh, measure_one_23769.sh,
  third_impl.js, jsreplay.js, build_verdict_23769.py,
  merge_raw_23769.sh, audit_23769.py (sed 20116 -> 23769
  lineage, engine pins unchanged: jsreplay 845856175d /
  third_impl 08ea958ff5).
- `output/raw/` - k18cal START logs, runner r1 log, per-key
  gate/third/legal/done raws (publish-as-you-go).
- `log-2026-12-31-1735z-23769-battery.md` - kit log.

## Engine pins

- jsreplay 845856175d, third_impl 08ea958ff5, k18.csv
  ece228430f (same as the 20116 kit d5f97cd0 and the 17118 kit
  5faa9d94).
