# n11 k69 (s5 199720 hi=4228) + k70 (199722) + k71 (199723) + k72 (199724) + k73 (199725) WIN pre-adoption scratches - TWENTY-FOURTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurements of five 4228-block worklist rows
pinned by the published twenty-third-host k68-end refresh worklist: k69 =
s5 199720 `1152921504606846978:4228` legal 96, k70 = s5 199722
`1152921504606846980:4228` legal 87, k71 = s5 199723
`1152921504606849024:4228` legal 82, k72 = s5 199724
`1152921504606846984:4228` legal 88, and (from this host's own k72-end
refresh worklist) k73 = s5 199725 `1152921504606846992:4228` legal 89.
Same non-commit format as k43..k68. NOTHING here adopts a row, consumes a
verdict, or claims a board outcome; the k42..k73 WIN treatments and every
hypothetical below stay owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

This host (twenty-fourth) reconstructed the whole measurement environment
from published bytes starting at HEAD ae0f7eb8. During the session the
parallel fast lane landed commits 72b9ebd6/6f54929c/97b86e8a/231c453d/
79ddff6d/834c77bc (finite-geometry K1470..K1473 items; paths non-overlapping
with this log, no collision). Latest main re-fetched immediately before this
push; none of k69..k73 was published by any host at push time.

## Measurements (all two-implementation, all WIN)

- k69 input csv `target,0,5,1152921504606846978,4228,96,0,0,0,0,0`
  sha256 a54715b6... . 15M: ALL FOUR result 0, nodes 15,000,000 - budget
  cutoff (k44/k58/k63..k66 precedent; the first 4228-block cutoff since the
  k63..k66 escalation block), raws 74e1c55c... / cd90b279... x2 /
  2d2dc0b4... (wall_s 29 straddle). 30M reescalation: ALL FOUR
  `replay,0,5,96,0,30000000,1,15424243,<wall>,1152921504606846978,4228` -
  **WIN(1), nodes 15,424,243 = 51.4% of the 30M budget**, 4/4 node-exact,
  wall_s 31/30/32/31 straddle disclosed (raws 07b6776d... x2 / 408d5de6... /
  b432eb74... - wall_s-variant raws; node fields identical on all four).
  Runner: **GATE-PASS `96,30000000,1,15424243`**. third_impl.js pair: both
  `third,r0,5,96,96,1,18461728,9389275,<wall>,...,clean,quads=95670,
  ttOverwrites=14267424,memoPower=22` - **WIN(1), nodes 18,461,728,
  expansions 9,389,275, legal 96 == 96 clean**, pair node-identical
  (wall 52.52/52.84 s).
- k70 input csv `target,0,5,1152921504606846980,4228,87,0,0,0,0,0`
  sha256 488d15c6... . 15M: ALL FOUR
  `replay,0,5,87,0,15000000,1,14239714,<wall>,1152921504606846980,4228` -
  **WIN(1), nodes 14,239,714 = 95.0% of budget** (no cutoff, margin thin like
  k68), 4/4 node-exact, wall_s 29/29/29/28 straddle (raws 3e58c345... x3 /
  1c354205...). **GATE-PASS `87,15000000,1,14239714`**. third pair: both
  WIN(1) nodes 16,945,418 / expansions 9,016,551 / ttOverwrites 12,751,114,
  legal 87 == 87 clean, node-identical (wall 49.58/49.21 s).
- k71 input csv `target,0,5,1152921504606849024,4228,82,0,0,0,0,0`
  sha256 d5f15306... . 15M: ALL FOUR
  `replay,0,5,82,0,15000000,1,4911996,9,1152921504606849024,4228` -
  **WIN(1), nodes 4,911,996 = 32.7% of budget**, 4/4 raw byte-identical
  (all four raws 166f93e2..., no straddle), wall_s 9 on all four.
  **GATE-PASS `82,15000000,1,4911996`**. third pair: both WIN(1) nodes
  5,727,888 / expansions 3,134,054 / ttOverwrites 1,567,600, legal 82 == 82
  clean, node-identical (wall 16.25/17.13 s).
