---
id: K3486
title: "固定Y0の幾何stabilizer H=Aut_geom(Y0)≅D16 order16（全PSp内）を明示: points25 orbits各16、lines31 orbits、Y0 9 orbits、free300 22 orbits。Lines103/117はHがswapするsize2 orbit、Dは単一H-orbit16点。Tracked E16 4 seedsのH-closureは8 valid E16 masks（2 orbits×4、新規4 masks N0,N1,N4,N5）、E24 tracked3 seedsは各trivial stabilizer自由orbit16→48 valid images（45新）。H-lex-leader全300-bit CP-SAT300秒はcanonical E16・bound E≥0止まりで改善なし。K3290のPGSp最小overlap2 histogram再現"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- Y0 geometric stabilizer order16 D16 orbits free300 22 E16 closure eight masks
- four new E16 masks from H orbit of tracked seeds
- full300 bit lex-leader symmetry breaking CP-SAT no improvement
relations:
- type: depends_on
  target: K3290
  note: "tracked exhaustive GSp orbit overlap of Y0 min2/outermin4/stab16をrecompiled toolで再現。本項はexplicit stabilizer Hとorbit action・residual landscapeを詳細化"
- type: depends_on
  target: K3475
  note: "固定Y0 E16/E24 plateau landscapeに群作用を追加。E16観測8 masksはH orbit2つ、E24 images48。HはD=L103∪H117とE16 defect supportを保つ"
- type: related
  target: K3459
  note: "round18 E16観測4 masks（K3459）はH-closureの半分。残り4新masksはH画像。E16 basinが幾何対称構造を持つことを示す"
- type: related
  target: K3485
  note: "同じround25の独立成果: trade capstone min volume24 computational。固定Y0非存在/新2cover非存在は意味しない"
artifacts:
- path: research/experiments/w37-y0-orbits-round25-20261227/README.md
  role: source
  note: "H=D16 order16、points/lines/Y0/free orbits、special lines103/117,D、E16 closure8/新4、E24 images48/新45、lex CP-SAT300秒boundE0、再現手順"
- path: research/experiments/w37-y0-orbits-round25-20261227/stab_results.json
  role: certificate
  note: "explicit16 stabilizer matrices/generators、orbit partitions全400lines/points、E16/E24 images実hex/検証/stabilizers"
- path: research/experiments/w37-y0-orbits-round25-20261227/stab_out.txt
  role: log
  note: "group order16 orders{1:1,2:9,4:2,8:4}=D16、point25×16、all-line orbits{2:2,4:1,8:7,16:21}、Y0 9 orbits{2:2,8:2,16:5}、free22{4:1,8:5,16:16}、103/117 swap,D invariant,E16/E24 closure"
- path: research/experiments/w37-y0-orbits-round25-20261227/gsp_hist_repro.txt
  role: certificate
  note: "tracked gsp_orbit_hist再実行:276,595,200 pairs,min overlap2,overlap10016,PGSp orbit17,287,200 images、PSp/outer counts。K3290再現"
- path: research/experiments/w37-y0-orbits-round25-20261227/gsp_hist_repro.log
  role: log
  note: "frames_Q7,683,200 det/gram/inv/line bad0、wall4.725秒、hist_all/PSp/outer、small overlap witnesses"
- path: research/experiments/w37-y0-orbits-round25-20261227/sb_full300_w16_s1.json
  role: certificate
  note: "lex-leader full300 compact chord CP-SAT w16 seed1 300.514秒 FEASIBLE E16 hex840462…, raw bound400→E≥0, canonical lex leader under H true, lex_audit4912 cases, aux4500 constraints26940"
- path: research/experiments/w37-y0-orbits-round25-20261227/sb_search_stats.json
  role: log
  note: "SB search per-run stats/no E0/no proof、lex audit details"
- path: research/experiments/w37-y0-orbits-round25-20261227/stab.py
  role: verifier
  note: "explicit H closure/order、matrix action検証、orbits、E16/E24 image closure"
- path: research/experiments/w37-y0-orbits-round25-20261227/solve_sb.py
  role: solver
  note: "full300 free lines lex-leader under15 nonidentity H elements、CP-SAT compact chord objective"
