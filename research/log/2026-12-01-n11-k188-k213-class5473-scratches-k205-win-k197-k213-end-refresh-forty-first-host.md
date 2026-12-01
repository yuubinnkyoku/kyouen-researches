# N11 lane log: k188..k213 class 5473 frontier scratches (first frontier WIN k205), k197-end and k213-end hypothetical refreshes - forty-first host

Date: 2026-12-01. Long-term lane session (forty-first host). All work in this log is
pre-adoption scratch measurement and read-only planning. No verdict is adopted or
consumed; no WIN/LOSS row enters any published chain cache. **The 11x11 empty board,
all 19 two-stone roots, the two-stone root {60,27}, the third-move {100,108} and every
closure class remain UNKNOWN.** Nothing here decides the game.

## Environment re-verification (all pins byte-exact before any new work)

- Gate sources trio: `kyouen_dfpn_root.cpp` 9193f5b6, `kyouen_residual_micro.hpp` 5976935d,
  `n11_s5_quarantine.hpp` 2e36d694 (from
  `research/experiments/n11-tenthcost-k01k02-cppgate-20261127/scripts/`).
- zig 0.13.0 tarball d45312e6; gate_runner.sh 9e483210
  (`n11-k08-958143-win-cppgate-20261129/scripts/`); third_impl.js 08ea958f
  (`n11-k06-957713-thirdimpl-20261129/scripts/`).
- k20 merged cache a6dfdd15
  (`n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache`,
  6,928 rows).
- k18 calibration GATE-PASS `88,15000000,2,2794769` (raw byte-exact 04975a19).
- Chain k21..k187 rebuilt from scratch, k187-end pin
  `531708c1ebcb53221573900c71913d08901f3229707a881576fb14a404307b4a` (7,095 rows)
  reproduced byte-exact. k187-end and k190-end refreshes reproduced byte-exact
  against the published pins (k190-end: closure b1e66f00, per-root 254ae5b9,
  worklist 88c3ea59 (64,024 lines), summary 0808d99d; 2-run byte-identical).

## Measurements k188..k197 (10 rows, all LOSS(2), all class 5473 frontier)

Gate: 4 fresh-cold passes each, node-exact 4/4, 15M budget, no truncation.
third_impl.js pair agrees on result and node counts for every row. Raw sha variety
(k189/k192/k194/k195/k197) is wall_s-only bookeelping (replay row field plus the
`# replay_done ... wall_s=N` comment line); all other bytes identical.

- k188 = s5 91746 `1158058423066034176:0` legal 82 LOSS(2) 3,618,287 = 24.1% (raws 077f7073 x4, input b1c1d674, third 4,143,095/2,368,875, tt 356,331)
- k189 = s5 107082 `1152921504741064704:1168` legal 80 LOSS(2) 4,229,344 = 28.2% (raws 2716c8e3 x2 / 49f7ecf2 x2, input f461f0ca, third 4,851,503/2,867,573, tt 816,177)
- k190 = s5 124588 `1158058422931816450:0` legal 88 LOSS(2) 2,812,376 = 18.7% (raws 8bf54ec4 x4, input 231e3280, third 3,194,236/1,860,952, tt 60,060)
- k191 = s5 130089 `1158058422931816452:0` legal 87 LOSS(2) 4,728,633 = 31.5% (raws 8040ae04 x4, input ec4a5542, third 5,414,733/3,110,818, tt 1,280,286)
- k192 = s5 135518 `1158058422931816456:0` legal 91 LOSS(2) 4,041,403 = 26.9% (raws 595f09c7 x2 / fa94b741 x2, input 9c74dc26, third 4,622,128/2,666,184, tt 647,826)
- k193 = s5 140758 `1158058422931816464:0` legal 88 LOSS(2) 3,619,180 = 24.1% (raws d6181ab5 x4, input 056163c9, third 4,115,688/2,423,017, tt 345,855)
- k194 = s5 147898 `1158058422931818496:0` legal 91 LOSS(2) 4,017,141 = 26.8% (raws 3665dfb4 x2 / 2dd533c0 x2, input d4754bba, third 4,592,728/2,685,411, tt 634,032)
- k195 = s5 152203 `1158058422931820544:0` legal 83 LOSS(2) 5,229,851 = 34.9% (raws cdd51711 x3 / d5676092 x1, input 1721624f, third 5,968,443/3,328,384, tt 1,794,845)
- k196 = s5 156428 `1158058422931824640:0` legal 82 LOSS(2) 3,242,409 = 21.6% (raws 18de304d x4, input b361b767, third 3,704,393/2,100,267, tt 174,384)
- k197 = s5 160599 `1158058422931832832:0` legal 86 LOSS(2) 1,923,670 = 12.8% (raws b88e6798 x3 / 10f0295b x1, input 10b55cd3, third 2,155,953/1,326,611, tt 1,985)

