# ordered-tuple lattice の直交補空間 v1,v2 の Fourier 像 (新ゴール round 39 / 丸 398–400, 2026-12-24)

round 39 は K3105 の v1,v2 を Fourier 変換 f_v(C)=Σ_i v_i χ_i(C) し、
class functions としての意味を明らかにした (K3118)。

## K3118: orthogonal complement class functions (orthogonal_complement_class_functions.py)

- **v1 ↦ f1 = −9·δ_{C14}**。
- **v2 ↦ f2 = −36·δ_{C12} + 6·δ_{C13} − 9·δ_{C14}**。
- よって W=L_ord^⊥ は **{C14}** と **{C12,C13}** の2方向に対応する:
  - C14 (order9): 全10 schemes で π_S(C14)=0 ⇒ 全 ordered-tuple chars が0。
  - C12/C13: fixed-count 行が同一 (tri45=1 のみ) ⇒ ordered-tuple chars は
    C12,C13 で同じ値 (π^k は1; (π)_k は k=1 で1, k≥2 で0)。
  - |C12|=720, |C13|=4320; f2 の C12/C13 係数 −36:6=−6:1 は −|C13|:|C12| に
    比例 (**720·36=4320·6=25920**) し、C12=C13 上で定数な class function に直交。
- f1,f2 が全 120×2 ordered-tuple chars に class-size 内積で直交することを直接確認。
- 検証: f1/f2 exact, orthogonality, C14 π=0, C12=C13 行, sizes/balance —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3105/K3093 と整合)。

## 検証・数値

- **926 ゲート 0 失敗** (前回 923 + OTDUAL 3)、**603 テスト OK** (前回 600 + 3)。
- K3118 validation エラー 0。
- 新規 K: **K3118**。
- 新規 script: `orthogonal_complement_class_functions.py`;
  出力: `output/orthogonal_complement_class_functions.{json,log}`,
  `output/run_round39_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. v1,v2 (C12,C13,C14 support) の幾何的意味; C14 (π=0) のクラス。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `orthogonal_complement_class_functions.py`
- `output/orthogonal_complement_class_functions.{json,log}`, `output/run_round39_checks.log`
- K: `research/knowledge/items/K3118-orthogonal-complement-class-functions-c12-c13-c14.md`
