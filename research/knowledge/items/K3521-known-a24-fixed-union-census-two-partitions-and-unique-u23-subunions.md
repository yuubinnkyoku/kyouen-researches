---
id: K3521
title: "既知明示a24 tradeの固定union census: 第一trade U24=192点に含まれる直線48本、第二tradeは54本。DLXとbitmaskの独立2実装が全分解を列挙し、両U24とも分解は既知の2 sidesのみ（partitions2,pairs1,extra0）。さらに各24個のU23 sub-union（184点）は含まれる直線39本/43本、partition each uniqueで既知R側24以外の解0（DLX nodes576）。確認した既知union内に新a23/a24 tradeなし・capstoneと整合"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- both explicit a24 trades have unique known U24 decompositions
- all24 U23 subunions of each explicit a24 trade uniquely decompose to known23 lines
- fixed-union partial a23/a24 exact-cover census negative
relations:
- type: related
  target: K3517
  note: "round26 AI提案のfixed-union census。既知a24 tradeの固定U内に追加a23/a24分解なし。Capstone min volume24 conditional computationalと整合するbounded positive-free census"
- type: depends_on
  target: K3390
  note: "K3390既知明示a24 tradeのうちtracked trades25 primary first/secondを使用。24-spread分解のprior記録とも一致"
- type: related
  target: K3482
  note: "既知U23 subunionsのunique decomposition。Partial a23の一般的exhaustive exclusionはK3517。本項は固定unionのみの完全census"
artifacts:
- path: research/experiments/w37-trade24-census-round26-20261227/output/summary.json
  role: certificate
  note: "全集約: first/second/control各U24 contained48/54/48,partitions2 each,pairs1,distinct_trades1 known only; U23 24subunions each total solutions24 all known extra0; alerts[],any_positive_alert false"
- path: research/experiments/w37-trade24-census-round26-20261227/output/census_first_conjugated.json
  role: data
  note: "詳細 per-union/trade solutions, contained lines, checkpoints, dual algorithm counts等を含む第一系出力"
- path: research/experiments/w37-trade24-census-round26-20261227/logs/census_run.log
  role: log
  note: "first/second/control入力検証、DLXとbitmask結果、prior decomposition一致、contained lines counts等"
- path: research/experiments/w37-trade24-census-round26-20261227/census.py
  role: solver
  note: "tracked geometry/verifyによる入力検証、contained-line抽出、Algorithm-X DLXと独立bitmask DFSの2実装、U24/U23全census、checkpoint"
- path: research/experiments/w37-trade24-census-round26-20261227/common.py
  role: verifier
  note: "tracked round21 common byte-identical、verify/geometry"
- path: research/experiments/w37-trade24-census-round26-20261227/README.md
  role: source
  note: "最終要約: first/second/control、U24/U23 counts、DLX+bitmask COMPLETE、aut試行はtimeoutで主張せず、scope fixed union only"
- path: research/experiments/w37-trade24-census-round26-20261227/REPORT.md
  role: source
  note: "詳細: 入力検証・contained-line抽出・2実装一致・checkpoint・identity・限界"
- path: research/experiments/w37-trade24-census-round26-20261227/results.md
  role: data
  note: "結果表"
scope: "Round26 blocked/timeboxed exact-cover census only for tracked explicit a24 primary first/second and first conjugated control（Sp image）。各U24全体とR-line1本除いた各24 U23 subunionsのみ。全a24 trades/全192点集合/全a23 tradesを網羅せず、見つからないことは新trade非存在の証明でない。Capstone K3517の一般a<24 exclusionを独立に補強するbounded negative。"
evidence: |
  **(1) 入力と幾何**
  Tracked `w37-trades25-20261226/output/a24_normalized_hint.json`（first）と
  `a24_second_trade.json`（second）をprimaryとして使用。Controlにround22
  `a24_hint_normalized.json`（firstのSp transvection image）を使用。
  Geometryはtracked `w37-quotient-exact-20261206/quotient.py geometry(7)`、
  common.py sha256 12b0eff7…cf048、400points/400lines、各line8点、
  任意2直線の交差≤1。各入力A,R24本ともmanual/common.verifyで有効、
  disjoint・各側pairwise skew・同一192点を各1回被覆（hist{0:208,1:192}）、
  trade support192でincidence-connected component [24,24]ただ1つ（indecomposable）。
  
  **(2) U24 exact-cover census**
  U24=known R-side24linesのunion192点。U24に完全に含まれるisotropic linesを
  全400linesから抽出。
  ```
    input      U24 contained lines   partitions   unordered pairs   distinct trades   extra partition
    first              48                 2              1               1              0
    second             54                 2              1               1              0
    first_conj(ctrl)   48                 2              1               1              0
  ```
  2 partitionsは既知R-sideとA-sideのみ。追加partitionなし、従ってこれらU上に
  新a24 tradeなし。DLXで first nodes49/rows_tried48、second等もCOMPLETE。
  独立bitmask DFSも同じsolution count。Prior tracked
  `a24_first_decompositions.json`のcandidate48/solutions2とlines/solutions一致。
  
  **(3) 全24個のU23 sub-union census**
  各R-line r（24本）について U23=U24 \ points(r)、184点。U23に含まれる
  直線集合から23本pairwise-disjoint exact coverを全列挙。
  ```
    input      U23 count   contained lines each   solutions each   total   known   extra   DLX nodes each
    first          24              39                    1            24      24       0          576
    second         24              43                    1            24      24       0          576
    control        24              39                    1            24      24       0          576
  ```
  各subunionの唯一解は既知R-sideからrを除いた23本そのもの。それ以外の
  23-line decompositionは0、よってこれらU23上に新partial-spread a23 tradeなし。
  独立bitmask実装も同じcounts。
  
  **(4) 意味・限界**
  Muse round26提案のfixed-union exact-cover censusを2独立algorithmで完了。
  既知a24 tradeの支持U24上ではalternative decompositionが存在せず、
  capstone K3517の「a<24不存在・min volume24」と整合。これら固定union内には
  新a23/a24 tradeはない。ただし対象は明示3入力のU24とその24 U23のみで、
  全a24 tradeや全192点集合を分類しておらず、新trade非存在の一般証明ではない。
  DLX/bitmask DFSの有限完全列挙・geometry/verify依存。Tracked
  `w37-trade24-census-round26-20261227`0.27MB source/log/output checkpoints。
---

## 要約

Museのfixed-union提案に基づき、tracked明示a24 trade（first, second、および
Sp画像control）の支持U24と24個のU23 subunionsをDLX・独立bitmask DFSの
2実装で完全列挙しました。両primary U24に含まれる直線は48本・54本、
分解は既知R/Aの2つのみで追加partition・新a24 tradeは0。各24 U23 subunion
（184点）は含まれる直線39本/43本、exact coverは各々唯一で既知23本以外の解0、
新partial a23 tradeは0でした。固定union上のbounded negativeで、capstone
min trade volume24 conditional computationalと整合します。全a24/a23 tradeの
非存在証明ではありません。