## Chain end pins k188..k197 (scratch-extended, pre-adoption; row count 7,096..7,098)

- k188-end 5639684f (7,096 rows)
- k189-end 2dbc210f (7,097)
- k190-end 3e650a39a7f50fda43cc0cb8853030f88016a6932687c6000c4ef70168dae243 (7,098)
- k191-end c0dabca9303aeaca29666c4a8beeb71a5ca072e2d0f4a77cbb8e1ffb1911b3d4 (7,099)
- k192-end 7d09cd4e14d98163f6332d470082f16d1e4ce063380861014d993f0caf20406a (7,100)
- k193-end 17f45c0c5d166639be7e2bd2dc1e04e0d3c60aaf792c5efe4ded302b8668c31a (7,101)
- k194-end f67f69107d84ad558ee7e5fad64cea6dbee2b4e419fffa395f911e34ef5001b8 (7,102)
- k195-end 70008d0d8f044ffc4d8cd58794658081f739606584674d84358bcec5cd8b96f7 (7,103)
- k196-end fdf11149f1c99d4a562c84eec24e1e45ce8a998497e620fd626058cf650aeda4 (7,104)
- k197-end caeb422dcb6ba3c9e8f4e8c260d4a57f8902e4bc30b89251fb8854ae07407e56 (7,105)

Serialization conventions carried over unchanged (k103/104/105/107/108/110/111 hi=0
storage, k75 nodes 5,807,791, k128 gate 8,371,260); row order is numeric (lo, hi).

## k197-end hypothetical refresh (three-region clone of refresh script f306885e; 2-run byte-identical)

Inputs pinned: dependency graph 54f9c364, update8 b658290a, board 954d3a10, policy
78655e94, quarantine 81d23160, cache = k197-end caeb422d. Outputs (run1 == run2
byte-identical):

- refresh-summary.json 1a5bb88a9f7bf152bc8da9a536fe668536bcbafb333f2ceb7d39d9cbcdb0cf1d
- per-root-coverage.csv e3f6d68f084ffe48ebe37bfd1f474c46477f2b4fb998d96f6c303c0540edf606
- closure-classes.csv 25c3ea77e56331625dfdb249f2372d578e928d5424533afcf874db17e9e35588
- probe-worklist.csv cf2c88c713601f36b20ecc9d5f608bfac95cab077f0beec1cf2f73c81f054281 (64,018 lines incl. header, worklist_total 64,017)
- stdout f394b75a73885cf8d6e29bd130b6f582b68e4ef76028999d1f7f9ef3c9466ba3d

Census: unknown 34,178 (unchanged; LOSS-only chain flips nothing), excluded_now 342,
free_now 39, excluded 390, closure classes 792, closure_classes_first EMPTY, joint
greedy union 41,005. Class 5473 unknown_now 48 -> 41 (k190-end) -> 41 (k197-end
worklist view: 41 after the ten k188..k197 rows; the k190-end view was 48 because only
k188..k190 were then chained). Next worklist heads (all class 5473): k198 = s5 164711
`1158058422931849216:0` legal 89, k199 = s5 167624 `1158058422931881984:2` legal 76,
k200 = s5 170359 `1158058422936010752:0` legal 90.

## Measurements k198..k213 (16 rows, class 5473 frontier; includes the first frontier WIN)

Same protocol: 4 fresh-cold gate passes, node-exact 4/4, 15M budget, no truncation,
third_impl.js pair agreement on result and nodes. Raw sha variety (k198 p4, k199 p3,
k200 p4, k201 p3, k203 p2, k205 p4, k206 p1/p3) is wall_s-only (comment line plus
replay field); all computational bytes identical.