scope: "Y0固定の幾何stabilizerとfinite orbit閉包、lex-leader CP-SAT300秒のbounded結果。H order16 D16、E16 closure8 masks・E24 tracked seeds orbit48は明示symplectic matrix作用でvalid検証。Full residual E0/E<16 witnessなし、global非存在証明なし。Lex run FEASIBLE canonical E16 boundE≥0のみでbound改善なし、非網羅。K3290 histogramはtracked exhaustiveの再現。新2cover/非対称2cover/固定Y0非存在を意味しない。"
evidence: |
  **(1) H=Aut_geom(Y0) explicit order16 D16**
  Worker y0-orbits25がtracked PGSp/Sp transvection枠組みでY0を集合として保つ
  幾何自己同型を列挙。H order **16**、全員PSp内、abstract **D16=<r,s|r^8=s^2=1,srs=r^-1>**
  （r_idx5,s_idx1）。Element orders `{1:1,2:9,4:2,8:4}`。
  Explicit16 stabilizer matricesが400点・400直線を置換しY0を集合として保つことを
  直接検証。Tracked exhaustive GSp overlap toolを再compile・rerun:
  全276,595,200 pairs、min overlapY0=2、overlap100 count16（PSp16/outer0）、
  PGSp orbit size17,287,200 images。K3290の完全分布を再現
  （hist all: ov2 32,ov3 256,ov4 1792,...ov10016、outer最小4）。
  
  **(2) Orbit分解**
  ```
    object        orbits   sizes
    points           25    16×25 (semiregular)
    all 400 lines    31    16:21, 8:7, 4:1, 2:2
    Y0 100 lines      9    16:5, 8:2, 2:2
    free 300 lines   22    16:16, 8:5, 4:1
  ```
  - Lines **103と117**は同一size2 orbit、8 elementsがswap・各D8(stab order8)。
    D=points(103∪117)はHの単一regular orbit16点。Tracked E16欠損support Dが
    H不変であることを説明。
  - Overlap-3 lines {117,137,302}は全てY0内。137はregular Y0 orbit member
    （trivial stabilizer）、302は146とのsize2 orbit・C8 stabilizer。
  
  **(3) E16 H-closure: 8 masks、2 orbits×4、新規4**
  Tracked E16:0..3の4 seedsは個別H不変でない。H-closureは
  **8 valid E16 masks、2 orbits size4**。
  - Orbit A: tracked E16:0,E16:2＋新規N4,N5。
  - Orbit B: tracked E16:1,E16:3＋新規N0,N1。
  全mask E16,I408,hist{1:8,2:384,3:8}、defects exactly D、stabilizer V4 order4。
  新規4 masks N0,N1,N4,N5は既存tracked w37-y0 text outputsに不在。
  Canonical lex-min reps: orbitA=new N4 `41054120…`、orbitB=tracked E16:3
  `84046200…`（global E16 min、lex CP-SAT hint hex
  `8404620065241110882410d2050242228440aa00c402189488208a01c03050904908448661001150028a89042e0c09282860`）。
  よってround18で観測した4 masksはH-closureの半分で、残り4つは幾何画像として
  新に得られた有効E16状態。以前の「E16は旧4 masksのみ」は観測sampleについて
  正しかったが、H閉包を取ると8 distinctに拡張される。
  
  **(4) E24 images**
  Tracked E24 seeds3つは各trivial stabilizer、free H-orbits size16で互いにdisjoint。
  合計 **48 valid E24 images**、tracked3以外45新（うち20は既存tracked出力に存在、
  25は既存tracked未出現）。DefectsはD外。Round19 2,937 plateauの一部をH対称性が
  結ぶことを示す。
  
  **(5) H-lex-leader symmetry-broken full CP-SAT**
  Full300 free lines compact chord modelへHの15非identity全員について
  300-bit lex-leader制約を線形化（aux Bool4,500、linear constraints26,940追加）。
  Direct lex比較4,912テストでencoding audit。16workers seed1 300秒:
  **FEASIBLE canonical E16 E=16,I=408,Q=8、raw bound400→E≥0のまま**。
  2nd solutionなし、bound改善なし、E0/E<16なし、OPTIMAL proofなし。
  Symmetry breakingで|H|=16分の削減を入れてもglobal boundは改善せず、固定Y0は
  依然open。Lex CP model自体はvalid canonical representativeを返し、結果は
  tracked E16 canonical maskで独立hex/E再計算一致。
  
  **(6) 限界**
  H orbit閉包は明示matrix検証済みだが、E24 2,937全体やE16以外の低energy全状態の
  分類ではない。H-lex CP-SAT300秒はboundedでUNKNOWN/FEASIBLE boundE0のみ。
  固定Y0 disjoint解は未取得、E0/E<16非存在は未証明。新2cover/非対称解の非存在も
  意味しない。Tracked `w37-y0-orbits-round25-20261227`0.44MB README/REPORT/
  results/stab JSON/scripts/logs/sb outputs。
---

## 要約

固定Y0の幾何stabilizer `H=Aut_geom(Y0)` を明示し、**order16・abstract D16・全員PSp内**
と検証しました。Pointsは25 orbits各16、全400 linesは31 orbits
（16:21,8:7,4:1,2:2）、Y0は9 orbits、free300は22 orbits。特にlines103と117は
Hがswapするsize2 orbitで、E16欠損support Dは単一H-orbit16点です。
Tracked E16 4 masksのH-closureは**8 valid E16 masks（2 orbits×4）**で、
新規N0,N1,N4,N5を加えます。E24 tracked3 seedsは各trivial stabilizerで
H-orbits48 valid images（45新）を生成しました。K3290のPGSp最小overlap2分布も
再現。H-lex-leader symmetry breakingを入れたfull300 CP-SATは300秒で
canonical E16・bound E≥0止まり、改善なし。固定Y0は依然openで、E0/E<16非存在や
新2cover非存在の証明ではありません。
