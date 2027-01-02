---
id: K8514
title: 有理中心二円の格子交点の平方・合同式判定と整数中心でのCRT障害
kind: proposition
status: proved
topics: [geometry, statistics, verification]
aliases: []
relations:
- type: related
  target: K8180
  note: 既知格子交点を仮定する鏡映分母公式に対し、交点未所与の有理中心二円を扱う。
artifacts:
- path: research/experiments/rational-circle-lattice-intersection-20270102/proof.md
  role: proof
  note: 根軸と直交恒等式による格子交点全体の式、CRT分類と反例。
- path: research/experiments/rational-circle-lattice-intersection-20270102/check.py
  role: verifier
  note: 独立直接座標走査と共通点集合比較。
- path: research/experiments/rational-circle-lattice-intersection-20270102/output.txt
  role: data
  note: 円対48960、CRT分類3272件の結果。
scope: 相異なる有理中心・正の有理半径二乗を持つ二円。CRT分類は整数中心かつ gcd(U,N)=1、正の平方判別式に限定。
evidence: 根軸の整数解、直交恒等式、CRTによる証明と直接有限検算。
---

原始整数法線 n=(a,b)、根軸 n·x=h について h が整数でないなら共通格子点なし。
h が整数なら根軸上の整数点 x₀ を取り、v=(-b,a)、N=a²+b²、q c₁=A∈Z²、q²r₁²=B∈Z、
U=qh−n·A、W=v·(qx₀−A)、D=NB−U² とする。
共通格子点は k²=D、k≡W (mod qN) を満たす整数根から
x=x₀+((k−W)/(qN))v として全て得られる。最大二点、接点は一度だけ数える。

整数中心 q=1、gcd(U,N)=1、D が正の平方数なら、
N の奇素因数がゼロ個（N=1,2）なら二点、一種類なら一点。
二種類以上では CRT の混合符号障害により平方数でも零点の場合がある。
例：(0,0), r²=5 と (1,8), r²=68 では D=324 だが合同式不成立。
実交点が両方有理でも格子交点の存在は保証しない。

[証明と検算](../../experiments/rational-circle-lattice-intersection-20270102/proof.md)。
独立した全異中心対48,960件、CRT分類3,272件、q 3倍の一致48,960件で不一致0。
一般の根軸とCRTの応用であり初出やゲームの勝敗・探索性能は主張しない。