- k198 = s5 164711 `1158058422931849216:0` legal 89 LOSS(2) 8,417,028 = 56.1% (raws e461df06 x3 / f2b76da9 x1, input 1b8d30f3, third 9,926,469/5,440,253, tt 5,732,166)
- k199 = s5 167624 `1158058422931881984:0` legal 76 LOSS(2) 2,416,358 = 16.1% (raws f4fe05d7 x3 / 4921ebb6 x1, input fe139e97, third 2,734,475/1,641,169, tt 18,176)
- k200 = s5 170359 `1158058422936010752:0` legal 90 LOSS(2) 2,550,942 = 17.0% (raws c7623623 x3 / 7486c27d x1, input 6a4d4585, third 2,887,744/1,707,022, tt 28,058)
- k201 = s5 173922 `1158058422940205056:0` legal 85 LOSS(2) 5,648,593 = 37.7% (raws c70a61c6 x3 / 19feddb6 x1, input 28545d14, third 6,494,184/3,620,351, tt 2,306,203)
- k202 = s5 177219 `1158058422948593664:0` legal 76 (worklist declared 83, see below) LOSS(2) 1,834,619 = 12.2% (raws 51a7be66 x4 after re-run with legal 76, input 1372dab1, third 2,055,270/1,265,149, tt 1,254)
- k203 = s5 180267 `1158058422965370880:0` legal 83 LOSS(2) 1,513,384 = 10.1% (raws 0fc0ead2 x3 / 13b50247 x1, input 7484045d, third 1,690,556/1,075,604, tt 192)
- k204 = s5 183294 `1158058422998925312:0` legal 72 LOSS(2) 2,306,602 = 15.4% (raws 25facdbe x4, input 245d7015, third 2,572,745/1,615,892, tt 11,331)
- **k205 = s5 184684 `1734519175235239936:0` legal 78 WIN(1) 5,936,863 = 39.6%** (raws 6c959ffb x3 / 8237f748 x1, input b780823a, third 6,776,591/3,973,507, tt 2,586,078). First WIN(1) measured in the class 5473 scratch series; both independent implementations agree (gate 4/4 node-exact, third pair identical). This row is pre-adoption scratch and requires owner adjudication before any chain adoption; nothing about the 11x11 outcome follows from it here.
- k206 = s5 186150 `1158058431521751040:0` legal 90 LOSS(2) 7,205,366 = 48.0% (raws 8cb93a52 x2 / bfdc4ef8 x2, input 22b6cad9, third 8,310,225/4,582,493, tt 4,116,014)
- k207 = s5 191645 `1158058457291554816:0` legal 86 LOSS(2) 1,838,218 = 12.3% (raws 6601c9c0 x4, input 9eee3a8b, third 2,070,774/1,253,260, tt 1,875)
- k208 = s5 198326 `1158058697809723392:0` legal 72 LOSS(2) 3,746,945 = 25.0% (raws 69dd4f9c x4, input c3a5f9d5, third 4,225,724/2,599,088, tt 412,009)
- k209 = s5 203504 `1152921504606846984:1168` legal 91 LOSS(2) 2,486,526 = 16.6% (raws 7771b7e8 x4, input d205a19c, third 2,825,279/1,633,378, tt 26,792)
- k210 = s5 203505 `1152921504606912512:1168` legal 74 LOSS(2) 1,580,948 = 10.5% (raws 2255135c x4, input 337acf19, third 1,754,322/1,140,130, tt 350)
- k211 = s5 203506 `1152921504606846992:1168` legal 91 LOSS(2) 2,018,368 = 13.5% (raws 3c20c6c7 x4, input 22acc6e7, third 2,272,099/1,389,046, tt 4,667)
- k212 = s5 203507 `1158058422931816448:16` legal 84 LOSS(2) 1,953,549 = 13.0% (raws b4f2367d x4, input 8da316bf, third 20180,791/1,376,583, tt 2,694)
- k213 = s5 203508 `1194087219950780416:0` legal 82 LOSS(2) 2,325,785 = 15.5% (raws 47fdcd9e x4, input acba43a4, third 2,634,425/1,553,890, tt 13,771)

### Worklist legal-count staleness found at k202

The k197-end worklist declares legal 83 for s5 177219 `1158058422948593664:0`, but the
board's derived legal count is 76: third_impl.js refuses the declared value
("legal count mismatch: derived=76 declared=83") and the gate produces the identical
node count 1,834,619 with either declaration (the gate derives legality itself; the
input declaration is metadata only). The worklist `legan` column inherits the value
stored in the dependency graph and is therefore not always board-accurate. The k202 row
above is recorded with legal 76. Consumers should treat worklist `legal` as advisory.

## Chain end pins k198..k213 (scratch-extended, pre-adoption; row count 7,106..7,121)

