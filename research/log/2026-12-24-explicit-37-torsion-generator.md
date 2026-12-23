# permutation-character lattice の explicit 37-torsion generator (新ゴール round 24 / 丸 368–370, 2026-12-24)

round 24 は K3096 の discriminant 37 の 37-torsion を生成する explicit な
整数ベクトルを与えた (K3098)。

## K3098: 37-torsion generator (discriminant37_torsion_generator.py)

schemes order: lines27, ds36, tri45, sixers72, int135, skew216, pairs351,
flags135, sixerline432, dsline432。

- **g = [10, 10, 10, 10, 15, 14, 29, 15, 18, 18]**
- **w = [94, 79, 55, −42, −16, 1, 0, 0, 1, 0]** に対し **H w = 37 g**
  (H w = [370,370,370,370,555,518,1073,555,666,666])。
- **g は primitive** (gcd=1)。
- **g ∉ im(H)**: **rank_F37(H)=6**, **rank_F37([H|g])=7**。
- 37g ∈ im(H), g∉im(H), SNF(H)=[1⁶,37] ⇒ **[g] が exact order37 で
  coker(H)_tors=Z/37 を生成**。
- **g は scheme 関係を満たす**: pairs351=29 = int135 15 + skew216 14;
  flags135=15 = int135; dsline432=18 = sixerline432。
- g,w は sympy smith_normal_decomp の U⁻¹e₆, V e₆ から取得 (exploratory); script は
  pure Python で Hw=37g, gcd, rank mod37, SNF, relations を検証。
- 検証: Hw=37g, gcd1, rank mod37 6→7, SNF [1⁶,37], relations — checks all True。

## 検証・数値

- **881 ゲート 0 失敗** (前回 878 + TORS37 3)、**558 テスト OK** (前回 555 + 3)。
- K3098 validation エラー 0。
- 新規 K: **K3098**。
- 新規 script: `discriminant37_torsion_generator.py`;
  出力: `output/discriminant37_torsion_generator.{json,log}`,
  `output/run_round24_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **g の幾何・表現論的意味**: なぜ g=[10,10,10,10,15,14,29,15,18,18] が
   admissible なのか; 37 の起源。
2. dual lattice 側の記述; 他の set family の discriminant。
3. fusion ring associativity, C12/C13 の理由, torsion (Z/2)² の W-加群解釈,
   K3088 独立検証, Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8,
   Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `discriminant37_torsion_generator.py`
- `output/discriminant37_torsion_generator.{json,log}`, `output/run_round24_checks.log`
- K: `research/knowledge/items/K3098-explicit-37-torsion-generator.md`
