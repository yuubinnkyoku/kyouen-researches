---
id: K2696
title: "定理 S10-EP+-CROSS (s=10 ep+ 交差構造) [PROVED]: prescan 検出の 23 交差 (interior 15 + boundary 8) について、(i) 15 interior 交差の t = cot φ はすべて無理数 (有理根定理・reduced 多項式の有理根は bracket (5.9926, 6.3139) 内 0 個)、(ii) 各 interior pair の開窓 (cot(π/19), cot(π/20)) 内の交差はちょうど 1 本 (Sturm 厳密根個数・有理数体演算・squarefree 化、3 区間 dissect L=(5.9926,5.9927)/W=(5.9927,6.3137)/R=(6.3137,6.3139) で interior 15 pair は (0,1,0)、唯一根の厳密 bracket は W 内部)、(iii) 15 交差は 15 個の相異なる無理点 (pairwise gcd 253 組中 152 組の非自明共有因子はすべて W 内 Sturm 根個数 0・窓外因子 t, t±1, (t−1)·m4, t·(t−1)·m4 等)、(iv) 8 つの境界縮退はすべてちょうど t0 = cot(π/20) で発生 (t0 = tan(81°) は tan(5x)=1 分子 (Im−Re)((1+it)^5) = (t−1)·m4, m4 = t⁴−4t³−14t²−4t+1 (係数比較 exact・有理根なし・Gauss 2 次分解探索で既約) の根、m4 | P を 8/8 boundary pair で exact 除算、m4 の R 内根個数 1・各 boundary poly の唯一根 bracket が m4 の bracket (6313751514675043, 6313751514675044)·10⁻¹⁵ と一致、開窓内根 0 本、p16 (+f6+g6 vs +g4+f6) の reduced は ±2·(t−1)·m4 そのもの)、さらに m4 | Q10 := Re((t+i)^10) (exact) ⟹ t0 がちょうど ep=0 点であることも確定、追加の厳密事実として interior box_q0 交差 p09 (-f2+g8 vs +f12+g12) も m4 | P09 で t0 で縮退 (3 区間 (0,1,1)・t0 は開窓外なので窓内一意性に影響なし)、(v) 窓端排除: Re((t+i)^10) の有理根 {±1} のみ (ep=0 有理 spot なし)、Im((t+i)^19) は有理根なし (cot(π/19) = 窓左端・19φ=π 縮退点は無理数)、(vi) box_q0 = +f12+g12 (K2685 QG: ep>0 は 2Im(z^{s+2})) の interior 交差は p09 の 1 本のみ (厳密 bracket (6212146214304908, 6212146214304909)·10⁻¹⁵)、位相方向: h = form − box_q0 は W 左端有理点 5.9927 で正 (+1)・右端有理点 6.3137 で負 (−1) (exact 符号評価) ⟹ -f2+g8 が box_q0 未満になるのは t > t_cross 側 [PROVED]、境界側 box_q0 交差 p18 (+g2+g12) は開窓内で一貫して box_q0 未満 (両端点 −1)・縮退は t0 のみ。P_h(t) = (1+t²)^6·h ∈ Z[t] (deg≤12)、B^12·P_h(A/B) === ゲーム整数差 (固定スケール) を s=10 ep+ 全 155 spot (B≤40) × 23 pair = 3565/3565 で exact 一致、reduced 係数は prescan 出版値と符号違いを除き 23/23 完全一致、float 照合 maxRel 6.2e-12、決定性 2 回 byte 一致。帰結: rank(box_q0) の 2 相位 (23/24, prescan [COMPUTED]) の境界 t_cross が無理数として全有理 spot で total な二分法になった (prescan 155 spot で rank-24 = t > t_cross 側 50/50・rank-23 = t < t_cross 側 105/105・違反 0)。rank の値そのものと below-set 完全性は引き続き [COMPUTED] (certify は別課題)"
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
  target: K2695
  note: ep− 姉妹項 (S10-EP−-CROSS) の ep+ 対称分岐。同一枠組 (P_h 整数多項式化・有理根定理・Sturm・厳密二分・境界 minpoly m4) を踏襲し、新規に (a) bracket の 3 区間 L/W/R dissect (開窓の有理囲い W と t0 を含む R を分離し、窓内一意性と t0 縮退を同時に厳密化)、(b) m4 | Q10 による「t0 = ちょうど ep=0 点」の確定、(c) interior pair (p09) の t0 追加縮退の発見 (m4div 駆動の期待根個数へ一般化)、(d) PevalRat 固定スケール化 (deg P < 12 の先頭項キャンセルで旧スケール比較が不整合になる潜在バグの修正、ep− 出版 kit では deg 12 揃いで無害だった) を追加
