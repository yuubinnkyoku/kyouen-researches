# n11-28405 battery stake claim (1745z long-term lane)

Claim-first ownership publish for the n11-28405 battery by the 1745z
long-term lane. Queue position: u63-band viable_rank 238 = 28405@63
(1450z band scan; 1717z queue prep 236-240 note 3ebb2134, keys staged
with sha256 pinned). Ranks 236-237 resolved at stake time: 23769
(236) in flight (1700z lane, r2, ck1 b85af86a 1/63), 23768 (237)
citation-closable (adjudication route, witness 753379). 28405 is the
lowest-rank unclaimed u63-band battery class. Queue below: 29226
(239), 29198 (240) prepped (3ebb2134).

Not-citation-closable verification (1717z prep note 3ebb2134 + this
session's independent re-verification, scripts/prep_28405.py, full
PASS, working-copy identity by reproducing keys-14593.txt sha256
9808b511 byte-exact from the frozen u63 children CSV, 1619z xcheck
lineage): exactly 63 serving rows, 0 dup s5_index, 0 dup key, 0
winchild, 0 overlap with the 1515z 132-key WIN sweep, 0 overlap with
the post-1515z WIN keys 304116/496101/383911/885619/562666/292020, 0
overlap with the pending WIN-candidate keys
144692/524576/542699/556613/634916. Citation-closable CSV
cross-check (mandatory since 3ebb2134): 28405 not-listed, witness
overlap 0. Keys file sha256
0b9ac7ec796c4ded70e94906df555081978be8f7cfc67827c5c8b00e77a57609
(2,153 bytes), accepted byte-exact from the 1717z staging; legal
84..115 mean 106.428571, published priority range 92..15938. A
battery is the correct route.

In-flight overlap (this session, kid-level against the published
keys files of each in-flight battery): 0 overlap with the 12016,
14711, 12243, 12166, 14783, 15540, 16081, 17118, 20116 and 23769
keysets. No in-flight battery shares any key with 28405; no
in-flight battery can produce a WIN key serving 28405 and vice
versa.

Serves-classes dual keys 9 (disclosure; all 63 keys measured
fresh-cold here except where a same-engine prior measurement is
disclosed - machine-checked by repo-wide code search per the 23769
stake precedent):

- 561681 {16982, 28405} p92 legal 94 - 16982 battery (0840z
  2026-12-21) input-only member (verdict CSV 15 rows, 0 kid hits) -
  unmeasured there, fresh-cold here.
- 854577 {28003, 28405} p93 legal 102 - SAME-ENGINE PRIOR LOSS(2)
  @15M in the completed partner kit n11-28003-battery-1035z-20261221
  (gate pp1-pp4 4/4 node-exact 4,156,326 result=2, third A/B
  pair-identical result=2 nodes 4,824,133 ttHits 2,732,893
  ttOverwrites 787,386 clean, done capres=15000000 res15=2; engine
  pins MANIFEST-verified identical: jsreplay 845856175d /
  third_impl 08ea958ff5 / k18.csv ece228430f). Cold re-measurement +
  cross-kit reproducibility check per the 17025 precedent
  (node-exact agreement will be an additional determinism evidence).
- 866206 {28405, 29226} p158 legal 102 - no battery kit for 29226 on
  main (rank 239, prepped 3ebb2134), no prior measurement.
- 866210 {28405, 29229} p159 legal 106 - no battery kit for 29229 on
  main, no prior measurement.
- 866213 {28405, 29231} p160 legal 84 - 29231 battery (0650z
  2026-12-22) input-only member (52 raw files on main, no 866213
  raws, no verdict CSV) - unmeasured there, fresh-cold here.
- 866216 {28405, 29232} p161 legal 108 - no battery kit for 29232 on
  main, no prior measurement.
- 865721 {28405, 28750} p215 legal 104 - 28750 battery (1720z
  2026-12-22) input-only member (verdict CSV 6 rows, 0 kid hits) -
  unmeasured there, fresh-cold here.
- 866128 {28405, 29046} p343 legal 88 - 29046 battery (0130z
  2026-12-19) input-only member (verdict CSV 5 rows, 0 kid hits) -
  unmeasured there, fresh-cold here.
- 511971 {15246, 28405} p560 legal 106 - 15246 battery (1330z
  2026-12-26) input-only member (verdict CSV 4 rows, 0 kid hits) -
  unmeasured there, fresh-cold here.

Kit lineage: sed 23769 -> 28405 from the published 23769 kit state
at main (42491063; engine pins unchanged: jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f; slice denominator stays
63; the 6 class scripts are inverse-roundtrip-verified byte-exact;
same lineage as the 23769 kit staked by the 1700z lane, itself sed
from the 20116 kit d5f97cd0).

k18cal START PASS 18:03:26Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 14/14s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean - all lane pins matched).

Runner: parallel_slice_28405.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached (r1 launched with
first wave 561681 + 854577 cold; 854577 doubles as the cross-kit
reproducibility check against the 28003 prior LOSS(2)).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
