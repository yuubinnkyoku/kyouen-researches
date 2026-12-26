---
id: K3417
title: "Round12 代数的最短路の全数負: 明示m4 cover40,992個の全840,151,536対で最大交差176・177超0、s150全84,692対中constant load3は0でXOR 2-coverなし。明示新m4 cover全13,512個は既知spread全1,176本のいずれもMにもM^cにも含まずspread-complement splice0。既知2-cover1,428個の全2955トレード切替closureは族外2個で直ちに飽和し双方既知Sp移送"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- exhaustive intersection histogram over40992 explicit m4 covers max176
- no constant load3 intersection at size150 hence no signed XOR 2-cover
- none of13512 new m4 covers contains any of all1176 spreads nor complement spread
- trade switch closure of known1428 2-covers reaches only two existing-orbit transports
relations:
- type: depends_on
  target: K3409
  note: "round11の明示m4 cover universe（既知27480+r9new1670+gen2new11524+r11new236+r10only82=40,992 distinct）を全対走査。最大交差176でa<24trade不在、c3 XOR経路不成立"
- type: related
  target: K3390
  note: "Round10抽出2955trade（サイズ24..50）を既知2cover1428へ反復適用するclosureを計算。族外2 targets以外新規なし。a<24側のtradeは交差からも出ず"
- type: related
  target: K3294
  note: "既知B疑似invariant2cover1428の族外切替えは2個だけで、双方random Sp walkで固定1428へ到達する既知orbit移送。新しい2cover orbitは得られず"
- type: related
  target: K3416
  note: "E16 repairは既知orbitの2coverを多数構成した。本項のXOR/spread/2cover-trade-closureも全て既知orbitのみで、新2cover・非対称2cover未取得を別経路から補強"
artifacts:
- path: research/experiments/w37-xor-intersections-round12-20261226/README.md
  role: source
  note: "XOR交差scan要約:840M pairs、s150=84692、constant3=0、max176、独立audit"
- path: research/experiments/w37-xor-intersections-round12-20261226/REPORT.md
  role: source
  note: "詳細報告: pool台帳、C/OpenMP scan、全候補point-load検証、audit23 checks、限界"
- path: research/experiments/w37-xor-intersections-round12-20261226/output/results.json
  role: certificate
  note: "universe40992, pairs_total840151536, max176, s>176=0, s150=84692, constant_load3_pairs0, verified_new_2covers_from_xor0, positives[]"
- path: research/experiments/w37-xor-intersections-round12-20261226/output/candidate_results.json
  role: data
  note: "全84692 s150 pairsのpoint-load署名190種（全て非constant）、class-pair内訳"
- path: research/experiments/w37-xor-intersections-round12-20261226/output/scan_audit.json
  role: log
  note: "pure Python再計算23/23 checks OK。r11new/gen2/r9newのhist等一致"
- path: research/experiments/w37-xor-intersections-round12-20261226/scan_pairs.c
  role: solver
  note: "16-thread OpenMP全pair bitcount交差scan1.46秒"
- path: research/experiments/w37-xor-intersections-round12-20261226/verify_candidates.py
  role: verifier
  note: "s150全84,692対の400点loadsを厳密計算しconstant3を判定"
- path: research/experiments/w37-xor-intersections-round12-20261226/output/profile_selftest.json
  role: log
  note: "known1428全件でprofile関数がH_A586/H_B428/Y0_type414再現、独立common.pyと一致"
- path: research/experiments/w37-xor-intersections-round12-20261226/root/spread_splice_scan.json
  role: certificate
  note: "root全数spread照合: gen2new11524+r9new1670+r11new236全件でM内含有spread0・M^c内0・both候補0"
- path: research/experiments/w37-xor-intersections-round12-20261226/root/spread_splice_r10only82.json
  role: certificate
  note: "残るr10only82もM内spread0/M^c内0。以上で明示新m4 cover全13512個についてtracked全1176 spreads含有0"
- path: research/experiments/w37-xor-intersections-round12-20261226/root/m2_trade_closure.json
  role: certificate
  note: "既知2cover1428へ全2955trades反復closure: wave1 new2 Y0_type(ovY0 21,24)、wave2 new0飽和。新targets2は既知Sp移送"