- k72 input csv `target,0,5,1152921504606846984,4228,88,0,0,0,0,0`
  sha256 3fc74b00... . 15M: ALL FOUR
  `replay,0,5,88,0,15000000,1,11349776,<wall>,1152921504606846984,4228` -
  **WIN(1), nodes 11,349,776 = 75.7% of budget**, 4/4 node-exact, wall_s
  22/22/23/22 straddle (raws 8c8eebc1... x3 / b9ec6679...).
  **GATE-PASS `88,15000000,1,11349776`**. third pair: both WIN(1) nodes
  13,569,936 / expansions 7,147,683 / ttOverwrites 9,375,632, legal 88 == 88
  clean, node-identical (wall 39.56/38.97 s).
- k73 input csv `target,0,5,1152921504606846992,4228,89,0,0,0,0,0`
  sha256 96c6de4d... . 15M: ALL FOUR
  `replay,0,5,89,0,15000000,1,8916641,17,1152921504606846992,4228` -
  **WIN(1), nodes 8,916,641 = 59.4% of budget**, 4/4 raw byte-identical
  (all four raws 3097dcd1..., no straddle), wall_s 17 on all four.
  **GATE-PASS `89,15000000,1,8916641`**. third pair: both WIN(1) nodes
  10,507,578 / expansions 5,470,933 / ttOverwrites 6,313,274, legal 89 == 89
  clean, node-identical (wall 29.63/31.10 s).

## Environment reconstruction (all from published bytes, sha-verified)

- zig 0.13.0 tarball d45312e6... verified; gate sources trio at commit
  154f3b7a: root 9193f5b6... (kyouen_dfpn_root.cpp), micro 5976935d...
  (kyouen_residual_micro.hpp), quarantine 2e36d694... (n11_s5_quarantine.hpp),
  sha256-verified after download; built `zig c++ -std=c++20 -O2` (host
  binary a1ce4f8c... bookkeeping). gate_runner.sh 9e483210... and
  third_impl.js 08ea958f... sha-verified.
- k18 calibration replayed byte-exactly: input csv 40a6aa78... regenerated
  from the published k18 key 1152921504606848033:268435456 legal 88; full
  stdout sha256 04975a19... including wall_s 5; k18 nodes 2,794,769
  reproduced (first attempt, no env reset occurred during this session).
- hand-merge: k16 head a0aeb868... (the repo k16 adoption kit merged cache,
  6,924 data rows, sha-verified download) + the 25 published k17..k41 rows
  (k17..k22 verbatim from the published adoption-premeasure logs, k23..k41
  verbatim from the published adoption-premeasure scratch logs, per-row
  (lo,hi) regex extraction per the twenty-first-host lesson) inserted in
  (lo,hi) sorted order: **ALL 25 intermediate chain pins reproduced
  byte-exactly** (k17 5d4106a5 / k18 0efa02ca / k19 eb147098 / k20 a6dfdd15 /
  k21 30db3ff3 / k22 f8691176 / k23 18c12d75 / k24 f2db44e2 / k25 887ba409 /
  k26 b5ed6863 / k27 7a457795 / k28 cc2e24be / k29 ddb09867 / k30 2b6031d6 /
  k31 6c68bb53 / k32 27064e3a / k33 18ae9db2 / k34 6fab65dc / k35 d326c729 /
  k36 86c87f57 / k37 f6535c2d / k38 ee8f01a7 / k39 47b17ff0 / k40 4abc60ee)
  and k41 SCEN c49c0eb1... (6,949 rows WIN 235 / LOSS 6,714) byte-identical.
- the published hypothetical WIN rows k42..k68 then reproduce the published
  chain-end serialization pins EXACTLY on this host: k42..k49 rows verbatim
  from the published reescalation / probe-order scratch logs, k50..k68 rows
  constructed as `s5verdict,<lo>,<hi>,5,1,<gate-nodes>` from the published
  measurements - **all 19 pins reproduced byte-exactly** (k50 4b8af76b /
  k51 bc2da539 / k52 16318bd3 / k53 c7f90498 / k54 8419b6b5 / k55 91b2bc3a /
  k56 1885680f / k57 cdbac394 / k58 79971174 / k59 eeedd47f / k60 99534435 /
  k61 b9e8f01b / k62 909e9149 / k63 03ba1ce8 / k64 fd840327 / k65 9f06f4f8 /
  k66 fe933ba1 / k67 3b8b7468 / k68 4b226b01, 6,976 rows) - 44 published
  pins in total reproduced byte-exactly (cross-host serialization
  consistency PASS).

