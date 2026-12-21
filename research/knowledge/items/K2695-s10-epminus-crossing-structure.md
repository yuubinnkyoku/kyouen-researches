---
id: K2695
title: "定理 S10-EP−-CROSS (s=10 ep<0 交差構造) [PROVED]: prescan 検出の 14 交差 (interior 12 + boundary 2) について、(i) 12 interior 交差の t = cot φ はすべて無理数 (有理根定理・reduced 多項式の有理根はすべて t∈{0,±1} で窓外)、(ii) 各 pair の窓 (cot(π/20), cot(π/21)) 内の交差はちょうど 1 本 (Sturm 厳密根個数・squarefree 化・有理数体演算、(6.3137, 6.6346) で全 14 pair count=1・interior 12 本の唯一根の厳密 bracket は開窓内部)、(iii) 12 交差は 12 個の相異なる無理点 (pairwise gcd の共有因子はすべて窓外因子 t, t±1, (t−1)·m4 のみで窓内無理根の共有組なし)、(iv) 境界 2 交差はともにちょうど t0 = cot(π/20) で発生 (t0 = tan(81°) は tan(5x)=1 分子 (Im−Re)((1+it)^5) = (t−1)·m4, m4 = t⁴−4t³−14t²−4t+1 (係数比較 exact・有理根なし・Gauss 2 次分解探索で既約) の根、m4 | P(f8+g8+f2−g2), m4 | P(f12−g2) を exact 除算で確認、m4 の bracket 内根個数 1・両 poly の唯一根 bracket が m4 の bracket と一致、開窓内根 0 本)、prescan 観測の「境界組の次数 5 共通因子」は (t−1)·m4 と特定、(v) 窓端排除: Re((t+i)^10) の有理根 {±1} のみ (ep=0 有理 spot なし)、Im((t+i)^21) は有理根なし (cot(π/21) 無理数)、(vi) box_q0 交差 3 本の厳密 bracket t1(+f10+1) ∈ (6486054846776653, 6486054846776654)·10⁻¹⁵ < t2(+g4+f8) ∈ (6548211459234561, 6548211459234562)·10⁻¹⁵ < t3(+g6+f8) ∈ (6571333056963856, 6571333056963857)·10⁻¹⁵、(vii) 位相方向: h = form − box_q0 は窓左側有理点 6.3137 で正・右側有理点 6.6346 で負 (exact 符号評価) ⟹ 3 条件付き形式が box_q0 未満になるのは t > t_cross 側 [PROVED]。P_h(t) = (1+t²)^6·h ∈ Z[t] (deg≤12)、P_h(A/B)·B^12 === ゲーム整数差を s=10 ep<0 全 22 spot (B≤15) × 14 pair = 308/308 で exact 一致、reduced 係数は prescan 出版値と符号違いを除き 14/14 完全一致、float 照合 maxRel 6.2e-12、決定性 2 回 byte 一致。帰結: rank(box_q0) の 4 相位 (27/28/29/30, prescan [COMPUTED]) の境界がすべて無理数として全有理 spot で total な二分法になった (A/B vs t1,t2,t3 の比較で確定)。rank の値そのものと below-set 完全性は引き続き [COMPUTED] (certify は別課題)"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s10-special
- rational-spot
- irrationality
- rational-root-theorem
- sturm-count
- phase-transition
- window-degenerate-endpoint
relations:
- type: extends
  target: K2693
  note: tstar8 (s=8 ep<0 T1/T3-IRR) 枠組の s=10 版。P_h(t)=(1+t²)^{s/2}·h 整数多項式化・有理根定理・厳密二分を踏襲し、Sturm 厳密根個数認証 (窓内一意交差の全称化) と境界 minpoly (m4) による退化機構確定を新規に追加。s=8 では mono は certify 側の導関数認証で処理したが、s=10 では Sturm が pin 設計前の独立した一意性保証を与える
- type: related
  target: K2689
  note: 第五値法則の s=10 ep<0 観測 (rank ≥ 23) は prescan で 27..30 に精密化済み。本項はその位相構造 (3 box_q0 交差の無理数性・方向・bracket) を確定し、certify (rank exactly 全称化) への必須部品を供給
- type: related
  target: K2690
  note: FOURTH-univ (q0 rank ≥ 5, 全偶数 s≥8) の s=10 ep<0 sharp 化への道筋。交差 12 pin + 境界 strip (t0 = Q(√5) 拡張... m4 = 4 次既約) が pin 設計として確定した
artifacts:
- path: research/experiments/s10tstar-0610z-20261220/s10tstar.js
  role: verification-script
  note: BigInt 多項式・有理根定理・Sturm (有理数体演算・squarefree 化)・厳密二分・tan5x 恒等式・m4 既約性・exact 除算・pairwise gcd
