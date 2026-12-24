# 27×45 line–tritangent incidence matrix: rank21 SNF [1²¹] (新ゴール round 54 / 丸 430–432, 2026-12-24)

round 54 は 27 lines ×45 tritangent planes の incidence 行列 B を解析し、
rank/SNF/kernel と W(E6)-加群としての意味を明らかにした (K3142)。

## K3142: line-plane incidence (line_plane_incidence.py)

- B: 27×45, row sum5 (各 line は5 planes), col sum3 (各 plane は3 lines)。
- **rank_Q(B)=21**; **SNF=[1²¹]**; mod2,3,5 でも rank21。
- **right kernel dim24**; **left kernel dim6**。
- **BBᵀ = 5I + A_Schläfli** (Schläfli graph SRG(27,10,1,5));
  BBᵀ spectrum **15¹, 6²⁰, 0⁶**; trace=135, trace²=945。
- Character decomposition (K3069):
  - π_lines = 1+χ6(row3)+χ20(row11) (27)
  - π_tri45 = 1+χ20(row11)+χ24(row13) (45)
  - よって **ker B = χ24(row13) (dim24)**, **coker/left kernel = χ6(row3)
    (dim6; true reflection)**, **image = 1+χ20(row11) (dim21)**。
- 検証: row/col sums, rank21, SNF, mod-p, kernel dims, BBt=5I+Schlafli,
  Schläfli params, traces, decompositions, kernel-irrep match — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3069/K3131/K3141 と整合)。

## 検証・数値

- **974 ゲート 0 失敗** (前回 971 + LINPLANE 3)、**651 テスト OK** (前回 648 + 3)。
- K3142 validation エラー 0。
- 新規 K: **K3142**。
- 新規 script: `line_plane_incidence.py`;
  出力: `output/line_plane_incidence.{json,log}`,
  `output/run_round54_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. B の W-equivariant structure / line-plane complex の完全分解。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `line_plane_incidence.py`
- `output/line_plane_incidence.{json,log}`, `output/run_round54_checks.log`
- K: `research/knowledge/items/K3142-line-tritangent-incidence-rank21-snf.md`
