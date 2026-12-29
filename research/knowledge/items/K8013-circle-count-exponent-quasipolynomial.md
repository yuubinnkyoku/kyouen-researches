---
id: K8013
title: 固定有理中心格子円の素因数指数方向の点数は厳密多重一次準多項式となる
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: extends
  target: K8004
  note: 任意分母の点数厳密式を指数族の準多項式・最高係数・非有界性へ発展。
artifacts:
- path: research/experiments/circle-count-exponent-quasipolynomial-20261229/README.md
  role: proof
  note: Gaussian一意分解、有限群環の巡回ブロック分解、最高係数と到達性。
- path: research/experiments/circle-count-exponent-quasipolynomial-20261229/scripts/verify.py
  role: verifier
  note: 全係数有限畳み込みと指数組直接列挙、低ノルム整数走査。
- path: research/experiments/circle-count-exponent-quasipolynomial-20261229/output/audit.json
  role: data
  note: 有限監査結果。
scope: "固定有理中心、N0≥1、互いに異なる分裂素数p_j∤QN0、ノルムN=N0∏p_j^{e_j}、全整数格子点。"
evidence: "有限群環での厳密展開、部分群指示関数の畳み込み、Gaussian素因数分解。整数精密有限照合。"
---

固定有理中心 $(a+bi)/Q$ と基本ノルム $N_0$ に対し、分母と基本ノルムに素な分裂素数の指数を可変にすると、全格子円点数は指数の一定合同類上で厳密な非負係数多重一次多項式となる。最高係数は回転比が生成する有限部分群と基本平方和表現の到達剰余によって決まる。到達剰余がない合同類では恒等0。

任意有理中心には、任意固定正整数sについて、半径の対数のs次多項式として円周上の格子点数が増える明示的なノルム列を構成できる（固定した有限個の分裂素数による列）。固定盤内の点数や全半径に対する下界は主張しない。

[証明・監査](../../experiments/circle-count-exponent-quasipolynomial-20261229/README.md)