- path: research/experiments/s10tstar-0610z-20261220/outputs/s10tstar.json
  role: verification-output
  note: allOK true・決定性 2 回 byte 一致 (timestamp 除く)
- path: research/experiments/s10tstar-0610z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s10tstar-0610z-20261220/MANIFEST-sha256.txt
  role: manifest
---

# 定理 S10-EP−-CROSS (s=10 ep<0 交差構造)

## 命題

s=10, ep<0 (Re(z^10) > 0 ⟺ φ ∈ (π/21, π/20)) の 26 点盤面
(model_points(6,A,B)、M = N^6 正規化、原子 f_{2r}/g_{2r} r=1..6 + 定数) の
below-box_q0 値順序に関して、prescan (s10epminus-prescan-0500z-20261220,
[COMPUTED]) が検出した 14 交差 (interior 12 + boundary 2) に対し:

1. **無理数性 [PROVED]**: 12 interior 交差の t = cot φ はすべて無理数。
   各交差の差 h は P_h(t) = (1+t²)^6·h ∈ Z[t] (deg ≤ 12) に整数化され、
   (1+t²) 分母芸術を除去した reduced 多項式の有理根は有理根定理
   (BigInt 全候補評価) ですべて t ∈ {0, ±1} (窓外)。
2. **窓内一意性 [PROVED]**: 各 pair の開窓 (cot(π/20), cot(π/21)) 内の
   交差はちょうど 1 本。Sturm 鎖 (有理数体演算・squarefree 化) で
   有理区間 (6.3137, 6.6346) ⊃ 窓 の根個数が全 14 pair で 1 であり、
   interior 12 本の唯一根の厳密 bracket (10^15 scale) は開窓内部。
3. **12 交差の相異性 [PROVED]**: pairwise gcd の共有因子はすべて
   窓外 (t, t±1, (t−1)·m4)。よって窓内無理根を共有する pair はなく、
   interior 12 交差は 12 個の相異なる無理点。certify の pin 12 + 境界 strip
   設計が多項式レベルで確定。
4. **境界退化の機構 [PROVED]**: 2 つの境界縮退
   (f8+g8 = −f2+g2 と −f2+f12 = −f2+g2、prescan の boundary 2 本) は
   ともにちょうど t0 = cot(π/20) で発生する。
   t0 = tan(81°)、tan(5·81°) = tan(45°) = 1 より t0 は
   (Im−Re)((1+it)^5) = (t−1)·m4、m4 = t⁴−4t³−14t²−4t+1 の根。
   m4 は有理根なし ± Gauss 2 次分解探索 (t²+at±1)(t²+bt±1) なしで既約
   ⟹ t0 は無理数 (deg 4)。m4 | P13, m4 | P14 (exact 除算)、m4 の
   bracket (6.3137, 6.3139) 内根個数 1、P13/P14 の唯一根 bracket が
   m4 の bracket と 10^-15 で一致。開窓内の根は 0 本。
   prescan 観測の「境界組の次数 5 共通因子」は (t−1)·m4 と特定。
5. **窓端排除 [PROVED]**: Re((t+i)^10) の有理根は {±1} のみ
   (φ = π/4, 3π/4、窓外) ⟺ ep=0 の有理 spot は存在しない。
   Im((t+i)^21) は有理根なし ⟹ cot(π/21) は無理数。窓の両端は
   どの有理 spot にも一致しない。
6. **box_q0 位相 [PROVED]**: box_q0 = g12+g2 (ep<0 閉形式) との
   3 交差 t1 (+f10+1) < t2 (+g4+f8) < t3 (+g6+f8) はすべて無理数で
   厳密 bracket 付き。h = form − box_q0 は窓左側有理点 6.3137 で正・
   右側有理点 6.6346 で負 (exact 符号評価) ⟹ 3 条件付き形式が
   box_q0 未満になるのは t > t_cross 側。

## 帰結と限界

- rank(box_q0) の 4 相位 (27/28/29/30) の境界 t1, t2, t3 がすべて
  無理数として、全有理 spot の rank は A/B と 3 つの bracket の比較で
  曖昧さなく決まる (二分法の totality)。
- **rank の値そのもの (27..30) と below-set の完全性 (29 形式で
  尽きること) は引き続き [COMPUTED]** (prescan の有限列挙に基づく)。
  全称化には gap cascade certify が必要 (別課題)。
- 実装は機械検証 (BigInt exact) だが、実装バグの可能性は通常の
  機械証明と同様に完全には排除されない。決定性 2 回 byte 一致・
  published 係数突合・308 spot exact 突合・float 独立経路で多重確認。

## 根拠

- `research/experiments/s10tstar-0610z-20261220/` (s10tstar.js +
  outputs/s10tstar.json + README + MANIFEST)。
- 入力交差リスト: `research/experiments/s10epminus-prescan-0500z-20261220/`
  (prescan-b40.json の crossings/crossingPolys)。
