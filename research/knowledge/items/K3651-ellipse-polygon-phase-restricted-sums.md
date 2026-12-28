---
id: K3651
title: "楕円上の正多角形像の位相則：禁止四点の巡回4和表示・辺数・素数次数の容量"
kind: proposition
status: proved
topics: [geometry, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K2189
  note: "放物線の整数零和則とは異なり、非円楕円では単位円上の積が1になる。有限巡回群の位相付き制限和を実現する。"
- type: related
  target: K0001
  note: "同一円または同一直線上の四点を禁止する標準規則を格子外の有限盤に適用。"
artifacts:
- path: research/experiments/ellipse-phase-four-sum-20261229/README.md
  role: proof
  note: "交点の積、分割格子での数え上げ、補間による容量上界。"
- path: research/experiments/ellipse-phase-four-sum-20261229/scripts/verify.py
  role: verifier
  note: "円行列式の円分環による厳密評価、および加法モデルの全数検算。"
- path: research/experiments/ellipse-phase-four-sum-20261229/output/audit.json
  role: data
  note: "行列式3960件、辺数1269パラメータ、素数7種類の容量検算。"
scope: "a,b>0, a≠b の実楕円。n≥4 の等間隔パラメータ点。素数容量は p≥5 の全素数で、一般の格子盤への上界ではない。"
evidence: "全称命題は代数的証明。辺数は等号パターンの排除、容量は補間による制限和定理の4項特例と区間構成。有限全数検算は独立の裏取り。"
---

# 楕円上の正多角形像の位相則

非円楕円上の点を $(a\cos t,b\sin t)$ と書くと、相異なる四点が共円であることは角度和が $2\pi$ の整数倍であることと同値である。等間隔の角度 $t_j=\phi+2\pi j/n$ を採ると、$r=-2n\phi/\pi$ が整数でない場合は全点が安全。整数の場合はちょうど「相異なる四つの添字の和が $r\pmod n$」を禁止するゲームになる。ここで位相は伸縮前の単位円上で指定し、楕円全体の剛体回転とは区別する。

とくに $n=p\ge5$ が素数で $r$ が整数なら、最大安全サイズはすべての対象位相について $\lfloor(p+14)/4\rfloor$ と完全に決まる。一般の $n$ の禁止四点数も位相別の閉式を持つ。たとえば $n=12$ で $r=0,1,2,3$ の個数は $42,40,43,40$。非整数位相では0個となる。

[証明・辺数公式・再現方法](../../experiments/ellipse-phase-four-sum-20261229/README.md)
