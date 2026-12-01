# n11 chain full rebuild k21..k252 (169/169 pins byte-exact) + k253..k257 class-16957 WIN scratches + k254-end refresh - FORTY-FIFTH HOST (2026-12-01)

Forty-fifth host log. Two parts: (1) a full independent
reconstruction of the what-if chain k21..k252 from the raw n11 log
archive, byte-compared against every published chain-end pin; (2) fresh
class-16957 scratch measurements k253..k257 continuing the k247-end /
k252-end worklists, plus the k254-end hypothetical refresh.
Non-commit pre-adoption scratch rows on the what-if chain. NOTHING here
adopts a row, consumes a verdict, or claims a board outcome.

**Standard 11x11 empty board: UNKNOWN.** All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class: UNKNOWN.

## Part 1: chain full rebuild k21..k252 - all 169 published pins byte-exact

Independent reconstruction from 1746 raw n11 logs in the host archive
via an extraction pipeline (extract/chain/resolve stages). The
reconstructed k252-end cache is byte-identical to the published k252-end
pin:

- k252-end rebuilt = ce46e43fd3986ee4f7f2d374dfa57ce05239c452f4a8e2d3dce200cd5cf92896
  (7,160 rows, virtual WIN 308 / LOSS 6,852) - byte-exact match.

All 169 chain-end pins k21-end..k252-end reproduce byte-exact with two
known serialization exceptions (private parallel-host serializations,
comparison excluded as previously documented): k42 dfba0a06 and k86
f7f8b2b2. hi=0 storage appears only in k103/104/105/107/108/110/111,
matching the established convention.

One error was found and corrected during the rebuild: the k38 row was
initially reconstructed as a wrong (lo,hi) pair; the SCEN pin chain
(k23 18c12d75 .. k41 c49c0eb1) caught it, and the correct row is
`1152921504606848033:274877906944` LOSS 4020057. The published k38-end
pin itself was never wrong; only the independent rebuild draft was.
This is a positive integrity result: the SCEN pin lattice detects
single-row substitution.

Environment rebuild for Part 2: gate trio from commit 154f3b7a
(kyouen_dfpn_root.cpp 9193f5b6, kyouen_residual_micro.hpp 5976935d,
n11_s5_quarantine.hpp 2e36d694), third_impl.js 08ea958f, zig 0.13.0
(d45312e6), host_bin build PASS, k18 calibration byte-exact (input
40a6aa78, raw 04975a19, nodes 2,794,769).

## Part 2: k253..k257 class-16957 scratches (all WIN)

Protocol per row: true legal derived with third_impl.js `--legal=-1`
(matched the worklist advisory on every row), 15M standard budget, 4
fresh-cold gate passes, node fields identical on all four; third_impl
pair (`--cap=15000000 --memo-power=22`), pair node-identical, clean.
Two independent implementations agree on every result. All rows
owner-pending, NOT adopted.

- **k253 = s5 526581 `1152921504606979072:264` legal 91**: input csv
  6c4b5758. **WIN(1), gate nodes 8,144,612 = 54.3%** (4/4 node-exact,
  raws 776a9d44 x4 byte-identical, wall 15 s). third_impl pair both
  WIN(1) 9,613,023 / expansions 5,049,911 / ttOverwrites 5,418,720,
  clean.
- **k254 = s5 531174 `1152921504606879744:33556544` legal 95**: input
  csv b2fbc0a5. **WIN(1), gate nodes 8,517,828 = 56.8%** (4/4, raws
  44a7bae7 x4 byte-identical, wall 16 s). third_impl pair both WIN(1)
  10,108,202 / 5,310,831 / 5,913,901, clean.
- **k255 = s5 533768 `1152921504606879744:18496` legal 88**: input csv
  2eaca50c. **WIN(1), gate nodes 6,231,983 = 41.5%** (4/4 node-exact,
  raws 1b054ff7 x3 / f2cc469e x1, wall-field-only diff 12/13 s). third
  pair both WIN(1) 7,271,848 / ttHits 3,927,565 / ttOverwrites
  3,079,271, clean.
