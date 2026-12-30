---
id: K8253
title: 多点有理外心格子円の分母指数は点数に応じて1/3から1/4へ減少する上界を持つ
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: extends
  target: K8252
  note: Gaussian分子殻の合同類を用い多点で立方根指数より厳しい上界を得る。
- type: related
  target: K8251
  note: 四点の立方根指数は鋭いが五点以上では不可能。
artifacts:
- path: research/experiments/multiplicity-denominator-20261231/README.md
  role: proof
  note: RamanaのVandermonde恒等式とGaussian共通因子除去、パリティ。
- path: research/experiments/multiplicity-denominator-20261231/verify.py
  role: verifier
  note: 独立な中心・半径幾何とGaussian Bareiss行列式。
- path: research/experiments/multiplicity-denominator-20261231/audit.json
  role: data
  note: 915中心、13870円窓、22615点数閾値、Gaussian行列式監査。
scope: 既約半径二乗A/Bの真円、相異なるm≥2整数点、合理外心の最小普通共通分母q。全円上の点数ではなく選んだm点にも成立。
evidence: Gaussian一意分解、Ramanaの既知行列式恒等式、Hadamard、合同式と独立厳密監査。
---

κ=2（v₂(B)が奇数）、それ以外1、F=∏_{p≡1 mod4, p∤q}p^{v_p(A)} と置く。任意m≥2について

q ≤ √κ · m^{1/(m−1)} F^{⌊m²/4⌋/[m(m−1)]}。

q奇数ならさらに係数1/√2、奇数mに対する離散パリティ改良もある。5・6点では指数3/10、7・8点では2/7、mを増すと指数は1/4へ近づくが、本上界だけで固定mの指数1/4を確立しない。K8251の四点で鋭い1/3は五点以上では不可能。上界の最適指数は未決。

証明はGaussian分子殻の選択点から共通因子を除き、単元合同類を再確認し、Ramana（2007）の既知Vandermonde恒等式の行列式を法の二項係数乗で割り、Hadamard上界と比較する。915中心の全窓幾何13870円・22615閾値、別法Gaussian行列式監査で一致。学術的初出・勝敗高速化は主張しない。

[証明と再現](../../experiments/multiplicity-denominator-20261231/README.md)
