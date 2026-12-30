---
id: K8250
title: 固定相似型の全格子コピー数は4変数Ehrhart準多項式で厳密評価できる
kind: proposition
status: proved
topics: [geometry, verification, rectangles]
aliases: []
relations:
- type: extends
  target: K0153
  note: 固定相似型のO(n^4)寄与を厳密な四次準多項式と計数アルゴリズムに具体化。
artifacts:
- path: research/experiments/similarity-template-ehrhart-20261231/README.md
  role: proof
  note: Gaussian最大公約元の正規化、4次元格子多面体、EhrhartとBarvinok。
- path: research/experiments/similarity-template-ehrhart-20261231/verify.py
  role: verifier
  note: 頂点分母、厳密相似型計数と全小窓組合せ照合。
- path: research/experiments/similarity-template-ehrhart-20261231/audit.json
  role: data
  note: 7型、固定尺度280照合、独立小窓56照合、準多項式146追加点照合。
scope: 固定有限非共線整数点集合、任意平行移動・回転・全体拡大縮小・鏡映、整数正方形窓。型のリストは固定。全半径・全相似型の一括計数ではない。
evidence: Gaussian Bezout、整数線形制約、古典的Ehrhart定理、対称性の商および独立厳密有限検算。
---

点差のGaussian最大公約元を g とすると、原型の点差を g で割った h_j の全直接相似像は t+w h_j (w,t∈Z[i], w≠0) と過不足なく表せる。固定尺度二乗 S での標識付き直接相似像（並進を除く）は S|g|² が正整数なら r₂(S|g|²)、そうでなければ0。

n×n の標識付き直接コピー数 D は、a+bi=w,c+di=t と置いた 0≤Re(wh_j+t),Im(wh_j+t)≤n−1 の4変数制約の整数点数から退化 w=0 の n² を引く。固定4次元多面体の (n−1) 倍であるため、頂点分母の最小公倍数を周期とする（最小周期とは限らない）厳密四次準多項式。鏡映込みの非標識数は 2D/|Isom(P)|、直接のみは D/|Isom⁺(P)|。周期確定後、各合同類5点の厳密計数から以後の巨大盤を定数項の算術操作で評価できる。任意長方形についても固定4次元Barvinok法により二進入力長に関する多項式時間計数アルゴリズムが存在（後者は既知定理を適用、実装・実測なし）。

7型で独立全組照合56・固定尺度280・補間合同類の追加点146が一致。真円上の非鏡映対称4点型の周期上限12、n=10¹²+17の個数141203703713305555555798916666669391074074085440。全禁止組・勝敗判定の速度向上、学術的初出は主張しない。

[証明と監査](../../experiments/similarity-template-ehrhart-20261231/README.md)
