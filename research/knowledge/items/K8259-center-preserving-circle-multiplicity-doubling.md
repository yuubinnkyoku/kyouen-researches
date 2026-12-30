---
id: K8259
title: 有理外心を変えずに格子円の点数を倍増し半径分子の増加を分母二乗で抑えられる
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: extends
  target: K8251
  note: 立方根指数の四点無限族から固定外心分母で多点無限族を構成。
- type: related
  target: K8253
  note: 多点分母上界に対する構成的下界。五点以上の鋭い指数はなお不明。
artifacts:
- path: research/experiments/multiplicity-denominator-20261231/README.md
  role: proof
  note: 同じ中心の二つのGaussian相似写像と有限衝突回避。
- path: research/experiments/multiplicity-denominator-20261231/verify.py
  role: verifier
  note: B=1/29の倍増族の最終座標から独立外心再計算。
- path: research/experiments/multiplicity-denominator-20261231/audit.json
  role: data
  note: 31族×2分母×4多点段階の248外心照合。
scope: 合理外心cの普通分母q、M≥2整数点を持つ真円。倍増は少なくとも2M点、厳密点数は保証しない。
evidence: Gaussian整数の二つの相似、有限衝突回避、既約分母保存、K8251と独立外心計算。
---

各円周点Pを c+(1±ihq)(P−c) に写すと、同じ有理外心c、同じ普通分母qの整数点が得られ、半径二乗A/Bは(1+h²q²)A/Bとなり既約分母Bも保存する。正整数hのうち高々M²候補が二符号間の衝突を引き起こすため 1≤h≤M²+1 から少なくとも2M点に倍増できる。四点無限族に固定回数s適用すると4·2^s点以上、A_s=Θ_s(q^{3+2s})。B=1または29、s=1で8点以上、q=Θ(A^{1/5})。K8253上界と合わせ5・6点で最適指数は[1/5,3/10]内、未確定。

[証明と再現](../../experiments/multiplicity-denominator-20261231/README.md)
