---
id: K3691
title: 任意約数双曲線指数直方体の禁止辺数・頂点次数・点対次数を分割Möbius反転で閉形式化
kind: proposition
status: proved
topics: [geometry, variants, statistics, verification]
aliases: []
relations:
- type: generalizes
  target: K3664
  note: 平方自由の均衡Boolean立方体の禁止辺数・点対次数を任意指数直方体へ一般化する
artifacts:
- path: research/experiments/divisor-box-incidence-20261229/README.md
  role: proof
  note: 分割包除による三種の閉形式・証明
- path: research/experiments/divisor-box-incidence-20261229/scripts/verify.py
  role: verifier
  note: 全四点組の直接列挙による三式独立照合
- path: research/experiments/divisor-box-incidence-20261229/output/audit.json
  role: data
  note: 76指数盤5863750四点組・1988頂点・35785点対
scope: "整数N>1の全約数双曲線盤 (d,N/d)。素因数指数ベクトルe、指数直方体X上の相異なる四点の和2eを禁止とする。"
evidence: "四位置の分割格子の包除、座標独立の有界整数組成の積による全称証明。76盤の有限数え上げ監査。"
---

# 約数指数直方体の incidence 閉形式

N の各素因数指数 n に A=C(2n+3,3)−4C(n+2,3)、B=ceil((n+1)²/2)、C0=n+1、D=floor(2n/3)−ceil(n/3)+1、Z=1_{n even} を割り当てる。

任意の N>1 における禁止辺数は

    E=(∏A−6∏B+3∏C0+8∏D−6∏Z)/24.

相異なる指数頂点 a,b の点対次数は s=a+b、Xを指数直方体として

    λ=(∏(e_j+1−|e_j−s_j|)−1_{s all even})/2
      −1_{2e−2a−b∈X, ≠a}−1_{2e−a−2b∈X, ≠b}+1_{s=e}.

頂点次数についても固定位置付き分割Möbius反転により同様の積公式を得た（実験README）。平方自由ではK3664の式に戻る。76盤の直接列挙で全三式を照合し不一致0。証明は指数和への幾何同値性K3664を前提とし、勝敗を直接決定するものではない。
