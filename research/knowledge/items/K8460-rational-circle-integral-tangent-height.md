---
id: K8460
title: 有理外心格子円の整数係数接線を有限合同類で完全分類し原始法線長H以下の本数を線形漸近評価できる
kind: proposition
status: proved
topics: [geometry, statistics, verification]
aliases: []
relations:
- type: related
  target: K8252
  note: 有理外心を持つ格子円の整数算術という接点。点数評価とは別の接線方向の結果。
artifacts:
- path: research/experiments/rational-circle-lattice-tangents-20270102/proof.md
  role: proof
  note: 有理弦のパラメータと合同条件、Möbius反転による重み付き線形漸近式。
- path: research/experiments/rational-circle-lattice-tangents-20270102/check.py
  role: verifier
  note: 直接距離等式で得た原始法線と有理弦からの接線集合の完全一致検査。
- path: research/experiments/rational-circle-lattice-tangents-20270102/output.txt
  role: data
  note: 624円・13196接線、6特殊係数とH≤10000の有限評価。
scope: 少なくとも一整数点を持つ固定の有理外心真円。整数原始法線と整数切片を持つ接線を数え、法線長はEuclidノルム。接点が整数点であることは要求しない。
evidence: Gaussian整数の恒等式、Bézout、有理パラメータ化、Möbius反転による円内原始格子点数、独立な有限集合照合。
---

一点を原点へ整数平行移動し、外心U/q=(u,v)/q、M=u²+v²>0、q>0、gcd(u,v,q)=1とする。原始弦方向w=(s,t)を±同値で取り、S=s²+t²、A=U·w、V=2Aw−SU、g=gcd(Vx,Vy)と置く。接点はX=2Aw/(qS)、外向き原始法線n=V/g、切片c=2A²/(qg)。原点接線はA=0に対応する。よって整数係数接線の条件はqg|2A²。逆も成り立ち、各接線はw mod±に一意対応する。原始整数法線を持たない接線は対象外である。

V=(s+it)² conjugate(u+iv) よりg|2M。L=2qMとして、mod Lのunimodularな剰余類rについてg_r=gcd(Vx,Vy,2M)とする。条件qg_r|2A²はrだけで決まり、該当類の集合Rは原点接線により空でない。

原始法線長≤Hの相異なる接線数N_C(H)は、固定円に対して

```
N_C(H) = π H/(2 L²√M) · ∏_{p∤L}(1−p⁻²) · Σ_{r∈R} g_r
         + O_C(√H log(2+H)).
```

Möbius反転で各原始剰余類の円内点数を評価し、|w|²≤Hg_r/√M、w↔−wで2除算する。係数は正、したがってΘ_C(H)で接線の法線方向は稠密かつ漸近等分布。円のパラメータに一様な誤差評価ではない。

中心(1,0)・半径1では係数4/π、中心(1/2,0)・半径1/2では2/π。奇素数qで中心(1/q,0)・半径1/qなら剰余条件q|s、係数4/[π(q+1)]。q≥3では円周整数点が原点一つでも可算無限の整数係数接線が稠密に存在し、適格原始弦パラメータ比率1/(q+1)は小さくできる。

624個のラベル付き円（u,v∈[-5,5]、q=1..6、gcd=1）でH=60の13196接線集合を直接距離式との全一致で検算。別の複素回転パラメータ監査でも同結果。学術的初出、固定盤・ゲーム・探索速度への帰結は主張しない。

[証明・検算](../../experiments/rational-circle-lattice-tangents-20270102/proof.md)
