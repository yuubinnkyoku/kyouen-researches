---
id: K3536
title: "Global W(3,7) isotropic spread分類の独立監査: tracked1176全件valid・全690,900 pair交差hist{1:176400,8:514500}・disjoint0、clean-room unrestricted exact-cover DFSが同一1176 sets/同一nodes1,425,967を再現。5 explicit symplectic transvectionsが全68,600 unordered skew pairsを単一orbitで推移→各skew pairを21 spreadsが含み68600×21/1225=1176。よって全spreadは既知1176のみ、いかなる2つのspreadもdisjointでなく、 **spread-decomposable 2coverは存在せず、k≥2のdisjoint spread packingも存在しない**"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all W(3,7) spreads are the1176 tracked, no two disjoint
- no spread-decomposable 2cover or k>=2 spread packing
- exhaustive spread census and transitivity proof
relations:
- type: depends_on
  target: K3529
  note: "Round29 fixed-axis symmetric-map48-clique全21既知とdouble count68600×21/1225=1176。本項はclean-room独立全列挙＋explicit transitivityでglobal分類を確定"
- type: related
  target: K3525
  note: "Known10080内部spread分解0。本項は全spread1176・disjoint pair0→任意の2coverはspread分解不能なのでK3525を仮説なく強化。一般non-decomposable2coverは存在しうる"
- type: related
  target: K3390
  note: "Round6 spread pack1176 exhaustive claimを独立検証。Spread対S∪T由来のvolume50 trade/new2cover構成は不存在。Trade最小24の既知a24/a25等とは別"
- type: related
  target: K3553
  note: "Round32 spread-exchange theorem uses global spread pair intersection{1,8}: removing common D gives all restricted a42/a49 trades; counts514500/176400 unordered"
- type: related
  target: K3554
  note: "Round33 full PSp order138297600 single orbit on tracked1176 spreads; feeds global exchange-side noncontainment"
artifacts:
- path: research/experiments/w37-global-spreads-round30-20261227/README.md
  role: source
  note: "verdict:tracked claim verified no gap、validity/pairs、clean-room1176 same nodes、explicit transitivity68600、local21 double count、no spread-decomposable2cover k-packing corollary、minor report nits"
- path: research/experiments/w37-global-spreads-round30-20261227/REPORT.md
  role: source
  note: "詳細: clean-room geometry、unrestricted DFS、pair audit、group transitivity、corollary proof、limits/nits"
- path: research/experiments/w37-global-spreads-round30-20261227/results.json
  role: certificate
  note: "tracked claim verified true,1176 valid,690900pairs hist,disjoint0,global enumeration complete,explicit transitivity,local21,no spread-decomposable2cover"
- path: research/experiments/w37-global-spreads-round30-20261227/out_group_transitivity.json
  role: certificate
  note: "5 generator vectors [e1,e2,e3,e4,(1,1,0,0)], each preserves B all160000point pairs; pair orbit from{0,57}=68600 equals all; group order arithmetic Sp276595200/PSp138297600/stab4032"
- path: research/experiments/w37-global-spreads-round30-20261227/out_enumeration.json
  role: data
  note: "independent clean-room unrestricted DFS:1176 sorted spreads,nodes1425967,capfalse,all loads1,hash be36bd1c…4794cbc。Tracked sets equal"
- path: research/experiments/w37-global-spreads-round30-20261227/out_tracked_audit.json
  role: certificate
  note: "all1176 validity/distinct,690900 pairs histogram matches,local skew pair count21 all68600,total pair incidences1440600,eachline147spreads"
- path: research/experiments/w37-global-spreads-round30-20261227/enumerate_spreads.py
  role: solver
  note: "clean-room unrestricted exact-cover DFS, no root normalization/symmetry/forced lines"
- path: research/experiments/w37-global-spreads-round30-20261227/group_transitivity.py
  role: verifier
  note: "explicit transvection symplectic preservation all160000 pairs and BFS orbit all68600 unordered skew pairs"
- path: research/experiments/w37-global-spreads-round30-20261227/audit_tracked.py
  role: verifier
  note: "independent validity/pairwise/local-count audit tracked pack"
