# n11 k90..k99 class-13342 frontier LOSS pre-adoption scratches - TWENTY-EIGHTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurements of the worklist rows that
follow the published twenty-seventh-host k85..k89 block: k90..k94 are
the five class-13342 rows pinned by the published k87-end refresh
worklist (187e753f...), k95..k99 are the five rows pinned by this
host's own k94-end hypothetical refresh worklist (d324cf13...). Same
non-commit format as k43..k89. NOTHING here adopts a row, consumes a
verdict, or claims a board outcome; the k42..k89 WIN treatments stay
owner-pending (k33 precedent, WIN-stop rule) and the k90..k99 LOSS
measurements below are likewise pre-adoption scratches.

STANDING RECORD (unchanged): 11x11 empty board, 19 roots, two-stone
root {60,27}, third moves {100,108}; every closure class at every
point in this log is UNKNOWN; no verdict is consumed; nodes/wall
figures are bookkeeping; a 15M/30M result 0 is a budget cutoff and
not a verdict of any kind.

## Situation at HEAD

This host (twenty-eighth) started after the published twenty-seventh
host log (672b21fd). Latest main re-fetched immediately before this
push (fast-lane K1482..K1487 renumbering commits in between; paths
non-overlapping with this log). None of k90..k99 was published by any
host at push time.

## Headline result: the class-13342 frontier is measuring LOSS

All ten rows measured on this host are **LOSS(2)** - the first
non-WIN measurements of the k-chain era since k41 (the k42..k89
block was all WIN). Each row is a 5-stone S5 child serving the
rank-1 class 13342 (or sibling classes); result 2 means the fixed
first player LOSES from that position under the pinned corpus
semantics. A LOSS label is not a win-hit and does NOT flip any
owner S4 class from unknown to excluded_now (the refresh-script
docstring precedent); the hypothetical deltas below only remove
the measured key from the unknown-children sets of its owner
classes. All ten results are two-implementation (C++ scrutiny
gate + third_impl.js) and every row is 4/4 node-exact.

## Measurements (all two-implementation, all LOSS(2))

All runs: gate `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`, FOUR
fresh-cold passes (one process per pass), every pass resolved
inside the 15M budget (no cutoffs, no escalations on this host).
third_impl.js pair: `--cap=400000000 --wallcap=260
--memo-power=22`, TWO cold passes, both runs node-identical.

- k90 = s5 403418 `1188950301642588192:1` legal 90. input csv
  sha256 f36a581f... . FOUR passes
  `replay,0,5,90,0,15000000,2,4756994,<wall>,1188950301642588192,1`
  - **LOSS(2), nodes 4,756,994 = 31.7%**, 4/4 node-exact, wall_s
  9/9/8/9 straddle (raws 7853bf3e... x3 / aa466b35... x1 - wall_s
  variant). **GATE-PASS `90,15000000,2,4756994`**. third pair:
  both LOSS(2), nodes 5,498,094, expansions 3,118,935, ttOverwrites
  1,362,691, legal 90 == 90 clean, pair node-identical (wall
  16.16/16.96 s).
- k91 = s5 420603 `1188950301642588194:0` legal 93. input sha256
  f5bc8399... . FOUR passes
  `replay,0,5,93,0,15000000,2,8937574,<wall>,1188950301642588194,0`
  - **LOSS(2), nodes 8,937,574 = 59.6%**, 4/4 node-exact, wall_s
  17/17/18/17 (raws 0ca65c1f... x3 / 436341cd... x1). **GATE-PASS
  `93,15000000,2,8937574`**. third pair: LOSS(2), nodes 10,390,867,
  expansions 5,575,937, ttOverwrites 6,196,563, legal 93 == 93 clean
  (wall 31.48/30.25 s).
- k92 = s5 420631 `1188950301642588704:0` legal 99. input sha256
  3cd2a917... . FOUR passes ALL raw byte-identical (all four raws
  d0073f41..., wall_s 17 on all four)
  `replay,0,5,99,0,15000000,2,9082839,17,1188950301642588704,0` -
  **LOSS(2), nodes 9,082,839 = 60.6%**. **GATE-PASS
  `99,15000000,2,9082839`**. third pair: LOSS(2), nodes 10,724,133,
  expansions 5,693,839, ttOverwrites 6,529,829, legal 99 == 99 clean
  (wall 31.31/31.93 s).
