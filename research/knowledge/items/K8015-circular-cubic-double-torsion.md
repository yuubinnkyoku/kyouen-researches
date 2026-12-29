---
id: K8015
title: 円形三次曲線の二重捩れZ×(Z2)^2実現と零和超グラフの混合標数完全判定
kind: proposition
status: proved
topics: [geometry, variants, formalization, verification]
aliases: []
relations:
- type: extends
  target: K8012
  note: 二独立位数2元を持つ有理円形三次曲線を構成し、一重捩れ型との表現力を分離
- type: extends
  target: K3665
  note: 有理行空間の避けられない制約を標数2の商空間に移して完全判定する
artifacts:
- path: research/experiments/circular-cubic-double-torsion-20261229/README.md
  role: proof
  note: 明示楕円曲線、分離例と混合標数線形判定
- path: research/experiments/circular-cubic-double-torsion-20261229/scripts/verify.py
  role: verifier
  note: 直接有理円行列式と独立全ラベル有限照合
- path: research/experiments/circular-cubic-double-torsion-20261229/output/audit.json
  role: data
  note: 有限監査
- path: research/experiments/circular-cubic-double-torsion-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "任意有限の相異なる非零Z×(Z2)^2ラベル集合の整数共円部分盤と4一様超グラフの当該ラベル実現。"
evidence: "K8012の群和定理、Nagell-Lutz定理、有限超平面回避と標数2線形写像の必要十分条件。有限照合。"
---

E:y²=x³−1872x−20736=(x+12)(x+36)(x−48) 上のP=(−32,80) は無限位数、T1=(−12,0), T2=(−36,0) は独立位数2元。写像(144/x,y/x)と有限整数化によりZ×(Z2)^2の任意有限非零ラベル盤を円のみで実現する。三組の三点対（18点）の点対合併パターンはZ×Z2型では実現不能。

任意4一様超グラフが相異なる非零Z×(Z2)^rラベルでちょうど零和辺となる必要十分条件を与える。有理数上の辺incidence行空間Wに属する非辺行、頂点差行、単頂点行について、その標数2での商空間像をすべて非零へ写す線形写像が存在すること。r=2なら本項の整数共円構成に直結する。

[証明・監査](../../experiments/circular-cubic-double-torsion-20261229/README.md)
