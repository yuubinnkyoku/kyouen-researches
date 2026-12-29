---
id: K8001
title: 分裂素数冪分母の完全格子円点数を二つの局所成分と有限巡回群で厳密計数
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: related
  target: K0308
  note: 分母5の個別式を含む分裂素数冪全体の係数公式。
artifacts:
- path: research/experiments/split-prime-power-circle-fourier-20261229/README.md
  role: proof
  note: 分裂環同型・原始中心・分母素因数の指数方向強制・指標公式。
- path: research/experiments/split-prime-power-circle-fourier-20261229/scripts/verify.py
  role: verifier
  note: 群畳み込みと整数平方和全走査の独立照合。
- path: research/experiments/split-prime-power-circle-fourier-20261229/output/audit.json
  role: data
  note: 7法・68516中心剰余の監査。
scope: "中心最小共通分母Q=p^k (p≡1 mod4の素数,k≥1)、正実半径、全整数格子点。"
evidence: "Gaussian一意分解、Hensel持ち上げによる分裂環同型、単元群の指標直交性、直接整数監査。"
---

分裂素数冪 Q=p^k の中心を持つ円の全整数格子点数は、平方根 i の二つの局所成分のうち中心が単元を持つ方を選ぶことで、位数 φ(Q)/4 の巡回群上の係数畳み込みへ帰着する。N=Q²R² が p で割れる場合にも、中心の原始性が Gaussian 素因数 p の向きを一意に強制するので、同じ指標積の公式が成り立つ。中心剰余の分布、完全均等の必要十分条件も与える。

[惰性素数分母の公式](K3733-inert-prime-circle-fourier.md)との相違は、分裂環で零因子となる N≡0 mod p の例も処理することである。固定窓への切断、複合素数種を含む分母の同時条件は対象外。

[証明・監査](../../experiments/split-prime-power-circle-fourier-20261229/README.md)
