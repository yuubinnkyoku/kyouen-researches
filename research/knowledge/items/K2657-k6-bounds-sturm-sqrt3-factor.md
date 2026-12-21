---
id: K2657
title: "C6 境界の Sturm 厳密認証（4 交差多項式 f_a1..f_b2 の唯一根・符号検査・有理根なし・a₁=1.627219173218, b₁=1.861197180951, a₂=3.336379700634, b₂=3.497703052470）+ σ₆ = x₅+x₆ の (a₂,b₂) 内唯一根認証（無理・cot(π/11) 同定の確定）+ T6a 因数分解系譜（既約コアは k=4/k=5 由来 + 新コア N8 のみ・O8 = q₊q₊(−t) 反射分解）+ 拡大 Farey 電池 2,313 点（failure 部分集合 S1/S2 同定・0 不一致・mod 8）+ 系 Tka k=6 構造検査 80 素数 160 ケース + √3 縮退の独立検証（K2655 追補 COLLAPSE と一致）+ 交差多項式の完全根目録と非拘束性検査（k6roots・11 根 = 4 binding + 7 extra・全 extra 非拘束・binding-outside W-winner 認証）+ σ₆ = cot(π/11) の厳密同定と rung 対 (3,6)/(5,6) 交換点完全センサス（k6cot・追補 2・K2656 TIE 予測の閉包）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- eps1
- k6-failure
relations:
- type: depends_on
  target: K2655
  note: 予想 C6 の float 発見と次課題№1（境界 Sturm 認証）を直接完了。境界値を float から認証済み代数的数に格上げ。√3 縮退は追補 COLLAPSE（W = D = 0 ⟺ t = √3）の独立検証（本項の計算は同時進行・優先権と iff 方向は K2655 追補にある）
- type: depends_on
  target: K2656
  note: TIE 三角法の σ₆ = cot(π/11) 予測（rung (5,6) 衝突・s = 11）を x₅+x₆ の唯一根認証で代数的に確定し、追補 2（k6cot）で厳密に同定して予測を定理として閉じた。O8 反射分解 q₊(±t) = Re((1∓i)(t+i)⁴) は ANG 角度構造と整合
- type: depends_on
  target: K2649
  note: 系 Tka（全称手証明済み）の k=6 モデル z_j = (t−i)^{12−j}(t+i)^j を使用。k6check で 80 素数 160 ケースに機械検証を拡大
- type: related
  target: K2652
  note: C5 の全称機械証明（完全 W/D 地図）。C6 の全称証明は同方式の k=6 版が次課題（本項の競合構造 C1L/C1R/C2・S1/S2 と因数分解系譜が出発点）
- type: related
  target: K2653
  note: (★)/(P3)/(P0) の定義。k=6 は 2,313 点電池で再確認（0 違反・max pos = 2）。全称化の k=6 拡張は次課題（√3 縮退 W = D = 0 が新しい境界ケース）
- type: related
  target: K2623
  note: failure ⟹ W ≡ 0 mod 8 の必要条件。k=6 の 95 failure で再確認（mod 16 は {0:91, 8:4} で強化不可・k=5 と同様）
