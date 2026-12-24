# line-incidence の Gram 行列は I,J,A_Schläfli の多项式 (新ゴール round 57 / 丸 436–438, 2026-12-24)

round 57 は 10自然集合の line-incidence Gram 行列 `G_S=B_S B_S^T` を計算し、
すべて **I,J,A_Schläfli の多项式** で与えられることを確認した (K3145)。

## K3145: incidence Gram polynomials (incidence_gram_polynomials.py)

A=Schläfli graph (27 lines, meet=1) adjacency; spectrum 10¹,1²⁰,(−5)⁶。

| S | G_S = cI+dJ+eA | eigenvalues (mult) | rank |
|---|---|---|---:|
| lines27 | I | 1²⁷ | 27 |
| ds36 | **10I+6J+2A** | 192¹,12²⁰,0⁶ | 21 |
| tri45 | **5I+A** | 15¹,6²⁰,0⁶ | 21 |
| sixers72 | **11I+5J−5A** | 96¹,36⁶,6²⁰ | 27 |
| int135 | **10I+A** | 20¹,11²⁰,5⁶ | 27 |
| skew216 | **15I+J−A** | 32¹,14²⁰,20⁶ | 27 |
| pairs351 | **25I+J** | 52¹,25²⁶ | 27 |
| flags135 | 5I | 5²⁷ | 27 |
| sixerline432 | 16I | 16²⁷ | 27 |
| dsline432 | 16I | 16²⁷ | 27 |

- 全10集合で BBᵀ=cI+dJ+eA が全 entry 一致 (exact)。
- ds36/tri45 rank21 = 0 固有空間 dim6 = coker χ6(row3);
  spectrum 非零固有値数 = atlas rank。
- ds36/tri45/sixers72 の spectra は K3086 と一致; int135/skew216/pairs351 の
  line-incidence spectrum は新規。
- 検証: all 10 formulas, ranks, spectra — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3086/K3142/K3143 と整合)。

## 検証・数値

- **983 ゲート 0 失敗** (前回 980 + GRAMPOLY 3)、**660 テスト OK** (前回 657 + 3)。
- K3145 validation エラー 0。
- 新規 K: **K3145**。
- 新規 script: `incidence_gram_polynomials.py`;
  出力: `output/incidence_gram_polynomials.{json,log}`,
  `output/run_round57_checks.log`。
- 注: K3142–K3144 の一部は K3086/K3087 の既存 11 incidence maps と重なるため、
  重複・新規部分の注記を round 57 中に追加 (commit 丸436)。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. integral torsion の W(E6)-加群構造; B_S の W-equivariant 完全分解。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `incidence_gram_polynomials.py`
- `output/incidence_gram_polynomials.{json,log}`, `output/run_round57_checks.log`
- K: `research/knowledge/items/K3145-incidence-gram-polynomials-schlafli.md`
