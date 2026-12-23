# 25×10 fixed-point fingerprint matrix の rank / SNF / 関係 (新ゴール round 15 / 丸 350–352, 2026-12-24)

round 15 は 10 自然 W(E6)-集合の固定点数 π_S(C) を並べた **25×10 fingerprint matrix**
の整数線形代数を調べた (K3089)。10 個の permutation character の span は 7 次元で、
3 本の独立な整数関係と (Z/2)² の cokernel torsion を持つ。

## K3089: fingerprint matrix (character_fingerprint_matrix.py)

- M: 行 = classes C1..C25, 列 = 10 schemes; M_{C,S}=π_S(C)。
- **rank_Q(M)=7**; **SNF nonzero = [1,1,1,1,1,2,2]** → coker ≅ Z^18 ⊕ (Z/2)²。
- **独立な整数関係はちょうど 3 本** (nullity 3=10−7):
  1. `pairs351 = int135 + skew216`
  2. `flags135 = int135`
  3. `dsline432 = sixerline432`
  - 3 本は全 25 行で成立、relation matrix の rank = 3。
- **7-column basis** (lines27, ds36, tri45, sixers72, int135, skew216,
  sixerline432) も SNF [1⁵,2²]。残り 3 列は basis の整数結合。
- **重複度行列** (10 irreps {1,3,6,8,11,13,15,17,20,23} × 10 schemes):
  rank7、SNF **1⁷** (torsion-free)。列 span の格子の torsion は重複度側には出ない。
- rank mod p: p=2 で 5 (rank_Q 7 から 2 drop; even invariants 2 個)、
  p=3,5,7,11,13 で 7。
- 10 個の既約指標が現れるが、10 個の permutation character の張る空間は 7 次元。
- 検証: rank/SNF/relations/basis/multiplicity/ranks mod p — checks all True。
- **DSH fingerprint-verifier: CONFIRM** (report/script/results を repo に保存):
  rank7/SNF/nullspace/basis/multiplicity/checks を sympy + independent script で確認;
  7×7 minor det 6718464; relations が full integer kernel の Z-basis;
  distinct columns 8; duplicates {dsline=sixerline, flags=int}; extra primes rank7。

## 検証・数値

- **854 ゲート 0 失敗** (前回 851 + FINGERPRINT 3)、**531 テスト OK** (前回 528 + 3)。
- K3089 validation エラー 0。
- 新規 K: **K3089**。
- 新規 script: `character_fingerprint_matrix.py`;
  出力: `output/character_fingerprint_matrix.{json,log}`,
  `output/run_round15_checks.log`。
- opencode deepseek/muse は free usage limit 継続; 独立検証は DSH fingerprint-verifier。

## 残る問い・次の方向

1. **torsion (Z/2)² の由来** (fixed counts の parity?); 3 関係以外の W-集合を含めた
   fingerprint matrix の一般形。
2. torsion の幾何・格子解釈 (K3087 と合わせて)。
3. Hecke 代数全体・image 1+χ20 条件; 分布漸近 (K3088) と flatness。
4. g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `character_fingerprint_matrix.py`
- `output/character_fingerprint_matrix.{json,log}`, `output/run_round15_checks.log`
- K: `research/knowledge/items/K3089-character-fingerprint-matrix-snf.md`
