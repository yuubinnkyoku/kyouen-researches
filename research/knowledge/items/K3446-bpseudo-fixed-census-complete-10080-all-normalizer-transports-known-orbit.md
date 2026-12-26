---
id: K3446
title: "pseudo-involution B固定2coverの完全 census はちょうど10080個（旧1428含む、新8652）。round7未完cube000を独立3探索木で2800にexhaust、6cube7280と合わせ全数。さらに明示symplectic normalizer N_Sp(<B>) order5376が旧1428から生成するorbit closureが14×672+4×168=10080で完全一致し、全10080が旧1428のsymplectic移送・profiles H_A4032/H_B3024/Y0type3024のみ・Y0重なり5..51。K3435と合わせ非自明stabilizerを持つ2coverは全て既知pseudo orbit内→新2coverは必然的に非対称"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- complete census of B_pseudo invariant line-side2covers is exactly10080
- all B-fixed 2covers are normalizer transports of known1428
- every symmetric2cover lies in known pseudo orbit
- any new2cover outside known orbit must be asymmetric
relations:
- type: depends_on
  target: K3435
  note: "PGSp全非pseudo素数位数類の不変2coverはsolver-reported不存在→非自明stabilizerを持つ任意2coverはpseudo-involution B固定族に属する。本項がそのB固定族全数を既知orbit内と確定し分類を完成"
- type: depends_on
  target: K3294
  note: "round7はB固定≥8894（6cube exhausted7280+cube000 partial1614）。本項がcube000を完全exhaust2800にし10080全体を確定、旧1428+新8652へ拡張。partial→complete"
- type: related
  target: K3293
  note: "Y0-disjoint2coverはtrivial stabilizer。全B固定census10080のY0重なりmin5でB固定内にdisjointなし。K3435と合わせ存在するなら非対称解のみ。非対称は未探索で非存在証明ではない"
- type: related
  target: K3436
  note: "高次m4対称カバーは幾何的A5/S4でH不変2cover0。B固定完全分類と整合し、対称2coverの唯一の既知familyはpseudo orbit"
- type: related
  target: K3445
  note: "同じround17の独立なtrade下界a≥18computational。対称性側の完全分類と小trade側の前進は別進展"
artifacts:
- path: research/experiments/w37-bfixed-census-round17-20261226/README.md
  role: source
  note: "B固定完全census要約:cube000 exact2800、3探索木一致、合計10080、profile/Y0 overlap、全2800のmembership walk"
- path: research/experiments/w37-bfixed-census-round17-20261226/REPORT.md
  role: source
  note: "詳細報告:round7 6cube再検証、R1-R9 run表、完全性・fidelity・独立検証・walk・限界・再現"
- path: research/experiments/w37-bfixed-census-round17-20261226/out/results_summary.json
  role: certificate
  note: "census exact10080=7280+2800,old1428 contained,new8652,profiles total HA4032/HB3024/YO3024;orbit_membership全2800/全1186 hits max767639"
- path: research/experiments/w37-bfixed-census-round17-20261226/logs/R2_file_subset_nu0_1200.log
  role: log
  note: "代表exhaust run R2: status exhausted,sols2800,nodes30348402,entries75991515,conflicts46227415,elapsed820.891s"
- path: research/experiments/w37-bfixed-census-round17-20261226/logs/R2_file_subset_nu0.sol
  role: certificate
  note: "R2完全2800 bitstrings生ログ。R3/R4/R5/R6/R7/R8/R9も同2800集合で一致、R1 nodecap1614がそのsubset"
- path: research/experiments/w37-bfixed-census-round17-20261226/logs/covers_all2800_hex.txt
  role: data
  note: "cube000全2800 masks hex"
- path: research/experiments/w37-bfixed-census-round17-20261226/logs/analyze_final.log
  role: log
  note: "全2800直接検証100lines/loads2/lp-invariant、bad=[]、profile/overlap統計"
- path: research/experiments/w37-bfixed-normalizer-closure-round17-20261226/README.md
  role: source
  note: "独立normalizer orbit closure:明示9 generators order5376、旧1428から18orbits=10080、全件検証、B固定完全censusとexact一致"
