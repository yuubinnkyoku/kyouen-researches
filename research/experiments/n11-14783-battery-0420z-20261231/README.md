# n11-14783-battery (0420z) - 63-key STOP_AT_WIN battery

Class 14783 battery, 0420z long-term-lane sandbox session. u63-band
battery: viable_rank 227 = 14783@63, from the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228), per-class summary
row "227,14783,63,63,unknown,unknown,0,3". Ranks 212-226 resolved at
stake time (see claim.md); 14783 is the lowest-rank unclaimed
u63-band class and is verified NOT citation-closable (1750z queue
prep log 2026-12-30-1750z-n11-u63-queue-prep-227-230.md + this
session's independent re-verification scripts/prep_14783.py).

Kit lineage: sed 14672 -> 14783 from the published 14672 kit state
(n11-14672-battery-1717z-20261230, MANIFEST-sha256-pinned; engine
pins unchanged: jsreplay 845856175d / third_impl 08ea958ff5 /
k18.csv ece228430f; slice denominator stays 63; the 6 class scripts
are inverse-roundtrip byte-exact against the pinned 14672 files).

## Status
- Rank 227 in the u63 band (1450z band scan).
- Keys: 63 (sha256
  be215c32fa36947da16245315591e4b0c300172773ed674293abf15d44017d77,
  the 1750z prep file accepted byte-exact), extracted from the frozen
  u63 children CSV (1619z xcheck working-copy lineage; exactly 63
  rows serve 14783, matching unknown_r6 63), legal mean 109.206
  (min 92 max 115), 0 dup s5_index, 0 dup key, 0 winchild,
  published priority range 91..15937.
- Serves-classes dual keys 7: 349939 {12243} p91 (in-band, partner
  in flight, PRIOR MEASUREMENT published - first-wave cross-kit
  determinism witness expected), 419341 {12359} p810, 329681 {9609}
  p825 (prior measurement published), 230029 {6653} p845 (prior
  measurement published, 15M INDET -> 30M battery), 121650 {3502}
  p861, 144904 {6526} p876 (prior measurement published), 251838
  {9486} p908. Full disclosure with pinned expected node counts in
  claim.md.
- In-flight keyset overlap: 0 with 12016 / 9399 / 14711; exactly 1
  with 12243 (the disclosed dual 349939, already LOSS(2) there).
- k18cal START PASS 04:28:11Z (gate pp1/pp2 node-exact 2,794,769
  result=2; third 3,206,199 / 1,825,665 / ttOverwrites 66,792
  clean).
## Checkpoints
- ck1 (0441z): 2/63 = 2 LOSS(2), audit 2/2 PASS; 349939 cross-kit
  witness vs the 12243 kit verified both directions.

- Runner: parallel_slice_14783.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
  04:29:44Z, first wave 349939 + 419341 cold).

## Layout
- claim.md - stake claim (queue position, keys provenance, dual +
  prior-measurement disclosures, kit lineage, k18cal START PASS).
- MANIFEST-sha256 - sha256 pins of the published kit files.
- input/ - keys-14783.txt (63 keys, priority order), k18.csv.
- scripts/ - 6 class scripts (sed 14672 lineage) + jsreplay.js +
  third_impl.js (engine pins) + prep_14783.py (this session's
  re-verification).
- output/raw/ - raw-k18cal pair, audit-start log, k18cal-start
  console capture, runner-r1 snapshot; per-key gate/third/legal/done
  raws accumulate here and are republished at every checkpoint.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.
