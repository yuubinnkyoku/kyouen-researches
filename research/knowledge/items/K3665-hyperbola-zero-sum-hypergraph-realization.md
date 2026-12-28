---
id: K3665
title: 直角双曲線正枝の4一様禁止超グラフ実現可能性は incidence 行空間で完全判定できる
kind: proposition
status: proved
topics: [geometry, variants, formalization, verification]
aliases: []
relations:
- type: related
  target: K0001
  note: "円・直線四点を禁止する標準規則の有限格子部分盤として実現。"
- type: related
  target: K2189
  note: "放物線の零和盤に対して、双曲線では指数を用いた零和辞書から超グラフ全体の実現可能性を判定する。"
artifacts:
- path: research/experiments/hyperbola-zero-sum-realization-20261229/README.md
  role: proof
  note: "正枝の円交点の積則、実現可能性の必要十分条件、二固有頂点クラスと余剰辺例。"
- path: research/experiments/hyperbola-zero-sum-realization-20261229/scripts/verify.py
  role: verifier
  note: "分数なし整数消去、実現側の独立有理行列式監査。"
- path: research/experiments/hyperbola-zero-sum-realization-20261229/output/audit.json
  role: data
  note: "n≤6の全ラベル付き超グラフとn8の余剰辺。"
scope: "正枝xy=1の有限相異点、及び整数拡大による任意の有限格子部分盤。任意4一様超グラフの実現可能性。標準正方形の全格子点盤ではない。"
evidence: "交点積則と有理線形空間の有限超平面回避による全称証明。有限全数と有理行列式監査。"
---

# 双曲線の零和超グラフ完全実現条件

正枝上の点 $(t,t^{-1})$ の相異なる四点はパラメータ積が1であるとき、かつそのときに限り共円。指数表現では四項零和である。与えられた4一様超グラフの辺 incidence 行の有理行空間を $W$ とすると、相異点による禁止族の完全実現は「非辺の incidence 行が $W$ に属さない」「任意の相異頂点差の標準基底ベクトルが $W$ に属さない」と同値。成立時は整数指数を採ることができ、相似拡大で整数座標の有限点盤にもなる。

各辺に固有頂点が2個以上ある超グラフは常に実現可能。一方、四つの素な頂点対 $A,B,C,D$ に対し禁止族を $A\cup B,B\cup C,C\cup D$ の三辺だけに指定すると $A\cup D$ が強制される。辺間の交差が高々2点という必要条件だけでは足りない。

[証明・有限完全監査](../../experiments/hyperbola-zero-sum-realization-20261229/README.md)