- path: research/experiments/w37-xor-intersections-round12-20261226/root/m2_trade_closure.log
  role: log
  note: "wave1 frontier1428→new2 elapsed1.5s、wave2 frontier2→new0。全1430 loads2検証"
scope: "round12の明示有限catalog40,992 m4 coversに対する全pair交差とXOR候補検査、および明示新m4 cover13,512に対する全1176 known spread照合、既知1428 2coversのtrade切替closure。いずれも有限集合の全数計算。一般のm4/2cover/多親Boolean演算の非存在ではない。新2cover・非対称2cover・固定Y0解決は未達。"
evidence: |
  **(1) 全40,992 m4 covers・全840,151,536 pair交差scan**
  明示tracked m4 cover universeを重複排除:
  known27480、r9new1670、gen2new11524、r11new236、r10only82
  = **40,992 distinct masks**（全件200直線loads4再検証）。
  - 全unordered pairs `C(40992,2)=840,151,536` をC/OpenMP16 threadsで1.46秒走査、
    histogram総和一致。**最大交差s=176、s>176のpairは0**。
    s176は双方24本除去/追加で点load残差が等しいa24 trade（s=200−a）。
    どのpairからもa<24 tradeは読めない。
  - s=150 pairsは**84,692**。全pairについて400点の交差load c_pを厳密計算。
    **constant load3（cp=3全点）は0 pair**、190種の署名は全て2種以上のload値を含む。
    したがって `H=A△B` が2coverになるc=3 XORは0。A∩B/A∖B/B∖Aからも2coverなし。
    c=2/s100は交差が2coverならAが分割可能となり、既知/新poolのunsplit性と矛盾するため
    成立しない。c=1/s50は得られるのが1coverで2coverでない。
  - 独立audit: pure Pythonでtracked gzから再読込し23/23 checks一致。
    known1428復元のprofile関数self-testも一致。

  **(2) spread-complement spliceの全数負（DeepSeek round12 rank1）**
  W(3,7)のtracked全spread **1,176本**（round6 exactcover_all, 各50直線全点load1）を
  使い、各m4 cover Mについて `S⊂M` と `T⊂M^c` の両方を満たすspreadがあるか全数照合。
  もしあれば `H=S∪T` は100直線loads2（S,TはMとM^cで自動素）で新2cover、
  `N=(M∖S)∪T` でM∩Nは150直線load3のc3 XOR例。
  - gen2new11524、r9new1670、r11new236、r10only82の**全13,512新cover**で、
    M内に含有されるspread数は全件0、M^c内も全件0、both候補0、H witness0。
  - すなわち明示した新m4 coverは既知1,176 spreadsのどれも内包せず、補集合にも
    内包しない。少なくともこの自然なc=3構成から新2coverは出ない。

  **(3) 既知2cover1428のtrade-switch closure**
  round10の2955検証済みtrade（size24..50）を既知1428 2coversへ反復適用。
  wave1: frontier1428×2955→有効切替え2 events、族外新target2（ともにY0_type profile、
  ovY0 21,24）、1.5秒。wave2: frontier2→新target0。**1430で飽和**。
  この2族外targetはrandom Sp walkで固定1428 masksにそれぞれ103,007/35,062 stepで
  到達し、既知pseudo orbitの移送。新2cover/新orbitは得られず。
  （前段のroot directly scanでは固定1428からの初回切替え自体を2件と確認。）

  **(4) 境界** 以上は明示catalog・固定trade集合・既知spread集合に対する有限全数結果。
  Boolean三親演算、trade集合を更に増やした2cover探索、一般の固定Y0 SAT、E16以外の
  repair経路は未探査で、新2coverの非存在証明ではない。
---

## 要約

Round12はE16 repair（K3416）に加え、代数的最短路を全数検査した。明示m4 cover
40,992個の全840,151,536対で最大交差176・177超0、s150全84,692対はconstant load3
0でXOR 2coverなし。明示新m4 cover全13,512個は既知spread全1,176本のいずれもMにも
M^cにも含まず、spread-complement splice0。既知2cover1428の全2955トレード切替
closureは族外2個で飽和し双方既知Sp移送。有限集合に対する厳密負で、新しい2cover・
非対称2cover・固定Y0解決は未達。詳細は
[xor README](../experiments/w37-xor-intersections-round12-20261226/README.md)。
