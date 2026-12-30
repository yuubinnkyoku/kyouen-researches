---
id: K8260
title: 格子円の自由分裂素因数が少ないと指数座標の箱分割から外心分母に強い上界が付く
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: extends
  target: K8253
  note: 共通因子除去後の合同類にGaussian二点gcdと整数箱を適用。
artifacts:
- path: research/experiments/sparse-shell-multiplicity-20261231/README.md
  role: proof
  note: 二点不等式と離散・異方的箱上界。
- path: research/experiments/sparse-shell-multiplicity-20261231/verify.py
  role: verifier
  note: 座標・半径から全閾値を検査。
- path: research/experiments/sparse-shell-multiplicity-20261231/audit.json
  role: data
  note: 652中心、87156円窓、99964点数閾値。
- path: research/experiments/sparse-shell-multiplicity-20261231/independent.py
  role: verifier
  note: 12523円と900構成の独立検査。
- path: research/experiments/sparse-shell-multiplicity-20261231/independent.json
  role: data
  note: 12523円と900構成の独立検査。
scope: 有理外心の普通分母q、既約半径二乗A/B、相異なるm≥2整数点。Fはp≡1 mod4かつp∤qのみのAの全素数冪積。
evidence: Gaussian殻合同類、二点のGaussian gcd、鳩ノ巣原理、独立な整数座標監査。
---

F=∏p^{e_p} とする。T=2q²（q奇数）またはq²/κ（q偶数、κはv₂(B)奇数なら2、それ以外1）。任意の正整数族 ∏t_p≤m−1 に対し T≤4∏p^{⌊e_p/t_p⌋}。殻の二点の指数差の重み付き距離が小さければ、そのGaussian gcdと殻の法の積が弦の差を割り切るためである。

特に自由分裂素因数が2種類以下で5点以上なら q=O(F^{1/4}) で、従来の一般五・六点上界指数3/10より厳しい。単一素因数なら T≤4p^{⌊e/(m−1)⌋}。支えの多い一般の場合の最適指数を解決したわけではない。有限窓の99964閾値で不等式を満たすことを確認。

[証明・再現・先行文献](../../experiments/sparse-shell-multiplicity-20261231/README.md)
