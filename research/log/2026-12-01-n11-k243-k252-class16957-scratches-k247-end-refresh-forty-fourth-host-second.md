# n11 k243..k252 class-16957 scratches (13 WIN + 1 LOSS) + k247-end refresh - FORTY-FOURTH HOST, second same-session log (2026-12-01)

Second log of the forty-fourth host (same environment as the first log;
chain reconstruction k21..k238, k239..k242 measurements and the k240-end
refresh are published there). This log covers the rest of the k240-end
worklist heads and the heads pinned by the k247-end refresh: k243..k252.
Non-commit pre-adoption scratch rows on the what-if chain. NOTHING here
adopts a row, consumes a verdict, or claims a board outcome.

**Standard 11x11 empty board: UNKNOWN.** All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class: UNKNOWN.

Protocol per row: true legal derived with third_impl.js `--legal=-1`
(matched the worklist advisory on every row), 15M standard budget, 4
fresh-cold passes, node fields identical on all four; third_impl pair
(`--cap=400000000 --wallcap=260 --memo-power=22`), pair node-identical,
clean. Two independent implementations agree on every result. All rows
owner-pending, NOT adopted.

- **k243 = s5 398128 `1152921504606978048:265` legal 89**: input 21e7d7c3.
  **WIN(1), gate nodes 7,921,494** (4/4 node-exact, raws 17807d83 x1 /
  724805c3 x3, wall straddle 16/15 s). third_impl pair both WIN(1)
  9,257,525 / expansions 5,056,925, clean.
- **k244 = s5 452611 `1152921504606978080:264` legal 86**: input d5b84789.
  **WIN(1), gate nodes 7,469,844** (4/4, raws ac0b82cc x2 / 8ac9081b x2,
  wall straddle 15/14 s). third_impl pair both WIN(1) 8,746,601 /
  4,632,324, clean.
- **k245 = s5 495175 `1162210178838298625:549755813888` legal 90**: input
  f2630c50. **WIN(1), gate nodes 3,473,598** (4/4, raws a5ba8a9c x4
  byte-identical). third_impl pair both WIN(1) 4,028,701 / 2,164,626,
  clean.
- **k246 = s5 499281 `1152921504606879744:34359740480` legal 88**: input
  33a5796b. **WIN(1), gate nodes 7,722,636** (4/4, raws bb7eb10b x2 /
  e08e9b3c x2, wall straddle 16/15 s). third_impl pair both WIN(1)
  9,112,496 / 4,916,238, clean.
- **k247 = s5 503457 `1152921504606879744:16779328` legal 93**: input
  530d48db. **WIN(1), gate nodes 9,315,913** (4/4, raws a65100d0 x4
  byte-identical). third_impl pair both WIN(1) 11,060,511 / 5,638,450,
  clean.
- **k248 = s5 507434 `1152921504606879744:10304` legal 94**: input
  8ceb39f6. **WIN(1), gate nodes 10,434,129** (4/4, raws 1704c241 x2 /
  738b78fd x2, wall straddle 21/20 s). third_impl pair both WIN(1)
  12,447,490 / 6,283,453, clean.
- **k249 = s5 511103 `1152921504606879744:2116` legal 83**: input
  44036e69. **LOSS(2), gate nodes 450,875** (4/4, raws a901cea5 x4
  byte-identical, wall 0 s). third_impl pair both LOSS(2) 519,811 /
  277,914, clean. First LOSS of the class-16957 series after nine
  consecutive WINs (k239..k248); the WIN streak is broken, no
  class-level claim follows from either.
- **k250 = s5 513916 `1170935903116460032:264` legal 94**: input
  fdd1671d. **WIN(1), gate nodes 8,958,581** (4/4, raws 2e21cd30 x3 /
  36dccb80 x1, wall straddle 18/17 s). third_impl pair both WIN(1)
  10,565,592 / 5,484,959, clean.
- **k251 = s5 517326 `1152930300700000256:264` legal 87**: input
  888e4b94. **WIN(1), gate nodes 5,805,227** (4/4, raws 8a94ae9e x4
  byte-identical). third_impl pair both WIN(1) 6,774,327 / 3,660,490,
  clean.