## Cross-host verification (k68-end refresh reproduced byte-identically)

The three-region clone of the published k22 refresh script f306885e...
(docstring / CACHE path / expected cache sha only), pointed at the
reconstructed k68 chain-end cache 4b226b01..., reproduces the published
twenty-third-host k68-end refresh outputs byte-identically on this host:
closure-classes fc3fe5a2..., per-root-coverage bfcd7672..., probe-worklist
0ee565bf... (64,164 data rows). The refresh-summary differs only in the
host-relative pin path fields, disclosed as in every previous host. All five
planning inputs sha-verified (dependency graph 54f9c364... / update8
b658290a... / board 954d3a10... / policy 78655e94... / quarantine
81d23160...).

## Offline measurer (calibrated, owner-pending)

s4_cost membership for owner unions (NOT mask containment - the
nineteenth-host lesson); direct frame = mask-contained cost child
(popcount 4+1). Calibrated against the published k68 step: union
[5343, 5353, 5389, 28022] with ALL direct frames byte-exact (5343 direct
1 -> 1 non-drop; 5353 65 -> 65 non-drop; 5389 84 -> 84 non-drop; 28022
57 -> 56), computed from the reconstructed k67-end cache 3b8b7468... -
full agreement with the published twenty-third-host k68 delta. unknown_now
cross-checked against the reproduced k68-end closure-classes.csv (5343 -> 19,
13342 -> 50 exact). Python int keeps the >2^53 mask literals exact.

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN + hypothetical WIN rows k42..k73
(owner-pending). Measured with the calibrated offline measurer.

- **k69 owner union = [5343, 5358, 5388, 28476]** (membership 3 rows aside
  from the rank-1 class). class 5358: cost 111 -> 110, direct 67 -> 67
  non-drop. class 5388: cost 112 -> 111, direct 79 -> 79 non-drop. class
  28476: cost 116 -> 115, direct 61 -> 60 (k69 direct). **class 5343: cost
  19 -> 18, direct 1 -> 1 non-drop - the TWENTY-EIGHTH consecutive
  hypothetical class-5343 WIN (k42..k69)**. Hypothetical k69-end cache
  d3181d36... (6,977 rows).
- **k70 owner union = [5343, 5362, 5387, 28858]**. class 5362: cost 103 ->
  102, direct 62 -> 62 non-drop. class 5387: cost 109 -> 108, direct 73 -> 73
  non-drop. class 28858: cost 116 -> 115, direct 61 -> 60 (k70 direct).
  **class 5343: cost 18 -> 17, direct 1 -> 1 non-drop - TWENTY-NINTH
  consecutive (k42..k70)**. Hypothetical k70-end cache 3d6eea35... (6,978
  rows).
- **k71 owner union = [5343, 5352, 5393, 27961]**. class 5352: cost 101 ->
  100, direct 58 -> 58 non-drop. class 5393: cost 107 -> 106, direct 76 -> 76
  non-drop. class 27961: cost 113 -> 112, direct 59 -> 58 (k71 direct).
  **class 5343: cost 17 -> 16, direct 1 -> 1 non-drop - THIRTIETH
  consecutive (k42..k71)**. Hypothetical k71-end cache 4f2e3155... (6,979
  rows). No separate k71-end refresh run was executed on this host
  (disclosed); the k72-end and k73-end refresh runs below supersede it for
  bookkeeping.
- **k72 owner union = [5343, 5366, 5386, 29176]**. class 5366: cost 105 ->
  104, direct 64 -> 64 non-drop. class 5386: cost 112 -> 111, direct 69 -> 69
  non-drop. class 29176: cost 114 -> 113, direct 60 -> 59 (k72 direct).
  **class 5343: cost 16 -> 15, direct 1 -> 1 non-drop - THIRTY-FIRST
  consecutive (k42..k72)**. Hypothetical k72-end cache 237310c6... (6,980
  rows).
