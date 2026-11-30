# n11 k74 (1171516445255794688:8) + k75..k78 (4228-block) + k79/k80 WIN pre-adoption scratches - TWENTY-FIFTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurements of the seven worklist rows
pinned by the published twenty-fourth-host k73-end refresh worklist
(c88a0dc1...): k74 = `1171516445255794688:8` legal 93 (membership 3 aside
from the rank-1 class), k75 = `1152921504606847008:4228` legal 88, k76 =
`1152921513196781568:4228` legal 90, k77 = `1152921521786716160:4228`
legal 86, k78 = `1152921642045800448:4228` legal 84, and (from this host's
own k78-end hypothetical refresh worklist) k79 = `1152921779484753920:4228`
legal 78 and k80 = `1152921504611041280:4228` legal 92. Same non-commit
format as k43..k73. NOTHING here adopts a row, consumes a verdict, or
claims a board outcome; the k42..k80 WIN treatments and every hypothetical
below stay owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

This host (twenty-fifth) reconstructed the whole measurement environment
from published bytes starting after the published k69..k73 log (8662ac33).
During the session the parallel fast lane landed finite-geometry commits
(2-ovoid / K1475 / K1476 / K1477 / vendored OR-Tools removal etc., latest
main 493db4a9 at push time); paths non-overlapping with this log, no
collision. Latest main re-fetched immediately before this push; none of
k74..k80 was published by any host at push time (search_code check for
path:research/log k74 returned only the twenty-fourth-host k69..k73 log).

## Measurements (all two-implementation, all WIN)

- k74 input csv `target,0,5,1171516445255794688,8,93,0,0,0,0,0`
  sha256 cad9fbe4... . 15M: ALL FOUR
  `replay,0,5,93,0,15000000,1,10283599,<wall>,1171516445255794688,8` -
  **WIN(1), nodes 10,283,599 = 68.6% of budget**, 4/4 node-exact, wall_s
  20/20/19/19 straddle (raws ddd8310b... x2 / 1f6c682a... x2 - wall_s
  variant). **GATE-PASS `93,15000000,1,10283599`**. third_impl.js pair:
  both WIN(1), nodes 12,153,804, ttHits 6,295,384, ttOverwrites 7,959,500,
  legal 93 == 93 clean, pair node-identical (wall 34.43/33.05 s). The
  anticipated 15M-exceed for the hi=8 row of the 1171516445255794688 family
  (k61/k62/k66/k67/k69 precedent) did NOT materialize.
- k75 input csv sha256 e77a0857... . 15M: ALL FOUR
  `replay,0,5,88,0,15000000,1,5800791,<wall>,1152921504606847008,4228` -
  **WIN(1), nodes 5,807,791 = 38.7%**, 4/4 node-exact, wall_s 11/11/11/10
  straddle (raws 89dfce66... x3 / 27e8c57f...). **GATE-PASS
  `88,15000000,1,5800791`**. third pair: both WIN(1) nodes 6,797,666 /
  ttHits 3,614,670 / ttOverwrites 2,607,881 / legal 88 == 88 clean
  (wall 19.21/19.04 s).
- k76 input csv sha256 8f75aec9... . 15M: ALL FOUR
  `replay,0,5,90,0,15000000,1,12069965,<wall>,1152921513196781568,4228` -
  **WIN(1), nodes 12,069,965 = 80.5%**, 4/4 node-exact, wall_s 24/23/23/24
  straddle (raws 56fa0903... x2 / 97ccfc1c... x2). **GATE-PASS
  `90,15000000,1,12069965`**. third pair: both WIN(1) nodes 14,412,813 /
  ttHits 7,582,242 / ttOverwrites 10,218,509 / legal 90 == 90 clean
  (wall 40.95/43.17 s).
- k77 input csv sha256 6c292559... . 15M: ALL FOUR
  `replay,0,5,86,0,15000000,1,9219778,<wall>,1152921521786716160,4228` -
  **WIN(1), nodes 9,219,778 = 61.5%**, 4/4 node-exact, wall_s 18/18/19/18
  straddle (raws 2a2ccce1... x3 / 486a3419...). **GATE-PASS
  `86,15000000,1,9219778`**. third pair: both WIN(1) nodes 10,904,035 /
  ttHits 5,884,535 / ttOverwrites 6,709,731 / legal 86 == 86 clean
  (wall 31.92/31.50 s).
