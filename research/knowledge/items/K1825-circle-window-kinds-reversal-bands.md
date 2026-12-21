---
id: K1825
title: 円窓の種類数は小さい固定窓で逆転する（最小反例 m=4・n=2、逆転帯と安定onsetの有限確認）
kind: computation
status: computed
topics:
- geometry
aliases: []
relations:
- type: extends
  target: K0232
  note: Layer 2（小窓の種類数比較）の反例候補を出版round4データの独立再集計で確定し、逆転帯とonsetまで拡張
artifacts:
- path: research/experiments/circle-window-kinds-reversal-20261207/README.md
  role: source
  note: 主張・範囲・限界の正本
- path: research/experiments/circle-window-kinds-reversal-20261207/scripts/kinds_reversal_aggregation.py
  role: verifier
  note: fail-closed検証・集計スクリプト（3実装の第三）
- path: research/experiments/circle-window-kinds-reversal-20261207/output/kinds_reversal_aggregation.json
  role: data
  note: per-n種類数・逆転帯・onsetの全結果
scope: 出版13円（q≥3はdenominator_3_4とdenominator_3_6の2円）の有限再集計。他の円・他のmへの一般化を含まない。
evidence: 出版156件fixed_side_checksの点集合からの再計算0不一致・3独立実装（出版round4_circle_windows.py・in-sandbox JS・本スクリプト）一致
---

# 円窓の種類数は小さい固定窓で逆転する

完全格子円Pの固定n×n整数正方形窓スペクトル S_n(P) = {|P ∩ W|}（空窓の0を含む）の種類数
kinds_n(P) = |S_n(P)| について、中心の正確な共通分母qでクラス分けして比較する。

## 確定した有限事実（computed）

出版round4データ（13円、commit 9a574ca8）の点集合から独立再計算して次を確認した。

1. 出版 `fixed_side_checks` 156件すべてが再計算と一致（0不一致、fail-closed検証）。
2. **無制限全称読み「同一完全点数m・同一窓nなら kinds_n(q≥3) ≥ kinds_n(q≤2)」は反例を持つ**。
   最小反例は **(m, n) = (4, 2)**: denominator_3_4（q=3）は kinds_2 = 3、
   integer_axial_4（q=1）は kinds_2 = 4。
3. 逆転帯（kinds_n(q≥3) < kinds_n(q≤2) となるnの集合）は
   - m=4: n ∈ [2, 5]、n ≥ 6 で q≥3 ≥ q≤2 が掃引範囲（n ≤ 14）の終端まで安定、
   - m=6: n ∈ {3} ∪ [5, 12]、n ≥ 13 で安定（掃引 n ≤ 21）。
   種類数の0を除外する規約でも逆転帯は同一。
4. K0232 Layer 1（十分大きい窓で q≥3 ≥ q≤2）と矛盾しない: これらの円対では
   「十分大きい」の発端は n=6（m=4）・n=13（m=6）。

## 限界

13円（q≥3は2円）への有限観察であり、逆転帯の一般特徴付け（どの (P1, P2) 対がどこまで逆転するか）は
open のまま。K0232 Layer 3（統計的傾向）の母集団・窓サイズ・集計量の指定は本項目では解決しない。