- k93 = s5 424940 `1188950301642588196:0` legal 89. input sha256
  9bdac7fb... . FOUR passes ALL raw byte-identical (a24c806b...,
  wall_s 5) - **LOSS(2), nodes 2,840,626 = 18.9%**. **GATE-PASS
  `89,15000000,2,2840626`**. third pair: LOSS(2), nodes 3,240,509,
  expansions 1,866,447, ttOverwrites 69,423, legal 89 == 89 clean
  (wall 9.90/10.02 s).
- k94 = s5 425010 `1188950301642588448:0` legal 88. input sha256
  76e45a48... . FOUR passes ALL raw byte-identical (018e9860...,
  wall_s 14) - **LOSS(2), nodes 7,691,957 = 51.3%**. **GATE-PASS
  `88,15000000,2,7691957`**. third pair: LOSS(2), nodes 8,903,277,
  expansions 4,847,453, ttOverwrites 4,708,997, legal 88 == 88 clean
  (wall 25.77/25.88 s).
- k95 = s5 429122 `1188950301642588200:0` legal 93. input sha256
  92c0d75b... . FOUR passes ALL raw byte-identical (09854c21...,
  wall_s 7) - **LOSS(2), nodes 3,678,570 = 24.5%**. **GATE-PASS
  `93,15000000,2,3678570`**. third pair: LOSS(2), nodes 4,208,246,
  expansions 2,354,226, ttOverwrites 399,002, legal 93 == 93 clean
  (wall 12.74/12.53 s).
- k96 = s5 429212 `1188950301642588320:0` legal 98. input sha256
  5b782ac6... . FOUR passes node-exact, wall_s 18/19 (raws
  151f1d6a... x3 / 1a77617c... x1) - **LOSS(2), nodes 9,630,375 =
  64.2%**. **GATE-PASS `98,15000000,2,9630375`**. third pair:
  LOSS(2), nodes 11,265,385, expansions 5,985,697, ttOverwrites
  7,071,081, legal 98 == 98 clean (wall 32.09/32.00 s).
- k97 = s5 433235 `1188950301642588256:0` legal 91. input sha256
  cd433a07... . FOUR passes ALL raw byte-identical (179bb7d4...,
  wall_s 8) - **LOSS(2), nodes 4,339,560 = 28.9%**. **GATE-PASS
  `91,15000000,2,4339560`**. third pair: LOSS(2), nodes 5,024,817,
  expansions 2,823,103, ttOverwrites 952,981, legal 91 == 91 clean
  (wall 14.82/14.83 s).
- k98 = s5 436911 `1188950301644685344:0` legal 92. input sha256
  55197c41... . FOUR passes ALL raw byte-identical (1e3dbb52...,
  wall_s 12) - **LOSS(2), nodes 6,491,358 = 43.3%**. **GATE-PASS
  `92,15000000,2,6491358`**. third pair: LOSS(2), nodes 7,615,215,
  expansions 4,118,742, ttOverwrites 3,421,678, legal 92 == 92 clean
  (wall 22.51/23.17 s).
- k99 = s5 440454 `1188950301642592288:0` legal 84. input sha256
  b9b4c566... . FOUR passes ALL raw byte-identical (7af95598...,
  wall_s 2) - **LOSS(2), nodes 1,532,532 = 10.2%**. **GATE-PASS
  `84,15000000,2,1532532`**. third pair: LOSS(2), nodes 1,751,623,
  expansions 1,010,603, ttOverwrites 336, legal 84 == 84 clean
  (wall 5.40/5.61 s).

Runner disclosure: the published gate_runner.sh (9e483210...) was
invoked once per row with the expected-fields argument pinned from
that row's p1 pass on this host (there is no published raw for a
new row); its 2-pass determinism check consumed the p1/p2 raws of
the four fresh-cold passes above. The four passes were four
separate processes (fresh-cold), matching the k16-era drive
protocol; the runner's "(published-raw node-exact)" wording in
gate-status.log is its fixed template, not a claim about a
pre-existing publication.

