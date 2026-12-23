# incidence operators の Smith normal form と cokernel torsion (新ゴール round 13 / 丸 344–346, 2026-12-24)

round 13 は K3086 の 11 incidence/overlap maps の **整数 Smith normal form** を計算し、
cokernel の torsion 構造を明らかにした (K3087)。統計・表現論とは別の
**integral lattice / torsion** 方向。

## K3087: incidence SNF (incidence_snf.py)

- 11 maps の invariant factors d_1|...|d_r (nonzero) と coker torsion:
  - **L→DS**: `1^6, 2^14, 4`; torsion `(Z/2)^14 ⊕ Z/4` (order 2^16=65536); rank21; coker free15; kernel6。
  - **S→L**: `1^21, 3^5, 18`; torsion `(Z/3)^5 ⊕ Z/18` (order 4374); rank27; coker free0; kernel45。
  - **S→P (overlap)**: `1^15, 3^5, 18`; torsion `(Z/3)^5 ⊕ Z/18`; rank21; coker free24; kernel51。
  - **P→DS (overlap)**: `2^15, 6^5, 36`; torsion `(Z/2)^15 ⊕ (Z/6)^5 ⊕ Z/36`
    (order 9172942848 = 2^22·3^7; 2-primary (Z/2)^20⊕Z/4; 3-primary (Z/3)^5⊕Z/9);
    rank21; coker free15; kernel24。
  - **torsion-free (all invariant factors 1)**: L→P (1^21, coker free24, kernel6),
    I135→P (1^45), F135→P (1^21, coker free24), F135→L (1^27),
    SF432→P (1^21, coker free24), SF432→L (1^27), SF432→S (1^72)。
- **同じ rank21 & image 1⊕χ20 でも**: L→P は torsion-free、L→DS は
  `(Z/2)^14⊕Z/4` の 2-torsion を持つ; S→L/S→P は 3-torsion; P→DS は 2 と 3 の両方。
- **free cokernel rank / kernel rank** は K3086 の rank と一致
  (L→P free24/kernel6; L→DS free15/kernel6; S→L free0/kernel45; S→P free24/kernel51;
  P→DS free15/kernel24; I135→P free0/kernel90; F135→P free24/kernel114;
  F135→L free0/kernel108; SF432→P free24/kernel411; SF432→L free0/kernel405;
  SF432→S free0/kernel360)。
- pure Python SNF (pivot/remainder 法; w33-link-spheres の exact.py から adapted) で
  計算; exploratory に sympy の invariant_factors とも一致。
- **DSH snf-verifier: PASS — 206/206 independent checks true, no discrepancies**
  (sympy 1.14 invariant_factors; 8 maps で unimodular S·M·T=D; ranks Q/mod p;
  equivariance 6 generators; pure Python SNF も一致)。report/script/results を repo に保存。

## 検証・数値

- **847 ゲート 0 失敗** (前回 844 + SNF 3)、**524 テスト OK** (前回 521 + 3)。
- K3087 validation エラー 0。
- 新規 K: **K3087**。
- 新規 script: `incidence_snf.py`; 出力: `output/incidence_snf.{json,log}`,
  `output/run_round13_checks.log`。
- opencode deepseek/muse は free usage limit 継続; 独立検証は DSH snf-verifier。

## 残る問い・次の方向

1. **torsion の解釈**: (Z/2)^14⊕Z/4 (L→DS), (Z/3)^5⊕Z/18 (S→L/S→P),
   (Z/2)^15⊕(Z/6)^5⊕Z/36 (P→DS) の由来; E6 lattice discriminant 3 /
   root lattice などとの関係。
2. **torsion-free の理由**: L→P は torsion-free なのに L→DS は 2-torsion;
   同じ rank21/image 1+χ20 での差。
3. K3086 の Hecke 代数全体・image 1+χ20 条件。
4. 分布漸近 (K3085), g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback。
5. twist/H¹, 他 35 クラス Aut, bounds 改善。

## ファイル

- `incidence_snf.py`
- `output/incidence_snf.{json,log}`, `output/run_round13_checks.log`
- K: `research/knowledge/items/K3087-incidence-snf-cokernel-torsion.md`
