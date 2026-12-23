# permutation-character lattice の discriminant 37 (新ゴール round 22 / 丸 364–366, 2026-12-24)

round 22 は 10 自然 W(E6)-集合の permutation character π_S を既約指標座標の
ベクトルとみなしたときの Gram 行列 H=mᵀm を調べ、**discriminant 37** を発見した (K3096)。
37 は |W(E6)|=51840 を割らない予想外の素数。

## K3096: permutation-character Gram (permutation_character_gram.py)

- m: 10 irreps × 10 schemes の重複度行列 (K3089); H = mᵀm = character inner product
  Gram (10×10, rank7; weighted Gram from π と一致)。
- **SNF(H) = [1⁶, 37]** → lattice の **discriminant 37**, discriminant group **Z/37**。
  - **37 ∤ |W(E6)| = 51840 = 2⁷3⁴5**; character table det 2⁴¹3¹⁹5² にも現れない。
- trace H = 124 (K3070 Haar 2次モーメントの和); rank7。
- **7-column basis** (lines,ds,tri,sixers,int,skew,sixerline) の Gram det = **37**。
- C(10,7)=120 の 7列部分集合: **10 個が基底 (det37)**, **110 個は従属 (det0)**
  (pairs=int+skew, flags=int, dsline=sixerline の関係による)。
- m の 7×7 minor: **370 個が非零で全て ±1** (+1:198, −1:172);
  二乗和 **370=10·37** = H の principal 7×7 minors の和 (Cauchy–Binet)。
- 検証: weighted=mᵀm, SNF [1⁶,37], rank7 trace124, basis det37,
  10 bases/110 dependent, 370 minors ±1, sums 370, 37∤W — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3070/K3089 と整合)。

## 検証・数値

- **875 ゲート 0 失敗** (前回 872 + PCGRAM 3)、**552 テスト OK** (前回 549 + 3)。
- K3096 validation エラー 0。
- 新規 K: **K3096**。
- 新規 script: `permutation_character_gram.py`;
  出力: `output/permutation_character_gram.{json,log}`, `output/run_round22_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **37 の起源**: なぜ 10 自然集合の permutation-character lattice の discriminant が
   37 なのか (|W| に現れない); 他の W(E6)-集合族・他の群との比較。
2. 37-torsion の explicit な generator / dual lattice。
3. C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証, Hecke 代数,
   分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `permutation_character_gram.py`
- `output/permutation_character_gram.{json,log}`, `output/run_round22_checks.log`
- K: `research/knowledge/items/K3096-permutation-character-lattice-discriminant-37.md`
