# n11 k260..k263 class-16957 scratches (3 WIN + 1 LOSS) + full chain k21..k259 rebuild (183/183 pins) + k259-end refresh - FORTY-SIXTH HOST (2026-12-01)

Forty-sixth host log. Three parts: (1) full independent
reconstruction of the what-if chain k21..k259 from the published k20
head of record plus the published lane-log rows, byte-compared against
every published chain-end pin this host could collect from main
(183 pins); (2) fresh class-16957 scratch measurements k260..k263
(the first four heads of the published k259-end worklist, measured
before this refresh was run: k260/k261 were pinned by the k254-end
refresh worklist, k262/k263 derive from this host's own k259-end
refresh worklist); (3) the k259-end hypothetical refresh (the first
refresh past k259; a k259-end refresh had not been run by any host at
this host's start). Non-commit pre-adoption scratch rows on the
what-if chain. NOTHING here adopts a row, consumes a verdict, or
claims a board outcome.

**Standard 11x11 empty board: UNKNOWN.** All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class: UNKNOWN.

## Part 1: chain full rebuild k21..k259 - all 183 collected pins byte-exact

Independent reconstruction: published k20 adoption-kit merged head
a6dfdd15... (6,928 data rows, sha-verified on fetch) plus the 239
published lane rows k21..k259, each inserted by numeric (lo,hi) key
into the header+rows serialization (k21-end 30db3ff3 reproduced
byte-exact on the first try as the serialization calibration; insert
pos 767 0-based). Serialization convention unchanged: the seven
29th-host `:2` rows (k103, k104, k105, k107, k108, k110, k111) enter
with hi=0; every other row enters with its actual hi; re-escalated
rows enter with their final-budget gate nodes (k44/k45 25M, k58/k63/
k64/k65/k80/k83/k88/k180 25M/30M as published).

Extraction corrections caught by the pin lattice during this host's
own draft passes (published values were never wrong; only this
host's draft): k180 nodes 24,761,799 (gate; a draft had picked up the
third_impl 28,982,245), k227 4,461,674 / k228 1,786,937 / k229
6,577,947 (a draft had repeated k226's 3,530,882 across k227..k229).
After these fixes every one of the 183 published chain-end pins this
host collected from main (k21..k259 range, including k41 SCEN
c49c0eb1, k129-end b77f5544, k187-end 531708c1, k213-end af3fc2c1,
k238-end 5a12a2ef, k252-end ce46e43f, k259-end 25c46001) reproduced
byte-exact. k42 dfba0a06 / k86 f7f8b2b2 (parallel-host private
serializations) are excluded from the comparison per the standing
convention; their rows enter this chain with this host's convention.

- k259-end rebuilt = 25c46001c3c7a331bb0cff4ef39d74937b7fc66060bf190f
  78bcfc8899b91d62 (7,167 rows, virtual WIN 314 / LOSS 6,853) -
  byte-exact match.

Environment rebuild, all from published bytes, sha-verified: zig
0.13.0 tarball d45312e6..., gate trio at commit 154f3b7a (root
9193f5b6..., micro 5976935d..., quarantine 2e36d694...), host_bin
build PASS (`zig c++ -std=c++20 -O2`), gate_runner.sh 9e483210...,
third_impl.js 08ea958f..., k18 calibration byte-exact (input csv
40a6aa78, full stdout 04975a19, result 2 / nodes 2,794,769 / wall_s
5, two passes identical).

## Part 2: k260..k263 class-16957 scratches

Protocol per row: true legal derived with third_impl.js `--legal=-1`
(matched the worklist advisory on all four rows), 15M standard
budget, 4 fresh-cold gate passes, node fields identical on all four;
third_impl pair (`--cap=15000000 --memo-power=22`), pair
node-identical, clean. Two independent implementations agree on every
result. All rows owner-pending, NOT adopted.

- **k260 = s5 541944 `1152921506754461696:264` legal 88**: input csv
  70378d6f. **LOSS(2), gate nodes 578,142 = 3.9%** (4/4 node-exact,
  raws a4bf70b1 x4 byte-identical, wall 1 s). third pair both
  LOSS(2) 670,950 / ttHits 346,718 / ttOverwrites 0, clean.
- **k261 = s5 545698 `1152921504606978560:264` legal 90**: input csv
  43177f26. **WIN(1), gate nodes 8,266,307 = 55.1%** (4/4
  node-exact, wall 16/18/19/18; raws bc09eaab x1 / 69cefb98 x2 /
  43b38025 x1 - wall-field-only variants). third pair both WIN(1)
  9,780,369 / ttHits 5,158,287 / ttOverwrites 5,586,068, clean.
- **k262 = s5 547061 `1152921504606879744:67110976` legal 90**:
  input csv 5bf9190c. **WIN(1), gate nodes 2,565,295 = 17.1%** (4/4
  node-exact, wall 5/4/5/4; raws 82487d4f x2 / 659ba849 x2 -
  wall-field-only variants). third pair both WIN(1) 2,960,341 /
  ttHits 1,591,046 / ttOverwrites 34,067, clean.
- **k263 = s5 548421 `1152921504606879744:34880` legal 89**: input
  csv e92b37ef. **WIN(1), gate nodes 5,368,753 = 35.8%** (4/4
  node-exact, wall 11/10/10/10; raws 22117863 x1 / 18f91c32 x3 -
  wall-field-only variants). third pair both WIN(1) 6,239,091 /
  ttHits 3,423,625 / ttOverwrites 2,058,274, clean.

The class-16957 series is now k239..k248, k250..k257, k259, k261,
k262, k263: twenty WIN scratch rows against three LOSS scratches
(k249, k258, k260), still all unadjudicated, so no class-level claim
follows; the WIN majority is a worklist-ordering artifact of
measurement order.

Virtual chain-end pins (owner-pending, nothing adopted):

- k260-end f08643262a86a52e7856efadfd6ef75c743618db7feb2153c28ced9c9
  2c3d9a7 (7,168 rows, virtual WIN 314 / LOSS 6,854)
- k261-end b68db64492f812ba69d9b1b65a188a156478ada60172a50e341c74b7
  884083c3 (7,169 rows, virtual WIN 315 / LOSS 6,854)
- k262-end e11a2f35f4352bfae236c6f24d0e83aeb1932cac0efaa56108cb7d85
  9ae90d4b (7,170 rows, virtual WIN 316 / LOSS 6,854)
- k263-end 449a6ef1b968b5878b0cbab3070fc65ce3da5bb89563fc5161708e7
  2ae0fe619 (7,171 rows, virtual WIN 317 / LOSS 6,854)

## Part 3: k259-end hypothetical refresh (two-run byte-identical)

Byte-clone of the published k22 premeasure refresh f306885e (all five
frozen inputs sha-verified on fetch: dependency graph 54f9c364...,
update8 b658290a..., independent.py 954d3a10..., evidence policy
78655e94..., quarantine 81d23160...); machine diff of the code region
against the published script shows exactly the two changed lines
(CACHE path, CACHE_SHA_EXPECTED = 25c46001...) plus the docstring
label, clone script sha256 61c03179.... Run twice, both runs
byte-identical: closure-classes 4b90faa1, per-root-coverage
f39f46e2, probe-worklist 06fa4ec2 (63,942 rows), refresh-summary
c11f6aad.

Conditional census (k248..k259 WIN rows are unadjudicated; deltas are
conditional on the owner upholding the WIN labels): unknown 34,127
(k254-end refresh) -> 34,115 (-12), excluded_now 393 -> 405 (+12),
all twelve flips are win-hit flips of the k255..k259 rows (k255/k256/
k257/k259 WIN; k258 LOSS flips nothing). free_now 39 / excluded 390
unchanged. closure_classes_first empty. **class 16957 unknown_now
30** (worklist head rows show class_unknown_now=30). joint greedy
41,005 -> 41,211 (unique_groups 2,115). worklist 63,950 -> 63,942.

Next worklist heads (k259-end refresh worklist, after this session
consumed probe_order 1-4 = k260..k263): k264 = s5 549792
`1152921504606978048:1288` legal 77, k265 = s5 550743
`1157425104234348544:264` legal 87 (all class 16957). A k263-end
refresh has not been run yet (next-session candidate; k260..k263 are
4 WIN-flip-eligible rows vs 1 LOSS, so the flip delta may be large,
all conditional on the owner's adjudication).

## Reminder

All scratch rows are pre-adoption measurements on the what-if chain.
WIN and LOSS here are experimental df-pn results pending the owner's
adjudication; nothing consumes a verdict and no board outcome is
claimed. The 11x11 empty board remains UNKNOWN; the twenty-vs-three
class-16957 WIN/LOSS scratch tally is not a class verdict and not a
board verdict.