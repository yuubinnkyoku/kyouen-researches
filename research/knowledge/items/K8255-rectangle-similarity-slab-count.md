---
id: K8255
title: 固定共円型は任意の長方形で角度分割と三次和により定数回の算術で厳密計数できる
kind: proposition
status: proved
topics: [geometry, verification, rectangles]
aliases: []
relations:
- type: extends
  target: K8250
  note: 固定縦横比の準多項式と一般長方形の存在結果を、独立な二辺を扱う明示算法へ拡張する。
artifacts:
- path: research/experiments/rectangle-similarity-slab-20261231/README.md
  role: proof
  note: 比較線の半開扇形・縦スラブ・有理端点の三次多項式総和。
- path: research/experiments/rectangle-similarity-slab-20261231/count.py
  role: verifier
  note: 固定型の板面積に依存しない厳密計数器。
- path: research/experiments/rectangle-similarity-slab-20261231/audit.json
  role: data
  note: 小窓336件・独立倍率走査160件と巨大長方形の記録。
- path: research/experiments/rectangle-similarity-slab-20261231/huge.json
  role: data
  note: 4次元Ehrhart法による5対4の巨大・非飽和長方形の別法照合。
scope: 固定した有限非共線整数テンプレートの全直接相似像。軸平行の任意の整数W×H格子点窓。型が入力のときの一様ビット計算量・全円一括列挙ではない。
evidence: 二次元整数倍率に関する並進数の和、比較線と固定分母の剰余列、厳密算術検査。
---

Gaussian gcd で原始化した点列 h の倍率 w に対し各像の並進数は (W−wx(w))_+(H−wy(w))_+。両方向の2点比較の同値線で倍率平面を半開扇形に分割すれば幅は2本の線形形式。4制約で切った領域を一定個の縦スラブに分割し、二次重みの離散原始関数を各端点 floor((pa+c)/d) で評価する。各 d はテンプレートのみで決まり、端点ごとに d 本以下の進行列では被加算項は三次以下。よって固定型なら独立な W,H に対し O_P(1) 算術操作、整数のビット長に関し多項式時間であり、巨大整数演算を定数時間とはしない。

8型の336小窓について元の2標識点の全画像の独立直接検査、160長方形で素朴な整数倍率走査と一致。5:4非飽和巨大板の結果も、独立に24頂点・分母30を算出した4次元Ehrhart式と一致。固定縦横比の表の事前補間は本算法には不要。証明は [実験README](../../experiments/rectangle-similarity-slab-20261231/README.md) I。
