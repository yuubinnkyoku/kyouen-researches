# n11 chain full reconstruction + k239..k242 class-16957 WIN scratches + k240-end refresh - FORTY-FOURTH HOST (2026-12-01)

Fourth-host lane log. This session rebuilt the entire s5 verdict chain
k21..k238 from the published lane logs (212 log files), measured the first
four worklist heads of the k238-end state (k239..k242, all class 16957),
and ran the k240-end hypothetical refresh. Non-commit pre-adoption scratch
rows on the what-if chain keyed to published chain states. NOTHING here
adopts a row, consumes a verdict, or claims a board outcome.

**Standard 11x11 empty board: UNKNOWN.** All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class: UNKNOWN.

## Environment (all pins verified this session)

- gate trio: kyouen_dfpn_root.cpp 9193f5b6, kyouen_residual_micro.hpp
  5976935d, n11_s5_quarantine.hpp 2e36d694 (from repo scripts/ kit),
  zig 0.13.0 (tarball sha256 d45312e6... verified), gate build PASS.
- third_impl.js 08ea958f, k20 head cache a6dfdd15 (6,928 rows).
- k18 CALIBRATION PASS byte-exact: input 40a6aa78, raw 04975a19,
  nodes 2,794,769, wall_s 5.

## Chain reconstruction k21..k238 (all 60+ published pins byte-exact)

Reconstructed 218 rows k21..k238 from the published logs via an extractor;
every published chain-end pin reproduces byte-exact, including k22-end
f8691176 ... k41-end c49c0eb1, k50..k89 groups, k99-end 92c5232e, k104-end
38d6f59e, k114-end e0259287, k119-end 9d738f71, k124-end cba8481a,
k129-end b77f5544, k134-end faaf2a81, k137-end 3863e8bc, k143-end ca59ec18,
k148-end 5869aec9, k161-end c524ec73, k182-end 89adac0d, k187-end 531708c1,
k190-end 3e650a39, k197-end caeb422d, k205-end 2134fe1c, k213-end af3fc2c1,
k217-end 0e833332, k221-end 96e9d887, k225-end 5308b870, k229-end 81242d1a,
k230-end 0886c921, k233-end 11baa668, k235-end 55b958e6, and **k238-end
5a12a2efac9a6bd8fe6396729af793e3b4a7b4fa365f988a2cfee158507b058c
(7,146 rows)**. Correction: the published prose "k238-end 7,147 rows" is
off by one; the actual row count of the pinned file is 7,146. Two pins are
not directly comparable under this host's serialization and were excluded
from byte-comparison: k42 dfba0a06 and k86 f7f812b2 (parallel-host private
serialization; under this host's convention the k42-end state hashes
6b598d4b...). Transcription defects found and fixed by the extractor:
k42 (1315631633331650560:0 WIN 13183855), k60 (1171516720133701632:0 WIN
3056950), k62 (hi=64 WIN 4860191), k73 (...6992:4228 WIN 8916641), k80 and
k84..k88 duplicates, k100..k104 and k115..k124 third values replaced with
gate values, k126/k127 gate value replacement, among others.

## New measurements k239..k242 (class 16957 frontier, 4 WIN scratches)

Protocol per row: true legal derived with third_impl.js `--legal=-1`
(matched worklist advisory), 15M standard budget, 4 fresh-cold passes,
node fields identical on all four; third_impl pair
(`--cap=400000000 --wallcap=260 --memo-power=22`), pair node-identical,
clean. Two independent implementations agree on every result. All four are
WIN(1); first WIN scratch group of the class-16957 series. All rows
owner-pending, NOT adopted.

- **k239 = s5 91296 `10376293541461753856:264` legal 87**: input
  f746648e. **WIN(1), gate nodes 5,291,064** (4/4 node-exact, raws
  cbcd7481 x1 / 5f7808a3 x3, wall straddle 11/10 s). third_impl pair both
  WIN(1) 6,097,382 / expansions 3,451,878 / tt 1,922,363, clean.
- **k240 = s5 201465 `3458764513820672000:264` legal 78**: input
  4cb8cc4b. **WIN(1), gate nodes 3,684,125** (4/4, raws b4ccabd7 x2 /
  622c321f x2, wall 7/6 s). third_impl pair both WIN(1) 4,221,613 /
  2,401,164 / tt 413,765, clean.
- **k241 = s5 303941 `5764607523034365952:264` legal 88**: input
  aab40c30. **WIN(1), gate nodes 7,667,159** (4/4, raws 1aa8cf10 x4,
  wall ~4 identical). third_impl pair both WIN(1) 8,988,681 / 4,764,187 /
  tt 4,794,393, clean.
- **k242 = s5 368510 `1152921504607043584:264` legal 84**: input
  34db2f1f. **WIN(1), gate nodes 5,321,639** (4/4, raws ff4d6416 x4).
  third_impl pair both WIN(1) 6,190,624 / 3,326,421 / tt 2,012,959,
  clean.

Virtual chain-end pins (owner-pending, nothing adopted):

- k239-end e721262c28d2223a1abaa81e703c60c586d1435457feb62d3aa93755d3ab411e
  (7,147 rows)
- k240-end 387434f3663c059b7383fcbc380eb5450fde49f712358f1a43d439a27a2e27c3
  (7,148 rows, virtual WIN 297 / LOSS 6,851)
- k241-end 2b388c5b87f66eb04b5668c49298a1ed78ab0c7da9a8b0dd9f6dc420ad8947f7
  (7,149 rows)
- k242-end 0675be4e7c97db607b31a4c4b2e5bea0af3850d160372ef325b65291e678c21a
  (7,150 rows, virtual WIN 299 / LOSS 6,851)

## k240-end hypothetical refresh (f306885e, two-run byte-identical)

Clone of the published refresh tool (docstring, CACHE path and
CACHE_SHA_EXPECTED=387434f3... only changes); inputs verified:
dependency-graph 54f9c364, update8 b658290a, independent.py 954d3a10,
policy 78655e94, quarantine 81d23160. Both runs byte-identical:
closure-classes b4d91211, per-root-coverage 8a3b5ab9, probe-worklist
ad5bae2e (63,966 rows), summary 4bbea8d7, stdout 70f2a7c4.

Conditional census (k239/k240 WIN rows are unadjudicated, so all deltas
are conditional on the owner upholding both WINs): unknown_now
34,167 -> 34,162 (-5), excluded_now 353 -> 358 (+5), all five flips are
win-hit flips of k239/k240. free 39 / excluded 390 unchanged.
closure_classes_first empty. **class 16957 unknown_now 51 -> 49.**

Next worklist heads (k240-end refresh): k243 = s5 398128
`1152921504606978048:265` legal 89, k244 = s5 452611
`1152921504606978080:264` legal 86, k245 = s5 495175
`1162210178838298625:549755813888` legal 90, k246 = s5 499281
`1152921504606879744:34359740480` legal 88, k247 = s5 503457
`1152921504606879744:16779328` legal 93 (all class 16957).

## Reminder

All scratch rows are pre-adoption measurements on the what-if chain. WIN
here is an experimental df-pn result pending the owner's adjudication;
nothing consumes a verdict and no board outcome is claimed. 11x11 empty
board remains UNKNOWN.
