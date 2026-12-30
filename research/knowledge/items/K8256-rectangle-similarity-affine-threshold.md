---
id: K8256
title: 固定相似型の長辺一次化の最初の幅は有限個の二品目問題の最大であり終局準線形になる
kind: proposition
status: proved
topics: [geometry, verification, rectangles]
aliases: []
relations:
- type: extends
  target: K8250
  note: 長方形計数に対し、正部が不要になる長辺幅の厳密閾値を与える。
artifacts:
- path: research/experiments/rectangle-similarity-slab-20261231/README.md
  role: proof
  note: 単位扇形の幅・高さを二品目容量問題に還元し交換で証明。
- path: research/experiments/rectangle-similarity-slab-20261231/verify_threshold.py
  role: verifier
  note: Cramer則の枠内の全倍率と閾値近傍の二階差分を検査。
- path: research/experiments/rectangle-similarity-slab-20261231/threshold.json
  role: data
  note: 6型114個の独立最大値、終局周期・開始点上界。
scope: 固定有限非共線整数テンプレート、長方形点格子、高さH固定。開始上界と周期上界は必ずしも最小でない。
evidence: 単位行列式錐の非負整数座標、二品目交換、有限最大の傾き比較、厳密検算。
---

k=H−1とし、M(k)=max{wx(w):wy(w)≤k}（倍率0を含む）。固定高さの標識付き相似コピー数が終局一次式と一致する最初の非負幅は M(k)。単位扇形の両生成元の水平・鉛直幅を (A,B),(C,E)、A/B≥C/E とすれば、同扇形の M は j=0,…,min(floor(k/E),B/gcd(B,E)−1) 上の A floor((k−Ej)/B)+Cj の最大。全扇形を最大化する。各 j の範囲は型だけで有界である。

ρ=max A/B。最大傾き扇形の B の最小公倍数 L で、明示した開始点以後 M(k+L)=M(k)+ρL。真円上の非鏡映対称4点 (1,2),(2,1),(−2,1),(−1,−2) では全 k≥0 で M(k)=3 floor(k/2)。6型114個の小容量で独立全探索と一致。一般ナップサックの新周期定理・ゲーム判定高速化ではない。証明は [実験README](../../experiments/rectangle-similarity-slab-20261231/README.md) II。