## Environment reconstruction (all from published bytes, sha-verified)

- zig 0.13.0 tarball d45312e6... verified; gate sources trio at
  commit 154f3b7a: root 9193f5b6... (kyouen_dfpn_root.cpp), micro
  5976935d... (kyouen_residual_micro.hpp), quarantine 2e36d694...
  (n11_s5_quarantine.hpp), sha256-verified after raw fetch; built
  `zig c++ -std=c++20 -O2` (host binary 8149d589... bookkeeping).
  gate_runner.sh 9e483210... (published k08 cppgate kit) and
  third_impl.js 08ea958f... (published k06 thirdimpl kit)
  sha-verified; kit layout honored (runner in `scripts/`, kit root
  one level up).
- k18 calibration replayed byte-exactly on the first attempt:
  input csv 40a6aa78... regenerated from the published k18 key
  1152921504606848033:268435456 legal 88; full stdout sha256
  04975a19... including wall_s 5; k18 result 2 / nodes 2,794,769.
- hand-merge: k16 head a0aeb868... (repo k16 adoption kit merged
  cache, byte-identical raw fetch) + k17..k20 increments from the
  published adoption-kit increment cache files + k21..k41 rows
  extracted verbatim from the published adoption-premeasure logs
  (per-row unique (lo,hi); the k25 log quotes the k24 row and was
  disambiguated by key) + k42..k45 verbatim from the published
  reescalation scratch logs + k46..k89 constructed as
  `s5verdict,<lo>,<hi>,5,1,<gate-nodes>` from the published lane-log
  measurements, all inserted in (lo,hi) sorted order. ALL published
  intermediate pins reproduced byte-exactly on this host: the 25
  k17..k41 pins (k17 5d4106a5 through k40 4abc60ee), k41 SCEN
  c49c0eb1 (6,949 rows), all 31 k50..k80 chain pins (k50 4b8af76b
  through k80 0095b862, 6,988 rows), k84-end c46c3d3e (6,992 rows),
  and k87-end f7e67f3d (6,995 rows) - 58 published pins in total
  (cross-host serialization consistency PASS). One transcription
  slip (k75 nodes typed 5807791 for 5800791) was caught by the
  k75-end pin check and corrected before any use; the corrected row
  reproduces the published k75-end pin fa366389 byte-exactly.
- Hypothetical chain-end caches beyond k87-end (owner-pending, this
  host): k88-end 6ffc9440... (6,996 rows), k89-end 64b49ee4...
  (6,997), k90-end fd11b34b... (6,998), k91-end 1a616e12... (6,999),
  k92-end 4ad4bbd6... (7,000), k93-end 32f7f8a0... (7,001), k94-end
  a2c10219... (7,002, full sha256
  a2c1021905d36e38d9f4df8fc14eb6dd0a0ae11a7886352994a3dda8224d233c),
  k95-end edf1f782... (7,003), k96-end 865ec0ce... (7,004), k97-end
  bce51ad7... (7,005), k98-end 041dc5dc... (7,006), k99-end
  92c5232e... (7,007 rows - the hypothetical chain first crossed
  7,000 rows on this host).

## Offline measurer (calibrated, owner-pending)

Reimplemented from the frozen graph 54f9c364... and the frozen
update8 receipts b658290a...: known-verdict filter = merged-chain
cache rows UNION the update8 receipt verdicts (twentieth-host rem
definition); owner union = s4_cost membership (nineteenth-host
lesson, NOT mask containment); rem = cost children with verdict
None, including the measured key itself; direct frame = cost child
whose combined 121-bit mask CONTAINS the class mask (Python int,
exact beyond 2^53). Calibrated against the published twenty-seventh
host k88/k89 owner unions and cost/direct frames:
**k88 union [5671, 5683, 6358, 13342] (102/55, 92/44, 98/50, 50/35)
and k89 union [8714, 8727, 9316, 13342] (107/63, 98/55, 100/56,
49/34) - both full-frame PASS.**

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN + hypothetical rows k42..k89 (WIN,
owner-pending) + this host's k90..k99 rows (LOSS, as measured).
Measured with the calibrated offline measurer; a LOSS row only
removes the key from unknown-children sets.

