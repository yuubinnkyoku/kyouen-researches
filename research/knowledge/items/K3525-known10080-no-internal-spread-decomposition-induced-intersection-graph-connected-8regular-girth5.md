---
id: K3525
title: "既知B-fixed 2cover 10080の内部50-line spread分解exhaustive census: 各coverの誘導line交差graph G_sは全件simple・connected・8-regular（100頂点/400辺）・triangle-freeでexplicit odd 5-cycleを持つ→全10080非bipartite。Spread分解可能cover0・内部spread S0・spread対0。独立bitset+BFS・networkx二重検証。Disjoint-spread partner探索分岐は適用不能（exhaustive negative）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no known10080 cover decomposes into two 50-line spreads
- induced line intersection graph known10080 connected 8-regular triangle-free odd girth5
- internal spread census exhaustive negative
relations:
- type: related
  target: K3390
  note: "Trade spine。Round9等のspread/trade構成と既知2cover族の関係。本項はliteral known10080が二つのspreadのunionでないことをexhaustiveに示す"
- type: related
  target: K3522
  note: "同じliteral known10080族の別構造census。全pair差connected/B-stableに対し、本項は内部spread分解不能。既知orbit画像nonBfixedやorbit外coverは対象外"
- type: related
  target: K3517
  note: "Trade最小24conditionalの文脈で、spread対S∪T（disjoint）は2coverかつvolume50 trade。既知10080内部にはspread分解が0。新2cover非存在の証明ではない"
artifacts:
- path: research/experiments/w37-spread-pairs-round28-20261227/results_summary.json
  role: certificate
  note: "census10080/10080 connected simple8-reg/triangle-free/odd girth5、bipartite0,decomposable0,internal spreads0,pairs0,profiles H_A4032/H_B3024/Y0_type3024全nonbip、independent verify全件"
- path: research/experiments/w37-spread-pairs-round28-20261227/README.md
  role: source
  note: "結果要約・files・再現方法"
- path: research/experiments/w37-spread-pairs-round28-20261227/REPORT.md
  role: source
  note: "spread分解↔誘導line交差graph bipartite同値の証明、全census表、奇5-cycle witness、独立検証、限界"
- path: research/experiments/w37-spread-pairs-round28-20261227/src/census.py
  role: solver
  note: "400 point pairsからG_s構築、BFS成分/2-color/odd-cycle witness抽出、degree check、bipartite時のorientation subset-sum DP(不使用)。wall15.49秒"
- path: research/experiments/w37-spread-pairs-round28-20261227/src/verify.py
  role: verifier
  note: "独立第2実装: point pencilsからline-meeting matrix→induced adjacency bitmask→bitset flood fill/2-coloring/conflict cert/triangle-free/stored witness geometry/networkx is_bipartite,is_connected全10080。wall33.83秒"
- path: research/experiments/w37-spread-pairs-round28-20261227/out/independent_verify.json
  role: certificate
  note: "independent verify: verified_covers10080,degree8 hist1008000,edge_count each400,components1, triangle_count0, witness_length5全10080,odd_girth5,bipartite bitset/networkx0, old1428+new8652 all nonbip, sample cycles geometry検証"
- path: research/experiments/w37-spread-pairs-round28-20261227/out/census_per_cover.json
  role: data
  note: "全10080 per-cover records: mask,component sizes,bipartite flags,odd5cycle line witness,profile,old1428 flag"
- path: research/experiments/w37-spread-pairs-round28-20261227/out/internal_spreads.json
  role: log
  note: "{} = internal spread S zero。partner spread enumeration未起動"
