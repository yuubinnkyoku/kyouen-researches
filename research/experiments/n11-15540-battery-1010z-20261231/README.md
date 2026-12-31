# n11-15540-battery (1010z) - 63-key STOP_AT_WIN battery

Class 15540 battery, 1010z long-term-lane sandbox session. u63-band
battery: viable_rank 228 = 15540@63, from the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228); keys staged by the
1750z queue prep (log 2026-12-30-1750z-n11-u63-queue-prep-227-230.md).
Ranks 212-227 resolved at stake time (see claim.md); 15540 is the
lowest-rank unclaimed u63-band class and is verified NOT
citation-closable (1750z queue prep + this session's independent
re-verification scripts/prep_15540.py).

Kit lineage: sed 14783 -> 15540 from the published 14783 kit state
(n11-14783-battery-0420z-20261231, MANIFEST-sha256-pinned; engine
pins unchanged: jsreplay 845856175d / third_impl 08ea958ff5 /
k18.csv ece228430f; slice denominator stays 63; the 6 class scripts
are inverse-roundtrip byte-exact against the pinned 14783 files).

## Status
- Rank 228 in the u63 band (1450z band scan).
- Keys: 63 (sha256
  311dea26badb99f0ec99f32699281a037e4726e696178d57fb35c56795529bd4,
  the 1750z prep file accepted byte-exact), extracted from the frozen
  u63 children CSV (1619z xcheck working-copy lineage; exactly 63
  rows serve 15540, matching unknown_r6 63), legal mean 109.508
  (min 98 max 115), 0 dup s5_index, 0 dup key, 0 winchild,
  published priority range 554..15980.
- Serves-classes dual keys 9: 524576 {16211} p554, 524460 {30390}
  p555, 524382 {34283} p556, 524279 {34917} p557, 494013 {34934}
  p558, 521752 {34897} p561, 522448 {34178} p573, 523078 {30081}
  p589, 524195 {34946} p661. All fresh-cold (no prior measurement
  on main for any of the 9 kids, machine-checked); no witness
  obligation. Full disclosure in claim.md.
- In-flight keyset overlap: 0 with 12016 / 14711 / 12243 / 12166 /
  14783 (kid-level, against each battery's published keys file).
- k18cal START PASS 10:15:11Z (gate pp1/pp2 node-exact 2,794,769
  result=2; third 3,206,199 / 1,825,665 / ttOverwrites 66,792
  clean).
## Checkpoints
- (none yet; ck1 pending first KEY_DONE)

- Runner: parallel_slice_15540.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
  10:15:15Z, first wave 524576 + 524460 cold).

## Layout
- claim.md - stake claim (queue position, keys provenance, dual +
  fresh-cold disclosures, kit lineage, k18cal START PASS).
- MANIFEST-sha256 - sha256 pins of the published kit files.
- input/ - keys-15540.txt (63 keys, priority order), k18.csv.
- scripts/ - 6 class scripts (sed 14783 lineage) + jsreplay.js +
  third_impl.js (engine pins) + prep_15540.py (this session's
  re-verification).
- output/raw/ - raw-k18cal pair, audit-start log, k18cal-start
  console capture, runner-r1 snapshot; per-key gate/third/legal/done
  raws accumulate here and are republished at every checkpoint.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.
