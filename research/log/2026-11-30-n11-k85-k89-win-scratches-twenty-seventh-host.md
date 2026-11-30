# n11 k85..k89 WIN pre-adoption scratches - TWENTY-SEVENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurements of the worklist rows that
follow the published twenty-sixth-host k81..k84 block: k85 =
`1152921504606851072:4228` legal 93 (s5 199737), k86 =
`1152921504606855168:4228` legal 95 (s5 199738), k87 =
`1152921504606863360:4228` legal 95 (s5 199739), and - after the
k87-end refresh re-ranked the frontier - the first two rows of the new
class-13342 worklist head: k88 = `3494793310856282144:0` legal 79
(s5 209134), k89 = `5800636320069976096:0` legal 87 (s5 311233).
Same non-commit format as k43..k84. NOTHING here adopts a row,
consumes a verdict, or claims a board outcome; the k42..k89 WIN
treatments and every hypothetical below stay owner-pending (k33
precedent, WIN-stop rule).

STANDING RECORD (unchanged): 11x11 empty board, 19 roots, two-stone
root {60,27}, third moves {100,108}; every closure class at every
point in this log is UNKNOWN; no verdict is consumed; nodes/wall
figures are bookkeeping; a 15M/30M result 0 is a budget cutoff and
not a verdict of any kind.

## Situation at HEAD

This host (twenty-seventh) started after the published
twenty-sixth-host log (89f9fb5f). Latest main re-fetched immediately
before this push. The measurement kit survived the environment
restart on this host (gate_bin cdf5f039 bookkeeping, runner 9e483210,
third_impl.js 08ea958f, all sha-verified; k18 calibration
byte-reproduction had passed earlier in this lane).

## Measurements (all two-implementation, all WIN)

- k85 input csv sha256 36213ee6... . 15M: four passes
  `replay,0,5,93,0,15000000,1,8976982,<wall>,1152921504606851072,4228` -
  **WIN(1), nodes 8,976,982 = 59.8% of budget**, 4/4 node-exact, wall_s
  17/18 straddle (raws f5b3690b... x1 / 207f470c... x3 - wall_s
  variant). **GATE-PASS `93,15000000,1,8976982`**. third_impl.js pair:
  both WIN(1), nodes 10,672,229, expansions 5,526,054, ttOverwrites
  6,477,925, legal 93 == 93 clean, pair node-identical (wall
  30.69/31.72 s).
- k86 input csv sha256 7fa4605a... . 15M four-pass result 0 cutoff
  (budget bookkeeping, no verdict). 30M reescalation: four passes
  `replay,0,5,95,0,30000000,1,16685872,34,1152921504606855168,4228` -
  **WIN(1), nodes 16,685,872 = 55.6%**, 4/4 raw byte-identical
  (all four raws f7924072..., wall_s 34 on all four). **GATE-PASS
  `95,30000000,1,16685872`**. third pair: both WIN(1), nodes
  19,952,660, expansions 9,981,076, ttOverwrites 15,758,356, legal
  95 == 95 clean, pair node-identical (wall 57.10/56.25 s).
- k87 input csv sha256 36cb283f... . 15M: four passes
  `replay,0,5,95,0,15000000,1,13227570,<wall>,1152921504606863360,4228` -
  **WIN(1), nodes 13,227,570 = 88.2%**, 4/4 node-exact, wall_s 26/27
  straddle (raws c9a48f64... x2 / f64ee864... x2 - wall_s variant).
  **GATE-PASS `95,15000000,1,13227570`**. third pair: both WIN(1),
  nodes 15,798,996, expansions 8,002,247, ttOverwrites 11,604,692,
  legal 95 == 95 clean, pair node-identical (wall 44.93/43.98 s).
