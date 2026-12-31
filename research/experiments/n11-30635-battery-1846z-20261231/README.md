# n11-30635 battery kit (1750z long-term lane, 2026-12-31)

## Status

- rank 248 (u63-band viable_rank, 1450z band scan; ranks 241-246
  deferred per the 1835z queue prep 655a97c4, 30625 (247) is the
  1800z lane's own prepped candidate, 30645 (249) remains spare),
  63 keys (sha256
  6715f7af07864c462677718357eb8bf7c404ac48d24a85497929c5722a253ead,
  2,353 bytes), legal 92..115 mean 107.523810, published priority
  range 491..14833.
- prep verified this session twice (scripts/prep_30635.py, full
  PASS, byte-identical outputs before and after the 1840z env
  reset): 63 serving rows, 0 dup, 0 winchild, 0 WIN-key overlap,
  citation-closable CSV cross-check (not listed, 0 witness
  overlap), 0 kid overlap with all 12 in-flight batteries
  (12016, 14711, 12243, 12166, 14783, 15540, 16081, 17118,
  20116, 23769, 28405, 29198), 9 duals disclosed (claim.md): 3
  same-engine prior measurements (903622 LOSS(2) @15M done
  marker in the 33576 kit; 903630 LOSS(2) @15M gate node-exact
  8,414,555 in the 33779 kit; 891346 LOSS(2) @15M gate node-exact
  6,928,916 in the 29892 kit - cold re-measurement + cross-kit
  reproducibility check per the 17025 precedent), 2 input-only
  partner kits (556400/17103, 903612/33301), 4 no-kit.
- k18cal START PASS 18:46:11Z (gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / 1,825,665 / ttOv 66,792
  clean).
- runner r1 18:47Z (maxpar 2, budget 100000s, STOP_AT_WIN,
  setsid detached, first wave 556400 + 901467 cold).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
  adoption-pending scratch. WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Contents

- `claim.md` - claim-first ownership publish (queue position +
  rank context, not-citation-closable verification, in-flight
  overlap 0x12, duals disclosure with prior-measurement status,
  kit lineage, k18cal, runner, env-reset note).
- `input/k18.csv` - frozen k18 calibration input (ece228430f).
- `input/keys-30635.txt` - 63 keys.
- `scripts/` - prep_30635.py, k18cal_30635.sh,
  parallel_slice_30635.sh, measure_one_30635.sh,
  third_impl.js, jsreplay.js, build_verdict_30635.py,
  merge_raw_30635.sh, audit_30635.py (sed 29198 -> 30635
  lineage from the published 29198 kit 8943636; engine pins
  unchanged: jsreplay 845856175d / third_impl 08ea958ff5).
- `output/raw/` - k18cal START logs, runner r1 log, per-key
  gate/third/legal/done raws (publish-as-you-go).
- `log-2026-12-31-1846z-30635-battery.md` - kit log.

## Engine pins

- jsreplay 845856175d, third_impl 08ea958ff5, k18.csv
  ece228430f (same as the 23769 / 28405 / 29198 kits).
