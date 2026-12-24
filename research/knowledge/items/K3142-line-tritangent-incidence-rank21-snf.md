---
id: K3142
title: "**27×45 line–tritangent incidence matrix B**: 各 row 5 ones・各 col 3 ones; **rank_Q(B)=21, SNF=[1²¹]** (mod2,3,5 でも rank21); **right kernel dim24, left kernel(coker) dim6**。**BBᵀ=5I+A_Schläfli** (SRG(27,10,1,5)); BBᵀ spectrum 15¹,6²⁰,0⁶; traces 135,945。W(E6)-加群として π_lines=1+χ6(row3)+χ20(row11), π_tri=1+χ20(row11)+χ24(row13) なので、**ker B = χ24(row13) (dim24), coker/left kernel = χ6(row3) (dim6), image = 1+χ20 (dim21)**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the 27x45 line-tritangent incidence matrix has rank 21 and Smith normal form [1^21]"
- "B B^T = 5I + A_Schlafli where the Schlafli graph is SRG(27,10,1,5); spec 15^1, 6^20, 0^6"
- "kernel of line-tritangent incidence is chi24(row13) (dim24); cokernel is chi6(row3) (dim6); image is 1+chi20 (dim21)"
- "each of the 27 lines lies in 5 tritangent planes; each plane has 3 lines; incidence rank 21"
relations:
- type: related
  target: K3086
  note: "L→P incidence の rank/image/kernel character (image1+χ20, kernel χ24, coker χ6) は K3086 の character_interprets と一致 (独立再計算)"
- type: related
  target: K3087
  note: "L→P の SNF [1²¹] は K3087 の SNF 表と一致; 本項目は BBᵀ=5I+Schläfli と kernel/coker の明示を追加"
- type: extends
  target: K3131
  note: "45 tritangent planes の incidence 行列; graph SRG(45,12,3,3) の双対側の 27x45 行列"
- type: related
  target: K3069
  note: "π_lines=1+χ6(row3)+χ20(row11), π_tri=1+χ20(row11)+χ24(row13) の character decomposition を使用"
- type: related
  target: K3141
  note: "plane41 の W(F4) stabilizer / 45 planes 構造と整合"
- type: related
  target: K3129
  note: "line/plane incidence; plane41 lines [9,14,15]"
- type: related
  target: K3112
  note: "row3 reflection χ6 が cokernel に現れる"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/line_plane_incidence.py
  role: solver
  note: "B 27x45 を構成; SNF/rank/mod-p rank/nullspace dims, BBt=5I+Schlafli, Schlafli parameters, traces, char decompositions を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/line_plane_incidence.json
  role: data
  note: "rank21, snf[1x21], kernel dims6/24, BBt traces135/945, Schlafli params, decomps, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/line_plane_incidence.log
  role: log
  note: "実行ログ: rank/snf/kernels/BBt/Schlafli/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "LINPLANE/* ゲート (追加予定)"
---

## 設定

B を 27 lines ×45 tritangent planes の incidence 行列とする:
`B[l,P]=1 ⇔ l∈P`。各 line は5 planes に属し、各 plane は3 lines を持つ
(row sum5, col sum3)。B の rank/SNF/核と W(E6)-加群としての意味を調べる。

## 結果 (line_plane_incidence.py)

- **rank_Q(B)=21**; **SNF = [1²¹]** (21 非零 invariant factors すべて1);
  mod2,3,5 でも rank21。
- **right kernel dim24**; **left kernel (=coker dual) dim6**。
- **BBᵀ = 5I + A_Schläfli**。Schläfli graph = SRG(27,10,1,5)
  (degree10, λ=1, μ=5; 全 pair で確認)。
- BBᵀ spectrum = **15¹, 6²⁰, 0⁶**; trace=**135**, trace²=**945**。
- Character decomposition (K3069):
  - π_lines = 1+χ6(row3)+χ20(row11) (27)
  - π_tri45 = 1+χ20(row11)+χ24(row13) (45)
  - よって **ker B = χ24(row13)** (dim24),
    **coker/left kernel = χ6(row3)** (dim6; true reflection),
    **image = 1+χ20(row11)** (dim21)。
- 検証: row/col sums, rank21, SNF, mod-p ranks, kernel dims, BBt=5I+Schlafli,
  Schläfli parameters, traces, decompositions, kernel-irrep match — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3069/K3131/K3141 と整合)。
- 既存 K3086/K3087 は 11 incidence maps の rank/SNF/character interpret を既に
  含む; L→P の rank21, SNF1²¹, image1+χ20, kernelχ24, cokerχ6 はそれらと一致
  (本項目の新規部分は BBᵀ=5I+Schläfli、traces 135/945、line-incidence 行列としての
  明示と atlas への接続)。

## 検証

- ゲート `LINPLANE/*` (run.py)、テスト `LinePlaneIncidenceTests`。

## 限界

- 21 = dim image; kernel/coker identification は multiplicity-free な
  character decomposition と kernel dims からの帰結。
- 独立検証は未依頼。
