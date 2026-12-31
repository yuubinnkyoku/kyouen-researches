# n11-17118-battery (1610z) - 63-key STOP_AT_WIN battery

Class 17118 battery, 1610z long-term-lane sandbox session (second
battery of the session; 16081 held 3/63 STOP_AT_WIN). u63-band
battery: viable_rank 232 = 17118@63, from the 1450z band scan.
Ranks 212-231 resolved at stake time (see claim.md); 17118 is the
lowest-rank unclaimed u63-band battery class and is verified NOT
citation-closable (1717z prep note d4e1b542 + this session's
independent re-verification via scripts/prep_17118.py; 0 overlap
with all published WIN-key evidence and with every current
in-flight battery keyset).

Kit lineage: sed 14783 -> 17118 from the published 14783 kit
state at main (engine pins unchanged: jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f; slice denominator
stays 63; the 6 class scripts are inverse-roundtrip-verified
byte-exact).

## Status
- Rank 232 in the u63 band (1450z band scan).
- Keys: 63 (sha256
  d4461b2c76ff3af15017a5c4761506e55459db90a544daa91adf80a64e62e118,
  the 1717z staged prep file accepted byte-exact), legal 88..115
  mean 107.460317, 0 dup s5_index, 0 dup key, 0 winchild,
  published priority order 292..14744.
- Serves-classes dual keys 9 (the two top-priority keys are
  duals, so the runner's first wave measures two duals): 556429
  {17118, 30650} p292, 547235 {17118, 34318} p293, 528847
  {17118, 34839} p295, 495353 {17118, 34840} p298, 562690
  {17118, 34700} p302, 562693 {17118, 34796} p307, 562663
  {17118, 34106} p315, 562462 {17118, 29828} p440, 501059
  {14950, 17118} p686. No prior measurement for any of the 9 kids
  anywhere on main (machine-checked; see claim.md).
- k18cal START PASS 16:45:54Z (gate pp1/pp2 node-exact 2,794,769
  result=2 x2, walls 16/17s; third 3,206,199 / 1,825,665 /
  ttOverwrites 66,792 clean).
- Runner: parallel_slice_17118.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-17118.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed "14783 -> 17118" from the
  14783 kit; engine scripts jsreplay.js / third_impl.js and
  input/k18.csv byte-exact pins, unchanged).
- output/raw/ - k18cal START raw pair, per-key raw files as the
  runner produces them, done markers, audit-stake log.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