- **k252 = s5 523639 `1152921504609075200:264` legal 95**: input
  5d479400. **WIN(1), gate nodes 11,771,851** (4/4, raws 6768c4c4 x4
  byte-identical). third_impl pair both WIN(1) 14,057,926 / 7,064,316,
  clean.

Virtual chain-end pins (owner-pending, nothing adopted):

- k243-end 8b2e5594a4f99e22f40d85fc036951300dfb19e2cbc8ea4f0afb3ed808136fc3
  (7,151 rows)
- k244-end ae81f54067877f2bde6bb430533ffafa5dff650178e6061228f1dbd7803cd72a
  (7,152 rows)
- k245-end 2b7a8df601656fdb24b7429f07072f69116c9b585caa16a53025b2a35fcf0e51
  (7,153 rows)
- k246-end c2cd015737475fcfc9e1bebcfbb6c04c762b24f20d8ee1bfa839ca2e54505e87
  (7,154 rows)
- k247-end 82b83348f3fe991226f1d0917827738b50056eed8f2122b6ab940ae7b3b51f47
  (7,155 rows)
- k248-end 83f8fc793e3ba4db93a2efd18b89be8085bbbbbe86a5c063ad9bc18146d2cb84
  (7,156 rows)
- k249-end fce41fbd4429180b4b04167dca7a6f115a6cb36150cc06d2753fb2201d17cad5
  (7,157 rows)
- k250-end 522caa583114b83c78fa17eb5b81ef3e34e28ae9c2b35628aafdf2448467ae2c
  (7,158 rows)
- k251-end 387310c7dbafd66065cf949b1f3dc92a51c3aacf1bed550faf2ff98c28d02f1d
  (7,159 rows)
- k252-end ce46e43fd3986ee4f7f2d374dfa57ce05239c452f4a8e2d3dce200cd5cf92896
  (7,160 rows, virtual WIN 308 / LOSS 6,852)

## k247-end hypothetical refresh (two-run byte-identical)

Byte-clone of the k240-end refresh clone (script sha256 1bb28a29;
exactly three regions differ from the k240-end clone: docstring label,
CACHE path, CACHE_SHA_EXPECTED = 82b83348...). Same frozen inputs
(dependency-graph 54f9c364, update8 b658290a, independent.py 954d3a10,
policy 78655e94, quarantine 81d23160). Two runs byte-identical:
closure-classes b99f5ba3, per-root-coverage 25b9e978, probe-worklist
8d0c4925 (63,958 rows), summary 7e1b7ba6, stdout fe0b9bc1.

Conditional census (k241..k247 are unadjudicated; deltas are conditional
on the owner upholding the WIN labels): unknown_now 34,162 -> 34,145
(-17), excluded_now 358 -> 375 (+17), all seventeen flips are win-hit
flips of the seven k241..k247 WIN rows. free_now 39 / excluded 390
unchanged. closure_classes_first empty. **class 16957 unknown_now 42**
(worklist head rows show class_unknown_now=42).

Next worklist heads (k247-end refresh): k248 = s5 507434
`1152921504606879744:10304` legal 94, k249 = s5 511103
`1152921504606879744:2116` legal 83, k250 = s5 513916
`1170935903116460032:264` legal 94, k251 = s5 517326
`1152930300700000256:264` legal 87, k252 = s5 523639
`1152921504609075200:264` legal 95 (all class 16957) - all five measured
above in this same session. Remaining heads after k252: k253 = s5 526581
`1152921504606979072:264` legal 91, k254 = s5 531174
`1152921504606879744:33556544` legal 95 (class 16957).

## Reminder

All scratch rows are pre-adoption measurements on the what-if chain. WIN
and LOSS here are experimental df-pn results pending the owner's
adjudication; nothing consumes a verdict and no board outcome is claimed.
The nine-row class-16957 WIN streak (k239..k248) followed by the k249
LOSS is a worklist-ordering artifact of measurement order, not a class
verdict. 11x11 empty board remains UNKNOWN.