- **k90 owner union = [11551, 11564, 12087, 13342]**. class 11551:
  cost 111 -> 110, direct 68 -> 68 non-drop. class 11564: cost 97
  -> 96, direct 66 -> 65 (k90 direct). class 12087: cost 103 ->
  102, direct 63 -> 62 (k90 direct). class 13342: cost 48 -> 47,
  direct 33 -> 32 (k90 direct).
- **k91 owner union = [12374, 12400, 12746, 13342]**. class 12374:
  109 -> 108, direct 37 -> 36 (k91 direct). class 12400: 103 ->
  102, direct 41 -> 40 (k91 direct). class 12746: 110 -> 109,
  direct 36 -> 36 non-drop. class 13342: 47 -> 46, direct 32 -> 31
  (k91 direct).
- **k92 owner union = [12375, 12401, 13342, 13346]**. class 12375:
  111 -> 110, direct 56 -> 55 (k92 direct). class 12401: 108 ->
  107, direct 71 -> 70 (k92 direct). class 13342: 46 -> 45, direct
  31 -> 30 (k92 direct). class 13346: 112 -> 111, direct 75 -> 74
  (k92 direct).
- **k93 owner union = [12470, 12494, 13163, 13342]**. class 12470:
  102 -> 101, direct 32 -> 31 (k93 direct). class 12494: 99 -> 98,
  direct 38 -> 37 (k93 direct). class 13163: 108 -> 107, direct 38
  -> 38 non-drop. class 13342: 45 -> 44, direct 30 -> 29 (k93
  direct).
- **k94 owner union = [12471, 12495, 13342, 13345]**. class 12471:
  99 -> 98, direct 45 -> 44 (k94 direct). class 12495: 103 -> 102,
  direct 60 -> 59 (k94 direct). class 13342: 44 -> 43, direct 29
  -> 28 (k94 direct). class 13345: 112 -> 111, direct 69 -> 68
  (k94 direct).
- **k95 owner union = [12564, 12590, 13324, 13342]**. class 12564:
  109 -> 108, direct 37 -> 36 (k95 direct). class 12590: 103 ->
  102, direct 44 -> 43 (k95 direct). class 13324: 109 -> 108,
  direct 42 -> 42 non-drop. class 13342: 43 -> 42, direct 28 ->
  27 (k95 direct).
- **k96 owner union = [12565, 12591, 13342, 13344]**. class 12565:
  110 -> 109, direct 47 -> 46 (k96 direct). class 12591: 108 ->
  107, direct 59 -> 58 (k96 direct). class 13342: 42 -> 41, direct
  27 -> 26 (k96 direct). class 13344: 112 -> 111, direct 65 -> 64
  (k96 direct).
- **k97 owner union = [12658, 12681, 13342, 13343]**. class 12658:
  101 -> 100, direct 38 -> 37 (k97 direct). class 12681: 104 ->
  103, direct 51 -> 50 (k97 direct). class 13342: 41 -> 40, direct
  26 -> 25 (k97 direct). class 13343: 111 -> 110, direct 58 -> 57
  (k97 direct).
- **k98 owner union = [12747, 12781, 13342, 13352]**. class 12747:
  104 -> 103, direct 54 -> 53 (k98 direct). class 12781: 108 ->
  107, direct 78 -> 77 (k98 direct). class 13342: 40 -> 39, direct
  25 -> 24 (k98 direct). class 13352: 112 -> 111, direct 76 -> 75
  (k98 direct).
- **k99 owner union = [12833, 12857, 13342]** (membership 3).
  class 12833: 98 -> 97, direct 32 -> 31 (k99 direct). class 12857:
  55 -> 54, direct 40 -> 39 (k99 direct). class 13342: 39 -> 38,
  direct 24 -> 23 (k99 direct).

The rank-1 class 13342 unknown-children cost fell 50 -> 38 under
the ten hypothetical rows (twenty-seventh host k87-end baseline
50); every one of the ten rows is a direct child of 13342.

## Refresh runs (read-only planning; clones of the published k22 script f306885e...)

Three-region clones (docstring / CACHE path / expected cache sha
only). All five planning inputs sha-pinned and verified (graph
54f9c364 / update8 b658290a / board 954d3a10 / policy 78655e94 /
quarantine 81d23160).

