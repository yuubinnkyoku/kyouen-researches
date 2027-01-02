---
id: K8482
title: 非単位有理回転による格子円周等角進行の最小半径と全格子円上の最大長・総数
kind: proposition
status: proved
topics: [geometry, statistics, verification]
aliases: []
relations:
- type: related
  target: K8480
  note: 円周上の格子点集合の算術構造という接点。ここでは平行移動差ではなく一定回転の反復を扱う。
- type: related
  target: K8460
  note: ガウス整数と円の整数幾何への応用という接点。接線の計数とは別の問題。
artifacts:
- path: research/experiments/lattice-circle-angular-progressions-20270102/proof.md
  role: proof
  note: ガウス整数の既約性・素因数分解からの分類・極値・計数の証明。
- path: research/experiments/lattice-circle-angular-progressions-20270102/check.py
  role: verifier
  note: 座標の直接列挙と回転適用で検算。
- path: research/experiments/lattice-circle-angular-progressions-20270102/output.txt
  role: data
  note: 145円、7744始点対、725長さ別計数、120第一弦条件・51296弦。
scope: z_j=c+w u^jが全て整数格子点およびw≠0。u∈Q(i), |u|=1, u∉{±1,±i}。L≥2、順序付き、周回可。全回転の最小半径はL≥3。最大長・総数は整数中心の全格子円。
evidence: ガウス整数の素因数分解による全称証明と有限直接検算。
---

等ノルムの既約ガウス整数分数u=α/β（B=N(β)>1）によるL点の等角進行 z_j=c+w u^j。格子点列である必要十分条件は z_0∈Z[i] と第一差 z_1−z_0=β^{L−2}t, t∈Z[i]非零。従って有理中心可の最小半径は B^{(L−1)/2}/|α−β|、整数中心では w=β^{L−1}s が必要十分で最小 B^{(L−1)/2}。L≥3の全非単位有理回転での最小値はそれぞれ 5^{(L−1)/2}/√18 と 5^{(L−1)/2}。B=5のu=(-4+3i)/5で達成。L≥5なら点の相異条件だけで単位回転を排除できる。L=3,4で単位回転を許す場合はこの極値の対象外。

整数中心の全格子円 N>0（平方半径）について、r₂(n)を和二平方の表示数とすると、長さL≥2の非単位回転の順序付き列の個数は Σ_{B≥2, B^{L−1}|N, p|B⇒p≡1 mod4} 4·2^{ω(B)} r₂(N/B^{L−1})。非空円での最大長は1+max_{p≡1 mod4} v_p(N)（そのようなpなしなら1、singletonの約束）。任意部分集合への主張ではない。

[証明・検算](../../experiments/lattice-circle-angular-progressions-20270102/proof.md) 。既知のガウス整数論の応用で、初出・ゲーム勝敗や探索改善は主張しない。