- k88 (first row of the post-5343 class-13342 worklist head) input
  csv sha256 d083f5c3... . 15M: four passes
  `replay,0,5,79,0,15000000,1,4589084,<wall>,3494793310856282144,0` -
  **WIN(1), nodes 4,589,084 = 30.6%**, 4/4 node-exact, wall_s 8/9
  straddle (raws eb68f50c... x3 / a2708927... x1 - wall_s variant).
  **GATE-PASS `79,15000000,1,4589084`** (two fresh runner
  invocations). third pair: both WIN(1), nodes 5,303,699,
  expansions 2,988,749, ttOverwrites 1,192,574, legal 79 == 79 clean,
  pair node-identical (wall 16.00/15.94 s).
- k89 input csv sha256 1ccab12c... . 15M: four passes
  `replay,0,5,87,0,15000000,1,10672931,<wall>,5800636320069976096,0` -
  **WIN(1), nodes 10,672,931 = 71.2%**, 4/4 node-exact, wall_s 21/22
  straddle (raws ab7babf5... x3 / 3a4fb6e5... x1 - wall_s variant).
  **GATE-PASS `87,15000000,1,10672931`** (two fresh runner
  invocations). third pair: both WIN(1), nodes 12,711,201,
  expansions 6,917,024, ttOverwrites 8,516,897, legal 87 == 87 clean,
  pair node-identical (wall 37.79/37.60 s).

## Chain reconstruction (cross-host serialization PASS)

Re-merged from scratch on this host: k16 head a0aeb868... (6,924 rows,
byte-exact) + k17..k20 increments + k21..k41 log rows (all 25
intermediate pins reproduced byte-exactly, k17 5d4106a5 through
k41 SCEN c49c0eb1, 6,949 rows) + k42..k45 verbatim reescalation rows
+ k46..k80 replay rows (all 31 chain pins reproduced byte-exactly,
k50 4b8af76b through k80 0095b862, 6,988 rows) + k81..k84 rows
(k84-end c46c3d3e, 6,992 rows) + the three new rows above: **k87-end
hypothetical cache sha256 f7e67f3d... (6,995 rows)**. 56 published
pins reproduced in total on this host.

## Offline measurer (calibrated, owner-pending)

Re-derived on this host from the frozen graph 54f9c364... and the
frozen update8 receipts b658290a...: known = merged-chain cache rows
UNION the update8 receipt verdicts (twentieth-host rem definition),
owner union = s4_cost membership, direct frame = cost child whose
121-bit mask CONTAINS the class mask (mask[0] | (mask[1] << 64),
Python int exact). Calibrated against the published k73 step
(union [5343, 5371, 5378, 29206]; 5343 cost 15 direct 1, 5371 108/65,
5378 111/66, 29206 109/57) and ALL published k81..k84 unions and
cost/direct frames - full-frame calibration PASS.

## Hypothetical closure implications (owner-pending; NOT adopted)

- **k85 owner union = [5343, 5357, 5392, 28424]**. class 5357: cost
  108 -> 107, direct 62 -> 62 non-drop. class 5392: cost 109 -> 108,
  direct 79 -> 79 non-drop. class 28424: cost 116 -> 115, direct
  60 -> 59 (k85 direct). **class 5343: cost 3 -> 2 - FORTY-FOURTH
  consecutive hypothetical class-5343 WIN (k42..k85)**.
- **k86 owner union = [5343, 5361, 5391, 28814]**. class 5361: cost
  110 -> 109, direct 65 -> 65 non-drop. class 5391: cost 111 -> 110,
  direct 76 -> 76 non-drop. class 28814: cost 116 -> 115, direct
  60 -> 59 (k86 direct). **class 5343: cost 2 -> 1 - FORTY-FIFTH**.
- **k87 owner union = [5343, 5365, 5390, 29140]**. class 5365: cost
  110 -> 109, direct 65 -> 65 non-drop. class 5390: cost 111 -> 110,
  direct 70 -> 70 non-drop. class 29140: cost 116 -> 115, direct
  60 -> 59 (k87 direct). **class 5343: cost 1 -> 0 - FORTY-SIXTH
  consecutive hypothetical class-5343 WIN (k42..k87): the
  hypothetical class-5343 cost set is EXHAUSTED at k87-end** (54
  children, all measured WIN or base-cache/receipt-known; still
  owner-pending, no class status is flipped here).
