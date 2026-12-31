---
id: K8323
title: 固定共円型の外接箱の両辺指定では有限個の例外比以外の整数相似倍率数が凸包辺数の4倍以下となる
kind: proposition
status: proved
topics: [geometry, verification, rectangles]
aliases: []
relations:
- type: related
  target: K8255
  note: 並進重み付き累積計数の混合二階差分が両辺指定の計数を与える。本項は支持弦による一様上界と例外比の構造を分離する。
- type: related
  target: K8256
  note: 一辺固定の累積計数とは異なる。
artifacts:
- path: research/experiments/exact-bounding-box-multipliers-20270101/README.md
  role: proof
  note: 半開角度錐と支持弦の内積による階数判定、退化線分の準多項式、非正方形五角形の閉式。
- path: research/experiments/exact-bounding-box-multipliers-20270101/check.py
  role: verifier
  note: 3型2700寸法対の扇形計数と直接倍率走査の照合。
- path: research/experiments/exact-bounding-box-multipliers-20270101/audit.py
  role: verifier
  note: 親による独立凸包・線形形式照合、五角形の閉式検査。
- path: research/experiments/exact-bounding-box-multipliers-20270101/output.txt
  role: data
  note: 3型の照合結果。
- path: research/experiments/exact-bounding-box-multipliers-20270101/independent-output.txt
  role: data
  note: 独立699328倍率チェックの結果。
scope: 固定有限非共線整数点集合P（共円型を含む）、凸包辺数k、z=a+ib≠0∈Z[i]の方向付き倍率、外接軸平行箱の座標差W,H。並進数・対称性剰余・原始倍率・全盤面の計数ではない。
evidence: 半開支持角度分割による閉式・整数線分計数の証明、二系統の有限照合。
---

四軸方向の支持点が変わる倍率平面の半開角度錐は高々4k個。各錐内で W=A·(a,b)、H=B·(a,b)、A=(d_x,-d_y)、B=(e_y,e_x)（d,e は元点集合の二方向の支持弦）。det(A,B)=d·e。非退化錐では指定されたW,Hに対し候補高々1、退化錐は支持弦直交に対応し B=qA の正有理数q=H/W のみ寄与。従って有限個の例外比以外の倍率総数は高々4k。境界は片側錐にのみ割当。

固定比(W,H)=t(w,h)に沿えば非退化は周期的な整数可否、退化は有理半開線分の格子点数となって次数高々1の準多項式。例外比以外は次数高々0。扇形と係数準備後はO(k)個の行列逆算・区間評価（整数ビット計算量とは区別）。

非正方形の共円五角形 P={(±5,0),(0,±5),(3,4)} でも W=H=10a (a≥1) の全方向付き倍率数は厳密に4(⌊a/2⌋+⌊a/3⌋+1)であり、それ以外の正の対角寸法は0。四分回転でa>0,-a≤b<aとすれば追加点が片方の幅を拡大する条件はb<−a/2又はb>a/3で同時成立しないことによる。既知のrotating calipers・Ehrhartの特殊化であり学術的先取権は主張しない。

3型2700寸法を独立直接列挙し一致、別コード3122共円標本・699328倍率について線形幅と実際の座標差を照合。五角形の対角寸法1..1000の閉式も一致。K8255との違いは計数可能性ではなく、有限例外比、一様上界、例外の一次成長である。[詳細証明](../../experiments/exact-bounding-box-multipliers-20270101/README.md)。