- k198-end 86ec982982e0978c048fff7abba725daf4a7ae5ba701ff158b0d0dfe0cfdcfb9
- k199-end 380bfc82db70029f62b919be698b14b05f29b396125ce2fc17ac32649f6fc678
- k200-end c49ad11fe2ae6ad8d2f9f05cce9d321d5061dabadd6e999677112b1bb8430a9c
- k201-end efd1cfa3ec3d480b2f7de997fb8a3c4e6d2f81883e1c47a7fac3b155c8e1f5bb
- k202-end 04207617aa85cb59cb8e9c916bc2687654d130ee4cba629c0f432b84e26e6b1c
- k203-end 21ebe7582df5677945abc702c41658a7b4630dae6ff123773a2dbfb162069e95
- k204-end ea349f1eef4ea9417b322eaff82c423a048526739479532eac446f4ebc917a64
- k205-end 2134fe1cff52259e4c2863c31497e9f8ba69f86d461bb1f489da139814d74325
- k206-end b481d67e39a35dbefd99eaaac8b3fa444733ce92a041821d5608daaeb30b3d60
- k207-end a5d38c2996022f7c108beb676ba3f67b43c6435bc31fc7b09a96b286e0a2eb51
- k208-end 55428bac47a66ee274558d4553649ed4423534c86414b8bfe45aacb2e56a9655
- k209-end b78f8731c836c0d9916b6971206978eb8b4b0ece963b0007c5fb85071cc46773
- k210-end 85c144b20c054d5ca6cd8a70b33c570d7d66254232ea64d5ed0ed5d8fee071d3
- k211-end 39ac46efc52404ef30cafd57eb2e7a6c306cdb3bdcd49fc6d425a0493302b531
- k212-end 8d656b9940bce68c8cf2f56fbf56b813fc6717de4fa5550b737bdf501d4cb383
- k213-end af3fc2c1d5d6c9e09ae254b157b957b3a8bdcc3a9d9831a9ad88c3523915f5ba

Note: k205-end .. k213-end include the unadjudicated WIN(1) row k205; these pins are
hypothetical planning artifacts only, exactly like the LOSS-only pins above.

## k213-end hypothetical refresh (three-region clone; 2-run byte-identical)

Inputs pinned as before; cache = k213-end af3fc2c1. Outputs (run1 == run2
byte-identical):

- refresh-summary.json 66f373b1e2086f84bef9e07c11603a45d46a04f6af38b6b4f964e13ff995f001
- per-root-coverage.csv 22aae03ccd2c20c59913d3b902b8947c60a3b2e1e758985f35f824873b502b00
- closure-classes.csv d64b08e9390fd8fe7960dceaeaecdc9fc390a122861ccdb61a3a0e72f4096787
- probe-worklist.csv c883af91b3ffcac425535788b7a9879d3e52015da08858b7c107bb2207b6ab0c (64,000 lines incl. header, worklist_total 63,999)
- stdout 7b66efae9410c1782dcdb2d832c6cd262f68a6ff0e7070b250ae4b27a06e8755

Census: unknown 34,174 (minus 4 vs the k197-end census), excluded_now 346 (plus 4),
free_now 39, excluded 390, closure classes 792, closure_classes_first EMPTY, joint
greedy union 41,004, worklist 64,017 -> 63,999. Class 5473 unknown_now 41 -> 25.
`resolved_among_baseline_requirement` grows 394 -> 410 (the 16 new s5 indices
164711, 167624, 170359, 173922, 177219, 180267, 183294, 184684, 186150, 191645,
198326, 203504..203508 are now resolved in the hypothetical chain view).

The 4 unknown -> excluded_now flips are exactly the 4 new win-hit groups of s4 class
5473 credited to the k205 WIN(1) row: (first 26, fourth 92, third 59), (26, 59, 92),
(49, 52, 46), (49, 46, 52). The fifteen LOSS(2) rows of k198..k213 flip nothing,
consistent with every earlier LOSS-only census. **This -4 is conditional on the k205
WIN row, which is unadjudicated scratch; the published-chain census remains at 34,178
unknown.**

Next worklist heads (all class 5473, unknown_now 25): k214 = s5 203509
`1230116016969744384:0` legal 81, k215 = s5 203510 `1446288799083528192:0` legal 79,
k216 = s5 203511 `1158058422931816448:4` legal 89, k217 = s5 203512
`1158058422931816448:128` legal 82.

## Status

- 11x11 empty board: UNKNOWN (unchanged; not approached by anything here).
- All 26 measured rows this session are pre-adoption scratch; the k205 WIN(1) row in
  particular awaits owner adjudication before any adoption into the chain.
- No verdict was consumed from any cache or certificate; all refresh work is read-only
  planning on hypothetical chain extensions.
- Parallel-run caution: main was re-fetched immediately before publishing (head
  3503221b, fortieth host second log); this file is a new log, no overwrite.
