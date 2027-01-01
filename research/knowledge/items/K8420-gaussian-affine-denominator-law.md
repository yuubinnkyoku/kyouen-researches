---
id: K8420
title: 有理相似・反相似の同時分母条件はGaussian剰余類で決まり単独分母の台は約数区間になる
kind: proposition
status: proved
topics: [geometry, statistics, verification]
aliases: []
relations:
- type: generalizes
  target: K8182
  note: 整数中心二円の多数鏡映合同条件を一般の有理相似・反相似へ拡張。
- type: related
  target: K8180
  note: 二条件の密度をGaussian整数の合同類から見直す。
artifacts:
- path: research/experiments/gaussian-affine-denominator-law-20270101/proof.md
  role: proof
  note: Gaussian CRT、素数別同時分布、分母の約数区間の証明。
- path: research/experiments/gaussian-affine-denominator-law-20270101/check.py
  role: verifier
  note: 90系統の直接有理座標でCDF・PMF照合。
- path: research/experiments/gaussian-affine-denominator-law-20270101/output.txt
  role: data
  note: 978817周期点、936 CDF、425 PMF。
- path: research/experiments/gaussian-affine-denominator-law-20270101/independent.py
  role: verifier
  note: 別seedの直接座標とGaussian素数付値監査。
- path: research/experiments/gaussian-affine-denominator-law-20270101/independent-output.txt
  role: data
  note: 354組545179周期点および210単独変換570閾値。
scope: z∈Z[i]を変え固定された有限個の非退化有理相似・反相似変換を評価。分母は普通整数の最小共通分母、密度は正方形窓の自然密度。有限盤の計数ではない。
evidence: Gaussian整数のEuclid算法・CRT・整数素数別独立性・Möbius差分の証明と二方式の厳密周期列挙。
---

f_j(z)=(a_j z+b_j)/c_j（a_j,c_j≠0、a_j,b_j,c_j∈Z[i]）とする。反相似ではzを共役に置き換えたうえで出力を共役し、係数を全て共役することで同じ式に帰着できる。d_j(z)を像の普通分母とする。

各正整数s_jについてg_j=gcd(s_j a_j,c_j)、m_j=c_j/g_jとすると、d_j(z)|s_j はg_j|s_j b_jでなければ不可能、可能なら単一の剰余類z≡r_j mod m_j。全条件が整合することと全二条件が整合することは同値。整合時にはただ一つの剰余類 mod lcm(m_j) をなし、密度は1/N(lcm(m_j))、不整合時は0。Gaussian素数を介するCRTで示す。有理係数や並進項の制約が異なる条件も扱える。例えば分母5の二相異なる共役回転「両方が整数格子点を返す」密度は1/25、同じ回転2個では1/5、一方に合同条件が矛盾する並進を加えれば0。

同時厳密分母分布は各普通素数の付値ベクトルについてCRTによる独立性を取り、CDFの有限差分で求まる。単独変換の可能分母の集合は厳密に{d∈N:D_min|d|D_max}。D_max=lcm(denom(a/c),denom(b/c))、D_minのp指数はπ|p, vπ(b)<vπ(a)にわたる max ceil((vπ(c)−vπ(b))_+/vπ(p))（空集合0）である。これら各分母には正の自然密度がある。複数変換の台は一般に直積にならない。

90系統978817周期点・936 CDF・425 PMF、別seed354組545179周期点・210単独変換570閾値の厳密検算を実施した。標準的なGaussian整数CRTの応用であり学術的初出、11×11勝敗、ソルバー高速化は主張しない。

[証明と再現](../../experiments/gaussian-affine-denominator-law-20270101/proof.md)
