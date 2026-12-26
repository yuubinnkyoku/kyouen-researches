---
id: K3408
title: "Round10第2世代gen2新m4 cover全11,524個の自己同型を完全分類: 位数1（trivial stabilizer=非対称）が1,646個=823相補対、位数2が8,382・4が1,296・6が54・8が146。line graphとcolored incidence graphの位数は11,524/11,524一致、全件exhaustive完走。trivialは24 classes（うち14 classes=598 masksはgen2 NEW-ONLY profile）。Round9の164個と合わせ非対称m4 cover1,810個。round12はround11新236個（trivial136）と未分類r10-only82個（trivial16,位数3/6/24/60出現）も全数分類→明示非対称合計1,962個、既知24 classes外の新trivial classなし"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- 1646 asymmetric gen2 m4 covers with trivial stabilizer
- full Aut census of 11524 second-generation switched m4 covers
- Aut orders 1 2 4 6 8 and 24 trivial profile classes for gen2 covers
- 1810 explicit asymmetric m4 covers across round9 and gen2
relations:
- type: depends_on
  target: K3400
  note: "round10第2世代switchが生成したaugmented外の新m4 cover11,524個を全件自己同型分類。gen2 NEW-ONLY65 classesのうち14 classes598 masksがtrivial stabilizer、残り51 classesは位数2/4/8"
- type: depends_on
  target: K3399
  note: "round9新1670の完全census（位数1:164,2:1340,4:166）を拡張。gen2は位数6・8の新自己同型型も出現。round9とgen2はmask不交なので非対称証人合計164+1646=1810個（少なくとも）"
- type: related
  target: K3351
  note: "局所swap探索の新m4なし有界負に対し、automorphic switchで得たgen2集合は多数の非自明対称型位数1を含む。非対称m4の存在と豊富さを明示"
- type: related
  target: K3293
  note: "Y0-disjoint2coverに必要なtrivial stabilizerをm4側で大量に明示。ただしgen2全件分割不能・Y0重なり28..73で新しい2cover/disjoint pairは得られていない"
artifacts:
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/README.md
  role: source
  note: "worker最終README:全11,524両graph完走、位数・profile class別・独立検証・限界"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/REPORT.md
  role: source
  note: "詳細報告: 方法・C port検証・24 trivial classes witness・新位数6/8・profile homogeneity"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/census_summary.json
  role: certificate
  note: "total11524,pairs5762,all_rows_complete_line/bip true,incomplete_rows[],exact_order_hist{1:1646,2:8382,4:1296,6:54,8:146},line_vs_bip_agreement11524,trivial_masks1646,pairs823,24classes,per_class"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/census_gen2_all.tsv
  role: data
  note: "全11,524 mask個別の自明性・line/bip Aut count/order/complete/nodes/profile/overlap"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/trivial_gen2_hex.txt
  role: certificate
  note: "trivial stabilizer 1,646 masksのhex一覧"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/trivial_gen2_aut.jsonl.gz
  role: certificate
  note: "trivial1646のmachine-readable証人。line/bipのcount1/complete/nodes/order"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/witnesses/index.json
  role: certificate
  note: "24 trivial classes代表証人index。同ディレクトリclass*.jsonにhex/200直線/profile/Aut結果"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/witnesses/class022.json
  role: certificate
  note: "gen2 NEW-ONLY trivial class22代表。class23等と対。全24 classesの代表をwitnessesに保存"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/ir_aut.c
  role: verifier
  note: "exact individualization-refinement C port。round9 tracked1670とcount/complete/nodes/order完全一致で検証、全gen2 11524を12threads256.2s failures0"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/ir_scan_gen2.py
  role: verifier
  note: "tracked Python exact enumerator driver。gen2 NEW-ONLY1510を両graph完走663.5s"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/verify_witnesses_python.py
  role: verifier
  note: "24 trivial class代表をtracked Python IRで再検証、24/24 complete identity both graphs"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/results/c_round9.jsonl
  role: log
  note: "C port vs round10 tracked census1670/1670 agreement"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/results/witness_python_verify.jsonl
  role: log
  note: "24 witness independent Python再検証結果"
- path: research/experiments/w37-asymmetric-gen2-census-round11-20261226/root/gen2_witness0_nx.json
  role: log
  note: "root独立NetworkX full enumeration: gen2 mask0 e1f41b6b... Aut count1 identityのみ110.95秒、trivial graph Aut true"