- type: related
  target: K2685
  note: 定理 QG (s≥6, ep>0: box_q0 = 2·Im(z^{s+2})) により ep+ の box_q0 = +f12+g12 を pin。prescan は全 155 spot で q0count>0 を確認済み
- type: related
  target: K2694
  note: s=8 ep+ 側 (R12-UNIV) の s=10 対応への道筋。本項で ep+ 側も rank 2 相位 (23/24) の境界が無理数・方向・bracket とも確定し、certify (rank exactly 全称化) への pin 1 本 + 境界 strip (t0, m4) 設計が確定
artifacts:
- path: research/experiments/s10epplus-tstar-0610z-20261220/s10tstarp.js
  role: verification-script
  note: BigInt 多項式・固定スケール PevalRat・有理根定理・Sturm (L/W/R 3 区間厳密根個数)・厳密二分・tan5x 恒等式・m4 既約性・exact 除算 (m4 | P 8/8 + m4 | Q10 + p16 = ±2(t−1)m4)・pairwise gcd + gcd の W 内 Sturm 根個数
- path: research/experiments/s10epplus-tstar-0610z-20261220/outputs/s10tstarp.json
  role: verification-output
  note: allOK true・決定性 2 回 byte 一致 (timestamp 除く)
- path: research/experiments/s10epplus-tstar-0610z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s10epplus-tstar-0610z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/experiments/s10epplus-prescan-0610z-20261220/prescan10p.js
  role: experiment-script
  note: s=10 ep+ prescan (155 spot B≤40・C(26,5)=65,780 全列挙・below 値 2-原子形式同定・交差 23 本検出・B=20/40 交差集合一致)
- path: research/experiments/s10epplus-prescan-0610z-20261220/outputs/s10epplus-prescan-b40.json
  role: experiment-output
  note: rank ∈ {23,24}・distinctTotal 67 不変・unidentified 0・always 22 + conditional 1 (-f2+g8, rank-24 の 50 spot のみ)・交差 23 本 (interior 15 + boundary 8 at t0)
---

# 定理 S10-EP+-CROSS (s=10 ep+ 交差構造)

## 命題

s=10, ep>0 (Re(z^10) < 0 ⟺ φ ∈ (π/20, π/19)) の 26 点盤面
(model_points(6,A,B)、M = N^6 正規化、原子 f_{2r}/g_{2r} r=1..6 + 定数) の
below-box_q0 値順序に関して、prescan (s10epplus-prescan-0610z-20261220,
[COMPUTED]) が検出した 23 交差 (interior 15 + boundary 8) に対し:

1. **無理数性 [PROVED]**: 15 interior 交差の t = cot φ はすべて無理数。
   各交差の差 h は P_h(t) = (1+t²)^6·h ∈ Z[t] (deg ≤ 12) に整数化され、
   (1+t²) 分母芸術を除去した reduced 多項式の有理根は有理根定理
   (BigInt 全候補評価) で列挙され、bracket (5.9926, 6.3139) 内は 0 個。
2. **窓内一意性 [PROVED]**: 各 interior pair の開窓
   (cot(π/19), cot(π/20)) 内の交差はちょうど 1 本。Sturm 鎖 (有理数体
   演算・squarefree 化) で 3 区間 L = (5.9926, 5.9927)・W = (5.9927,
   6.3137) (開窓の有理囲い)・R = (6.3137, 6.3139) (t0 を含む) の根個数を
   厳密に計測し、interior 15 pair は (0, 1, 0) (p09 のみ (0, 1, 1))、
   boundary 8 pair は (0, 0, 1)。interior 15 本の唯一の W 内根の厳密
   bracket (10^15 scale) はすべて開窓内部。boundary pair の開窓内根は
   0 本。
