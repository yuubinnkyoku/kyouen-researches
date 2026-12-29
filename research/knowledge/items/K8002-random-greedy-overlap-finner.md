---
id: K8002
title: 乱貪欲終局確率のブロッカー重複による改善下界とFinner型鋭い上界
kind: proposition
status: proved
topics: [statistics, maximal-safe, variants, verification]
aliases: []
relations:
- type: related
  target: K0112
  note: "乱貪欲の標本偏りを、指定極大集合の確率の両側評価として定量化する。"
- type: depends_on
  target: K3676
  note: "独立円ブロックを整数部分盤として実現する鋭さに利用する。"
artifacts:
- path: research/experiments/random-greedy-overlap-finner-20261229/README.md
  role: proof
  note: "二ブロッカー重複の厳密積分、ペアリング下界、積空間Hölderと鋭さ。"
- path: research/experiments/random-greedy-overlap-finner-20261229/scripts/verify.py
  role: verifier
  note: "全合法局面有理数DP、重複式と境界鋭さの独立検査。"
- path: research/experiments/random-greedy-overlap-finner-20261229/output/audit.json
  role: data
  note: "小超グラフ及び幾何盤の監査。"
scope: "有限q一様禁止超グラフ(q>=2)、逐次合法手一様の指定極大安全集合。上界はブロッカー一意の場合。"
evidence: "Harris型相関とFinner型不等式の自足証明、厳密有理数DP・整数行列式による有限監査。"
---

# ブロッカー重複からの確率両側評価

極大安全集合Tの外点数をmとし、各外点vに禁止辺を完成するT内(q−1)集合B_vを一つ選ぶ。
外点の任意マッチングMに対し、指定終局確率
$$p(T)\ge q^{-m}\prod_{uv\in M}\frac{2q}{2q-|B_u\cap B_v|}.$$

各外点のブロッカーが一意でm>0、任意のT頂点が属するブロッカー数の最大値をΔとすると
$$p(T)^\Delta\le \binom{q-1+\Delta}{q-1}^{-m}.$$
この上界はΔ個の外点が同一ブロッカーを持つ互いに素なグループで鋭く、q=4では独立円ブロック整数部分盤で実現可能。
一般の全格子盤・最適対戦勝率への主張ではない。

基礎確率式：[K3748 乱貪欲ブロッカー確率](K3748-random-greedy-blocker-probability.md)。
[証明・監査](../../experiments/random-greedy-overlap-finner-20261229/README.md)
