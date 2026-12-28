---
id: K3724
title: 一般二面体軌道盤の鏡映ラベル禁止・終局多項式・偶数軌道型Grundy閉形式
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, residual-games, verification]
aliases: []
relations:
- type: related
  target: K3653
  note: 同心正多角形の位相を二面体自由軌道へ拡張
artifacts:
- path: research/experiments/dihedral-reflection-label-game-20261229/README.md
  role: proof
  note: 一般位置実現と終局数・Grundy公式の全称証明
- path: research/experiments/dihedral-reflection-label-game-20261229/scripts/verify.py
  role: verifier
  note: 独立終局計数DP・直接幾何・対称圧縮状態のmex
- path: research/experiments/dihedral-reflection-label-game-20261229/output/audit.json
  role: data
  note: 有限検査結果
scope: "整数m≥3,n≥1、平面実二面体群D_mの一般位置の自由軌道n個、各2m点、異半径。m=4は整数座標の部分盤実現。標準q4とq≥5、真円のみ版も同型。"
evidence: "四点軌道型分類、独立変数の非零多項式格子回避、ラベル局所拡張、終局数え上げ、parity mex。小盤で独立検査。"
---

一般位置の二面体自由軌道n個では、四点共円・共線禁止は同軌道4点と、二軌道の対が同じ鏡映軸を共有する2+2に限られる（すべて真円）。安全手は軌道容量3と鏡映ラベルの異軌道重複禁止に対応する。最大3n、極大サイズ3nまたは3n−b（b≥1、b+2t=m、b+t≤n、t≥0整数）。終局数は本文の閉形式で与える。m偶数なら全安全面SのGrundy値は(3n−|S|) mod2。m=4で整数盤実現可能。q≥5では同軌道容量min(q−1,2m)だけとなる。固定全格子盤は対象外。

[証明・監査](../../experiments/dihedral-reflection-label-game-20261229/README.md)