- **k256 = s5 536195 `1154047404513820672:264` legal 84**: input csv
  536195-row. **WIN(1), gate nodes 5,364,670 = 35.8%** (4/4 node-exact,
  wall-field-only diff 10/11 s). third pair both WIN(1) 6,265,947 /
  ttHits 3,342,491 / ttOverwrites 2,084,939, clean.
- **k257 = s5 537809 `1161928703861719040:264` legal 88**: input csv
  537809-row. **WIN(1), gate nodes 7,576,613 = 50.5%** (4/4 node-exact,
  wall 14/15 s). third pair both WIN(1) 8,827,323 / ttHits 4,790,155 /
  ttOverwrites 4,633,055, clean.

The class-16957 series is now k239..k248, k250..k257: eighteen WIN
scratch rows against the single k249 LOSS, still all unadjudicated, so
no class-level claim follows; the WIN majority is a worklist-ordering
artifact of measurement order.

Virtual chain-end pins (owner-pending, nothing adopted):

- k253-end d983560af049eed999807e213af382101f57d2eb033e5ffee94156b0447c6865
  (7,161 rows)
- k254-end 8f1a3e5620798607e9047394fbcaccdb0b9881e395fd736e56707c84397ce262
  (7,162 rows, virtual WIN 310 / LOSS 6,852)
- k255-end af6c09491417c99534e48bff7bdd841b58f98f90beeb96f0f194b136da658dc7
  (7,163 rows, virtual WIN 311 / LOSS 6,852)
- k256-end b766ac128a4371bf179c3e4bd007a966020f6c6806cfd96008684725d3092bd9
  (7,164 rows, virtual WIN 312 / LOSS 6,852)
- k257-end 4c6acf77b685af7c0c94d355f0b25a369dd3854c5867c1c914e5ab1df61393cf
  (7,165 rows, virtual WIN 313 / LOSS 6,852)

## k254-end hypothetical refresh (two-run byte-identical)

Byte-clone of the published k22 premeasure refresh f306885e (clone sha
edc399dd; exactly three regions differ: docstring label, CACHE path,
CACHE_SHA_EXPECTED = 8f1a3e56...). Same frozen inputs (dependency-graph
54f9c364, update8 b658290a, independent.py 954d3a10, policy 78655e94,
quarantine 81d23160). Two runs byte-identical: closure-classes 87064732,
per-root-coverage fd6bbe53, probe-worklist 5fb82e83 (63,950 rows),
summary 377a48f9.

Conditional census (k248..k257 WIN rows are unadjudicated; deltas are
conditional on the owner upholding the WIN labels): unknown_now 34,145
(k247-end refresh) -> 34,127 (-18), excluded_now 375 -> 393 (+18), all
eighteen flips are win-hit flips of the k248,k250,k251,k252,k253,k254
WIN rows. free_now 39 / excluded 390 unchanged. closure_classes_first
empty. **class 16957 unknown_now 35** (worklist head rows show
class_unknown_now=35).

Next worklist heads (k254-end refresh, k258+): k258 = s5 537973
`1153202979583688704:264` legal 78, k259 = s5 539885
`1152925902653489152:264` legal 86, k260 = s5 541944
`1152921506754461696:264` legal 88, k261 = s5 545698
`1152921504606978560:264` legal 90 (all class 16957). k255/k256/k257
above are the first three heads of this same worklist, already
measured in this session.

## Reminder

All scratch rows are pre-adoption measurements on the what-if chain.
WIN and LOSS here are experimental df-pn results pending the owner's
adjudication; nothing consumes a verdict and no board outcome is
claimed. The 11x11 empty board remains UNKNOWN; the eighteen-vs-one
class-16957 WIN/LOSS scratch tally is not a class verdict and not a
board verdict.