scope: "Tracked literal B-fixed known10080 covers各100lines/loads2の内部spread分解（S⊂s size50が各点1回被覆）のexhaustive negative。Line-intersection graph G_sは各selected lineが8点を通り各点でsの他1本と交わるので8-regular。全件connected/nonbipartiteで内部spread0。Known full Sp orbitのnonB-fixed transports・orbit外2cover・他family/m4・新2cover非存在は意味しない。"
evidence: |
  **(1) Spread分解↔bipartite同値**
  sを100-line2cover（各点load2）とする。S⊂s size50が各点をちょうど
  1回覆うならspread。残りs\Sも各点を1回覆うのでspread。逆にs=S∪T
  二つのdisjoint spreadsならsは2cover。
  G_s=induced line-intersection graph: vertices sの100 lines、2lines共有点
  があればedge。Selected line lは8点を通り、各点pでsの他1本l_pがpを
  通る。各l_pはlとp相異なる点でも交わることはない（2直線は高々1点）。
  よって各lの隣接は8本のl_pでsimple8-regular。SがspreadならS内の2linesは
  互いにskew=independent set、Tもindependent。逆にbipartite 2-coloring
  なら各色独立→各色pairwise skew。各色50本が400点各1回覆うかは
  G_sの各色独立だけでは各点に同色2本あり得る? 実際sは各点2本で、
  independent制約は同色2本が同じ点を通れない。各点の2本は必ず異色なので
  各色各点ちょうど1本。従って G_s bipartite⇔spread分解可能。
  更に各connected componentの二色class size(a_i,b_i)から向きを選び
  Σselected a_i or b_i=50となるorientation subset-sumが必要。本censusでは
  全件nonbipなので分岐不使用。
  
  **(2) 全10080 census**
  ```
    covers                         10,080
    vertices checked              1,008,000
    degree hist                   {8:1,008,000} 全vertex degree8
    edges per cover               400
    connected component count     {1:10,080}  全件1成分size100
    triangle-free                 全10,080 triangle count0
    explicit odd cycle witness    全10,080 length5
    bipartite covers              0
    decomposable covers           0
    internal spreads S            0
    unordered spread pairs        0
    profiles                      H_A4032 nonbip,H_B3024 nonbip,Y0_type3024 nonbip
    old1428/new8652               old1428 nonbip1428,new8652 nonbip8652
  ```
  All10080 induced G_sはconnected simple8-regular triangle-free odd girth5。
  各coverにexplicit length5 odd-cycle line witnessesを保存。
  Odd cycleがあるのでnonbip→internal spreadなし。Spread Sが一つもないので
  「Sにdisjointな350linesからpartner spread Tを列挙」分岐は適用不能、
  新cover候補なし。Overlap-1 disjoint spreads S,Tのunionは2coverかつ
  volume50 tradeだが、known10080はそもそもspreadのunionでない。
  
  **(3) 独立二重検証**
  First census BFS/2-colour/geometry odd-cycle witness15.49秒。独立verify.pyは
  point pencilsからline-meeting matrix→bitmask induced adjacency→bitset flood fill
  と独立2-colour conflict certificate→triangle-free/stored witness geometry→
  networkx is_bipartite/is_connected全10080、33.83秒。Bipartite cover bitset0・
  networkx0一致、degree hist/edge400/components1/witness length5/triangle0全一致。
  Sample3 coversのmask_hex/cycle_lines/intersection_points保存。
  
  **(4) 限界**
  Tracked literal known10080のみ。Non-B-fixed known-orbit transportsやorbit外
  coverは対象外。10080に内部spreadがないことは、disjoint spread pair族が
  存在しない証明でなく、新2cover・非対称cover・新orbit非存在の証明ではない。
  Complete computational census、formal proofではない。Tracked
  `w37-spread-pairs-round28-20261227`4.31MB README/REPORT/results/source/output。
---

## 要約

Known B-fixed 2cover10080の各々について内部50-line spread分解の有無を
exhaustiveに判定しました。各cover sの100本のうち2本が共有点を持つ関係で
誘導line-intersection graph G_sを作ると、全件が**simple 8-regular（1,008,000
vertex checks）・connected（1成分size100）・triangle-free・explicit odd 5-cycle
保持**で、**10080/10080非bipartite**。Spread分解可能cover0、内部spread S0、
spread pair0でした。独立bitset/BFS/networkx検証も全件一致。Known10080は
二つのspreadのunionではなく、disjoint spread partner探索分岐も不適用。
新2coverやorbit外coverの非存在を意味しません。
