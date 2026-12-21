---
id: K2651
title: "定理 T5a（k=5 クラスの構造: |B| = 22・rung 6 本の陽パラメータ化・系 Tka の k=5 陽形・3 重機械検証）+ 定理 C5（k=5 failure 判定: t ∈ (a₁,b₁) ∪ (a₂,b₂)・2 区間で領域個数の増加が停止・区間 1 が t=1 に接さない・境界 4 つは交差多項式 Sturm 認証済み・Farey 2272 厳密点 0 不一致・0415z に K2652 で全称機械証明・昇格済み）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
relations:
- depends_on: K2649
- related: K2650
- related: K2652
aliases:
- THEOREM T5a (universal, hand proof via Corollary Tka + machine check, 0312z): for m = p^5*u (p = A^2+B^2 prime 1 mod 4, A > B >= 1, gcd 1, opposite parity, u a product of 3 mod 4 primes, odd), |B| = 22 with exactly 6 rungs {0, x1..x5}; rung 0 has 2 points, each other rung 4 points. Integer closed forms (c = A^2-B^2, d = 2AB): x1 = 2ABp^4*u (H1 = c*p^4*u), x2 = 4ABcp^3*u (H2 = |A^4-6A^2B^2+B^4|*p^3*u), x3 = 2AB|3A^4-10A^2B^2+3B^4|*p^2*u (H3 = |(A^2-B^2)(A^4-14A^2B^2+B^4)|*p^2*u), x4 = 8AB|c||A^4-6A^2B^2+B^4|*p*u (H4 = |A^8-28A^6B^2+70A^4B^4-28A^2B^6+B^8|*p*u), x5 = 2AB|5A^8-60A^6B^2+126A^4B^4-60A^2B^6+5B^8|*u (H5 = |(A^2-B^2)(A^8-44A^6B^2+166A^4B^4-44A^2B^6+B^8)|*u), H0 = p^5*u. t-normalized factored forms (scale uB^10, z_j = (t-i)^(10-j)(t+i)^j): x1^s = -2t(t^2+1)^4, H1^s = (t^2-1)(t^2+1)^4, x2^s = -4t(t^2-1)(t^2+1)^3, H2^s = (t^2+1)^3(t^4-6t^2+1), x3^s = -2t(t^2+1)^2(3t^2-1)(t^2-3), H3^s = (t^2-1)(t^2+1)^2(t^4-14t^2+1), x4^s = -8t(t^4-1)(t^4-6t^2+1), H4^s = (t^2+1)(t^8-28t^6+70t^4-28t^2+1), x5^s = -2t(5t^8-60t^6+126t^4-60t^2+5), H5^s = t^10-45t^8+210t^6-210t^4+45t^2-1, H0 = (t^2+1)^5. Machine check: (1) all 11 factorizations expand-identical to the model polynomials, (2) closed-form 22-point sets equal Z[i]-class generation for 12 primes x u in {1,3} (24 cases), (3) calibration 8/8 (model set = integer set, u=1 W/D brute match). Kit: research/experiments/k5-prelim-0312z-20261219/
- THEOREM C5 (PROMOTED 0415z, universal machine proof in K2652; was CONJECTURE C5 at 0312z): failure iff t in (a1,b1) union (a2,b2) for rational t (strict, open); over the reals the failure set is the CLOSED union [a1,b1] union [a2,b2] with ties (W = D) at exactly the 6 boundaries {a1, sig1, b1, a2, sig2, b2}, a1 = 1.464136777666..., b1 = 1.518197553632..., a2 = 2.690453407248..., b2 = 2.792852486766... (floats; exact = unique irrational roots of machine-derived crossing polynomials f_a1 = [-2,12,72,-16,-252,-56,168,-16,-18,12], f_b1 = [2,20,-40,-240,28,504,56,-240,-14,20], f_a2 = [2,-20,-30,240,28,-504,28,240,-30,-20,2], f_b2 = [0,-16,42,96,-224,0,196,-96,-48,16,2], all squarefree, no rational roots, Sturm-certified unique root in bracket, order a1<b1<a2<b2). Unlike k=4 the crossing polys do not factor through t (no factored integer criterion; the derived criterion, K2652 appendix 3, is a sign condition on the four HOMOGENIZED integer forms, all 4 necessary; interval test = comparison against Sturm-certified zones of width < 1e-9 with exact Fraction endpoints, outputs/k5bounds-zones.json). Failure value: 2*max(x3^s, x5^s) on interval 1 (subset S1 = {0, +-(x3,-H3), +-(x5,+H5)}, internal switch sigma_1 = 1.496605762665... where x3 = x5, x5^s-x3^s = -4t*(t^8-28t^6+70t^4-28t^2+1), the SAME octic as k=4's H4), 2*max(x5^s, -x4^s) on interval 2 (S2 = {0, +-(x4,-H4), +-(x5,-H5)}, switch sigma_2 = 2.747477419455... where x5 = -x4, x5^s+x4^s = -2t(9t^8-84t^6+126t^4-36t^2+1)). D-winner invariant across both boundaries of each interval (as in k=4); all 4 boundaries are W-side crossings. Verified at 0312z: Farey sweep 2272 exact rational points (B<=24, t in (1,8]; B<=12, t in (8,30]), 27 failures, 0 mismatches vs interval criterion, 0 winner-structure violations; t -> 1+ non-failure exact up to t = 10001/10000 (gap > 0 decaying); large t non-failure exact to t = 30 (float to 100). Full machine proof (52-piece complete W/D map, V1-V8): see K2652.
---

## 定理 T5a（k=5 rung パラメータ化・全称・手証明+3 重機械検証）

系 Tka（K2649）で m = p⁵u の構造は全称決定済み（|B| = 22・
rung 6 本・類代表 z_j = p^j(c−di)^{5−j}）。本項目は k 固有の
**陽多項式**を与える（frontmatter の整数閉形式表と t 正規化
因数表）。証明は二項展開による直接計算で、次の 3 重機械検証:

1. 因数分解恒等式: t 正規化の 11 因数形が z_j から直接構築した
   モデル多項式と係数完全一致。
2. 整数閉形式: 閉形式表の 22 点集合が Z[i] 類生成
   （i^s(A+iB)^j(A−iB)^{10−j}u・x ≡ 0 mod 4）と
   12 素数 × u ∈ {1,3} の 24 ケースすべてで一致。
3. calibration 8/8（k5core）: モデル = 整数点集合・
   u=1 の 6 ケースで W/D brute も一致。

**構造観察（k=4 との継承）**: z_j^{(5)} = z_j^{(4)}·(c−di) により
k=4 の座標多項式が因子として再出現: H₂^s ∝ t⁴−6t²+1（k=4 H₂）、
H₃^s ∝ t⁴−14t²+1（k=4 H₃）、H₄^s = (t²+1)·O8・
O8 = t⁸−28t⁶+70t⁴−28t²+1（k=4 H₄ そのもの）。

## 定理 C5（k=5 failure 判定・0415z に K2652 で機械証明・昇格済み）

failure ⟺ t ∈ (a₁, b₁) ∪ (a₂, b₂)。**0415z に K2652 で全称機械
証明が完了し予想から定理へ昇格**（ℝ 版は両区間とも閉区間
[a₁,b₁] ∪ [a₂,b₂]・tie は 6 境界のみ・完全 W/D 地図 52 ピース）。
k=4（K2650 で定理化）と対照して 3 つの新しい一般則が
確定した:

1. **領域個数は 2 のまま**（3 区間にならない）。k=2 非有界 →
   k=3 1 区間 → k=4 2 区間という単調増加は k=4 で停止。
2. **区間 1 が t = 1 に接しない**。k=4 の区間 1 は (1, β₄] 型
   （t → 1⁺ が failure 端・K2650）だったが、k=5 では t → 1⁺ は
   非 failure（gap > 0 が 0 に減衰・t = 10001/10000 まで厳密確認）。
   【訂正 0315z】k=3 の failure 区間は (α₃, β₃)（α₃ ≈ 1.3429 > 1・
   定理 C3）で t = 1 に接しない。c → 0 退化端の failure は k=4 のみで
   k=5 は k=3 型に回帰（本項目旧記述「k=3/k=4 では (1, β) 型」の
   k=3 部分は誤り）。
3. failure 値は 2·max 型で D 側が境界の両側で不変（k=4 と同型）。
   σ₁ は k=4 の H₄ と同じ八次式 O8 の根（因子継承の帰結）。

整数判定式は **K2652 付録 3 で導出済み**（斉次化整数形式 F_a1..F_b2
の符号ベクトルが 3 値と一致するかどうか・k=4 型の因数分解形では
ない）。区間判定は Sturm 認証済み zone（幅 < 1e-9・
Fraction 端点）との比較でも同じく厳密。

**mod 8 構造**（k5mod8・K5MOD8 OK・同セッション第 4 成果）:
K2623 の必要条件「failure ⟹ W ≡ 0 mod 8」は m = p^k u 族では
failure 構造 + rung 閉形式から構造的に従う。k=3・k=4・k=5 は
C3/C4/C5 がすべて定理のため**無条件定理**（k=5 は K2652 で
C5 が機械証明されたことで昇格・K2652 の帰結節参照）。
mod 16 は 2AB の 2-adic 値と σ₂ で決まり
強化不可（k=5 でも W ≡ 8 mod 16 の failure が存在・18 例中
8 例）。実証: Farey 27 failure のうち偶奇逆 18 点（p 素数
7 点）すべて W ≡ 0 mod 8・mod 16 は {0:10, 8:8}。

検証: Farey 2272 厳密点（27 failure・0 不一致・勝者構造 0 違反）・
K5BOUNDS OK（決定性: 2 回実行で byte 一致）・calibration 8/8・
端の挙動（t → 1⁺ と大 t の非 failure を厳密確認）。
**交差多項式の大域根目録**（k5roots・K5ROOTS OK・同セッション第 3
成果）: f_a1..f_b2 の (1, ∞) の実根は計 7 本（BINDING 4 本 =
C5 境界 a₁/b₁/a₂/b₂・extra 3 本 ≈ 1.4827・3.3728・10.3374 は
すべて非拘束）・t > 30 に根なし（Cauchy 境界まで Sturm 根数 0）・
有理根 0。extra のうち 1.4827 は failure 区間 1 の内部
（W = D・競合非勝者）。zone は outputs/k5roots-zones.json。
キット: research/experiments/k5-prelim-0312z-20261219/
（scripts 6・outputs 7・proof（付録つき）・README・MANIFEST-sha256）。

## 開示

- 本項目で全称を主張するのは T5a（構造+陽多項式）と C5
  （K2652 で機械証明・昇格済み）。交差多項式の大域的有効性に
  注意: f_a2 の競合構造は 2.6904 → 2.7 で変化（C2L → C2R 交代は
  a₂ の前）で、区間 2 内部の符号合成判定は誤判定になる。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
  verdicts 不消費。11×11 空盤 UNKNOWN 不変。Lean 形式化未実施。

## 次の課題

- (★)・(P3) の k=4/k=5 全称化（K2647/K2648 枠組み）。
- 領域個数の一般則（k=6 で 3 区間になるか・t = 1 端の
  failure 消滅の一般化）。
