---
id: K3420
title: "2-cover空間の有限全数構造: 明示1621個の有効2-cover全pair 1,313,010対の対称差tradeが全て単一連結balanced成分→二親component hybridは一切内部解なし。修復186起点のE0 tabu/SA walkは新規134個（H_A89/H_B25/Y0type20）を含む233 distinct coversを発見するも134/134がSp walkで既知1428に命中し既存orbit移送、trivial Aut/new profile0。186三元XOR全1,055,240は最小size126で2cover0。SAT no-good突破モデルもAut16・既知orbit"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all pairwise differences among1621 explicit 2-covers have one connected component
- no internal component hybrids exist among the1621 known-orbit 2-covers
- E0 tabu walk finds134 novel explicit 2-covers all Sp-transports of known1428
- no triple XOR of186 repaired2covers has size100
- SAT model outside1428 plus186 blocks has Aut order16 and hits known orbit
relations:
- type: depends_on
  target: K3416
  note: "round12の修復186個を起点に、E0 tabu/SA walkと全pair差tradeの成分分析を実施。186は既知pseudo orbit移送で、新規134も既存orbitに留まる"
- type: related
  target: K3408
  note: "非対称m4 coverは1,962個明示済みだが、2-cover側の新規134・hybrid・SATモデルはいずれも既知3 profileかつ既知pseudo orbit移送。非対称2coverは依然未取得"
- type: related
  target: K3293
  note: "Y0-disjoint2coverが存在すればtrivial stabilizer。本項の明示2cover pool1621にはY0を含むが、新規134・hybrid・SATのどれもY0重なり0を出さず、固定Y0未解決"
- type: related
  target: K3417
  note: "round12のXOR 2cover全数負に続き、本項は2cover同士の対称差tradeの成分分解と三元XORを検査。pairwise hybridはpool1621全対で不成立、三元XOR186もsize100候補0"
- type: related
  target: K3390
  note: "m2同士の差tradeはside size44..95の大tradeで、round10のm4差由来tradeとは別。小さな成分に分解されないため新2cover生成の交換操作には使えない"
artifacts:
- path: research/experiments/w37-m2-hybrids-round13-20261226/among186/README.md
  role: source
  note: "expanded1621 pool hybrid全数負のworker要約"
- path: research/experiments/w37-m2-hybrids-round13-20261226/among186/REPORT.md
  role: source
  note: "詳細: pool A186+B1428+E7、全1,313,010 pair BFS成分分解、NetworkX独立監査13545対、限界"
- path: research/experiments/w37-m2-hybrids-round13-20261226/among186/results_summary.json
  role: certificate
  note: "total_distinct1621,total_unordered_pairs1313010, groups A-A17205,A-B265608,A-E1302,B-E9996,E-E21,B-B1018878、全k_hist{1:n},multi0,internal_hybrids0"
- path: research/experiments/w37-m2-hybrids-round13-20261226/among186/pairs_summary_stats.json
  role: data
  note: "A-A全17205の成分サイズ・k統計。他group scan_*_stats.jsonも同dir"
- path: research/experiments/w37-m2-hybrids-round13-20261226/among186/pools.json.gz
  role: data
  note: "1621 pool masks/sources/profiles。A186,B1428,E7=Y0+root4+tradeclosure2"
- path: research/experiments/w37-m2-hybrids-round13-20261226/among186/audit_connectivity.json
  role: log
  note: "独立NetworkX incidence graph components: samples13545,mismatches0,all_single_balanced true"
- path: research/experiments/w37-m2-hybrids-round13-20261226/among186/scan_pairs.py
  role: verifier
  note: "全pairs差trade BFS成分分解器"
- path: research/experiments/w37-m2-walk-round13-20261226/README.md
  role: source
  note: "E0 tabu/SA walk要約:233 distinct hits,134 novel,全件既知orbit"
- path: research/experiments/w37-m2-walk-round13-20261226/REPORT.md
  role: source
  note: "詳細報告:サンプリング、検証、Sp membership、trade screening、限界"
- path: research/experiments/w37-m2-walk-round13-20261226/results_summary.json
  role: certificate
  note: "233 distinct=99 repaired以内+134 novel(H_A89,H_B25,Y0type20)。walk budget20M,134/134 hit,min691/median61591/max524387,terminal masks all known1428"