- k78 input csv sha256 f8a22a39... . 15M: ALL FOUR
  `replay,0,5,84,0,15000000,1,12371943,<wall>,1152921642045800448,4228` -
  **WIN(1), nodes 12,371,943 = 82.5%**, 4/4 node-exact, wall_s 24/24/25/24
  straddle (raws 5debe515... x3 / 6a1dcb19...). **GATE-PASS
  `84,15000000,1,12371943`**. third pair: both WIN(1) nodes 14,662,004 /
  ttHits 7,859,885 / ttOverwrites 10,467,700 / legal 84 == 84 clean
  (wall 41.43/41.02 s).
- k79 input csv sha256 89d80581... . 15M: ALL FOUR raw byte-identical
  (all four raws b0f6dfe8..., wall_s 3 on all four)
  `replay,0,5,78,0,15000000,1,2185149,3,1152921779484753920,4228` -
  **WIN(1), nodes 2,185,149 = 14.6%**. **GATE-PASS
  `78,15000000,1,2185149`**. third pair: both WIN(1) nodes 2,503,964 /
  ttHits 1,397,082 / ttOverwrites 7,546 / legal 78 == 78 clean
  (wall 6.93/6.95 s).
- k80 input csv sha256 1a3bfab0... . 15M: ALL FOUR result 0, nodes
  15,000,000 - budget cutoff (k44/k58/k63..k66/k69 precedent), raws
  d61e6aa4... x1 / ef04f84e... x3 (wall 30/29). 30M reescalation: ALL FOUR
  `replay,0,5,92,0,30000000,1,16230465,<wall>,1152921504611041280,4228` -
  **WIN(1), nodes 16,230,465 = 54.1% of the 30M budget**, 4/4 node-exact,
  wall_s 31/31/32/31 straddle (raws 69801604... x3 / 3ee6077c...).
  **GATE-PASS `92,30000000,1,16230465`**. third pair: both WIN(1) nodes
  19,721,784 / ttHits 10,022,029 / ttOverwrites 15,527,480 / legal 92 ==
  92 clean (wall 54.80/53.94 s).

## Environment reconstruction (all from published bytes, sha-verified)

- zig 0.13.0 tarball d45312e6... verified; gate sources trio at commit
  154f3b7a: root 9193f5b6... (kyouen_dfpn_root.cpp), micro 5976935d...
  (kyouen_residual_micro.hpp), quarantine 2e36d694... (n11_s5_quarantine.hpp),
  sha256-verified after download (raw CDN fetch); built `zig c++ -std=c++20
  -O2` (host binary 7456ffae... bookkeeping). gate_runner.sh 9e483210... and
  third_impl.js 08ea958f... sha-verified (fifteenth-host lesson: runner must
  sit in `scripts/` so `dirname $0/..` resolves to the kit root).
- k18 calibration replayed byte-exactly: input csv 40a6aa78... regenerated
  from the published k18 key 1152921504606848033:268435456 legal 88; full
  stdout sha256 04975a19... including wall_s 5; k18 result 2 / nodes
  2,794,769 reproduced (first attempt; no env reset occurred during this
  session).
- hand-merge: k16 head a0aeb868... (repo k16 adoption kit merged cache,
  6,924 data rows) + the 25 published k17..k41 rows (k17..k20 verbatim from
  the published adoption-kit increment cache files, k21..k41 verbatim from
  the published adoption-premeasure scratch logs, per-row unique (lo,hi)
  regex extraction; the k25 log quotes the k24 row and was filtered by
  its own key) inserted in (lo,hi) sorted order: **ALL 25 intermediate
  chain pins reproduced byte-exactly** (k17 5d4106a5 / k18 0efa02ca / k19
  eb147098 / k20 a6dfdd15 / k21 30db3ff3 / k22 f8691176 / k23 18c12d75 /
  k24 f2db44e2 / k25 887ba409 / k26 b5ed6863 / k27 7a457795 / k28 cc2e24be /
  k29 ddb09867 / k30 2b6031d6 / k31 6c68bb53 / k32 27064e3a / k33 18ae9db2 /
  k34 6fab65dc / k35 d326c729 / k36 86c87f57 / k37 f6535c2d / k38 ee8f01a7 /
  k39 47b17ff0 / k40 4abc60ee) and k41 SCEN c49c0eb1... (6,949 rows)
  byte-identical.
