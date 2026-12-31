# n11-29198 battery kit (1800z long-term lane, 2026-12-31)

## Status

- rank 240 (u63-band viable_rank, 1450z band scan; rank 239 =
  29226 deferred by this lane - its keyset shares dual kid
  866206 {28405, 29226} p158 with the in-flight 28405 battery,
  see claim.md), 63 keys (sha256
  ce95e6499bd236c80146e55a4d59fb5674dd8a0a9944b93ed9eca5c208b96ace,
  byte-exact from the 1717z queue prep 3ebb2134 staging),
  legal 86..115 mean 107.015873, published priority range
  772..14973.
- prep re-verified this session (scripts/prep_29198.py, full
  PASS): 63 serving rows, 0 dup, 0 winchild, 0 WIN-key overlap,
  citation-closable CSV cross-check (not listed, 0 witness
  overlap), 0 kid overlap with all 11 in-flight batteries
  (12016, 14711, 12243, 12166, 14783, 15540, 16081, 17118,
  20116, 23769, 28405), 9 duals disclosed (claim.md): 2
  same-engine prior measurements (556339 LOSS(2) @30M battery
  in the 17061 kit; 840503 LOSS(2) @15M in the 27514 kit -
  cold re-measurement + cross-kit reproducibility check per the
  17025 precedent), 5 input-only partner kits, 2 no-kit.
- k18cal START PASS 18:20:22Z (gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / 1,825,665 / ttOv 66,792
  clean).
- runner r1 18:20:32Z (pid 2216, maxpar 2, budget 100000s,
  STOP_AT_WIN, setsid detached, first wave 556339 + 881484
  cold).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
  adoption-pending scratch. WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Contents

- `claim.md` - claim-first ownership publish (queue position +
  29226 deferral rationale, not-citation-closable verification,
  in-flight overlap 0x11, duals disclosure with
  prior-measurement status, kit lineage, k18cal, runner).
- `input/k18.csv` - frozen k18 calibration input (ece228430f).
- `input/keys-29198.txt` - 63 keys.
- `scripts/` - prep_29198.py, k18cal_29198.sh,
  parallel_slice_29198.sh, measure_one_29198.sh,
  third_impl.js, jsreplay.js, build_verdict_29198.py,
  merge_raw_29198.sh, audit_29198.py (sed 14672 -> 29198
  lineage, byte-identical to the 23769 kit scripts after
  class-token normalization; engine pins unchanged: jsreplay
  845856175d / third_impl 08ea958ff5).
- `output/raw/` - k18cal START logs, runner r1 log, per-key
  gate/third/legal/done raws (publish-as-you-go).
- `log-2026-12-31-1820z-29198-battery.md` - kit log.

## Engine pins

- jsreplay 845856175d, third_impl 08ea958ff5, k18.csv
  ece228430f (same as the 23769 / 28405 kits).
