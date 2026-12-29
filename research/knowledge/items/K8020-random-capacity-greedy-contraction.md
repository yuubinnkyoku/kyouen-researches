---
id: K8020
title: 頂点容量型共円乱貪欲残容量結合のL1非拡大性と加重頂点被覆型指数集中
kind: proposition
status: proved
topics: [statistics, variants, strategy-length, verification, geometry]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: "頂点容量0..3を整数共円盤の初期占有で実現する。"
- type: extends
  target: K8017
  note: "単位容量の集中を任意非負整数容量へ拡張し、全時点での残容量L1非拡大を与える。"
artifacts:
- path: research/experiments/random-capacity-greedy-contraction-20261229/README.md
  role: proof
  note: "残容量差の局所収縮、容量切詰め、加重有界差分の全称証明。"
- path: research/experiments/random-capacity-greedy-contraction-20261229/scripts/verify.py
  role: verifier
  note: "結合走査と独立厳密確率DP・最小被覆全列挙。"
- path: research/experiments/random-capacity-greedy-contraction-20261229/output/audit.json
  role: data
  note: "16932グラフ容量組、235146結合走査、134212再順序化の監査。"
scope: "有限単純グラフ、非負整数頂点容量、各辺一回の逐次貪欲。確率は独立一様優先度。共円適用は容量0..3。"
evidence: "局所L1非拡大と加重有界差分の全称証明、有限有理数監査。"
---

# 残容量結合と加重集中

同じ辺順序で容量 b,c の残容量を R_b(k),R_c(k) とすると

$$\|R_b(k+1)-R_c(k+1)\|_1\le\|R_b(k)-R_c(k)\|_1.$$

終局採用数 X の差は

$$-\sum_v(b_v-c_v)_+\le X_c-X_b\le\sum_v(c_v-b_v)_+.$$

容量0の頂点に接する辺を除去した有効グラフの次数を d_v、頂点被覆 C の最小重みを
$$W^*=\min_C\sum_{v\in C}\min(b_v,d_v)^2$$
とする。独立一様優先度では
$$\operatorname{Var} X_b\le W^*/4,\qquad
\Pr(|X_b-E X_b|\ge t)\le 2e^{-2t^2/W^*}\quad(t>0,W^*>0).$$
有効辺無しはX=0確定。単位容量でK8017の上界を回収する。一般超グラフ・最適対戦には適用しない。

[証明・独立再現監査](../../experiments/random-capacity-greedy-contraction-20261229/README.md)