- **k88 owner union = [5671, 5683, 6358, 13342]** (first
  post-5343-block row). class 5671: cost 102 -> 101, direct 55 -> 55
  non-drop. class 5683: cost 92 -> 91, direct 44 -> 43 (k88 direct).
  class 6358: cost 98 -> 97, direct 50 -> 49 (k88 direct). class
  13342: cost 50 -> 49, direct 35 -> 34 (k88 direct).
- **k89 owner union = [8714, 8727, 9316, 13342]**. class 8714: cost
  107 -> 106, direct 63 -> 63 non-drop. class 8727: cost 98 -> 97,
  direct 55 -> 54 (k89 direct). class 9316: cost 100 -> 99, direct
  56 -> 55 (k89 direct). class 13342: cost 49 -> 48, direct 34 -> 33
  (k89 direct).

## k87-end refresh (read-only planning; two runs byte-identical)

Clone of the published refresh-premeasure-k22-415110.py (f306885e...)
with only the docstring, the CACHE path, and CACHE_SHA_EXPECTED
changed (cache = the hypothetical k87-end chain f7e67f3d... above).
All five planning inputs sha-pinned and reproduced (graph 54f9c364,
update8 b658290a, board 954d3a10, policy 78655e94, quarantine
81d23160). Run twice: all four outputs byte-identical across runs
(closure-classes ab53ca03..., per-root-coverage ce07a738...,
probe-worklist 187e753f..., refresh-summary 3ee4eca3...).

- census: unknown 34,201 (k84-end 34,210, -9 = 3 rows x 3 owner
  classes), excluded_now 319 (k84-end 310, +9), excluded 390,
  free_now 39 (all 39 Board-verified free).
- closure ladder 794 classes (k84-end 795, -1: class 5343 left the
  closure ranking - its unknown_now hit 0 under the hypothetical
  k85..k87 WINs); closure_classes_first now EMPTY (k84-end had 5343
  rank-1 unknown_now 3).
- joint greedy union 41,058 (k84-end 40,943; owner-pending
  bookkeeping), unique groups 2,115.
- frozen update8 refresh: resolved 381 (k84-end 378, +3),
  groups_free_now 131, remaining_now 31,275.
- worklist 64,138 rows (k84-end 64,141, -3).
- **frontier transition: the worklist head moved off the exhausted
  199733..199739 (4228-block) onto class 13342 (class_unknown_now
  50)**. Next candidates pinned by this refresh: k90 = s5 403418
  `1188950301642588192:1` legal 90, k91 = s5 420603
  `1188950301642588194:0` legal 93, k92 = s5 420631
  `1188950301642588704:0` legal 99, k93 = s5 424940
  `1188950301642588196:0` legal 89, k94 = s5 425010
  `1188950301642588448:0` legal 88 (all serving class 13342,
  membership_class_count 4).

## k84-end cross-check (independent verification PASS)

Before the k87-end run, the same cloned refresh was run once against
the k84-end hypothetical chain cache c46c3d3e... (6,992 rows): all
three published twenty-sixth-host k84-end pins reproduced
byte-exactly on this host - closure-classes 463f44c6...,
per-root-coverage f4480ecd..., probe-worklist d4821966... (64,141
rows). This cross-validates the reconstructed chain, the graph and
update8 inputs, and the cloned script end-to-end.

## Disclosure

k85..k87 were measured in the earlier segment of this same lane
session (before a conversation compaction); k88..k89, the chain
re-merge, the measurer re-derivation, the refresh runs, and the
k84-end cross-check were executed after it on the surviving kit. No
row is adopted; the WIN-stop ruling for the whole k42..k89 block
stays with the chain owner. The standard 11x11 empty-board outcome
remains UNKNOWN; nothing in this log changes that.
