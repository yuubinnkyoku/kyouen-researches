---
id: K3748
title: 乱貪欲共円ゲームの指定極大安全盤到達確率の鋭い局所ブロッカー下界と等号分類
kind: proposition
status: proved
topics: [statistics, maximal-safe, strategy-length, verification, variants]
aliases: []
relations:
- type: related
  target: K0112
  note: "乱貪欲標本と真の極大サイズの違いに対し、指定極大盤の到達確率を評価。"
- type: related
  target: K0362
  note: "逐次合法手一様分布に対する任意禁止超グラフの確率公式。"
- type: depends_on
  target: K3676
  note: "鋭さを整数部分盤の互いに独立な四点ブロックで実現する。"
artifacts:
- path: research/experiments/random-greedy-blocker-probability-20261229/README.md
  role: proof
  note: "優先度積分、正の相関による下界と厳密等号条件、対象部分集合DP。"
- path: research/experiments/random-greedy-blocker-probability-20261229/scripts/verify.py
  role: verifier
  note: "直接全順列乱貪欲と有理数DP、等号分類・整数盤行列式の検査。"
- path: research/experiments/random-greedy-blocker-probability-20261229/output/audit.json
  role: data
  note: "全小超グラフ、固定標本、鋭い整数盤の監査。"
scope: "有限q一様禁止超グラフ q>=2、逐次合法手一様選択。幾何鋭さはq=4整数部分盤。"
evidence: "独立優先度とHarris型正相関の直接証明、全順列・厳密有理数DPの独立有限監査。"
---

# 指定極大安全盤の乱貪欲到達確率

有限q一様禁止超グラフのN頂点から、合法点を逐次一様選択する。指定極大安全集合Tの終局確率 p(T) は
$$p(T)\ge \max\{\binom{N}{|T|}^{-1},q^{-(N-|T|)}\}.$$
後者の下界に等号が成立するのは、各外点vに対してT内の(q−1)点ブロッカーが一意であり、外点間でそれらのブロッカーが互いに素である場合かつその場合のみ。
q=4では独立四点円ブロックの整数部分盤で実現できる。

またp(T)をTの部分集合のみを状態とする厳密有理数DPで計算できる。一般の全格子盤や最適対戦の勝率ではなく、逐次乱貪欲で指定した終局への確率である。

[証明・監査](../../experiments/random-greedy-blocker-probability-20261229/README.md)