- path: research/experiments/w37-bfixed-normalizer-closure-round17-20261226/REPORT.md
  role: source
  note: "詳細:normalizer生成・行列・orbit BFS・closuresoundness・profiles/Y0/fixed-line層別・限界"
- path: research/experiments/w37-bfixed-normalizer-closure-round17-20261226/results_summary.json
  role: certificate
  note: "normalizer order5376,9 generators,18 orbits14×672+4×168,total10080,verified10080/bad0/Bfail0,profiles,overlapY0 min5 max51,fixed-line counts"
- path: research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json
  role: certificate
  note: "全10080 masks hex・新8652 hex・orbit sizes・group order（2MB）"
- path: research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/analysis_orbits.json
  role: data
  note: "全10080各のok/profile/Y0 overlap/per-cover記録"
- path: research/experiments/w37-bfixed-normalizer-closure-round17-20261226/src/orbits.py
  role: solver
  note: "明示symplectic normalizer matricesのexact closureとline permutations/旧1428 BFS"
- path: research/experiments/w37-bfixed-normalizer-closure-round17-20261226/src/analyze_orbits.py
  role: verifier
  note: "全10080の100lines/loads2/B不変/profile/Y0 overlap独立検証"
- path: research/experiments/w37-bfixed-census-round17-20261226/logs/walk_all2800_20M_seed777.tsv
  role: log
  note: "全2800 cube000 coversがrandom Sp transvection walkでknown1428へ命中:2800/2800,steps min8 median40844 max767639 cap20M"
