# s=10 ep<0 crossing structure T-IRR (fast lane s11, 0610z, 2026-12-20)

s=10, ep<0 (Re(z^10) > 0, φ ∈ (π/21, π/20)) の q0 rank prescan
(s10epminus-prescan-0500z-20261220) が検出した 14 交差 (interior 12 + boundary 2)
の整数多項式構造を、K2693 addendum (tstar8.js, s=8 ep<0) と同じ枠組で厳密確定した。
t = cot φ = A/B、P_h(t) = (1+t²)^6·h ∈ Z[t] (deg ≤ 12)、
P_h(A/B)·B^12 === ゲーム整数差 (exact)。

## 主な結果

1. **published 係数一致 14/14**: 再構成した reduced 多項式 (全 (1+t²) 分母芸術除去後)
   は prescan 出版済み crossingPolys と符号違いを除き完全一致。
2. **exact spot 一致 308/308**: s=10 ep<0 spot 全 22 個 (B≤15) × 14 交差で
   P_h(A/B)·B^12 === ゲーム整数差、不一致 0。float 照合 maxRel 6.2e-12
   (201 点 grid、交差近傍のスケールフロア 1e-4 つき)。
3. **有理根定理**: 各 reduced 多項式の有理根はすべて列挙され、すべて
   t ∈ {0, ±1} (窓外)。**よって 12 interior 交差の t はすべて無理数 [PROVED]**。
   box_q0 交差 3 本 (+f10+1, +g4+f8, +g6+f8) を含むため、全有理 spot で
   条件付き形式の box_q0 比較は曖昧さがない。
4. **Sturm 厳密根個数 [PROVED]**: 有理数体演算・squarefree 化した Sturm 鎖で
   (c,b) = (6.3137, 6.6346) ⊃ 窓 の根個数を厳密に数え、**全 14 交差で
   ちょうど 1 本**。interior 12 本はその唯一の根の厳密 bracket が開窓
   (cot(π/20), cot(π/21)) の内部にある ⟹ **各 pair の窓内交差はちょうど 1 本**
   (prescan の mono/unique-crossing 観測を昇格)。
5. **12 交差はすべて別点 [PROVED]**: pairwise gcd 表 (91 ペア中 29 ペアが
   次数 ≥1 の共有因子を持つが、そのすべては t, t±1, (t−1)·m4 の窓外因子)。
   窓内に無理根を共有する組は存在しない ⟹ interior 12 交差は 12 個の
   相異なる無理点。certify の「pin 12 + 境界 strip」設計が確定。
6. **境界退化の機構 [PROVED]**: t0 = cot(π/20) = tan(81°) は
   tan(5x)=1 の分子 (Im−Re)((1+it)^5) = (t−1)·m4, m4 = t⁴−4t³−14t²−4t+1
   (係数比較 exact・m4 は有理根なし + Gauss 2 次分解探索で既約) の根。
   **m4 | P13 (f8+g8+f2−g2), m4 | P14 (f12−g2)** (exact 除算) ⟹
   2 つの境界縮退はともにちょうど t0 で発生 (m4 の bracket 内根個数 1・
   P13/P14 の唯一の (c,b) 根の bracket が m4 のそれと一致)。
   prescan が観測した「次数 5 の共通因子」は **(t−1)·m4 と特定**
   (P13red = −2(1+t)(1+3t−3t²−... )·(t−1)·m4・残因子の有理根は −1、
   P14red = (t−1)·m4·(14t−70t³+42t⁵−2t⁷)・残因子の有理根は 0、すべて窓外)。
   開窓内の根は 0 本。
7. **窓端の spot 排除 [PROVED]**: Re((t+i)^10) の有理根は {±1} のみ
   (φ=π/4 系・窓外) ⟹ ep=0 の有理 spot は存在しない。
   Im((t+i)^21) は有理根なし ⟹ cot(π/21) も無理数。窓の両端はどの
   有理 spot にも一致しない。
8. **厳密二分**: 12 interior 交差の 10^15 scale 有理 bracket を確定。
   特に box_q0 交差 3 本:
   - t1 (+f10+1) ∈ (6486054846776653, 6486054846776654)·10⁻¹⁵
   - t2 (+g4+f8) ∈ (6548211459234561, 6548211459234562)·10⁻¹⁵
   - t3 (+g6+f8) ∈ (6571333056963856, 6571333056963857)·10⁻¹⁵
   t1 < t2 < t3。
9. **位相の方向 [PROVED]**: 各 box_q0 交差の h = form − box_q0 は
   窓の左側有理点 (6.3137) で正・右側有理点 (6.6346) で負 (exact 符号評価)。
   Sturm 一意性と合わせて、3 条件付き形式が box_q0 未満になるのは
   t > t_cross 側であることが証明済み (prescan の入れ子観測と整合)。
   rank 4 相位 (27/28/29/30) の境界がすべて無理数として全有理 spot で
   total な二分法になった。**rank の値そのもの (27..30) は引き続き
   [COMPUTED]** (prescan below-set 完全性・certify は別課題)。

## 再現

```bash
node s10tstar.js   # ~2 s、標準出力が outputs/s10tstar.json と同一 (timestamp 除き決定性確認済み)
```

## ファイル

- `s10tstar.js` — 検証スクリプト (BigInt 多項式・有理根定理・Sturm・厳密二分・
  tan5x 恒等式・m4 既約性・exact 除算)。
- `outputs/s10tstar.json` — 実行結果 (allOK: true、決定性 2 回 byte 一致)。
- `MANIFEST-sha256.txt` — sha256。

## K item

- K2695 (proposition / proved: 交差無理数性・窓内一意性・境界機構・窓端排除。
  rank 値は computed のまま)