- path: research/experiments/w37-asymmetric-new236-round12-20261226/README.md
  role: source
  note: "round12追加census: round11新236を両graph完全分類。orders{1:136,2:72,4:26,24:2}、trivial136=68相補対"
- path: research/experiments/w37-asymmetric-new236-round12-20261226/census_summary.json
  role: certificate
  note: "236全行complete,line/bip一致236,trivial136 pairs68,trivial classes6=gen2既知{22,23,56,57,125,126}のみ,新trivial class0,order24新最高"
- path: research/experiments/w37-asymmetric-new236-round12-20261226/trivial_new236_aut.jsonl.gz
  role: certificate
  note: "trivial136のmachine-readable Aut証人"
- path: research/experiments/w37-asymmetric-new236-round12-20261226/witnesses/index.json
  role: certificate
  note: "trivial6 round11 classes代表およびorder24代表 witness index"
- path: research/experiments/w37-asymmetric-new236-round12-20261226/r10only82/summary_r10only82.json
  role: certificate
  note: "optional r10-only82完全census: line/bip82一致完走、orders{1:16,2:34,3:4,4:6,6:2,24:10,60:10}、trivial16=8対は全てbase162由来・既知24 classes内、新最高order60"
scope: "round10 gen2新m4 cover全11,524のline graph/colored incidence graph自己同型完全分類。C exact portをround9既存censusと1510 Python双方で検証。非自明位数6/8の自己同型が幾何collineation由来かは未解析。trivial stabilizerのみが非対称m4の厳密証明。gen2全件分割不能・新2cover未取得。"
evidence: |
  **(1) 全数結果（exhaustive complete, cap未達0）**
  gen2新m4 covers11,524 masks=5,762相補対（K3400、augmented29,150外）について
  200頂点line-collinearity graphとcolored bipartite incidence graph（200 line
  color0 deg8 +400 point color1 deg4）の両方の自己同型を完全列挙。
  ```
    |Aut|   masks   complement pairs
      1      1646          823
      2      8382         4191
      4      1296          648
      6        54           27
      8       146           73
    total  11524         5762
  ```
  `all_rows_complete_line=true`, `all_rows_complete_bip=true`, `incomplete_rows=[]`。
  line graphとcolored incidence graphの位数は **11524/11524一致**。
  全5,762相補対で両員の位数一致（pair histogram1+1:823,2+2:4191,4+4:648,
  6+6:27,8+8:73）。profile classは147類すべて単一位数で均一。
  class数: 位数1が24 classes、2が89、4が24、6が6、8が4。

  **(2) trivial stabilizer（非対称m4）の内訳**
  ```
    gen2 NEW-ONLY65 classes (1510 masks) trivial: 598 masks=299 pairs in14 classes
      classes [22,23,50,51,56,57,83,85,119,120,122,123,125,126]
      class sizes:105,105,65,65,63,63,40,40,9,9,9,9,8,8
      overlapY0 range34..66
    round9-profile-match76 classes (9960 masks) trivial:1048 masks in10 classes
      classes [16,17,18,19,34,35,38,39,40,41], overlapY0 28..72
    known-profile-match6 classes (54 masks): all Aut order6, trivial0
  ```
  NEW-ONLY65の位数内訳: order1 14 classes/598 masks、order2 35/594、
  order4 12/172、order8 4/146。round9-profile-match76: order1 10/1048、
  order2 54/7788、order4 12/1124。known-match6: order6 54。
  位数6はknown-profile-match6 classesのみ、位数8はNEW-ONLY classes
  [60,61,111,112]のみ（146 masks）。gen2 trivial合計 **1,646 masks=823 pairs**、
  24 skew-profile classes。trivial全体のY0重なり28..72、0/100なし。
  gen2 masksはround9 masksと不交（augmented外）なので、Round9 trivial164と合わせ
  **明示的非対称m4 coverは164+1646=1,810個**（少なくとも）。

  **(3) 証明と独立検証**
  trivial line graph Aut⇒任意のg∈Aut(W(3,7))がCを保てば200直線を個別固定、
  Cは全400点を覆い各点はC中4直線の交点→全点固定→g=id。よってStab(C)={1}。
  位数1の1,646個は非対称exact m4 cover。
  - tracked Python exact enumerator: gen2 NEW-ONLY1510（両graph）を663.53秒/16workers、
    line/bip orders `{1:598,2:594,4:172,8:146}`完全一致。
  - C exact individualization-refinement port `ir_aut.c`: まずround10既知round9
    census1670とcount/complete/nodes/exact order **1670/1670一致**。gen2
    NEW-ONLY1510でもPythonと1510/1510一致。全gen2 11,524を12 threads256.19秒、
    failures0・cap全くなしで完走。
  - 24 trivial class代表 witnessをtracked Python IRへ直接再入力し24/24
    identity both graphs, complete, count1、node counts Cと一致（13.9秒）。
  - root独立NetworkX GraphMatcher full enumeration: gen2 canonical mask0
    hex `0xe1f41b6bd34464d256f27255a2693656b6878662c2e5fc234636a3c378f2646234ed3ccaa4cc0fc5d364b1f2b9abd0df1b4`
    line graph2400edges/degree24、autos=1 identityのみ110.95秒、early breakなし。
    mask0はNEW-ONLY true class23（total class22/23各105 masks）。
  - 自己同型位数2/4/6/8の非自明元が幾何collineation由来かは別途。非対称性には
    位数1のgraph trivialityで十分。新しい2cover・固定Y0拡張は本項から未取得。

  **(4) round12追記: round11新236個のAut census、非対称136追加・合計1,946**
  round11のtrade-derived新236（全件loads4、相補閉）を同じC exact portと
  tracked Pythonで両graph分類。全236完走・未完了0、line/bip位数236/236一致。
  ```
    |Aut|   masks  complement pairs
      1       136         68
      2        72         36
      4        26         13
     24         2          1
  ```
  全118相補対で両員同位。**trivial stabilizer 136 masks=68対**は
  round11 histogram classes {0,1,15,17,26,28}に属し、既知gen2 trivial classes
  {22,23,56,57,125,126}へ写る。すなわちtrivial個体は既知24 classesの範囲内で、
  **新trivial profile classは0**。136のうち134がbrand-new、2はround10 base162の
  再発見。trivialのovY0は33..67、0/100なし。
  - 新最高位数 **order24** の2 masks=1相補対が出現。brand-new222のknown383-profile
    classes pair42、canonical `0x3abb896d...` ovY055、complement `0xc5447692...`
    ovY045。両graph完全enumerationでcount24,complete,node201。既存シリーズの
    最高orderはround9 max4,gen2 max8だったので新しい自己同型型。
  - 他status: extra12-only2 classes12 masksはorder2、round9-profile48は
    order2が24・order4が24、known383-profile2はorder24。trivial0。
  - 検証: 新規compile C exeをgen2 tracked C結果と25 held-out masks
    （orders1,2,4,6,8各5）で完全一致確認。tracked Python IRが36/36 masks
    （36 hist classes各代表）で一致、trivial6 class代表も直接identity確認。
  - よって不交な明示集合Round9 164＋gen2 1,646＋round11新236の136
    = **非対称exact m4 cover 1,946個=973相補対**。round10 trade由来の
    未分類base/extra82個は含めていない。
  - **optional r10-only82も追加分類**（round10 outside174からgen2・r11newを除く
    82=base162由来72+extra12由来10）。同じC exact portで全82完走・line/bip一致、
    位数 `{1:16,2:34,3:4,4:6,6:2,24:10,60:10}`。trivial16 masks=8対は全て
    base162由来で既知gen2 trivial classes {22,23,50,51,56,57}内、新trivial
    class0。order3/6/24/60は新最高型で、order60の10 masks=5対がcompleteで
    count60（cap64未到達）。optional82はC portのみで個別Python再列挙は未実行
    （同一Cは既にheld-out gen2・r11newで検証済み）。以上を足すと4つの不交な
    明示集合で **非対称m4 cover 1,962個=981相補対**（Round9 164＋gen2 1,646＋
    r11new236の136＋r10only82の16）。trivial profile classは依然既知24 classes
    のみで、新規trivial classは0。非自明order60等の幾何実現は未解析。
---

## 要約

gen2新m4 cover全11,524個を両graphで完全分類し、**trivial stabilizerが1,646個
（823相補対、24 profile classes）**あることを厳密確認した。位数分布は
1:1,646、2:8,382、4:1,296、6:54、8:146。NEW-ONLY65 classesでは14 classes
598 masksが非対称で、位数8の新型4 classesも含む。C/Python/NetworkXの独立検証を
重ね、Round9の164個と合わせ**非対称exact m4 cover 1,810個**を明示した。
新しい2-cover・固定Y0解決・a<24トレードは未達。

詳細は [gen2 asymmetric census README](../experiments/w37-asymmetric-gen2-census-round11-20261226/README.md)。