- **k73 owner union = [5343, 5371, 5378, 29206]**. class 5371: cost 108 ->
  107, direct 65 -> 65 non-drop. class 5378: cost 111 -> 110, direct 66 -> 66
  non-drop. class 29206: cost 109 -> 108, direct 57 -> 56 (k73 direct).
  **class 5343: cost 15 -> 14, direct 1 -> 1 non-drop - THIRTY-SECOND
  consecutive (k42..k73), all owner-pending**. Hypothetical k73-end cache
  5f326b68... (6,981 rows, WIN 267 / LOSS 6,714).

## Hypothetical chain-end refresh runs (owner-pending; NOT adopted)

Three-region clones of the published k22 refresh script f306885e... pointed
at the hypothetical chain-end caches, 2 runs each, all four outputs
byte-identical between the runs on this host (refresh-summary differs only
in the host-relative pin path fields, disclosed).

- k69-end: closure-classes a39d943a..., per-root-coverage e14b80e3...,
  probe-worklist 5b17f362... (64,163 data rows), refresh-summary
  a1b9b5f4... . Predicted bookkeeping: census unknown 34,256 -> 34,253 /
  excluded_now 264 -> 267 / free_now 39 / excluded 390 (membership-3 row);
  ladder 795 unchanged; 5343 rank-1 unknown_now 18; update8 resolved 362 ->
  363 (remaining_now 31,275 unchanged, groups_free_now 131 unchanged); joint
  greedy 41,208 -> 41,207; group_best_options_nonfree 2,070 unchanged;
  worklist 64,164 -> 64,163.
- k70-end: closure-classes 4681afb9..., per-root-coverage 95e11a51...,
  probe-worklist 6f1d175b... (64,161 data rows), refresh-summary 2da35deb...
  . Census 34,250 / 270; update8 resolved 364; joint greedy 41,206; 5343
  unknown_now 17; worklist 64,161.
- k72-end: closure-classes 9f4aca03..., per-root-coverage d29bcc7d...,
  probe-worklist b1323260... (64,157 data rows), refresh-summary
  e8de1e58... . Census 34,244 / 276; update8 resolved 366; joint greedy
  41,204; 5343 unknown_now 15; worklist 64,157.
- k73-end: closure-classes 220366b3..., per-root-coverage abffcb7d...,
  probe-worklist c88a0dc1... (64,156 data rows), refresh-summary
  25bdfec5... . Census 34,241 / 279 / free 39 / excluded 390; ladder 795
  unchanged; 5343 rank-1 head unknown_now 14; update8 resolved 367
  (remaining_now 31,275 unchanged); joint greedy 41,203;
  group_best_options_nonfree 2,070 unchanged; worklist 64,156.
- Hypothetical next candidates (full keys pinned by the k73-end refresh
  worklist): k74 = `1171516445255794688:8` legal 93 (membership 3),
  k75 = `1152921504606847008:4228` legal 88 (membership 2),
  k76 = `1152921513196781568:4228` legal 90,
  k77 = `1152921521786716160:4228` legal 86,
  k78 = `1152921642045800448:4228` legal 84. The 4228 block continues but
  is no longer the worklist head: after k69..k73 the probe_order-1 entry is
  the hi=8 row of the 1171516445255794688 family (k61 hi=32 / k62 hi=64 /
  k66 hi=4 / k67 hi=128 precedent - 15M-exceed possible, k69 needed 30M).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board: UNKNOWN.
All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN. Every closure class (5343 and all
others): UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. The
WIN rows must NOT be folded into SCEN candidates before the chain owner's
WIN-stop ruling; the hypothetical refresh numbers above are what-if
measurements of that mechanism, not coverage claims. A 15M result 0 is a
budget cutoff and not any verdict (k69's 15M pass).

## Reproducibility

Gate invocation `--exact-replay=<csv>` with `--exact-replay-budget=<N>`.
Working tree /home/user/lane84/ may be lost to env reset; every pin needed
to rebuild this session is in the published logs and this one. One env
reset occurred early in the session (during an aborted bulk repo download;
no measurement, no pin, and no published byte was affected - the
environment was rebuilt from the per-file raw fetches described above and
every pin re-verified from scratch afterwards).