- the published hypothetical WIN rows k42..k73 (k42..k45 verbatim from the
  published reescalation scratch logs, k46..k73 constructed as
  `s5verdict,<lo>,<hi>,5,1,<gate-nodes>` from the published measurements)
  then reproduce the published chain-end serialization pins EXACTLY on
  this host: **all 24 pins reproduced byte-exactly** (k50 4b8af76b / k51
  bc2da539 / k52 16318bd3 / k53 c7f90498 / k54 8419b6b5 / k55 91b2bc3a /
  k56 1885680f / k57 cdbac394 / k58 79971174 / k59 eeedd47f / k60 99534435 /
  k61 b9e8f01b / k62 909e9149 / k63 03ba1ce8 / k64 fd840327 / k65 9f06f4f8 /
  k66 fe933ba1 / k67 3b8b7468 / k68 4b226b01 / k69 d3181d36 / k70 3d6eea35 /
  k71 4f2e3155 / k72 237310c6 / k73 5f326b68, 6,981 rows) - 49 published
  pins in total reproduced byte-exactly (cross-host serialization
  consistency PASS).

## Offline measurer (calibrated, owner-pending)

Reimplemented from the frozen graph 54f9c364...: owner union = s4_cost
membership (NOT mask containment - the nineteenth-host lesson); direct
frame = mask-contained cost child (popcount 4+1); rem sets are taken
against the pre-step cache and include the measured key itself (before =
len(rem), after = len(rem)-1 - the twenty-first-host lesson). Python int
keeps the >2^53 mask literals exact. Calibrated against two published
steps, both PASS on every frame:
- k68 step from the reconstructed k67-end cache 3b8b7468...: union
  [5343, 5353, 5389, 28022], 5343 20 -> 19 / direct 1 -> 1 non-drop,
  5353 108 -> 107 / 65 -> 65 non-drop, 5389 111 -> 110 / 84 -> 84 non-drop,
  28022 110 -> 109 / 57 -> 56 - full agreement with the published
  twenty-third-host k68 delta.
- k73 step from the reconstructed k72-end cache 237310c6...: union
  [5343, 5371, 5378, 29206], 5343 15 -> 14 / direct 1 -> 1 non-drop, 5371
  108 -> 107 / 65 -> 65 non-drop, 5378 111 -> 110 / 66 -> 66 non-drop,
  29206 109 -> 108 / 57 -> 56 - full agreement with the published
  twenty-fourth-host k73 delta.

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN + hypothetical WIN rows k42..k80
(owner-pending). Measured with the calibrated offline measurer.

- **k74 owner union = [5343, 5354, 5379, 25116]**. class 5354: cost 108 ->
  107, direct 49 -> 49 non-drop. class 5379: cost 111 -> 110, direct 63 ->
  62 (k74 direct). class 25116: cost 116 -> 115, direct 71 -> 70. **class
  5343: cost 14 -> 13, direct 1 -> 0 - the THIRTY-THIRD consecutive
  hypothetical class-5343 WIN (k42..k74) and the LAST direct child of the
  rank-1 class consumed in the hypothetical chain**. Hypothetical k74-end
  cache fd96d6bb... (6,982 rows).
- **k75 owner union = [5343, 5373, 14204]**. class 5373: cost 103 -> 102,
  direct 54 -> 54 non-drop. class 14204: cost 63 -> 62, direct 61 -> 60
  (k75 direct). **class 5343: cost 13 -> 12, direct 0 -> 0 non-drop -
  THIRTY-FOURTH consecutive**. Hypothetical k75-end cache fa366389...
  (6,983 rows).
- **k76 owner union = [5343, 5350, 5401, 27834]**. class 5350: cost 105 ->
  104, direct 53 -> 53 non-drop. class 5401: cost 111 -> 110, direct 69 ->
  69 non-drop. class 27834: cost 115 -> 114, direct 57 -> 56 (k76 direct).
  **class 5343: cost 12 -> 11 - THIRTY-FIFTH consecutive**. Hypothetical
  k76-end cache 96597542... (6,984 rows).
- **k77 owner union = [5343, 5355, 5400, 28314]**. class 5355: cost 110 ->
  109, direct 57 -> 57 non-drop. class 5400: cost 109 -> 108, direct 68 ->
  68 non-drop. class 28314: cost 109 -> 108, direct 55 -> 54 (k77 direct).
  **class 5343: cost 11 -> 10 - THIRTY-SIXTH consecutive**. Hypothetical
  k77-end cache a22c2b47... (6,985 rows).