**Cross-host validation first**: the clone pointed at the
reconstructed hypothetical k87-end cache f7e67f3d... reproduced the
published twenty-seventh-host k87-end refresh outputs
byte-exactly - closure-classes ab53ca03..., per-root-coverage
ce07a738..., probe-worklist 187e753f... (64,138 data rows) - and
two runs were byte-identical (summary differs only in the
host-relative pin path, eighteenth/nineteenth-host precedent).

**k94-end hypothetical refresh** (cache a2c10219..., 7,002 rows),
two runs, all four outputs byte-identical: closure-classes
0251ac28..., per-root-coverage b69d8df3..., probe-worklist
d324cf13... (64,131 data rows), summary f7909610... . Census:
unknown 34,194 (k87-end 34,201; the k88/k89 WIN rows flip 7 owner
classes to excluded_now, excluded_now 319 -> 326, excluded 390,
free_now 39); closure ladder 794 unchanged; closure_classes_first
EMPTY (13342 stays rank-1 with unknown_now 43 - independently
equal to the measurer's k94-end class-13342 cost 43); joint greedy
41,058 -> 41,055; frozen update8 resolved 381 unchanged
(remaining_now 31,275); worklist 64,138 -> 64,131 (-7 for the 7
rows k88..k94). Next candidates pinned: k95 = s5 429122
`1188950301642588200:0` legal 93, k96 = s5 429212
`1188950301642588320:0` legal 98, k97 = s5 433235
`1188950301642588256:0` legal 91, k98 = s5 436911
`1188950301644685344:0` legal 92, k99 = s5 440454
`1188950301642592288:0` legal 84 (all serving class 13342).

**k99-end hypothetical refresh** (cache 92c5232e..., 7,007 rows),
two runs, all four outputs byte-identical: closure-classes
b7697372..., per-root-coverage 07f0a5b5..., probe-worklist
22f63c77... (64,124 data rows), summary c0b247b1... . Census:
unknown 34,194 / excluded_now 326 / excluded 390 / free_now 39
(LOSS rows flip nothing); closure ladder 794; closure_classes_first
EMPTY (13342 rank-1 unknown_now 38 - again equal to the measurer's
k99-end class-13342 cost 38); joint greedy 41,054; **frozen update8
resolved 381 -> 382, remaining_now 31,275 -> 31,274** (one of the
k95..k99 keys is in the frozen update8 baseline requirement - the
first lane row to touch that set since k89); worklist 64,131 ->
64,125 (six fewer rows for five measured rows - the extra
departure is a worklist re-ranking effect reported as measured,
not investigated further on this host). Next candidates pinned:
k100 = s5 440471 `1188950301643636768:0` legal 89, k101 = s5
443828 `1188950301642596384:0` legal 85, k102 = s5 443913
`1188950301643112480:0` legal 91, k103 = s5 447151
`1188950301642604576:0` legal 83, k104 = s5 447245
`1188950301642850336:0` legal 87 (all serving class 13342,
class_unknown_now 38).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure
class (13342, 5343 and all others): UNKNOWN. Nodes and wall_s are
bookkeeping, never verdicts. The ten LOSS rows must NOT be folded
into any adoption or certificate before the chain owner's ruling;
the hypothetical deltas, chain-end caches, and refresh numbers
above are what-if measurements of that mechanism, not coverage
claims. The WIN-stop ruling for the whole k42..k89 block stays
with the chain owner.

## Reproducibility

Gate invocation `--exact-replay=<csv>` with
`--exact-replay-budget=15000000` and `--n=11 --memo=22 --only=5
--exact-order=count`. Working tree /home/user/lane88/ may be lost
to env reset; every pin needed to rebuild this session is in the
published logs and this one (zig 0.13.0 d45312e6, trio 154f3b7a at
cpp/solvers, runner 9e483210, third 08ea958f, k18 calibration input
40a6aa78 / stdout 04975a19, k16 head a0aeb868, the k17..k41 rows
in the published adoption/premeasure logs, the k42..k89 gate-nodes
in the published lane logs, the five refresh planning inputs as
pinned above, refresh script f306885e).
