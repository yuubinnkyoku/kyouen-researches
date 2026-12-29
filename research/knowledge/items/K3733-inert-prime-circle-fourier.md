---
id: K3733
title: 惰性素数分母の完全格子円点数を有限体ノルム1群の指標積で厳密計数する定理
kind: proposition
status: proved
topics: [geometry, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K0228
  note: 中心分母素因数型による上界から任意の3 mod 4素数分母の剰余類別厳密公式へ
- type: related
  target: K0308
  note: 5・6・8分母個別公式と異なる任意惰性素数分母の群論的計数
artifacts:
- path: research/experiments/inert-prime-circle-fourier-20261229/README.md
  role: proof
  note: Gaussian一意分解と有限巡回群Fourier積、分母7の閉形式
- path: research/experiments/inert-prime-circle-fourier-20261229/scripts/verify.py
  role: verifier
  note: 正確な有限群畳み込みと整数格子の直接走査照合
- path: research/experiments/inert-prime-circle-fourier-20261229/output/audit.json
  role: data
  note: 6素数分母と剰余類32560件の監査
scope: "中心(a+bi)/qの最小共通分母qが3 mod4の素数、整数a,b、q∤gcd(a,b)、正半径の全整数格子点。有限窓での切断点数は対象外。"
evidence: "Gaussian整数UFD、有限体ノルム1群の商巡回性、指標直交性、Euler基準。整数格子全走査の有限監査。"
---

N=q²R²、q≡3 mod4素数、Nが正整数かつN≡a²+b² mod qのとき、Gaussian素因数分解を用い全格子点を分類できる。3 mod4素数の奇指数を含むNでは0点。残りのNでは、ノルム1群Hの単位商C=H/{±1,±i}におけるsplit primeの比r_p=π_p/barπ_pの指数列の畳み込みから点数L=(1/h)Σχ([ρ])^{-1}∏Σχ([r_p])^kを得る（h=(q+1)/4、ρは中心剰余とGaussian基準元の比）。

中心剰余クラス間で点数均等となる必要十分条件は、各d|h,d>1に対して少なくとも一つのsplit primeがd∤s_pかつd|s_p(e_p+1)を満たすこと。q=7では二元商により厳密閉形式L=(T+εB)/2、T=∏(e_p+1)、ε=ρ^4∈{±1}、B=∏_{(p/7)=1}(e_p+1) ·∏_{(p/7)=−1} 1_{e_p偶数}となる。

[証明と直接走査検証](../../experiments/inert-prime-circle-fourier-20261229/README.md)