- path: research/experiments/w37-m2-walk-round13-20261226/novel134_evidence.jsonl.gz
  role: certificate
  note: "新規134各maskのprofile/overlapY0/源walk/hit step/terminal known mask証人"
- path: research/experiments/w37-m2-walk-round13-20261226/hits_classified.jsonl.gz
  role: data
  note: "全233 distinct hitsの個別classification"
- path: research/experiments/w37-m2-walk-round13-20261226/spwalk_novel_all.tsv
  role: log
  note: "134 novelのSp walk命中stepとterminal mask生ログ"
- path: research/experiments/w37-m2-walk-round13-20261226/walker.c
  role: solver
  note: "E0 tabu/SA/ILS walker source。固定100 lines, energy E=Σ(load−2)²、E0 hit収集"
- path: research/experiments/w37-m2-walk-round13-20261226/root/triple_xor186.json
  role: certificate
  note: "root三元XOR全C186,3=1,055,240、size histogram min126 max236、size100候補0,hits0"
- path: research/experiments/w37-m2-walk-round13-20261226/root/sat_outside.log
  role: log
  note: "root exact2of8 CNF+known1428∪rep186=1614 no-goodsで82.86秒model0 H_B loads2"
- path: research/experiments/w37-m2-walk-round13-20261226/root/sat_model0_aut_nx.json
  role: certificate
  note: "SAT model0のNetworkX linegraph Aut full enumeration:16 autos complete（identity+15非自明）、trivialでない"
- path: research/experiments/w37-m2-walk-round13-20261226/root/sat_model0_in_known1428.json
  role: log
  note: "SAT model0がrandom Sp walk100,555 stepでfixed1428 maskに命中した既知orbit証拠"
- path: research/experiments/w37-m2-walk-round13-20261226/root/tabu_novel0_aut.json
  role: log
  note: "rootが独立にm2-walk新規mask1個をNetworkX full enumeration: autos4、非自明（既知orbit移送と整合）"
