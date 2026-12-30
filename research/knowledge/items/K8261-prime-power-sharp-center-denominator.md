---
id: K8261
title: 半径分子が5冪の格子円では所定の厳密点数に対する外心分母指数と三つの先頭定数が鋭い
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: extends
  target: K8260
  note: 単一自由素因数の分母上界に合致する構成。
- type: related
  target: K8259
  note: 固定半径分母の倍増とは別に半径分母を動かした鋭さ。
artifacts:
- path: research/experiments/sparse-shell-multiplicity-20261231/README.md
  role: proof
  note: 5冪の共役積構成、三パリティ、ちょうどm点の証明。
- path: research/experiments/sparse-shell-multiplicity-20261231/verify.py
  role: verifier
  note: 分子殻全列挙と直交二等分線・半径の分数照合。
- path: research/experiments/sparse-shell-multiplicity-20261231/audit.json
  role: data
  note: 480円で全点数照合、440円で厳密m点。
- path: research/experiments/sparse-shell-multiplicity-20261231/independent.py
  role: verifier
  note: 12523円と900構成の独立検査。
- path: research/experiments/sparse-shell-multiplicity-20261231/independent.json
  role: data
  note: 12523円と900構成の独立検査。
scope: 任意に固定したm≥2。円上の整数点数は十分先の部分列で厳密m。A=5^{(m−1)L}、半径分母Bは動く。
evidence: Gaussian素因子の非同伴性、無理回転の稠密性、m+1点上界と独立な全殻検証。
---

各m≥2についてK8260の単一素因数指数1/[2(m−1)]は鋭い。q/A^{1/[2(m−1)]} が q奇数で√2、q偶数κ=1で2、q偶数κ=2で2√2に近づく無限族が存在する。いずれもAは同じ素数5の冪。U=(2+i)^L、Vはその共役または共役のi倍とし、U^j V^{m−1−j} を共通合同類から平行移動・縮小して整数点を得る。部分列でqが大きすぎてm+1点上界に反することから、得られた点以外はない。固定Bや多素因数の一般最適値は未主張。

[証明と3系列の照合](../../experiments/sparse-shell-multiplicity-20261231/README.md)