scope: "W(3,7)のisotropic50-line spread（全400点を1回被覆）の全分類とdisjoint pairsのみ。Clean-room geometryはtracked wplaneと完全一致、computational exhaustive certificate。Spread-decomposable2cover（二つのdisjoint spreadsのunion）とk≥2 disjoint spread packingの非存在を証明。一般2cover(H_A/H_B/Y0_type等)や非spread分解cover、固定Y0 E0、trade最小24・新trade非存在は意味しない。"
evidence: |
  **(1) Tracked round6 pack独立検証**
  Tracked `w37-spread-pack-round6-20261226/exactcover_all.json`
  SHA256 1a9720d0…11d9、1176 records。全件独立検証：
  - 1176/1176がsize50・distinct line indices・pairwise point-disjoint・
    400点loads histogram `{1:400}`・集合として全distinct。
  - 全C(1176,2)=**690,900 pairs**を再計算：intersection size histogram
    **`{1:176400, 8:514500}`**、合計=690900、**disjoint pair0**。
    Report/JSON recordedと一致。各spreadのpartner histは`{1:300,8:875}`全件同一、
    max intersection8/min1。
  - SHA note: recorded `be36bd1c…4794cbc`はflattened globally sorted multiset hash
    （independent clean-room hashと一致）。Per-spread-sorted concatは
    `b4d23618…e5c4a644`で別。Tracked REPORTの「525KB」は実file464,111Bの
    非数学的nits、data issueなし。
  
  **(2) Clean-room unrestricted enumerationがglobal completenessを独立確証**
  Tracked geometryと独立clean-room W(3,7) geometryがpoints/lines/through/perp
  全てexact一致。Root normalization・symmetry breaking・forced linesを一切使わない
  independent unrestricted exact-cover DFSが全spreadを列挙：
  **1176 spreads、nodes1,425,967、hit_cap false、all distinct/loads1、13.19秒**。
  Setはtracked packと完全一致（symmetric difference0）、tracked nodes
  1,425,967とも一致。Tracked `mode=all`実装がunrestrictedであることも静的に確認。
  従って既知packは単なるsliceでなく全spreadリスト。
  
  **(3) Explicit transitivityとlocal21/double count**
  Five explicit symplectic transvections `t_v(x)=x+B(x,v)v`（v=e1,e2,e3,e4,(1,1,0,0)）：
  - 各generatorが全160,000 point pairsでBを保存することをexact確認。
  - Unordered skew line pair `{0,57}`のBFS orbitが **全68,600 skew pairs**
    に一致（pair orbit0.131秒、total group transitivity3.1秒）。よって
    Sp(4,7)/PSp(4,7)はunordered skew pairs上transitive。Orbit-stabilizer
    arithmetic Sp276,595,200/68600=4032、PSp138,297,600/68600=2016整数。
  - Independent forced-pair DFSは固定skew pair `{0,57}`を含むspreadsを**21個**列挙、
    tracked indices0..20・round29 48-cliquesと一致。全68,600 skew pairsのtracked
    local count histも`{21:68600}`でzero missingなし。
  - 各spreadはC(50,2)=1,225 skew pairsを含む。全pair incidences=
    1176×1225=1,440,600=68600×21。Double count **68600×21/1225=1176**。
    Clean-room enumeration1176と合わせ、全spreadは既知1176以外ない。
    Eachline frequency全400lineで147spreads。
  
  **(4) Corollary: spread-decomposable2cover/k-packing不存在**
  Spread S,Tのunion Z=S∪Tが2cover（各点load2）なら、各点はSから1本、Tから
  1本を通る。SとTが同じlineを共有すればそのline上の点は自分の寄与と合算で
  loadが2にならない（または共有lineを除けば各点S only/T onlyで重複1）。
  正確にはS,T各spreadは各点ちょうど1本通る。Zの各点の通過本数は
  S,Tが同じlineを含む場合その点でunion distinct line count1、含まなければ2。
  Load2のためには全点で2 distinct lines必要⇒**S∩T=∅**。逆にdisjointなら
  unionは各点2で100-line2cover。
  全1176 spreads間にdisjoint pairは0⇒ **二つのspreadのunionである2coverは
  存在しない**。同様にk≥2のpairwise disjoint spreadsのpackingも存在しない
  （任意の2つでdisjoint pairが必要）。従ってY0-disjointであろうと何であろうと
  spread-union型2cover候補なし。K3525のknown10080内部spread0を全2cover仮説へ強化。
  一般のnon-decomposable2covers（known H_A/H_B/Y0_type）の存在・非存在や
  固定Y0 E0、trade最小24・新trade非存在は無関係。
  
  **(5) 限界・nits**
  Computational certificate（clean-room Python bitset exhaustive DFS＋explicit
  finite group orbit）でLean/formal proofや文献定理証明でない。Transitivityは
  5transvections生成部分群の全68600 pairs上の明示orbitで証明、geometryは
  W(3,7) clean-roomとtracked wplane exact一致。CP-SAT k2/k4 INFEASIBLE・
  known_scan等はtracked logs/JSONをinspectのみで独立再実行せず、exact-cover＋
  transitivityで結論に不要。Tracked `w37-global-spreads-round30-20261227`360KB。
---

## 要約

W(3,7)の50-line spread全分類を独立監査しました。Tracked round6 pack1176は
全件valid、全690,900 pairs再計算でintersection hist`{1:176400,8:514500}`・
disjoint0。更にclean-room geometry上の**unrestricted exact-cover DFS**が
root正規化なしで同一1176 sets・同一nodes1,425,967を再現しました。
5本のexplicit symplectic transvectionsが全68,600 unordered skew pairsを
単一orbitで推移することも確認し、independent fixed-pair DFSのlocal count21、
double count68600×21/1225=1176で全spreadが既知1176のみと確定。
Spread S,Tのunionが2cover⇔S,Tがdisjoint。Disjoint pair0なので
**spread-decomposable2coverは存在せず、k≥2 disjoint spread packingも不在**。
Known10080内部spread0（K3525）を全2coverへ仮説なしに強化しました。
一般non-decomposable2coversや固定Y0 E0、trade分類とは別です。
