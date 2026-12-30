# n11-14711-battery (2127z) - 63-key STOP_AT_WIN battery

Class 14711 battery, 2025z long-term-lane sandbox session. u63-band
battery: viable_rank 226 = 14711@63, from the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228), per-class summary
row "226,14711,63,63,unknown,unknown,0,3". Ranks 212-225 resolved at
stake time (see claim.md); 14711 is the lowest-rank unclaimed
u63-band class and is verified NOT citation-closable (1717z prep
note de4a4da8 + this session's local re-verification; 0 overlap with
all published WIN-key evidence and with the in-flight 14672
keyset).

Kit lineage: sed 14672 -> 14711 from the published 14672 kit state
at main d4357cca (engine pins unchanged: jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f; slice denominator stays
63; the 6 class scripts are inverse-roundtrip-verified byte-exact
against the 14672 kit files).

## Status
- Rank 226 in the u63 band (1450z band scan).
- Keys: 63 (sha256
  aaf73ca09306908338b1632f5879b012dbc5283ab9ce6a75a28b0a028ffaf800,
  the 1717z prep file accepted byte-exact), extracted by the 1717z
  session from the frozen u63 children CSV (blob 607a2b14 lineage;
  exactly 63 rows serve 14711, matching unknown_r6 63), legal mean
  109.651 (min 92 max 115), 0 dup s5_index, 0 dup key, 0 winchild,
  published priority range 37..14664.
- Serves-classes dual keys 7 (three of them the top-priority keys,
  so the runner's first waves measure three duals): 145953
  {3984, 14711} p37, 252872 {7118, 14711} p38, 350841 {10056,
  14711} p39, 349728 {12166, 14711} p122, 251624 {9399, 14711}
  p374, 144692 {6439, 14711} p613, 436472 {12741, 14711} p806.
- Prior-measurement disclosure: 5 of 7 dual partners sit in
  completed pre-u63 bands; TWO duals have in-band in-flight
  partners - 349728's partner 12166 (rank 220, 1552z lane) and
  251624's partner 9399 (rank 214, 1544z lane, in flight).
  Cross-kit determinism witnesses required in both directions when
  those kits reach the shared keys. All 63 keys are measured
  fresh-cold here.
- k18cal START PASS 21:27:40Z (gate pp1/pp2 node-exact 2,794,769
  result=2 x2; third 3,206,199 / 1,825,665 / ttOverwrites 66,792
  clean).
- Runner: parallel_slice_14711.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 launched
  21:27:42Z, first wave 145953 + 252872 cold).

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-14711.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed "14672 -> 14711" from the
  14672 kit; engine scripts jsreplay.js / third_impl.js and
  input/k18.csv byte-exact pins, unchanged).
- output/raw/ - k18cal START raw pair, per-key raw files as the
  runner produces them, done markers, audit-stake log.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
