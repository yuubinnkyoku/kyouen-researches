# s=10 ep+ crossing structure T-IRR (fast lane s11, 0610z, 2026-12-20)

s=10, ep>0 (Re(z^10) < 0, φ ∈ (π/20, π/19)) の q0 rank prescan
(s10epplus-prescan-0610z-20261220) が検出した 23 交差 (interior 15 +
boundary 8) の整数多項式構造を、K2695 (s10tstar.js, s=10 ep<0) と同じ枠組で
厳密確定した。t = cot φ = A/B、P_h(t) = (1+t²)^6·h ∈ Z[t] (deg ≤ 12)、
B^12·P_h(A/B) === ゲーム整数差 (exact・固定スケール)。

## 主な結果

1. **published 係数一致 23/23**: 再構成した reduced 多項式 (全 (1+t²)
   分母芸術除去後) は prescan 出版済み crossingPolys と符号違いを除き
   完全一致 (prescan の dkey は first-nonzero 正規化、こちらは h = A − B)。
2. **exact spot 一致 3565/3565**: s=10 ep+ spot 全 155 個 (B≤40) × 23 交差で
   B^12·P_h(A/B) === ゲーム整数差、不一致 0 (固定スケール PevalRat)。
   float 照合 maxRel 6.2e-12 (201 点 grid)。
3. **有理根定理**: 各 reduced 多項式の有理根はすべて BigInt 全候補評価で
   列挙され、 bracket (5.9926, 6.3139) 内は 0 個。
   **よって 15 interior 交差の t はすべて無理数 [PROVED]**。
4. **Sturm 厳密根個数 [PROVED]** (有理数体演算・squarefree 化)。
   bracket を 3 つの有理区間に分割:
   L = (5.9926, 5.9927) (窓左外)・W = (5.9927, 6.3137) (開窓の有理囲い)・
   R = (6.3137, 6.3139) (t0 を含む窓右外)。
   - interior 15 pair: (0, 1, 0) ただし **p09 (-f2+g8 vs box_q0) は
     (0, 1, 1)** — p09 は interior 交差に加えて t0 でも縮退する
     (m4 | P09、追加の厳密事実。t0 は開窓外なので窓内構造に影響しない)。
   - boundary 8 pair: (0, 0, 1)。
   interior 15 本の唯一の W 内根の厳密 bracket (10^15 scale) はすべて
   開窓内部 ⟹ **各 interior pair の窓内交差はちょうど 1 本** (prescan の
   観測を昇格)。boundary 8 pair の開窓内根は 0 本。
5. **15 交差はすべて別点 [PROVED]**: pairwise gcd 253 組中 152 組が次数 ≥1
   の共有因子を持つが、**すべての非自明 gcd の W 内根個数は Sturm で 0**
   (共有因子は t, t±1, (t−1)·m4, t·(t−1)·m4, その他窓外 minpoly 系)。
   窓内に根を共有する組は存在しない ⟹ interior 15 交差は 15 個の相異なる
   無理点。
6. **境界退化の機構 [PROVED]**: 8 つの境界縮退はすべてちょうど
   t0 = cot(π/20) = tan(81°) で発生。t0 は (Im−Re)((1+it)^5) = (t−1)·m4、
   m4 = t⁴−4t³−14t²−4t+1 (係数比較 exact・有理根なし + Gauss 2 次分解
   探索で既約) の根で無理数 (deg 4)。**m4 | P を 8/8 boundary pair で
   exact 除算で確認**、m4 の R 内根個数 1、各 boundary poly の唯一根
   bracket は m4 の bracket と一致 (10^-15)。p16 (+f6+g6 vs +g4+f6) の
   reduced は ±2·(t−1)·m4 そのもの。さらに **m4 | Q10 := Re((t+i)^10)**
   (exact) ⟹ t0 はちょうど ep=0 点 (Re(z^10) = 0) であることも多項式
   レベルで確定。
7. **窓端の spot 排除 [PROVED]**: Re((t+i)^10) の有理根は {±1} のみ
   (窓外) ⟹ ep=0 の有理 spot は存在しない。Im((t+i)^19) は有理根なし
   ⟹ cot(π/19) (窓左端・19φ=π 縮退点) も無理数。窓の両端はどの有理
   spot にも一致しない。
8. **box_q0 位相の方向 [PROVED]**: box_q0 = +f12+g12 (K2685 QG)。
   interior box_q0 交差は p09 (-f2+g8) の 1 本のみ (t_cross ∈
   (6212146214305, 6212146214306)·10⁻¹⁵)。h = form − box_q0 は W 左端
   有理点 5.9927 で正 (+1)・右端有理点 6.3137 で負 (−1) (exact 符号評価)
   ⟹ **-f2+g8 が box_q0 未満になるのは t > t_cross 側**。prescan の
   155 spot 観測 (rank-24 = t > t_cross 側 50/50、rank-23 = t < t_cross 側
   105/105、違反 0) と完全整合。境界側 box_q0 交差 p18 (+g2+g12) は
   開窓内で一貫して box_q0 未満 (両端点で −1)、縮退は t0 のみ。
   **rank の 2 相位 (23/24) の境界が無理数として全有理 spot で total な
   二分法になった** (below-set 完全性は引き続き prescan [COMPUTED])。

## 再現

```bash
node s10tstarp.js   # ~0.3 s、標準出力が outputs/s10tstarp.json と同一 (timestamp 除き決定性確認済み)
```

## ファイル

- `s10tstarp.js` — 検証スクリプト (BigInt 多項式・固定スケール PevalRat・
  有理根定理・Sturm (L/W/R 3 区間厳密根個数)・厳密二分・tan5x 恒等式・
  m4 既約性・exact 除算・pairwise gcd + gcd の W 内 Sturm 根個数)。
- `outputs/s10tstarp.json` — 実行結果 (allOK: true、決定性 2 回 byte 一致)。
- `MANIFEST-sha256.txt` — sha256。

## K item

- K2696 (proposition / proved: 交差無理数性・窓内一意性・相異性・境界機構・
  窓端排除・位相方向。rank 値 23/24 は computed のまま)。
