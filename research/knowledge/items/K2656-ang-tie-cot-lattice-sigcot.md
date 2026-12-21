---
id: K2656
title: "定理 ANG（角度等間隔: rung は半径 R = (t²+1)^k の同一円周上の等角族・W/D/CC/pos 構造は φ = arctan(1/t) 単独の関数・k=6 衝突 cot 格子 25 点）+ 定理 TIE（rung-pair tie の三角法: x/H の和差は (t²+1)^{k−a}·Re/Im((t+i)^{a+b})·Re/Im((t+i)^{a−b}) に厳密分解・144/144 恒等式・すべての tie は cot 格子 t = cot(πm/(2s)) 上のみ・O8 = Re((t+i)^8)・σ₂ octic = Im((t+i)^9) 同定）+ Olmsted 系（有理 t > 1 では tie も衝突も起きない・26 点常に相異なる・手証明）+ SIGCOT（σ₂ = cot(π/9) 新閉形式・σ₁ = cot(3π/16)・τ = cot(π/16)・octic 因数分解 (3t²−1)(3t⁶−27t⁴+33t²−1)・厳密）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
relations:
- type: depends_on
  target: K2652
  note: σ₂ 同定（σ₂ = cot(π/9)）は K2652 の認証結果「σ₂ = octic 9t⁸−84t⁶+126t⁴−36t²+1 の (a₂,b₂) 唯一根」に条件づく。Sturm 区間端点 a₂ = 739546201295/274877906944・b₂ = 383846723015/137438953472 は K5BOUNDS の Fraction をそのまま使用
- type: related
  target: K2651
  note: T5a モデル（k=5）に ANG・TIE を適用。K2652 の交差多項式 f_a1/f_b1/f_a2/f_b2 が cot 格子形になる必然性の説明（O8 = Re((t+i)^8) は x₅−x₃ = −4t·O8 の因子）
- type: related
  target: K2654
  note: 「σ₁ で勝者 tie x₃ = x₅」の説明: σ₁ = cot(3π/16) は k=5 rung (3,5) の衝突点（φ = 3π/16・s = 8・Re((t+i)^8) = 0）。τ = cot(π/16) はもう一方の (3,5) 衝突点。σ₂ = cot(π/9) は rung (4,5) の衝突点
- type: related
  target: K2655
  note: C6 の交代点 cot(π/11)（rung (5,6)・s = 11）と √3 三重衝突（rung {0,3,6}/{1,4}/{2,5}）は TIE/cot 格子の予測。k=6 境界の Sturm 認証は本構造で案内される
