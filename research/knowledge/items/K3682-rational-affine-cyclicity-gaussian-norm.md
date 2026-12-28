---
id: K3682
title: "有理アフィン共円化のGaussianノルム障害、同時実現判定、整数せん断による円の全排除"
kind: proposition
status: proved
topics: [geometry, variants, verification]
aliases: []
relations:
- type: related
  target: K0518
  note: "二次形式例外族の分類に対して、実座標変換でなく有理アフィン変換に固有の平方類障害を与える。"
- type: related
  target: K0532
  note: "有限例外の原理を単一整数せん断に適用し、普遍禁止族が共線四点のみであることを証明する。"
artifacts:
- path: research/experiments/rational-affine-cyclicity-norm-20261229/README.md
  role: proof
  note: "対角線の積条件、有理Gram行列式平方類、せん断排除の証明。"
- path: research/experiments/rational-affine-cyclicity-norm-20261229/scripts/verify.py
  role: verifier
  note: "有理点の直接行列式・小整数行列と有理平方和の検査。"
- path: research/experiments/rational-affine-cyclicity-norm-20261229/output/audit.json
  role: data
  note: "400係数、6016行列、12650四点組の監査結果。"
scope: "任意有限有理点盤の可逆アフィン変換。整数せん断の明示一様境界は整数座標盤。固定正方形全盤の同値性は主張しない。"
evidence: "対角線を用いた円根積と古典的二平方和定理、正定値計量の有理Cholesky規格化、行列式の線形性・整数根整除性に基づく全称証明。小盤全検査を付す。"
---

# 有理アフィン共円化と円の全排除

狭義凸有理四角形を対角線交点を原点として $u,v,-au,-bv$ ($a,b>0$) と書く。実アフィン写像なら常に共円化可能だが、有理アフィン写像で可能なのは $b/a$ がGaussian有理数のノルム、即ち全素数 $p\equiv3\pmod4$ の付値が偶数である場合に限る。例えば係数 $a=1,b=3$ の四角形は実共円化可、有理共円化不可。

複数の非共線四点を共円化する制約は対称計量 $G$ に関する斉次一次式。有理アフィン写像での同時実現は正定値有理解の行列式が有理平方の場合に等価。単位正方形と係数 $a=1,b=2$ の四角形は個別に有理共円化可、同時には計量が $\operatorname{diag}(2,1)$ の正倍率に限定され有理共円化不可。

逆に任意 $N$ 点の有理盤は高々 $2\binom N4+1$ の正整数せん断係数のどれか一つで真円由来の禁止組をすべて排除できる。幅・高さ $W$ 以下の整数盤なら $t=6W^4+1$ で一様に保証する。せん断後の共円ゲームは元盤の共線のみゲームと完全同型となる。

[証明・独立監査](../../experiments/rational-affine-cyclicity-norm-20261229/README.md)。
