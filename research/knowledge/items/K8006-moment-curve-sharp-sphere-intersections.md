---
id: K8006
title: 正対角スケール付きモーメント曲線の球面最大交点数と偶数次元の単調一意補完
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations:
- type: extends
  target: K2240
  note: 純モーメント曲線の球面交点数上界を各次元で鋭く改善し、正対角スケールも許す
artifacts:
- path: research/experiments/moment-curve-sharp-sphere-20261229/README.md
  role: proof
  note: 完全斉次対称式による共球条件・極値・単調補完の全称証明
- path: research/experiments/moment-curve-sharp-sphere-20261229/scripts/verify.js
  role: verifier
  note: BigInt独立行列式と共球条件、単調性、部分Steiner性の有限照合
- path: research/experiments/moment-curve-sharp-sphere-20261229/output/audit.json
  role: data
  note: d=2..8の有限再現監査
scope: "d≥2、γ_d(t)=(a_1 t,a_2 t²,...,a_d t^d)、全a_i>0、実パラメータ上の球面包含"
evidence: "Vandermonde補間と完全斉次対称式の非負性・単調性による全称証明。有限BigInt照合は補助検証。"
---

任意の正対角スケール付きモーメント曲線について、球面との相異実交点数の最大値は奇数次元で d+1、偶数次元で d+2 である。いずれも達成可能。

偶数次元における d+2 点共球条件は完全斉次対称式の正係数和であり、各パラメータについて厳密単調である。任意の相異なる d+1 個の実パラメータに対して形式的共球補完値は実数として一意に存在する。ただし既存値と一致する場合や、無理数となる場合がある。

従って有限パラメータ盤の禁止 d+2 点族は、各 d+1 点組を高々1辺に含む部分Steiner系をなす。

[証明・監査](../../experiments/moment-curve-sharp-sphere-20261229/README.md)
