# n11-14672-battery (1717z) - 63-key STOP_AT_WIN battery

Class 14672 battery, 1717z long-term-lane sandbox session. u63-band
battery: viable_rank 225 = 14672@63, from the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228), per-class summary
row "225,14672,63,63,unknown,unknown,0,3". Ranks 212-224 resolved at
stake time (see claim.md); 14672 is the lowest-rank unclaimed
u63-band class and is verified NOT citation-closable (1659z prep
note 30113361 + 1619z independent CSV-level xcheck 9467261d +
this session's local re-verification; 0 overlap with all
published WIN-key evidence and with the in-flight 14593
keyset).

Kit lineage: sed 14593 -> 14672 from the published 14593 kit state
at main 62b0a78e (kit files sha256-verified against the 14593
MANIFEST-sha256 before the sed; engine pins unchanged: jsreplay
845856175d / third_impl 08ea958ff5 / k18.csv ece228430f; slice
denominator stays 63; the 6 class scripts are
inverse-roundtrip-verified byte-exact against the fetched 14593 kit
files).

## Status
- Rank 225 in the u63 band (1450z band scan).
- Keys: 63 (sha256
  2f54febca4490b1d5e5cdd65919b457c64bce986a343ef7af834966dafc1b56f,
  the 1659z prep file accepted byte-exact), extracted by the 1659z
  session from the frozen u63 children CSV (git blob 607a2b14,
  906,468 bytes CRLF; exactly 63 rows serve 14672, matching
  unknown_r6 63), legal mean 107.032 (min 88 max 115), 0 dup
  s5_index, 0 dup key, 0 winchild, published priority order
  328..15966.
- Serves-classes dual keys 7 (three of them the top-priority keys,
  so the runner's first waves measure three duals): 350105
  {12124, 14672} p328, 461613 {13397, 14672} p817, 378049
  {10738, 14672} p836, 284134 {7869, 14672} p851, 179255 {4763,
  14672} p869, 145069 {6397, 14672} p885, 252005 {9355, 14672}
  p917.
- Prior-measurement disclosure: 6 of 7 dual partners sit in
  completed pre-u63 bands; 350105's partner 12124 is IN-BAND
  (rank 219) and in flight (1633z lane, 48/63 all LOSS at ck32).
  Cross-kit determinism witness required in both directions when
  the 12124 kit reaches 350105. All 63 keys are measured
  fresh-cold here.
- k18cal START PASS 17:22:44Z (gate pp1/pp2 node-exact 2,794,769
  result=2 x2, walls 15/14s; third 3,206,199 / 1,825,665 /
  ttOverwrites 66,792 clean).
- Runner: parallel_slice_14672.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
  17:22:55Z, first wave 350105 + 461613 cold).

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-14672.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed "14593 -> 14672" from the
  14593 kit; engine scripts jsreplay.js / third_impl.js and
  input/k18.csv byte-exact pins, unchanged).
- output/raw/ - k18cal START raw pair, per-key raw files as the
  runner produces them, done markers, audit-stake log.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