- **k78 owner union = [5343, 5368, 5384, 20313]**. class 5368: cost 106 ->
  105, direct 56 -> 56 non-drop. class 5384: cost 100 -> 99, direct 56 ->
  56 non-drop. class 20313: cost 116 -> 115, direct 58 -> 57 (k78 direct).
  **class 5343: cost 10 -> 9 - THIRTY-SEVENTH consecutive (k42..k78), all
  owner-pending**. Hypothetical k78-end cache 97a75fbc... (6,986 rows).
- **k79 owner union = [5343, 5375, 8861]** (membership 2 as pinned). class
  5375: cost 98 -> 97, direct 49 -> 49 non-drop. class 8861: cost 62 -> 61,
  direct 43 -> 42 (k79 direct). **class 5343: cost 9 -> 8 - THIRTY-EIGHTH
  consecutive**. Hypothetical k79-end cache d49f6f89... (6,987 rows).
- **k80 owner union = [5343, 5351, 5397, 27898]** (membership 3 as pinned).
  class 5351: cost 108 -> 107, direct 60 -> 60 non-drop. class 5397: cost
  110 -> 109, direct 75 -> 75 non-drop. class 27898: cost 113 -> 112,
  direct 58 -> 57 (k80 direct). **class 5343: cost 8 -> 7 - THIRTY-NINTH
  consecutive (k42..k80), all owner-pending**. Hypothetical k80-end cache
  0095b862... (6,988 rows, WIN 274 / LOSS 6,714 of the hypothetical chain).

## Hypothetical chain-end refresh run at k78-end (owner-pending; NOT adopted)

Three-region clone (docstring / CACHE path / expected cache sha only) of
the published k22 refresh script f306885e..., pointed at the hypothetical
k78-end cache 97a75fbc... (6,986 rows), all five planning inputs
sha-verified (dependency graph 54f9c364... / update8 b658290a... / board
954d3a10... / policy 78655e94... / quarantine 81d23160...). Two runs, all
four outputs byte-identical between the runs (refresh-summary identical
sha too on this host): closure-classes fef90b60..., per-root-coverage
d7f454a5..., probe-worklist 805c2828... (64,150 data rows), refresh-summary
fbcf8496... .

Predicted bookkeeping (owner-pending what-if): census unknown 34,241 ->
34,227 / excluded_now 279 -> 293 / free_now 39 / excluded 390; closure
ladder 795 unchanged; **5343 rank-1 unknown_now 9** (independent
cross-check: matches the offline measurer's k78-end class-5343 cost 9);
frozen update8 resolved 367 -> 372 (remaining_now 31,275 unchanged,
groups_free_now 131 unchanged); joint greedy 41,203 -> 41,198;
group_best_options_nonfree 2,070 unchanged; worklist 64,156 -> 64,150.

Hypothetical next candidates pinned by the k78-end refresh worklist:
k79 = `1152921779484753920:4228` legal 78 (membership 2), k80 =
`1152921504611041280:4228` legal 92 (membership 3), k81 =
`1152921504615235584:4228` legal 87, k82 = `1152921504623624192:4228`
legal 83, k83 = `1152921504640401408:4228` legal 94. k79 and k80 were then
measured on this host (above); k81..k83 remain unmeasured. No separate
k79-end or k80-end refresh run was executed on this host (disclosed); the
k79/k80 deltas above are offline-measurer computations against the
hypothetical k78-end / k79-end caches.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board: UNKNOWN.
All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN. Every closure class (5343 and all
others): UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. The
WIN rows must NOT be folded into SCEN candidates before the chain owner's
WIN-stop ruling; the hypothetical refresh numbers above are what-if
measurements of that mechanism, not coverage claims. A 15M result 0 is a
budget cutoff and not any verdict (k80's 15M pass).

## Reproducibility

Gate invocation `--exact-replay=<csv>` with `--exact-replay-budget=<N>`
and `--n=11 --memo=22 --only=5 --exact-order=count`. Working tree
/home/user/lane85/ may be lost to env reset; every pin needed to rebuild
this session is in the published logs and this one (zig 0.13.0 d45312e6,
trio 154f3b7a at cpp/solvers, runner 9e483210, third 08ea958f, k18
calibration input 40a6aa78 / stdout 04975a19, k16 head a0aeb868, the
k17..k41 rows in the published adoption/premeasure logs, the k42..k73
gate-nodes in the published lane logs).