aliases:
- THEOREM ANG (angle parametrization, hand proof + machine check, 0511z): z_{j+1}(t-i) = z_j(t+i) (polynomial identity, j = 0..5), so consecutive rungs differ by the constant argument 2*phi with phi = arctan(1/t); x_r^2 + H_r^2 = (t^2+1)^(2k) for ALL rungs (k = 6: (t^2+1)^12), so every rung lies on the SAME circle of radius R = (t^2+1)^k and the model point set is an exact scaling of the equilateral rung family R*(sin 2r*phi, cos 2r*phi) with sign symmetry. Consequence (hand proof): W/R, D/R, 2|H_i|/R, pos, failure, CC are all functions of phi alone; t = cot(phi) is a bijection (1,inf) <-> (0,pi/4). k=6 collision (rung-direction coincidence) cot lattice: exactly 20 DISTINCT phi values in (0,pi/4), all with irrational t (CORRECTED in the 0511z addendum: k6ang.json's 25 entries are (s,phi) pairs with phi repeated across s = 1/5, 1/6, 1/8, 1/10; independent enumeration in k6collapse.py gives the same 20); at t = 1 (phi = pi/4, outside the open domain) rungs {0,2,4,6} (points (0,+-R)) and {1,3,5} (points (+-R,0)) collapse (CORRECTED; the earlier {0,4}/{1,5}/{2,6}/{3} reading was wrong).
- THEOREM TIE (tie trigonometry, machine-verified 144/144 exact polynomial identities, 0511z): for every rung pair (a,b) of k=5 and k=6 (including b = 0): x_a - x_b = -2(t^2+1)^(k-a) Re((t+i)^(a+b)) Im((t+i)^(a-b)); x_a + x_b = -2(t^2+1)^(k-a) Im((t+i)^(a+b)) Re((t+i)^(a-b)); H_a - H_b = -2(t^2+1)^(k-a) Im((t+i)^(a+b)) Im((t+i)^(a-b)); H_a + H_b = +2(t^2+1)^(k-a) Re((t+i)^(a+b)) Re((t+i)^(a-b)). Derivation: x_r = -R sin 2r*phi, H_r = R cos 2r*phi, product-to-sum. Consequence (universal, hand proof): every rung-pair tie (x_a = +-x_b with H_a = +-H_b) occurs only at t = cot((2m+1)pi/(2(a+b))) or cot(pi*m/(a+b)) — the COT LATTICE. This explains why K2652's certified crossing polynomials have this shape: O8 = t^8-28t^6+70t^4-28t^2+1 = Re((t+i)^8) (factor of x_5 - x_3 = -4t*O8, the sigma_1/tau polynomial), 9t^8-84t^6+126t^4-36t^2+1 = Im((t+i)^9) (factor of x_5 + x_4 = -2t*Im((t+i)^9), the sigma_2 polynomial); both K2652 identities machine-reproduced exactly.
- COROLLARY (Olmsted, hand proof, 0511z): for rational t > 1 no tie and no collision ever occur (all 26 k=6 points always distinct). Collisions and ties require phi = pi*q with rational q, whence tan phi = 1/t rational; by Olmsted's theorem a rational multiple of pi with rational tangent has tangent in {0,+-1}, impossible for t > 1. So the (star) argument's premise is sound at k = 6 (and the same proof covers all k).
- THEOREM SIGCOT (exact cot closed forms, 0511z): (1) NEW FACTORIZATION 9t^8-84t^6+126t^4-36t^2+1 = Im((t+i)^9) = (3t^2-1)(3t^6-27t^4+33t^2-1), exact. (2) Trigonometric identity (3t^2-1)^2 - 3t^2(t^2-3)^2 = -(3t^6-27t^4+33t^2-1) exact; tan 3*theta = sqrt(3) at theta = pi/9 gives, via the triple-angle formula with u = tan theta = 1/c, that c = cot(pi/9) is a root of the cubic (hand proof). (3) Sturm (Fraction): the cubic and the octic each have exactly ONE root in the K5BOUNDS-certified zone (a_2, b_2) = (739546201295/274877906944, 383846723015/137438953472). (4) Hence sigma_2 = cot(pi/9) = 2.7474774194546225... EXACTLY (conditional on K2652's certification of sigma_2 as the unique octic root in the zone). (5) sigma_1 = cot(3pi/16) and tau = cot(pi/16): exact Q(sqrt 2) certificates ((sqrt2-1)^2(4+2sqrt2) = 4-2sqrt2, (1+sqrt2)^2(4-2sqrt2) = 4+2sqrt2, double-angle from tan(3pi/8) = 1+sqrt2, tan(pi/8) = sqrt2-1) match K2652's closed forms; float agreement 1e-12. Interpretation: sigma_1 is the k=5 rung (3,5) collision point (phi = 3pi/16, s = 8, Re((t+i)^8) = 0), tau the other (3,5) collision point, sigma_2 the rung (4,5) collision point (phi = pi/9, s = 9, Im((t+i)^9) = 0); K2654's "winner ties x_3 = x_5 at sigma_1" is a direct consequence of the collision. The k=4 dual boundaries (K5FACTOR) not being collisions is consistent with k=4 having no rungs 5/6 (no (3,5)/(4,5) pairs); the k=4-side mechanism remains open.
artifacts:
- path: research/experiments/k6-prelim-0511z-20261219/scripts/k6prelim.py
  role: proof
  note: ang/tie/sigcot モード（恒等式の整数係数厳密比較・Sturm Fraction・衝突 cot 格子列挙）
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k6ang.json
  role: evidence
  note: ANG 恒等式検証・同一円周・等角検証（float）・衝突 cot 格子 25 φ 値
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k6tie.json
  role: evidence
  note: TIE 144/144 恒等式 OK・O8/OCT9 同定・cot 格子 tie 値表
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k6sigcot.json
  role: evidence
  note: octic 因数分解・三角恒等式・cubic Sturm・σ₁/τ の ℚ(√2) 証明書
- path: research/experiments/k6-prelim-0511z-20261219/proof.md
  role: proof
  note: 主張・導出・検証プロトコル・開示
- path: research/experiments/k6-prelim-0511z-20261219/scripts/k6collapse.py
  role: evidence
  note: 追補: 格子 φ の独立列挙（20 一致）・各 (s,φ) エントリの pair と類の一致検証・t=1 の類構造
- path: research/experiments/k6-prelim-0511z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全 29 ファイル sha256（追補込み）
---

## 命題

### 定理 ANG（角度等間隔・厳密）

1. z_{j+1}(t−i) = z_j(t+i)（j = 0..5・複素多項式恒等式）。
   連続する rung の偏角差は一定の 2φ（φ = arctan(1/t)）。
2. x_r² + H_r² = (t²+1)^{2k}（全 rung・k=6 では (t²+1)^12）。
   すべての rung が半径 R = (t²+1)^k の同一円周上にある。
3. モデル点集合は R·(sin 2rφ, cos 2rφ) の 4 符号族の厳密
   スケーリング。

**帰結（手証明）**: W/R・D/R・2|H_i|/R・pos・failure・CC は
すべて φ 単独の関数。t = cot φ は (1,∞) ↔ (0,π/4) 全単射。
k ≤ 5 の既知構造（K2650/K2652 の地図境界・K5FACTOR の双対境界）
はすべて φ 表示に置き換えられる。

**k=6 衝突 cot 格子**: rung a < b の 4 符号集合の一致は
2(a+b)φ ≡ 0 (mod π) または 2(b−a)φ ≡ 0 (mod π) のみ。
φ ∈ (0,π/4) で **20 個の distinct φ 値**（すべて t は無理数。
0511z 追補で訂正: k6ang.json の 25 は (s,φ) エントリ数で
φ が重複する。k6collapse.py の独立列挙も 20 で一致）。
t = 1（φ = π/4・開区間外）では rung {0,2,4,6}（点 (0,±R)）と
{1,3,5}（点 (±R,0)）に崩壊退化（追補の類計算で確定・
旧記述 {0,4}/{1,5}/{2,6}/{3} は誤り）。

### 定理 TIE（tie 三角法・144/144 機械検証）

すべての rung 対 (a,b)（k=5・k=6・b = 0 を含む）について
4 恒等式:

- x_a − x_b = −2(t²+1)^{k−a}·Re((t+i)^{a+b})·Im((t+i)^{a−b})
- x_a + x_b = −2(t²+1)^{k−a}·Im((t+i)^{a+b})·Re((t+i)^{a−b})
- H_a − H_b = −2(t²+1)^{k−a}·Im((t+i)^{a+b})·Im((t+i)^{a−b})
- H_a + H_b = +2(t²+1)^{k−a}·Re((t+i)^{a+b})·Re((t+i)^{a−b})

（導出: x_r = −R sin 2rφ・H_r = R cos 2rφ・積和公式。検証は
整数係数多項式の厳密比較。計 144 恒等式すべて OK。）

**帰結（全称・手証明）**: rung-pair tie は
t = cot((2m+1)π/(2(a+b))) または cot(πm/(a+b)) のみ
（**cot 格子**）。K2652 の交差多項式がこの形になる必然性:

- O8 = t⁸−28t⁶+70t⁴−28t²+1 = **Re((t+i)^8)**
  （x₅−x₃ = −4t·O8 の因子・σ₁/τ の多項式）
- 9t⁸−84t⁶+126t⁴−36t²+1 = **Im((t+i)^9)**
  （x₅+x₄ = −2t·Im((t+i)^9)・σ₂ の多項式）

両者の K2652 認証済み恒等式を本キットで厳密再現。

### Olmsted 系（手証明）

有理 t > 1 では tie も衝突も起きない（26 点は常に相異なる）。
衝突・tie はすべて φ = πq（有理 q）で起き、そのとき
tan φ = 1/t は有理数。Olmsted の定理（有理倍角の tan が
有理なら値は 0, ±1）より 1/t ∈ {0,±1}、t > 1 で不成立。
(★) 論証の前提が k=6 でも健全（同じ証明が全 k をカバー）。

### 定理 SIGCOT（σ の cot 閉形式・厳密）

**σ₂ = cot(π/9)（新規）**:

1. 因数分解: 9t⁸−84t⁶+126t⁴−36t²+1 = Im((t+i)^9) =
   **(3t²−1)(3t⁶−27t⁴+33t²−1)**（新規・厳密）。
2. 三角恒等式: (3t²−1)² − 3t²(t²−3)² =
   −(3t⁶−27t⁴+33t²−1)（厳密）。θ = π/9 で tan 3θ = √3、
   三倍角公式から c = cot(π/9) は cubic の根（手証明）。
3. Sturm（Fraction）: cubic も octic も K5BOUNDS 認証 zone
   (a₂,b₂) = (739546201295/274877906944,
   383846723015/137438953472) にちょうど 1 根。
4. **σ₂ = cot(π/9) = 2.7474774194546225…**（K2652 の
   「σ₂ = octic の (a₂,b₂) 唯一根」認証に条件づく厳密同定）。

**σ₁ = cot(3π/16)・τ = cot(π/16)**: ℚ(√2) 厳密証明書
（(√2−1)²(4+2√2) = 4−2√2・(1+√2)²(4−2√2) = 4+2√2・
tan(3π/8) = 1+√2・tan(π/8) = √2−1 からの倍角公式）で
K2652 の閉形式と一致（float 1e-12）。

**解釈**: σ₁ は k=5 rung (3,5) の衝突点（φ = 3π/16・s = 8・
Re((t+i)^8) = 0）・τ はもう一方の (3,5) 衝突点・σ₂ は
rung (4,5) の衝突点（φ = π/9・s = 9・Im((t+i)^9) = 0）。
K2654 の「σ₁ で勝者 tie x₃ = x₅」は衝突の直接帰結。
k=4 地図の双対境界（K5FACTOR）が衝突でない点は、k=4 には
rung 5/6 がなく (3,5)/(4,5) 対が存在しないことと整合
（k=4 側の機構は未解決のまま）。

## 対象範囲

ANG・TIE・Olmsted 系・cot 格子は全 k（k ≤ 6 で機械検証・
構造は全称手証明）。SIGCOT の σ₂ 同定は K2652 の認証に
条件づく。k=6 衝突格子の 25 φ 値は k=6 限定の列挙。

## 現在の根拠

- TIE 144 恒等式: 整数係数多項式の厳密比較（float 不使用）。
- ANG 恒等式: 多項式恒等式の厳密比較 + 等角・同一円周の
  float 検証（< 1e-8 相対）。
- SIGCOT: 因数分解・三角恒等式は厳密展開、Sturm は Fraction、
  zone 端点は K5BOUNDS の認証済み Fraction をそのまま使用。
- 決定性: 出力 JSON は fresh 2 回実行で byte 一致。

## 限界

- σ₂ = cot(π/9) は K2652 の認証（σ₂ = octic の (a₂,b₂)
  唯一根）に条件づく。K2652 が崩れれば同定も要再検討。
- k=4 側の双対境界が衝突でない機構は未解決（本項目は
  「k=4 に (3,5)/(4,5) 対がない」との整合のみを主張）。
- √3（k=6 三重衝突）や cot(π/11)（rung (5,6)）を含む
  k=6 側の応用（C6 境界の Sturm 認証・√3 崩壊の厳密化）は
  K2655 の次課題で、本項目は構造（格子・恒等式）のみ。
- Lean 形式化未実施。check.py/build.py 未実施（repo checkout
  なし・慣例開示）。verdicts 不消費。11×11 空盤 UNKNOWN 不変。
