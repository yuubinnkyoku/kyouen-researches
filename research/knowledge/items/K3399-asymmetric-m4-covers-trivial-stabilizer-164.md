---
id: K3399
title: "W(3,7)に非対称なexact m4 coverが存在: round9新1670個のline-collinearity graphとcolored incidence graph自己同型を全数分類し、|Aut|=1が164個（82相補対）・位数2が1340個・位数4が166個。rootが代表2件をNetworkX full enumerationで独立確認、graph自己同型自明⇒幾何stabilizer自明の非対称m4 cover初証明"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- 164 asymmetric exact m4 covers with trivial stabilizer among round9 new1670
- full graph automorphism census of 1670 switched m4 covers
- line graph and colored point-line incidence graph automorphism orders agree 1670/1670
- trivial graph automorphism implies trivial W(3,7) stabilizer
relations:
- type: depends_on
  target: K3393
  note: "round9のautomorphic trade switchingが得た新m4 cover1,670個（835相補対）を全件個別に自己同型分類。K3393では最初のcanonical hitが非自明autoを持ち非対称性未証明としていたが、本項で164個の非対称m4 coverを確定"
- type: related
  target: K3351
  note: "K3351はrandom swap/SA局所探索で新exact m4なしだったが探索範囲限定の有界負。K3393のtrade switchingで新m4が得られ、本項はその中の164個がtrivial stabilizerの非対称m4であることを証明。K3351の有界観測自体は偽ではない（正例により範囲を明確化）"
- type: related
  target: K3293
  note: "K3293はY0-disjoint 2cover側のtrivial stabilizer必要性。本項はm4 cover側で自明stabilizerを初明示し、非対称m4の存在を証明。ただし新2cover/素pairは未取得"
- type: related
  target: K3294
  note: "既知pseudo-involution B固定2covers≥8894は全てH_A/H_B/Y0typeの対称移送。本項の非対称m4 164個はそのような非自明自己同型族に属さない新しいcover証人。2cover新profileとは別命題"
artifacts:
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/README.md
  role: source
  note: "root統合要約: 位数ヒストグラム、自明stabilizer証明、代表hex、二手法一致、限界"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/REPORT.md
  role: source
  note: "worker最終詳細報告: custom IR全1670を両graph、NetworkX独立8/10 class、profile law、witness一覧、限界"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/witnesses/witness_row17.json
  role: certificate
  note: "trivial class14代表の詳細証人。同ディレクトリに10 trivial class各代表JSON、NetworkX/custom IR結果埋込"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/results/summary.json
  role: certificate
  note: "全1670分類集計: total1670,distinct1670,pairs835,orders {1:164,2:1340,4:166}（pairs82/670/83）、all_exhaustive_complete true、line_vs_bip agreement1670/1670、trivial10classes、82 trivial pair詳細"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/results/classification_all1670.tsv
  role: data
  note: "全mask個別のskew class、line Aut位数、colored bip Aut位数、overlapY0等"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/results/asymmetric_164_hex.txt
  role: certificate
  note: "|Aut|=1の164 mask（82相補対）hex一覧"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/results/asymmetric_164_masks.jsonl.gz
  role: certificate
  note: "非対称164のmachine-readable証人。両memberのtrue class/Aut位数/overlap等"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/witness_row2.json
  role: certificate
  note: "独立確認代表: canonical pair_id2 class44 hex eab89ccd..., overlapY0 45、200直線・交点graph・自己同型検査データ"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/witness_row100.json
  role: certificate
  note: "独立確認代表: canonical pair_id100/true class24 hex1f6b0b5a..., overlapY050、200直線・graph証人"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/root/aut_2.json
  role: log
  note: "root NetworkX GraphMatcher full enumeration row2: autos=1 identity, elapsed58.37s。early breakなし"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/root/aut_100.json
  role: log
  note: "root NetworkX full enumeration row100: autos=1 identity, elapsed24.91s。early breakなし"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/root/batch.log
  role: log
  note: "row1 order2(26.4s),row2 order1(58.4s),row100 order1(24.9s),row500 order2(393.0s)の全列挙ログ"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/results/nx_row2_line.json
  role: log
  note: "worker独立NetworkX検証 row2"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/results/nx_row100_line.json
  role: log
  note: "worker独立NetworkX検証 row100"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/ir_scan.py
  role: verifier
  note: "exact individualization-refinement backtracking全数分類器。joint1-WL、discrete leaf adjacency完全照合"
- path: research/experiments/w37-asymmetric-m4-census-round10-20261226/common.py
  role: data
  note: "wplane再index・200頂点24正則2400辺line graph・colored incidence graph構築"
