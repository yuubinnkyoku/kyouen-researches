---
id: K8029
title: 専用葉完全グラフ乱貪欲のJacobiスペクトルによるPoisson二項分布と超指数尾部上界
kind: proposition
status: proved
topics: [statistics, variants, strategy-length, geometry, verification]
aliases: []
relations:
- type: extends
  target: K8023
  note: 母関数からスペクトル分解と精密な尾部上界へ。
- type: depends_on
  target: K3681
  note: グラフの整数部分盤実現。
artifacts:
- path: research/experiments/pendant-clique-poisson-binomial-20261229/README.md
  role: proof
  note: Jacobi行列と独立Bernoulli和、分散・尾部の証明。
- path: research/experiments/pendant-clique-poisson-binomial-20261229/scripts/verify.py
  role: verifier
  note: 有理数係数と独立整数行列式による監査。
- path: research/experiments/pendant-clique-poisson-binomial-20261229/output/audit.json
  role: data
  note: 行列式325件、対数凹性2401件、分散101件。
- path: research/experiments/pendant-clique-poisson-binomial-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "専用葉完全グラフ族の一様乱貪欲マッチング。"
evidence: "母関数漸化式、実対称Jacobi行列、Chernoff上界、有理数監査。"
---

K8023 の葉辺数 L_n の正確な分布は ε+2Σ_j Bernoulli(p_j)（独立、ε=n mod2）。p_j=1/(1+λ_j²) で λ_j は対角0、非対角 √(j(j+1))/2 の Jacobi 行列の正固有値。分散 Var(L_n)≤2(E L_n−ε)=O(log n)。総手数 X=(n+L_n)/2 に対し固定 0<δ≤1/2 なら P(X/n≥1/2+δ)≤exp(−δn log(n/log n)+O_δ(n))。圧縮支持上の確率列は対数凹。

[証明・再現](../../experiments/pendant-clique-poisson-binomial-20261229/README.md)
