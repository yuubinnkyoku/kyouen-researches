---
id: K1828
title: 円窓種類数の Layer 3 最初の有界母集団仕様 — 完全列挙 Pop(m;8,100) で逆転は多数派（m=8で84.8%）・n≥20で全滅（K0299の系）・m=4は平均でも小窓でlo>hi
kind: computation
status: computed
topics:
- geometry
aliases: [Layer 3 bounded population, 円窓種類数 母集団測定, kinds population census]
relations:
- type: extends
  target: K1825
  note: 出版13円の有限再集計が残した Layer 3（統計的傾向）の量化未指定に対し、母集団・窓範囲・集計量を明示した最初の実例化を与えて全数測定
- type: depends_on
  target: K0299
  note: q≥3の穴なし定理。hi円は常にkinds_n=M_n+1であり、n≥母集団最大hiスパン(=20)でkinds_n=m+1となって逆転不可能という系の証明側
- type: related
  target: K0232
  note: B457のLayer 3読みに最初の完全指定された測定を供給。元の文言の量化は依然未指定なのでK0232のstatusは変更しない
- type: related
  target: K1830
  note: m=8 lo 70円の穴 {5,7} と m=4 lo の穴 {3}・全107円の count 1 実現が K1830 の接点ダイコトミー定理（lo円）で全窓サイズ・全位置・全半径に一般化されて完全説明。m≡0 (mod 8) の lo円は接点を持たず count m−1・m−3 が無条件に不可能
artifacts:
- path: research/experiments/circle-window-kinds-population-20261207/README.md
  role: source
  note: 主張・母集団定義・検証スタック・インシデント記録・再現コマンド・範囲と限界の正本
- path: research/experiments/circle-window-kinds-population-20261207/scripts/kinds_population_stats.py
  role: verifier
  note: 主系（厳密整数演算の母集団全列挙・kinds計算・集計・round4 fail-closed交差検査）
- path: research/experiments/circle-window-kinds-population-20261207/scripts/kinds_population_indep.js
  role: verifier
  note: 独立第二実装（JS・コード共有なし）。per-circle 10835値含む計10906比較0不一致・K0299機械検査534688対0違反
- path: research/experiments/circle-window-kinds-population-20261207/output/kinds_population_stats.json
  role: data
  note: 主系出力（census・per_class・histograms・pair_splits・radius_stats・full_spectrum_witnesses・round4交差検査）
- path: research/experiments/circle-window-kinds-population-20261207/output/kinds_population_indep.json
  role: data
  note: 拡張出力（m=2,8追加・n=2..32・onset分布・M_n分解・lo穴ヒストグラム・per-lo-circle内訳）
- path: research/experiments/circle-window-kinds-population-20261207/output/kinds_population_per_circle_m4.tsv
  role: data
  note: m=4全2043円のper-circle kinds（n=2..6）
- path: research/experiments/circle-window-kinds-population-20261207/output/kinds_population_per_circle_m6.tsv
  role: data
  note: m=6全124円のper-circle kinds（n=2..6）
scope: 宣言された有限母集団 Pop(m; Q=8, R2=100)（m∈{2,4,6,8}、総716500円の国勢調査付き）の全数計算。全円への全称定理ではなく、母集団・窓範囲・集計量の選択依存性が残る
evidence: 決定性（両実装ともbyte-identical再実行）・独立JS実装との全数一致（10906比較0不一致、per-circle 10835値含む）・出版round4 fail-closed交差検査（母集団内6円26対0不一致）・K0299機械検証（hi 17248円×31窓=534688対0違反）
---

# 円窓種類数 Layer 3 の最初の有界母集団仕様と全数測定

K0232 Layer 3（B457の「統計的傾向」読み）は母集団・窓サイズ・集計量が未指定のまま残っていた。
本項はそれに最初の完全指定された実例化を与える: 母集団 Pop(m; Q=8, R2=100)
（中心の正確な共通分母 q ≤ 8、radius² ≤ 100、完全点数 m、整数並進類の代表ちょうど1つ、
厳密整数演算で全列挙、総 716,500 円）、窓 n = 2..32、集計量 = クラス別 kinds_n 統計
+ 全異クラス組の3方向分割 + 組ごとの逆転 onset。

## 確定した有限事実（computed）

1. **逆転は多数派の経験**: 少なくとも1つの n ∈ [2,19] で
   kinds_n(q≥3) < kinds_n(q≤2) となる組の割合は m=2: 48.7%・m=4: 63.4%・
   m=6: 74.1%・**m=8: 84.8%**（mとともに単調増加）。
   K1825 の最小反例 (m,n)=(4,2) はこの母集団では孤立しない。
2. **逆転は局限され消滅する**: 窓別逆転率のピークは m=2: 27.1% (n=4)・
   m=4: 30.0% (n=11)・m=6: 49.1% (n=13)・m=8: 64.8% (n=13)。
   **n ≥ 20（m=8 は n ≥ 19）で全組の逆転率が 0 になり以降持続**（掃引 n ≤ 32）。
3. **消滅の n ≥ 20 側は K0299 からの系（証明）**: n ≥（hi 円の最大スパン = 20）
   で各 hi 円は M_n = m・kinds_n = m+1 を達成し、kinds_n(lo) ≤ m+1 ゆえ逆転不可能。
   m=8 の n0=19 は証明可能境界の1つ先行（有限観察）。
4. **漸近領域の様相**: n ≥ n0 で hi は全円 kinds_n = m+1（K0299+M_n=m）。
   m=2,6 は lo も全円 m+1（m=6 は全928組 tie）。m=4 は lo 107円中99円が
   穴1つ（kinds=4）、8円のみ m+1（tie 15488・hi>lo 191664）。
   m=8 は lo 全70円 kinds ≤ 7 < 9（全840組 hi > lo）。
5. **平均でも小窓は逆転（m=4）**: クラス平均は n=2,3,4 で lo > hi
   （2.140>2.116・2.318>2.281・2.458>2.430）、n ≥ 5 で逆転。
   統計的傾向の最初の実例では小窓において平均でも成立しない。
6. **K0299 の機械検証**: hi 全 17,248 円 × n=2..32 の 534,688 (円,窓) 対で
   kinds_n = M_n + 1、違反 0。
7. **M_n 分解**: 逆転は lo 円が同じ窓に多くの点を詰める M_n 差が駆動力
   （K0299より hi は常に kinds_n = M_n + 1）。ピーク窓での M_n 逆転組数は
   kinds 逆転組数を常に上回り、差は lo 側の穴に吸収される。

## 限界

宣言された有限母集団の全数計算であり、全称定理ではない。母集団・窓範囲・集計量を
変えれば数値は変わる（K0232 scope-unclear の内容そのもの）。m=6 の lo 8円・
m=8 の hi 12円は少数クラスで組統計の解釈は構成依存（per-lo-circle 内訳を出版）。
次の自然な拡張は Q・R2 の増大、m=3,5,12,16 への片クラス統計、
および n0 < 最大hiスパン となる母集団の探索（m=8 型の先行消滅の一般化）。
