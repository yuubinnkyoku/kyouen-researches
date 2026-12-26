---
id: K3352
title: "W(3,7)の全spreadを独立に完全列挙: ちょうど1176個、全690,900対が交差1または8で素な対0。よって2個以上の互いに素なspread packingは存在せず、2-coverはどの既知15有効例も非二部、4-spread分割m4は不可能。DeepSeek round6の4-spread構成案を閉じた独立検証"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- complete enumeration of all 1176 spreads of W(3,7)
- no two line-disjoint spreads in W(3,7), independent of prior repo census
- CP-SAT k2 and k4 spread packings infeasible
- every known valid 2-cover has non-bipartite line intersection graph
- four pairwise disjoint spreads cannot form a splittable m4 cover
relations:
- type: depends_on
  target: K1663
  note: "K1663は固定spreadから残り350直線にspreadなしをexact coverで確認し、Q(4,7)楕円ovoid1176個・互いに素な対0を独立レーンで記録した。本項はspreadを全数生成して直接その交差分布を調べ、CP-SATでも独立確認した"
- type: depends_on
  target: K1717
  note: "K1717のW(3,7)2-cover派生Hは非二部で2spread和ではない。本項は既知の全有効2-coverを監査し二部0、全spread1176の交差も想定双対で確認。DeepSeekの4-spread分割案を既知の理由で棄却"
- type: related
  target: K1692
  note: "Q(4,7)楕円ovoid/spread双対。K1692やK3313のFMX構成とは独立に、本項は全spreadの完全列挙と交差を直接ビット演算/CP-SATで検証。新objectは出さず既知負の確認"
- type: related
  target: K3314
  note: "既知m4対称catalogは全て分割不能だった。spread4個分割という特別な分割経路も、spread2個が既に素になり得ないため0。一般の非対称splittable m4の非存在は主張しない"
- type: related
  target: K3350
  note: "round6 AI scoutingのDeepSeek Rank3が提案した4-spread構成を既知定理・完全列挙で棄却。K3350の非対称2-cover探索とは独立した負の緑"
artifacts:
- path: research/experiments/w37-spread-pack-round6-20261226/REPORT.md
  role: source
  note: "spread定義、CP-SAT k2/k4 INFEASIBLE、独立bitset exact cover全1176列挙、690,900対交差、既知2-cover audited、参考文献・限界"
- path: research/experiments/w37-spread-pack-round6-20261226/cpsat_results.json
  role: certificate
  note: "CP-SAT9.15.6755,16workers: k2無対称800vars1200cons INFEASIBLE24.04s; k2 x00=1 INFEASIBLE11.05s; k4 x00=1 1600vars2000cons INFEASIBLE13.16s"
- path: research/experiments/w37-spread-pack-round6-20261226/exactcover_fixed.json
  role: certificate
  note: "固定spreadから残り350直線の第2spread探索がexhausted、0解"
- path: research/experiments/w37-spread-pack-round6-20261226/exactcover.py
  role: verifier
  note: "bitset exact-cover DFSで全spread列挙。1176個、全690,900対の交差を検証"
- path: research/experiments/w37-spread-pack-round6-20261226/known_scan.json
  role: data
  note: "catalog15047 entry監査: 完全100直線2coverは15のみ、profiles Y0-type1,H_A8,H_B6、二部0/15。590seedファイルも同様"
- path: research/experiments/w37-spread-pack-round6-20261226/REPORT.md
  role: source
  note: "実行手順と結果の要約"
scope: "W(3,7)のライナースプレッド（50本の互いに素な等方直線、各点1本）と直線側2-cover。全spread数1176と交差分布は完全列挙。CP-SAT k2は完全INFEASIBLE。既知2-cover catalogは著者らの収集範囲。一般の2-cover非存在、非対称m4非存在、固定Y0拡張は対象外。"
evidence: |
  **(1) 全spreadの独立完全列挙**
  W(3,7)の400点・400直線をwplane座標から再構成。spreadは50本の
  互いに素な等方直線で全400点を丁度1回覆う。bitset exact-cover DFSで重複なく
  全数生成し、**1176個**を得た（q²(q²−1)/2=49·48/2=1176）。
  各spreadを50直線・全点loads{1:400}で検証。二回の独立実行が同じnode数
  （1,425,967）・同じ集合。sorted flattened spreadsのSHA256
  `be36bd1ca1eaa22c99d25d5ddd59a48642823866ac0ec816246a108fd4794cbc`。
  固定spreadに対する残り350直線の第2spread探索もnodes94,269でexhausted、0解。
  これは既知独立レーンの楕円Q(4,7) ovoids1176個と同数・整合（我々の座標で再生成）。

  **(2) 全pair交差分布**
  1176個から選ぶ全690,900 unordered pairsを独立ビット演算で完全走査:
  ```
    line intersection size 0 :      0 pairs
                          1 : 176400 pairs
                          8 : 514500 pairs
  ```
  全てのspreadは他の1175個と交差し、素なspread対は**0**。
  よって互いに素なspreadをk個並べるpackingは任意のk≥2で不可能、特にk=4もなし。
  Ball–Govaerts–Stormeの素数q楕円ovoid相互交差定理の双対・既知repo K1663/K1717と一致。

  **(3) CP-SAT独立確認**
  OR-Tools CP-SAT9.15.6755,16 workers:
  - 完全無対称k2モデル（800 BoolVars,1200 constraints: 各色各点load1、各直線色間≤1）
    **INFEASIBLE 24.040s**、220,713 branches・53,410 conflicts。timeoutなし。
  - k2色0先頭直線固定 INFEASIBLE11.050s。
  - k4先頭直線固定（1600 vars,2000 constraints）INFEASIBLE13.163s。
  これは任意のdisjoint k-spread existenceに対する完全判定。

  **(4) 既知2-coverの二部性と4-spread分割**
  2spreadの和なら100直線2-coverの交差グラフは二部になる: 各spread内の直線は
  互いに素なので同色間に辺はなく、異色間では各点を通る2直線が交わる。各頂点は
  8点に対応する8本の他色直線と隣接し、8正則・400辺の二部グラフになる。
  workerはcatalog15,047 entryを
  点loadで監査し、完全100直線2-coverは15個だけ（Y0とround5の14個）で、
  どれも8正則400辺だが**二部0/15**、balanced split0/15。profileは
  Y0-type1,H_A8,H_B6のみ。590 seed-file解析でも有効14個同様。よって既知2-coverに
  spread2個の和はなく、4個の互いに素なspreadの和としてm4を分割する道も無い。
  これは既知集合の監査であり全2-coverの二部性定理ではないが、(2)の全spread素対0
  から任意の2-coverが2spread和になることも原理的にない。

  **(5) DeepSeek round6提案の評価** DeepSeekはRank3で4個の互いに素なspread packingを
  提案したが、既知定理・repo K1663/K1717・本項独立列挙で不可能と確定。
  案の前提が成立しないため棄却。新しい2-cover/m4は生成されていない。
---

## 要約

W(3,7) の全 spread を独立に完全列挙するとちょうど **1,176個**。全690,900対の交差は
0が0対、1が176,400対、8が514,500対で、**互いに素なspread対は存在しない**。
CP-SATもk=2とk=4をINFEASIBLEで確認。既知の有効2-cover15個も全て非二部で、
2-spread和や4-spread分割から新しい2-cover/4-coverを作る道は無い。DeepSeek round6の
spread-packing提案は既知結果の独立検証により棄却された。

詳細は [spread-pack README](../experiments/w37-spread-pack-round6-20261226/REPORT.md)。
