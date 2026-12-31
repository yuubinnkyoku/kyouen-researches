# n11-20116 battery kit (1700z long-term lane, 2026-12-31)

## Status

- rank 234 (u63-band viable_rank, 1450z band scan), 63 keys
  (sha256 9dcaf5b1fa61ea800b0fdd1d4b8c5e1b95cb3a2c1b68101900c52b5bf82b855c,
  2,196 bytes, byte-exact from the 1717z queue prep d4e1b542
  staging), legal 95..115 mean 106.523810, published priority
  range 143..14702.
- prep re-verified this session (scripts/prep_20116.py, full
  PASS): 63 serving rows, 0 dup s5_index, 0 dup key, 0 winchild,
  0 WIN-key overlap (1515z 132-key sweep and post-1515z WIN keys
  304116/496101/383911/885619/562666/292020), 0 kid overlap with
  all 8 in-flight batteries (12016, 14711, 12243, 12166, 14783,
  15540, 16081, 17118), 9 duals disclosed (claim.md).
- k18cal START PASS 16:58:16Z (gate pp1/pp2 node-exact 2,794,769
  result=2, third 3,206,199 / 1,825,665 / ttOv 66,792 clean).
- runner r1 16:58:19Z (maxpar 2, budget 100000s, STOP_AT_WIN,
  first wave 556613 + 655221 cold, legal probe 96==96 both PASS).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
  adoption-pending scratch. WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Contents

- `claim.md` - claim-first ownership publish (queue position,
  not-citation-closable verification, in-flight overlap 0x8,
  duals disclosure, kit lineage, k18cal, runner).
- `input/k18.csv` - frozen k18 calibration input (ece228430f).
- `input/keys-20116.txt` - 63 keys.
- `scripts/` - prep_20116.py, k18cal_20116.py,
  parallel_slice_20116.sh, measure_one_20116.py,
  third_impl_20116.py, jsreplay_20116.py, build_verdict_20116.py,
  merge_raw_20116.py, audit_20116.py (sed 17118 -> 20116 lineage,
  engine pins unchanged: jsreplay 845856175d / third_impl
  08ea958ff5).
- `output/raw/` - k18cal START logs, runner r1 log, per-key
  gate/third/legal/done raws (publish-as-you-go).
- `log-2026-12-31-1700z-20116-battery.md` - kit log.

## Engine pins

- jsreplay 845856175d, third_impl 08ea958ff5, k18.csv ece228430f
  (same as the 17118 kit, 5faa9d94).