scope: "round13の明示valid2cover pool1621に対する全pair pairwise hybrid有限全数負、および186起点E0 tabu/SA walkのbounded heuristic sampling。walk134 novelは全て既知orbitと正のSp移送で確定したが、他orbitが存在しない大域証明ではない。triple XORは186限定、SATは時間内model1個のみ。新/asymmetric2cover・固定Y0解決は未取得。"
evidence: |
  **(1) 明示1621個の全pair差tradeが単一連結balanced成分（全数）**
  pool:
  - A: round12 local-search repaired186（valid2covers、H_A136/H_B30/Y0type20）
  - B: known fixed B_pseudo-invariant1428（H_A586/H_B428/Y0_type414）
  - E7: Y0＋root独立CP-SAT修復証人4個＋trade closure new2個
  全**1621 distinct**をwplaneで100相異なる直線・全400点load2再検証、A∩B=A∩E=B∩E=∅。
  任意の2つのvalid2covers D1,D2についてP=D1\D2,N=D2\D1は点数incidenceが等しい
  trade。P∪Nの二部線交差graphの各連結成分はbalancedで、成分ごとにP側/Q側を
  選び直すとhybrid H=D1△(選んだ成分)は常に有効2cover。
  しかし全 `C(1621,2)=1,313,010` unordered pairsをBFS成分分解すると:
  ```
    group    pairs       k=1 connected   multi-component
    A-A       17,205         17,205             0
    A-B      265,608        265,608             0
    A-E        1,302          1,302             0
    B-E        9,996          9,996             0
    E-E           21             21             0
    B-B    1,018,878      1,018,878             0
    total  1,313,010      1,313,010             0
  ```
  **全pairが単一linked balanced成分**で、k=1なので内部hybrid候補は
  `2^1−2=0`。生成されるのは端点D1,D2自身のみ。全multi_*.jsonl.gzは空。
  A-Aの差side|P|46..93、最小差はB-Bのa24 trade440対・a28 1100対等も
  全て単一成分。独立NetworkX incidence-based connected-components監査:
  13,545 pairs（A-A200 random,B-B200 random,B-B |P|≤33全1826, B-E/A-E/E-E全数）
  mismatches0。**この1621 pool内のいかなる二親component hybridも新2coverを
  生まない**（有限全数負）。互いに異なる共役involutionを持つA186同士でも
  差が単一成分なので対称性を混ぜる余地がない。
  H_B/H_A等の既知profile同士・非既知involution間を含む点が重要。固定1428同士は
  共通B対称性でhybridもB対称になるが、A186は異なる共役対称性で、それら全pairも
  connected。Y0を含むE7とも全pair connected。

  **(2) E0 tabu/SA/ILS walkerの新規134個も全件既知pseudo orbit**
  round12修復186をseedに、固定size100・energy E=Σ(load−2)²=0の解をtabu search、
  SA、ILS reset等で探索（walker.c、budget/tenure等はREPORT）。
  - 得られた全生hitをdedupすると **233 distinct valid2covers**。全件独立検証:
    100相異なる直線・全400点load2。
  - 233のうち99は既にrepaired186内、direct fixed1428一致は0。残る
    **134個がrepaired186∪fixed1428の外の新explicit mask**:
    ```
      profile    novel134   all233 distinct hits
      H_A          89             158
      H_B          25              43
      Y0_type      20              32
    ```
    新profile0。これまでの既知3 profileのみ。
  - 134 novelに対しrandom Sp transvection walk（budget20,000,000 steps）実行:
    **134/134が既知fixed1428 maskに命中**、terminal mask134/134再検証・
    125 distinct known masks。hit step min691/p10 9,036/median61,591/
    p90 219,600/max524,387/mean95,749。walk-resistant0。
    よって134各Hはg(K) for K∈fixed1428の移送であり、既知pseudo-involution
    familyの既存orbit member。共役非自明stabilizerを持ち非対称ではない。
    新profile・新orbit・非対称2coverの証拠0。
  - 134 novelのovY0は H_A13..36,H_B12..35,Y0_type14..36。0/100なし。
    repaired186との最大重なり37..76。disjoint2coverなし。
  - これはbounded heuristic samplingで、E0解の全数分類ではない。低tenure tabuは
    小さい既知orbit部分集合を巡回しがちだったとworker報告。
  - rootは最初の新規mask1個を独立NetworkX full enumerationしAut order4
    （identity+非自明3）を確認、既知orbit移送と整合。

  **(3) 三元XORと直接SATの追加負**
  - **三元XOR全数（root）**: A186から重複なし三元 `C(186,3)=1,055,240` について
    `T=D1△D2△D3` のsize分布を計算。min126/max236、**size100候補は0**、
    よって各点load2の2coverは0（load2なら|T|=800/8=100が必要）。
  - **直接SAT（root）**: 400変数、各点8直線のうちちょうど2本を選ぶexact2of8
    CNF（25,600節）に、fixed1428＋rep186=1614 masksのno-good節を追加。
    CaDiCaL195が82.86秒で最初のモデルを発見: hex
    `0x310486054182018449408416042065022822820928810c03080d4502104340821431014c01140a4600ac0188b043820c450`、
    100直線loads2、profile H_B。既知block集合外だが、NetworkX linegraph
    full enumerationでAut order16（identity含む16 autos、complete）、
    random Sp walkが100,555 stepでfixed1428 maskに命中→既存orbit移送。
    追加モデル探索は時間切れでmodel1個のみ。SATでも新orbitは得られなかった。
  - 以上は有限pool・bounded探索の負で、別orbitや非対称2coverの存在を否定しない。
---

## 要約

Round13は明示1621個の有効2-cover（既知1428＋修復186＋root4＋closure2＋Y0）の
**全1,313,010 pair**について差tradeを成分分解し、全pairが単一連結balanced成分で
あることを厳密確認した。したがって二親component hybridはpool内に一切の内部解を
持たず、異なる共役involutionを持つ修復186同士でも対称性混合は不可能だった。
E0 tabu/SA walkは新規134個（H_A89/H_B25/Y0type20）を含む233 distinct coversを
得たが、134/134がSp移送walkで既知1428 maskに命中し、既知pseudo orbitの移送のみ。
三元XOR全1,055,240もsize100候補0、SAT no-good突破モデルもAut16既知orbit。
新profile・新orbit・非対称2cover・Y0-disjoint coverは未取得。非対称m4 cover
1,962個（K3408）は不変。

詳細は [m2 hybrids README](../experiments/w37-m2-hybrids-round13-20261226/among186/README.md) と
[m2 walk README](../experiments/w37-m2-walk-round13-20261226/README.md)。
