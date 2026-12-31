# n11-16081-battery (1610z) - 63-key STOP_AT_WIN battery

Class 16081 battery, 1610z long-term-lane sandbox session. u63-band
battery: viable_rank 229 = 16081@63, from the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228), per-class summary
row rank 229. Ranks 212-228 resolved at stake time (see claim.md);
16081 is the lowest-rank unclaimed u63-band class and is verified
NOT citation-closable (1717z prep note 21c19752 + this session's
independent re-verification via scripts/prep_16081.py; 0 overlap
with all published WIN-key evidence and with every current
in-flight battery keyset).

Kit lineage: sed 14783 -> 16081 from the published 14783 kit state
at main (kit files sha256-verified lineage; engine pins unchanged:
jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv ece228430f;
slice denominator stays 63; the 6 class scripts are
inverse-roundtrip-verified byte-exact against the fetched 14783
kit files).

## Status
- Rank 229 in the u63 band (1450z band scan).
- Keys: 63 (sha256
  81e3cc40cf192515cf37c3d98a63915a264e91b10086f48eb2ccd5266ebcec7b,
  the 1717z staged prep file accepted byte-exact), extracted from
  the frozen u63 children CSV (working-copy identity confirmed by
  reproducing keys-14593.txt sha256 9808b511 byte-exact), legal
  86..115 mean 105.841270, 0 dup s5_index, 0 dup key, 0 winchild,
  published priority order 262..15981.
- Serves-classes dual keys 9 (top-priority key 542409 is a dual, so
  the runner's first wave measures a dual): 542409 {16081, 34636}
  p262, 542699 {16081, 16562} p563, 542602 {16081, 30518} p564,
  542861 {16081, 34297} p565, 494446 {16081, 34472} p566, 527954
  {16081, 34545} p567, 540989 {16081, 34240} p575, 541492
  {16081, 30316} p591, 542498 {16081, 34635} p672. No prior
  measurement for any of the 9 kids anywhere on main
  (machine-checked; see claim.md).
- k18cal START PASS 16:11:11Z (gate pp1/pp2 node-exact 2,794,769
  result=2 x2, walls 18/18s; third 3,206,199 / 1,825,665 /
  ttOverwrites 66,792 clean).
- Runner: parallel_slice_16081.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
  16:11:18Z, first wave 542409 + 542699 cold).

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-16081.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed "14783 -> 16081" from the
  14783 kit; engine scripts jsreplay.js / third_impl.js and
  input/k18.csv byte-exact pins, unchanged).
- output/raw/ - k18cal START raw pair, per-key raw files as the
  runner produces them, done markers, audit-stake log.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