scope: "W(3,7)直線側m=2のB_pseudo不変2cover有限censusとnormalizer orbit closure。完全性はround7六cube exhausted＋本項cube000 C列挙3探索木exhaust、および独立normalizer closure total一致に基づく。K3435の非pseudo対称類排除はsolver-reported negativesを含むため、『全対称2cover=既知pseudo orbit』の結論はその前提条件付き。非対称2cover・Y0-disjoint解の存在/非存在、固定Y0、新profileは未決。"
evidence: |
  **(1) cube000の完全exhaustと全B固定census10080**
  Round7 K3294はB_pseudo不変2cover quotient（204 line orbits=8固定+196対、
  201 equations,target100）をroot line equation x0+…+x7=2の
  (x0,x1,x2)∈{0,1}³で7 cubesに分割し、6 cubes exact exhausted=7280、
  cube000=x0=x1=x2=0のみ900秒timeout1614だった。
  Round17worker bfixedがtracked quotient_search.cをgcc -O3で再構築
  （R1 nodecapでround7の1614・conflicts29,851,200・profile572/504/538・
  min overlap5を完全再現）。cube000を8つの長時間run（1200秒上限）で走らせ、
  **R2..R9すべてstatus exhausted・solution数ちょうど2800**、R2..R9の
  2800集合は一致、R1の1614はその先頭subset。異なる3探索木:
  ```
    tree/config        nodes       entries     conflicts   elapsed_s  solutions
    R2 subset/first    30,348,402  75,991,515  46,227,415   820.891      2800
    R3 var/first       43,095,479  86,185,359  43,089,880   799.659      2800
    R4/R5 var/deg/wdeg 43,090,043  86,174,487  43,084,444   921–927      2800
  ```
  （R4/R5のconflicts表記はresults_summary参照。8 exhaustive config全て同一集合。）
  よってcube000 **exactly2800**。round7の6 exact cubes
  001:1808,010:2128,011:512,100:2128,101:512,110:192 合計7280と合わせ、
  **B_pseudo不変line-side m=2 covers総数=7280+2800=10080 distinct**。
  下限でなく完全census。旧1428は全て含まれ、旧1428外 **8652新**；
  round7 partial union8894から **+1186新**（8894→10080）。
  全2800 bitstringを独立expanderで展開し、2800/2800が100相異なる直線・
  全400点load2・B不変（bad=[]）。旧1428展開はtracked1428 masksと完全一致。

  **(2) 明示symplectic normalizer N_Sp(<B>) order5376のorbit closure**
  別worker alt17が独立に、B pseudo-involutionをnormalizeする
  symplectic行列群N≤Sp(4,7)を明示9 generatorsで構成（commuting・anti-commuting
  含む、exact matrix closure **order5376**、追加random samples全てclosure内）。
  Nをtracked旧1428 coversへ作用させexact orbit BFS:
  ```
    orbit数18 = size672が14個 + size168が4個
    14×672 + 4×168 = 9408+672 = 10080 distinct covers
    = 旧1428 + 新8652（旧1428全包含）
  ```
  全10080を独立検証: size100・相異なる直線・各点load2、
  **10080/10080 ok、bad0、B不変失敗0**。profileも
  **H_A4032・H_B3024・Y0_type3024**でbfixed完全censusとexact一致。
  固定直線数fは **f=2が1344（全てY0_type）、f=4が8736
  （H_A4032+HB3024+Y0type1680）**のみ。奇数fはSATで即不成立、
  Nの作用で得られないB固定解が残らないことは、(1)独立完全census総数10080と
  N-closureのdistinct総数10080の完全一致による。したがって
  **B固定2coverの全体は旧1428のN_Sp(<B>)移送（従って既知Sp orbit）ちょうど10080個**。
  closure単独は≥10080だが、独立exhaust総数との一致がexhaust性を与える。

  **(3) Y0重なり・membership**
  全10080のY0重なりは **min5・max51**（min5は1個、max51は1個）。
  旧1428は9..45、新8652は5..51。**overlap0–4のB固定coverは0**。
  bfixed workerは全2800 cube000 coversにrandom Sp transvection walk
  （cap20M、tracked known1428をtarget）を実行し、
  - 新1186 beyond1614: **1186/1186 hit**、steps min33/median41080/p90 177349/max711892。
  - 全2800: **2800/2800 hit**、steps min8/median40844/p90 177284/max767639。
  正のhitはknown1428からのinvertible symplectic移送を証明。alt17の正常化群
  構成は他5852も含む全10080がsymplectic移送であることを代数的に示す。
  walkはbounded positive evidence、group closureはexact。

  **(4) 分類定理への統合と限界**
  K3435: 非pseudoな全素数位数symmetry class（inner order3/5/7、R、outer
  split/nonsplit involutions）は有効2coverを固定しない（solver-reported）。
  任意の非自明有限stabilizerは素数位数元を含むので、対称2coverはpseudo-involution
  B固定族に属する。本項(1)-(2)によりB固定族全10080は既知pseudo orbit内。
  よって **局所的に非自明なstabilizerを持つW(3,7)有効2coverは全て既知pseudo
  orbitに属する**。対偶として **既知orbit外の新2coverは必ず非対称（trivial
  stabilizer）**。既知orbitはこの10080等の対称カバーとそのSp移送から成る。
  - 条件付き: K3435の負はsolver-reportedで独立DRATなし、特にouter nonsplitは
    root CP-SAT1実装のみ。またC完全censusはC enumerator/cube partitionの
    soundnessに依存。normalizer closureは独立検証可能なexact行列計算。
  - 非対称2coverの存在/非存在は何も証明しない。固定Y0 disjoint解はK3293により
    非対称でなければならないが、その非存在は未証明。B固定内にdisjointなしは
    認証済み（min5は観測完全censusの最小で、非対称側の下限ではない）。
  - 既知3 profileは全B固定で尽きるが、非対称新orbitが同profileを取る可能性は
    排除されない。新2cover発見は非対称探索が唯一の的。
---

## 要約

Round17のカップストーンです。pseudo-involution B固定2-coverの未完だった
cube000を独立3探索木・8 exhaustive runで**ちょうど2800**に完成させ、round7の
6 cubes7280と合わせ **全B固定census=10080 distinct**（旧1428含む、新8652、
round7比+1186）を確定しました。全件が100直線・loads2・B不変、profilesは
**H_A4032・H_B3024・Y0_type3024**のみ、Y0重なり5..51。
さらに独立に明示symplectic normalizer `N_Sp(<B>)` order5376を9行列で構成し、
旧1428への作用が **14×672+4×168=10080** の18 orbitsでB固定全数と完全一致、
全10080が旧1428のsymplectic移送であることを示しました。K3435の非pseudo
対称類排除と合わせ、**非自明stabilizerを持つ2coverは全て既知pseudo orbit内**、
**新2coverは必ず非対称**という分類に到達しました（K3435のsolver-reported負と
C exhaustive censusの正確さに条件付き）。非対称2cover・固定Y0 disjoint解は
依然未取得・未排除です。