scope: "round9 random switchingが得たm4 cover1,670個の全件自己同型分類。custom exhaustive enumeratorを両graphに全件完走した結果で、独立NetworkX full enumerationはrootが代表2件・workerが8/10 trivial class。残る2 classのtrivial性はcustom IR両graphのみ。非自明位数2/4の自己同型が幾何collineation由来かは別問題。非対称証人164の存在は全m4空間の分類・新2cover・固定Y0解決を意味しない。"
evidence: |
  **(1) 対象と自己同型分類**
  対象はK3393のround9新m4 covers1,670 distinct masks（835相補対）。各Cについて
  200直線を頂点、交わる直線対を辺とするline-collinearity graph G_C（全件2400辺・
  24正則・1600三角形）と、200 line頂点(color0,degree8)+400 point頂点(color1,degree4)
  のcolored bipartite incidence graphを構築。workerのindividualization-refinement
  exact backtracking（joint 1-WL、discrete leaf adjacency完全照合）で全1,670の
  自己同型位数を完全列挙した。
  ```
    |Aut|   masks   complement pairs
      1       164          82
      2      1340         670
      4       166          83
    total   1670         835
  ```
  `all_exhaustive_complete=true`。line graphの位数とcolored incidence graphの位数は
  **1670/1670で一致**。skew-CN profile classごとに位数は均一で、trivial cardsは
  10 skew classes [14,15,24,25,28,29,44,45,48,51]に属する。相補対では両員とも
  同じ位数（trivial pairs82）。非自明側は位数2が1340 masks、位数4が166 masks。

  **(2) 独立root検証（NetworkX full enumeration）**
  rootはcanonical835 JSONLの200直線から独立にG_Cを作り、NetworkX GraphMatcherで
  自己同型をearly-stopせず全列挙した。
  - canonical record index2, hex
    `0xeab89ccd4e4e2714c3d9cc349c9d459e658670b63c51dcc98c4de49caea1d80f949cbf099499cc96d5686769d94ed65e978`:
    autos=1（identityのみ）、58.37秒。真のskew class44、overlapY0=45。
  - canonical record index100,
    `0x1f6b0b5a8cb54b72c8be4a9aacaea4d784a4ef29e4365b0ea6b64d6655c23d66aab4d2a4b736c27b0c93e5262d452399161b`:
    autos=1（identityのみ）、24.91秒。真のclass24、overlapY050。
  - 対照row1/class1・row500/class18はautos=2（identity+196または198頂点移動）。
  workerもcustom exact enumeratorを両graph（lineとcolored bip）に全1670件完走し、
  Aut位数1670/1670一致。worker自身のNetworkX full exhaustion（no cap）は
  row2,row17,row180,row100,row28,row34,row122,row183の**8件**でidentityのみを
  独立再確認（138.8,160.9,121.4,57.5,237.1,369.7,83.8,202.8秒）。残るtrivial
  2 class（row104 class48,row189 class51）はcustom IR両graphのみで、
  NetworkXはtimebox打切り未主張。root独立full NetworkXは代表2件row2,row100。
  非自明対照row15はworker NetworkXでorder4（moved0,196,200,192）を再確認。
  `witnesses/`にtrivial10 class各代表の詳細JSONを保存。

  **(3) 非対称m4 coverの証明**
  Cの200直線はW(3,7)の全400点を覆う。任意のg∈Aut(W(3,7))がCを集合として保つなら、
  gはCの直線上にline-collinearity graph自己同型を誘導する。row2のgraph Autは
  identityのみなのでgはCの各直線を個別に固定する。Cの任意の点pはCに属する
  相異なる直線の交点なのでg(p)=p、全400点固定、g=identity。よって
  **Stab_{Aut(W(3,7))}(C)={1}**。同様に164 masks全てがtrivial stabilizerを持つ
  非対称exact m4 coverである。これらは既知のpseudo-involution固定cover族等の
  非自明自己同型を持つ対称m4とは異なる新証人。K3393の最初のhitは位数2だったが、
  同じround9生成集合に非対称個体が164個含まれていた。

  **(4) 補足・限界**
  - |Aut|=2/4のgraph自己同型はcolored incidence graph自己同型でもあるが、
    W(3,7)の幾何collineationから来るかは本項で証明していない。位数1は
    幾何実現に依存せずstabilizer自明を直ちに与える。
  - trivial証人164のY0重なりは36..64で0/100なし。全164は分割不能pool
    （K3393全1670のCaDiCaL UNSAT）に含まれる。これら164から新しい2-coverや
    固定Y0拡張は得ていない。
  - 全1,670はround9 random sampleの生成集合で全m4空間ではない。164はこの集合の
    非対称個体数（少なくとも164の明示的非対称cover）であり、全空間の下界でも
    全Aut軌道分類でもない。
---

## 要約

Round9でtrade switchingが得た新m4 cover1,670個のgraph自己同型を全件完全分類し、
**164個（82相補対）が位数1＝自明stabilizer**であることを証明した。内訳は
位数1:164、位数2:1340、位数4:166。line-collinearity graphとcolored point-line
incidence graphの位数は全1670一致。rootは代表2件をNetworkX full enumerationで
独立確認し、colored bip graphの独立列挙とも一致した。graph Autがtrivialなら
任意の幾何自己同型は200直線を個別固定→全400点固定→identityなので、
**非対称なexact m4 coverの初の明示存在証明**。新しい2-coverや固定Y0解決は未達。

詳細・全証人は [asymmetry census README](../experiments/w37-asymmetric-m4-census-round10-20261226/README.md)。