aliases:
- THEOREM (machine-certified, 0515z): the four boundaries of conjecture C6 (K2655) are certified as unique irrational roots of explicit integer crossing polynomials: f_a1 = (H6+H4)+2x6 (deg 12), f_b1 = (H6-H5)-2x6, f_a2 = (x5-x2)-2x6, f_b2 = (-x2-x6)+2x5 (deg 11 each), with unique-root-in-bracket Sturm counts, two-sided sign checks (f = W(competitor) - D(S) < 0 outside, > 0 inside), no rational roots in (1,40), ordering a1 < b1 < a2 < b2, and all roots in (1,40) recorded (f_a1: 3, f_b1: 3, f_a2: 3, f_b2: 2; none beyond 40 up to the Cauchy bound). Competitor structure: a1/b1 are y-span crossings of C1L = {x1H1+,x2H2-,-x4H4-,-x5H5+,x6H6+} / C1R = {x1H1+,x2H2-,-x4H4-,-x5H5+,-x6H6+} against D(S1) [CORRECTED 0533z: the third point of C1L is -x4H4- (index 17), not -x3H3- as in the first edition — established by exact winner enumeration just outside each boundary; the crossing polynomials themselves were correct from the start]; a2/b2 are x-span crossings of the SAME competitor C2 = {x1H1+,x2H2+,x4H4-,x5H5-,-x6H6-} against D(S2), with branch switches at sigma6. K2655's float endpoints are thereby upgraded to certified algebraic numbers.
- THEOREM (machine-certified, 0515z): sigma6 = 3.405687238985... is the unique root of x5+x6 in (3.40,3.41) (Sturm, 1e-9 zone, Fraction endpoints), is irrational (no rational roots of x5+x6 in (1,40)), and lies strictly inside (a2,b2) — the internal exchange point of interval 2 (|x6| -> |x5|), confirming K2656's TIE prediction sigma6 = cot(pi/11) at the algebraic level.
- THEOREM (machine-verified, 0515z): T6a factorization genealogy — every k=6 coordinate polynomial factors as {t, t^2-1, t^2+1} times k=4/k=5 cores (3t^4-10t^2+3, t^4-6t^2+1, t^4-14t^2+1, O8 = t^8-28t^6+70t^4-28t^2+1, 5t^8-60t^6+126t^4-60t^2+5, t^8-44t^6+166t^4-44t^2+1) times exactly ONE new core N8 = t^8-60t^6+134t^4-60t^2+1 (in H6^s = (t^4-6t^2+1)*N8; closed form H6^s = a(a^2-3b^2) with (t-i)^4 = a-ib). New reflection factorization O8 = q+(t)*q+(-t), q+(t) = t^4+4t^3-6t^2-4t+1 irreducible, q+(+-t) = Re((1-+i)(t+i)^4). All cores have no rational roots (consistent with K2656's Olmsted corollary).
- FINITE BATTERY (exact, 2,313 points, 0515z): Farey B <= 24 in (1,8] + B <= 12 in (8,30] + boundary-adjacent 4/6/8-digit decimals on both sides of a1,b1,a2,b2,sigma6,sqrt(3) + large t. 95 failures (54 + 41), ZERO mismatches against the certified zones; at every failure the winner is exactly S1 = {0,11,13,22,24} (interval 1, value 2*max(|x3|,|x6|)) or S2 = {0,19,21,23,25} (interval 2, value 2*max(|x5|,|x6|)) with W = D = max(xspan,yspan) = max(uspan,vspan); (star)6 violations 0, (P3)6 maxpos = 2, (P0)6 violations 0; all failure W = 0 mod 8 (mod 16 split {0:91, 8:4}, no strengthening); pos=2 pair census matches K2655.
- MACHINE CHECK (160/160, 0515z): Corollary Tka (K2649) k=6 structure verified for ALL 80 primes p <= 1000 with p = 1 mod 4 and u in {1,3}: |B| = 26, point set = model, 7 rungs, rung values = class representatives z_j = p^j(c-di)^{6-j} (both forms). Extends K2655's 8-case calibration.
- INDEPENDENT VERIFICATION (concurrent, 0515z): exact Q(sqrt3) evaluation of ALL C(26,5) = 65,780 subsets at t = sqrt(3) gives W = D = 0, with the 26 indices collapsing to 6 distinct points ((0,+-4096) 5-fold each, (+-2048*sqrt3,+-2048) 4-fold each; H0 = H6 = -H3 = 4096, |x1|=|x2|=|x4|=|x5|=2048*sqrt3, |H1|=|H2|=|H4|=|H5|=2048), and sqrt(3) certified inside (a1,b1). Agrees with K2655's addendum COLLAPSE (published 0530z by the concurrent 0511z session, which additionally proved the iff direction W=D=0 ⟺ t=sqrt3 via the 20-lattice enumeration); independent codebase, same conclusion.
- THEOREM (machine-certified, addendum 0515z, k6roots): the complete real-root inventory of the four crossing polynomials on (1, +inf) is 11 roots = 4 binding (the certified boundaries a1,b1,a2,b2 — zones match the published k6bounds zones) + 7 extra: f_a1 has 2.875086683 and 14.086378879, f_b1 has 1.127524963 and 3.839140231, f_a2 has 1.071419023 and 2.225739382, f_b2 has 1.199265101 (each isolated by Sturm, 1e-9 zones, Fraction endpoints; no rational roots; no roots beyond 40 up to the Cauchy bounds). ALL 7 extra roots are certified NON-BINDING: at rational sample points zone_mid +- 1e-6 on both sides, the global W/D computation gives non-failure (gap > 0) on both sides, and the crossing competitor's span value strictly EXCEEDS the global W there (the competitor is not the W-winner, so the crossing cannot bound the failure region); WD_fast cross-checked against brute C(26,5) enumeration; all 7 extra roots lie OUTSIDE the certified failure intervals (unlike k=5, no extra root lies inside). Binding-outside W-winner check (new): at rational points just outside each boundary (a1-1e-4, b1+1e-4, a2-1e-4, b2+1e-4), the global W exactly equals the competitor's span (C1L left of a1 with y-span H6+H4, C1R right of b1 with H6-H5, C2 with x-span x5-x2 left of a2 and -x2-x6 right of b2) with gap > 0 — the competitor structure of the boundary table is thereby certified at rational sample points. Consequence: inside the failure intervals (a1,b1) and (a2,b2) the crossing polynomials have only the 4 boundary roots, so the complete W/D walk (universal proof of C6) needs only the 4 boundaries + sigma6 + the sqrt3 collapse.
- THEOREM (machine+hand, addendum 2, 0515z, k6cot): sigma6 = cot(pi/11). Assembly: x5+x6 = -2t*Im((t+i)^11) [exact identity, independently machine-verified]; D11 := Im((t+i)^11) = 11t^10-165t^8+462t^6-330t^4+55t^2-1 has a unique root in (a2,b2) whose 1e-9 zone overlaps the published sigma6 zone, one more root in (1,a1), none in (a1,b1)/(b1,a2)/(b2,40], no rational roots [Sturm]; hand lemmas: (cot phi + i) = e^{i phi}/sin(phi) so the roots of D11 are exactly cot(m pi/11), m=1..10; cot(m pi/11) > 1 iff 4m < 11 so the roots in (1,inf) are exactly cot(pi/11) and cot(2pi/11); 2pi/11 > pi/6 so cot(2pi/11) < sqrt3 < b1 < a2 [sqrt3 placement and ordering certified in this item]. Hence the unique root of x5+x6 in (a2,b2) — sigma6 — is cot(pi/11). This closes K2656's TIE prediction (rung (5,6) collision, s = 11, 1e-12 float agreement) as a theorem, the k=6 analog of SIGCOT's sigma2 = cot(pi/9).
- THEOREM (machine+hand, addendum 2, 0515z, k6cot): complete exchange-point census of the rung pairs (3,6), (5,6) on (1,40]. With the four exact identities x5+x6 = -2t*Im11, x6-x5 = -2*Re11, x3+x6 = -2*(t^3-3t)*Im9, x6-x3 = -2*(3t^2-1)*Re9 (Re/Im of (t+i)^s; independently machine-verified, 4 of K2656's 144 TIE identities), the roots are Sturm-censused (1e-9 zones, no rational roots, none beyond 40) and hand-labelled on the cot lattice: x5+x6 = 0 at cot(2pi/11) = 1.556030 (below a1) and cot(pi/11) = sigma6 (in (a2,b2)); x6-x5 = 0 at cot(5pi/22) = 1.154062 (below a1), cot(3pi/22) = 2.189695 (in (b1,a2)), cot(pi/22) = 6.955153 (above b2); x3+x6 = 0 at cot(2pi/9) = 1.191754 (below a1), sqrt3 = cot(pi/6) (in (a1,b1)), cot(pi/9) = 2.747477 (in (b1,a2)); x6-x3 = 0 at sqrt3 (in (a1,b1), via Re9's root cot(3pi/18) = cot(pi/6)) and cot(pi/18) = 5.671282 (above b2). Consequences (machine-certified): (i) the ONLY exchange point inside (a1,b1) is sqrt3, where BOTH x3+x6 and x6-x3 vanish (x3 = x6 = 0, the collapse point; zone overlap certified); (ii) the ONLY exchange point inside (a2,b2) is sigma6 = cot(pi/11) (sum only; x6-x5 has no root there); (iii) no exchange point is rational, so at rational t > 1 the pairs (3,6), (5,6) never exchange (consistent with K2656's Olmsted corollary).
artifacts:
- path: research/experiments/k6-bounds-0515z-20261219/scripts/k6bounds.py
  role: proof
  note: 4 境界の Sturm 認証・交差多項式導出・√3 縮退の独立検証（ℚ(√3) 全部分集合）・σ₆ 認証
- path: research/experiments/k6-bounds-0515z-20261219/scripts/k6farey.py
  role: proof
  note: 拡大 Farey 電池 2,313 点（zone 判定・勝者構造・(★)/(P3)/(P0)/mod）
- path: research/experiments/k6-bounds-0515z-20261219/scripts/k6factor.py
  role: proof
  note: T6a 因数分解系譜の機械検証（再掛け算照合・有理根検査）
- path: research/experiments/k6-bounds-0515z-20261219/scripts/k6check.py
  role: proof
  note: 系 Tka k=6 構造検査 80 素数 × u ∈ {1,3}
- path: research/experiments/k6-bounds-0515z-20261219/scripts/k6core.py
  role: proof
  note: k=6 モデル（26 点・WD_fast・較正 10/10・K2655 の独立再検証）
- path: research/experiments/k6-bounds-0515z-20261219/scripts/poly.py
  role: proof
  note: Sturm 機械（repo 正本 sha256 3f846651… と一致確認済み）
- path: research/experiments/k6-bounds-0515z-20261219/scripts/k6map.py
  role: evidence
  note: float 発見用探針（証明書の役割なし）
- path: research/experiments/k6-bounds-0515z-20261219/scripts/k6roots.py
  role: proof
  note: 追補: 4 交差多項式の (1,∞) 完全根目録（11 根）・7 extra 根の非拘束認証・binding-outside W-winner 検査（C1L 訂正の根拠）
- path: research/experiments/k6-bounds-0515z-20261219/scripts/k6cot.py
  role: proof
  note: 追補 2: σ₆ = cot(π/11) の厳密同定（TIE 恒等式 + Sturm）・rung 対 (3,6)/(5,6) の交換点完全センサス
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6bounds-log.txt
  role: evidence
  note: K6BOUNDS OK（Sturm 認証・√3 独立検証・σ₆ 認証の全出力）
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6bounds-zones.json
  role: evidence
  note: 認証済み zone（a1/b1/a2/b2/sigma6・Fraction 端点・幅 1e-9）
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6farey-log.txt
  role: evidence
  note: K6FAREY OK（2,313 点・95 failure・0 不一致・検査結果）
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6farey-report.json
  role: evidence
  note: 95 failure 点の全リスト・mod 16 分布・pos=2 census・spot 交差検査
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6check-log.txt
  role: evidence
  note: K6CHECK OK（160/160）
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6factor-log.txt
  role: evidence
  note: K6FACTOR OK（因数分解形・有理根検査）
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6core-log.txt
  role: evidence
  note: CALIBRATE OK 10/10（三方式 W/D 一致）
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6map-log.txt
  role: evidence
  note: float 4 遷移（発見用）
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6roots-log.txt
  role: evidence
  note: 追補: K6ROOTS OK（11 根目録・7 extra 非拘束・binding-outside・2 回実行 byte 一致）
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6roots-zones.json
  role: evidence
  note: 追補: 11 根の Fraction 端点 zone・非拘束認証データ（W/D/gap/competitor）
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6cot-log.txt
  role: evidence
  note: 追補 2: K6COT OK（4 恒等式・センサス 10 根・σ₆ 同定・√3 両消滅・2 回実行 byte 一致）
- path: research/experiments/k6-bounds-0515z-20261219/outputs/k6cot-zones.json
  role: evidence
  note: 追補 2: 交換点 zone（Fraction 端点）・σ₆ 同定データ・ラベル
- path: research/experiments/k6-bounds-0515z-20261219/proof.md
  role: proof
  note: 主張・方法・検証プロトコル・エピステミック状態・次課題（README は同内容の日本語要約）
- path: research/experiments/k6-bounds-0515z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全 23 ファイル sha256（自己エントリ除外）
---

## 命題

### C6 境界の Sturm 厳密認証（機械認証・proved）

K2655 の予想 C6（k=6 failure ⟺ 2 区間）の 4 端点は、次の明示的
整数交差多項式の唯一根として認証された（f = W(競合) − D(S)・
外側で f < 0・内側で f > 0）:

| 境界 | 交差多項式（低次→高次） | 値 |
|------|------------------------|----|
| a₁ | f_a1 = (H₆+H₄)+2x₆（deg 12）= [1,12,−46,−220,255,792,−420,−792,255,220,−46,−12,1] | 1.627219173218 |
| b₁ | f_b1 = (H₆−H₅)−2x₆（deg 11）= [1,−12,−55,220,330,−792,−462,792,165,−220,−11,12] | 1.861197180951 |
| a₂ | f_a2 = (x₅−x₂)−2x₆（deg 11）= [0,−19,0,269,0,−862,0,730,0,−159,0,9] | 3.336379700634 |
| b₂ | f_b2 = (−x₂−x₆)+2x₅（deg 11）= [0,9,0,−107,0,266,0,−134,0,−3,0,1] | 3.497703052470 |

認証: bracket 内唯一根（Sturm 計数）・zone 幅 1e-9（Fraction 端点）・
両側符号検査・(1,40) に有理根なし・順序 a₁ < b₁ < a₂ < b₂・
(1,40) 内の全根を記録（3/3/3/2 本・t > 40 に根なし）。
競合構造: a₁/b₁ は y-span 型（C1L/C1R・W = H₆+H₄ / H₆−H₅）、
a₂/b₂ は同じ競合 C2 の x-span 型（W = max(x₅−x₂, −x₂−x₆)・σ₆ で枝交代）。
K2655 の float 端点は認証済み代数的数に格上げされた。

### σ₆ = cot(π/11) の認証（機械認証・proved）

σ₆ = 3.405687238985… は x₅+x₆ の (3.40,3.41) 内唯一根（Sturm）・
無理数（(1,40) 内に有理根なし）・(a₂,b₂) 内（区間 2 の内部交代点）。
K2656 TIE 予測（rung (5,6) 衝突・s = 11・cot(π/11)）の代数的確定。

### T6a 因数分解系譜（機械検証・proved）

k=6 全座標多項式の既約コアは k=4/k=5 由来
（3t⁴−10t²+3・t⁴−6t²+1・t⁴−14t²+1・O8・
5t⁸−60t⁶+126t⁴−60t²+5・t⁸−44t⁶+166t⁴−44t²+1）に
**新コア N8 = t⁸−60t⁶+134t⁴−60t²+1**（H₆^s = (t⁴−6t²+1)·N8・
閉形式 H₆^s = a(a²−3b²), (t−i)⁴ = a−ib）を加えたもののみ。
**O8 = q₊(t)·q₊(−t)**（q₊ = t⁴+4t³−6t²−4t+1・ℤ 上既約・
q₊(±t) = Re((1∓i)(t+i)⁴)）の新反射分解。全コア有理根なし
（Olmsted 系と整合）。

### 拡大 Farey 電池（有限・厳密）

2,313 点（B ≤ 24 in (1,8] + B ≤ 12 in (8,30] + 境界近傍両側小数 +
大 t）で 95 failure（54+41）・認証済み zone との **0 不一致**。
全 failure で勝者は S1 = {0,11,13,22,24}（区間 1・値 2max(|x₃|,|x₆|)）/
S2 = {0,19,21,23,25}（区間 2・値 2max(|x₅|,|x₆|)）で
W = D = max(xspan,yspan) = max(uspan,vspan)。(★)₆ 0 違反・
(P3)₆ max pos = 2・(P0)₆ 0 違反・W ≡ 0 mod 8
（mod 16 は {0:91, 8:4} で強化不可）。

### 系 Tka の k=6 構造検査（機械検証・160/160）

80 素数（p ≤ 1000, 1 mod 4）× u ∈ {1,3}: |B| = 26・点集合 = モデル・
7 rung・rung 値 = 類代表 z_j = p^j(c−di)^{6−j}（両形式）。
K2655 の 8 ケースから 80 素数へ拡大（Tka 自体は K2649 全称手証明済み）。

### √3 縮退の独立検証（K2655 追補 COLLAPSE との一致）

ℚ(√3) の順序付き比較で全 C(26,5) = 65,780 部分集合の W/D を計算し、
t = √3 で W = D = 0・26 index → 6 点
（(0,±4096) 各 5 重・(±2048√3,±2048) 各 4 重）を確認。
√3 ∈ (a₁,b₁) も本項の zone で認証。並走 0511z セッションの追補
COLLAPSE（0530z 出版・W = D = 0 ⟺ t = √3・20 格子完全列挙つき）と
独立コードで同一結論に到達した。優先権と iff 方向は K2655 追補にある
（本項は独立検証の証拠）。

### 交差多項式の完全根目録と非拘束性検査（追補・k6roots・機械認証）

4 交差多項式の (1, ∞) の実根は計 **11 本 = 4 binding（境界 a₁, b₁,
a₂, b₂）+ 7 extra**（f_a1: 2.875086683, 14.086378879 / f_b1:
1.127524963, 3.839140231 / f_a2: 1.071419023, 2.225739382 /
f_b2: 1.199265101・Sturm 孤立化・zone 幅 1e-9・有理根なし・
t > 40 に根なし）。7 extra 根はすべて**非拘束**と認証: 中点 ±1e-6
の両側で非 failure（gap > 0）・競合 span は大域 W を厳密に上回る
（競合は W 勝者でない）・brute C(26,5) 列挙と交差検査一致・
すべて failure 区間の外（k=5 と違い区間内の extra なし）。
境界直外の 4 有理点で大域 W = 競合 span（C1L/C1R/C2）・gap > 0 を
厳密認証（binding-outside 検査）。この検査で C1L の第 3 点が
−x₄H₄⁻（index 17）と確定し、初版の −x₃H₃⁻ を訂正した
（交差多項式自体は初版から正しい）。帰結: failure 区間内部の
交差根は境界 4 本のみ → C6 全称証明（完全 W/D ウォーク）の対象は
境界 4 本 + σ₆ + √3 縮退に限定された。

### σ₆ = cot(π/11) の厳密同定 + 交換点完全センサス（追補 2・k6cot）

**定理 A**: σ₆ = cot(π/11)。x₅+x₆ = −2t·Im((t+i)^{11})（厳密恒等式・
独立機械検証）・D11 = Im((t+i)^{11}) の (a₂,b₂) 内唯一根が σ₆ zone
と同一（Sturm）・手補題（(cot φ+i) = e^{iφ}/sin φ により D11 の根は
cot(mπ/11)・(1,∞) 内は cot(π/11), cot(2π/11) のみ・
cot(2π/11) < √3 < a₂）により、(a₂,b₂) 内の唯一根は cot(π/11)。
K2656 TIE 予測が定理として閉じた（k=5 の SIGCOT σ₂ = cot(π/9) の
k=6 対応）。

**定理 B**: rung 対 (3,6), (5,6) の交換点（x_a±x_b = 0 の根）の
(1, 40] 完全センサス: 計 10 根を Sturm 列挙（有理根なし）し、
4 恒等式（x₆−x₅ = −2Re((t+i)^{11})・x₃+x₆ = −2(t³−3t)Im((t+i)^9)・
x₆−x₃ = −2(3t²−1)Re((t+i)^9) を含む）と手補題で cot 格子上に
ラベル付け。帰結: (i) (a₁,b₁) 内の交換点は √3 のみで和差両方が
消える（崩壊点・zone overlap 認証）、(ii) (a₂,b₂) 内は σ₆ = cot(π/11)
のみ（和のみ）、(iii) 有理交換点なし（有理 t > 1 で (3,6), (5,6) は
決して交換しない・Olmsted 系と整合）。

## 対象範囲

本項の主張はすべて機械認証・有限全称・恒等式検証・独立検証の
いずれか（追補 2 の σ₆ 同定・交換点ラベルは初等三角法の手補題
H1–H3 と機械認証の混合・手補題は (cot φ+i) = e^{iφ}/sin φ と
整数比較のみ）。C6 の全称（failure ⟺ 2 区間）は**含まない**
（K2655 の予想のまま・完全 W/D 地図が別課題）。追加根の非拘束性は
追補（k6roots）で、σ₆ = cot(π/11) 同定と交換点センサスは
追補 2（k6cot）で確定済み。

## 現在の根拠

- Sturm 認証: 全演算 Fraction・repo 正本 poly.py（sha256 一致確認）。
- √3 独立検証: ℚ(√3) 順序付き比較による 65,780 部分集合の完全列挙
  （K2655 追補の k6collapse.py とは別コード）。
- 決定性: 全スクリプト 2 回実行で byte 一致。
- farey の zone 判定は幅 1e-9 の認証済み zone 中点との比較
  （掃引点は境界から ≥ 1e-8 離れ・不確定帯内に掃引点なし）。

## 限界

- C6 全称には K2652 相当の完全 W/D 地図が必要（次課題）。
  追補（k6roots）により、交差多項式側で扱うべき根は境界 4 本のみ
  に限定済み（7 extra 根はすべて非拘束・区間外と認証）。
  追補 2（k6cot）により、区間内の交代点は √3（区間 1・和差）と
  σ₆ = cot(π/11)（区間 2・和のみ）に限定済み。
- (★)₆/(P3)₆/(P0)₆ は有限支持のみ（K2653 の k=6 拡張は次課題・
  √3 縮退が新しい境界ケース）。
- CC6 の認証は本項の対象外。
- Lean 形式化未実施。check.py/build.py 未実施（repo checkout なし・
  慣例開示）。verdicts 不消費。11×11 空盤 UNKNOWN 不変。
