---
id: K8004
title: 任意の有理中心格子円の点数をGaussian最大公約元による単元商環で厳密計数
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: generalizes
  target: K8001
  note: 分裂素数冪分母の式を惰性・分裂・分岐を混ぜた任意整数分母へ一般化。
- type: related
  target: K0228
  note: 分母素因数型に依存する上界を全分母の有限畳み込み厳密式に拡張。
artifacts:
- path: research/experiments/general-denominator-circle-fourier-20261229/README.md
  role: proof
  note: Gaussian局所指数強制、gcd縮約、単位核の多重度、完成指標積。
- path: research/experiments/general-denominator-circle-fourier-20261229/scripts/verify.py
  role: verifier
  note: Gaussianユークリッド算法・商畳み込みと直接平方和全走査照合。
- path: research/experiments/general-denominator-circle-fourier-20261229/output/audit.json
  role: data
  note: 16分母、69784中心剰余の有限監査。
scope: "中心(a+bi)/Qの最小共通分母Q≥1、原始分子、正実半径、全整数格子点。"
evidence: "Gaussian一意分解・最大公約元による合同縮約・有限アーベル群指標直交性。直接整数平方和監査。"
---

全有理中心格子円の点数を、中心分母のGaussian最大公約元による縮約と有限アーベル単元群の指標積で厳密計数する。分母と共通の素因数について中心原始性がすべての指数選択を強制し、残った自由指数のみ畳み込めばよい。分岐素数2と単位像の退化も含む。CRTで局所点数を独立に掛けることはできない（分母65、N=1の反例）。

[惰性素数分母式](K3733-inert-prime-circle-fourier.md)および分裂素数冪式を包含する。有限窓切断や全盤最適化は対象外。

[証明と監査](../../experiments/general-denominator-circle-fourier-20261229/README.md)
