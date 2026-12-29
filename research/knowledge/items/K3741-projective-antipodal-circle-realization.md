---
id: K3741
title: "実射影方向の対蹠倍化によるランク2禁止族の共円実現"
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, formalization, verification]
aliases: []
relations:
- type: related
  target: K3709
  note: "射影表現可能性を用いるが、本項は任意実射影方向の倍化実現であり双対Fano障害と異なる。"
- type: related
  target: K3665
  note: "双曲線零和実現とは異なるマトロイド平坦族の共円実現。"
artifacts:
- path: research/experiments/projective-antipodal-circle-realization-20261229/README.md
  role: proof
  note: "球面正規化、絶対値関数の折れ目、根号積多項式と整数パラメータ境界、容量。"
- path: research/experiments/projective-antipodal-circle-realization-20261229/scripts/verify.py
  role: verifier
  note: "整数小行列式と平方根有理区間による独立共面監査、容量全探索。"
- path: research/experiments/projective-antipodal-circle-realization-20261229/output/audit.json
  role: data
  note: "固定種の有限実射影配置監査。"
scope: "有限実射影平面点集合の対蹠倍化、全q≥4を同時実現する実平面部分盤。整数パラメータ行列は得るが盤座標の有理性・整数性は未保証。"
evidence: "非比例方向の絶対値関数の折れ目により共面条件の非恒等性を証明し、符号積の多項式化と有限格子回避で構成。球面立体射影で真円化。"
---

相異なる実射影方向 m 個に各2点を対応させた平面盤が存在し、相異q点（q≥4）が真円に載ることと元方向ランク≤2が同値となる。共線三点なし。可逆整数Bで球面上の対蹠点 ±Ba_i/||Ba_i|| を作り、立体射影する。

異方向4点がランク3なら共面条件は一次元核cに対する Σ c_j s_j sqrt(a_j^T Q a_j)=0（Q=B^T B）。これが全正定値Qで恒等的ならランク1極限により Σ c_j s_j |a_j·v|=0 が恒等的となるが、相異超平面の一箇所の折れ目で矛盾。16符号積が次数≤16のB成分多項式になるので、det(B)との積の有限格子回避で全成分 0..(16 C(m,4)+3) の整数Bを選べる。全3点交円を避けた極から立体射影し真円のみにする。

q4安全集合は各射影直線への重み総和≤3で、同一元の二点を選べるのは高々1元。容量を一石のみと一元二石の最適化の最大値へ還元できる。

[証明と厳密監査](../../experiments/projective-antipodal-circle-realization-20261229/README.md)