3. **15 交差の相異性 [PROVED]**: pairwise gcd 253 組中 152 組が次数 ≥1
   の共有因子を持つが、そのすべてについて共有因子の W 内 Sturm 根個数
   は 0 (因子は t, t±1, (t−1)·m4, t·(t−1)·m4, その他窓外 minpoly 系)。
   よって窓内無理根を共有する pair はなく、interior 15 交差は 15 個の
   相異なる無理点。certify の pin 15 + 境界 strip 設計が多項式レベルで確定。
4. **境界退化の機構 [PROVED]**: 8 つの境界縮退はすべてちょうど
   t0 = cot(π/20) = tan(81°) で発生する。t0 は
   (Im−Re)((1+it)^5) = (t−1)·m4、m4 = t⁴−4t³−14t²−4t+1 の根で、
   m4 は有理根なし ± Gauss 2 次分解探索なしで既約 ⟹ t0 は無理数
   (deg 4)。m4 | P を 8/8 boundary pair で exact 除算で確認、m4 の
   R 内根個数 1、各 boundary poly の唯一根 bracket が m4 の bracket
   (6313751514675043, 6313751514675044)·10⁻¹⁵ と一致。p16
   (+f6+g6 vs +g4+f6) の reduced は ±2·(t−1)·m4 そのもの。
   さらに m4 | Q10 := Re((t+i)^10) (exact 除算) ⟹ **t0 はちょうど
   ep=0 点 (Re(z^10) = 0) であることも確定** (ep+ 窓の右端 = ep=0)。
   追加の厳密事実: interior box_q0 交差 p09 (-f2+g8 vs +f12+g12) も
   m4 | P09 で t0 で縮退する (3 区間 (0,1,1))。t0 は開窓外なので
   p09 の窓内一意性・位相に影響しない。
5. **窓端排除 [PROVED]**: Re((t+i)^10) の有理根は {±1} のみ (窓外)
   ⟺ ep=0 の有理 spot は存在しない。Im((t+i)^19) は有理根なし
   ⟹ cot(π/19) (窓左端・19φ=π 縮退点) は無理数。窓の両端はどの有理
   spot にも一致しない。
6. **box_q0 位相 [PROVED]**: box_q0 = +f12+g12 (ep+ 閉形式、K2685 QG)
   との interior 交差は p09 (-f2+g8) の 1 本のみで、厳密 bracket
   (6212146214304908, 6212146214304909)·10⁻¹⁵ を持つ。h = form − box_q0
   は W 左端有理点 5.9927 で正 (+1)・右端有理点 6.3137 で負 (−1)
   (exact 符号評価) ⟹ -f2+g8 が box_q0 未満になるのは t > t_cross 側。
   境界側 box_q0 交差 p18 (+g2+g12) は開窓内で一貫して box_q0 未満
   (両端点 −1)・縮退は t0 のみ。

## 帰結と限界

- rank(box_q0) の 2 相位 (23/24) の境界 t_cross が無理数として、
  全有理 spot の rank は A/B と p09 の bracket の比較で曖昧さなく
  決まる (二分法の totality)。prescan の 155 spot で rank-24 =
  t > t_cross 側 50/50・rank-23 = t < t_cross 側 105/105・違反 0
  (観測との完全整合)。
- **rank の値そのもの (23/24) と below-set の完全性 (22 always 形式 +
  条件付き -f2+g8 で尽きること) は引き続き [COMPUTED]** (prescan の
  有限列挙に基づく)。全称化には certify が必要 (別課題)。
- 実装は機械検証 (BigInt exact) だが、実装バグの可能性は通常の
  機械証明と同様に完全には排除されない。決定性 2 回 byte 一致・
  published 係数突合・3565 spot exact 突合・float 独立経路で多重確認。

## 根拠

- `research/experiments/s10epplus-tstar-0610z-20261220/` (s10tstarp.js +
  outputs/s10tstarp.json + README + MANIFEST)。
- 入力交差リスト: `research/experiments/s10epplus-prescan-0610z-20261220/`
  (outputs/s10epplus-prescan-b40.json の crossings/crossingPolys)。
