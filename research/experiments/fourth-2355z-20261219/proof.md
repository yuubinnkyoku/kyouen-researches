# fourth-2355z: 第四値 (4th distinct achieved box value) の構造 + 系 FOURTH (q0 rank ≥ 5) + s=6 ep>0 での rank = 4 sharpness

K2687 (2310z) で q0 族は勝者・第二値・第三値のいずれでもないこと (rank ≥ 4) が
[PROVED] になった。本項は順位構造を第四値まで進める:

1. **第四値達成族 (Y 族 / apex 族) の特定** と **第四値の閉形式**
   Fourth = M·[g(2φ−e) − f((s−4)φ)] (s≥8, 両分岐で統一),
2. **系 FOURTH [PROVED]**: q0 族は第四値にもならない (rank ≥ 5)、
   偶数 s ∈ [8,30] 両分岐 + s=6 ep<0、
3. **s=6 ep>0 では第四値 = box_q0 [COMPUTED]**: q0 rank = 4 exactly、
   **系 THIRD (K2687) の rank ≥ 4 は s=6 ep>0 で sharp**、
4. **block containment [COMPUTED]**: 第一〜第四値の corner block 局在 (s≥8)。

機械検証: enum 794 spot 完全列挙 / sweep 9154 spot pin / factor 576 点 /
certify 412 項目 (厳密有理数区間) allOK、決定性 2 回バイト一致。

---

## §0 記法・前提

z = A+Bi (0 < B < A, gcd(A,B)=1), N = A²+B², φ = atan(B/A),
s = round(π/(2φ)) は偶数 ≥ 6, k = s/2+1, M = N^k。
sφ = π/2 ± e (e = |sφ−π/2| > 0, Niven; ep>0: sφ = π/2+e ⟺ Re(z^s) < 0,
ep<0: sφ = π/2−e)。φ ∈ [π/(2s+1), π/(2s−1))、e ≤ π/(2(2s−1))、e < φ。

f(x) = sin x − cos x、g(x) = sin x + cos x。
f(π/2+x) = g(x)、g(π/2+x) = −f(x)、f(π/2−x) = cos x−sin x、
g(π/2−x) = g(x) (g の π/2 対称性)。cos x−sin x は (0, π/2) で狭義減少、
g は (0, π/4) で狭義増加。

**rung 補題 (K2685)**: rung r の 4 点 (M-normalized (u,v) 値, u = x−y, v = x+y):
a(r): (−g(2rφ), −f(2rφ))、b(r): (−f(2rφ), −g(2rφ))、
c(r): (+f(2rφ), +g(2rφ))、d(r): (+g(2rφ), +f(2rφ))。
apex± = (0, ±M): (u,v) = (∓M, ±M)。
x-鏡像 (a↔c, b↔d) は (u,v) → (−v,−u)、y-鏡像 (a↔b, c↔d) は
(u,v) → (−u,−v)。どちらも span の多重集合を保つので box 値は不変。

**第四値**: 盤面 n = 4k+2 点からの C(n,5) 全列挙で得られる
相異なる box 値の昇順列 vals[0] < vals[1] < vals[2] < vals[3] の vals[3]。
既知: D = vals[0] (K2680)、second = min{minV, F4} (K2682)、
third = ep>0 ? max{minV,F4} : min{F4,X} (K2687, [COMPUTED])。
box_q0 (q0 族の box 値, K2685): ep>0: 2M cos(2φ+e) = 2·Im(z^{s+2})、
ep<0: M[cos(2φ−e)−sin(2φ−e)+g(2φ)]。

## §1 Y 族 (第四値達成族, s≥8) の定義と妥当性

k ≥ 5 (s ≥ 8) に対し:

- **ep>0**: S⁺ = {a(k−3), a(k−2), b(k−2), a(k−1), b(k−1)}
- **ep<0**: S⁻ = {a(k−3), a(k−2), a(k−1), b(k−1), a(k)}

いずれも rung k−3..k (≤ k) の盤面内点のみ。Klein 軌道 (x-鏡像・y-鏡像・
xy-鏡像) と合わせ 4 集合を **Y 族** と呼ぶ。

v-値 (M-normalized): v(a(r)) = −f(2rφ), v(b(r)) = −g(2rφ) より

- ep>0: {−f((s−4)φ), −f((s−2)φ), −g((s−2)φ), −f(sφ), −g(sφ)}
- ep<0: {−f((s−4)φ), −f((s−2)φ), −f(sφ), −g(sφ), −f((s+2)φ)}

u-値: u(a(r)) = −g(2rφ), u(b(r)) = −f(2rφ) より

- ep>0: {−g((s−4)φ), −g((s−2)φ), −f((s−2)φ), −g(sφ), −f(sφ)}
- ep<0: {−g((s−4)φ), −g((s−2)φ), −g(sφ), −f(sφ), −g((s+2)φ)}

## §2 角度の統一

**ep>0** (e = sφ−π/2、(s−j)φ = π/2+(e−jφ)):

- g((s−2)φ) = cos(2φ−e)+sin(2φ−e) = **g(2φ−e)**
- f((s−2)φ) = cos(2φ−e)−sin(2φ−e)
- f((s−4)φ) = cos(4φ−e)−sin(4φ−e)
- f(sφ) = g(e)、g(sφ) = cos e−sin e

**ep<0** (e = π/2−sφ、(s−j)φ = π/2−(e+jφ)):

- f((s−4)φ) = cos(e+4φ)−sin(e+4φ)、g((s−4)φ) = g(e+4φ)
- f((s−2)φ) = cos(e+2φ)−sin(e+2φ)、g((s−2)φ) = g(e+2φ)
- f(sφ) = cos e−sin e、g(sφ) = g(e)
- (s+2)φ = π/2+δ (δ = 2φ−e): f((s+2)φ) = **g(δ) = g(2φ−e)**、
  g((s+2)φ) = cos δ−sin δ

**両分岐で v-原子の最大値が g(2φ−e) に統一される** (ep>0: g((s−2)φ)、
ep<0: f((s+2)φ))。これが第四値法則の核心である。

## §3 Lemma Y1 (span 恒等式) [PROVED]

### 3.1 v-原子の順序

**ep>0** (s≥8): v-原子 = {f((s−4)φ), f((s−2)φ), g((s−2)φ), f(sφ), g(sφ)}
(符号反転前)。主張: min = f((s−4)φ)、max = g((s−2)φ) = g(2φ−e)。

- f((s−4)φ) < f((s−2)φ): 0 < 2φ−e < 4φ−e < π/2 (s≥8: 4φ−e < 4π/15 < π/2)
  と cos−sin の減少性。
- f((s−4)φ) < f(sφ) = g(e): cos(4φ−e)−sin(4φ−e) ≤ 1 < g(e) (e > 0)。
- f((s−4)φ) < g(sφ) = cos e−sin e: e < 4φ−e (e < 2φ) と減少性。
- g((s−2)φ) > f((s−2)φ): sin(2φ−e) > 0。
- g((s−2)φ) > f(sφ) = g(e) かつ > g(sφ) = cos e−sin e:
  2φ−e > e (φ > e)、2φ−e < 2φ < 2π/15 < π/4、e < π/4、g の増加性。

**ep<0** (s≥8): v-原子 = {f((s−4)φ), f((s−2)φ), f(sφ), g(sφ), f((s+2)φ)}。
主張: min = f((s−4)φ)、max = f((s+2)φ) = g(δ)。

- f((s−4)φ) < f((s−2)φ) < f(sφ) = cos e−sin e:
  0 < e < e+2φ < e+4φ < π/2 ((s−4)φ > 0) と減少性。
- f((s−4)φ) < g(sφ) = g(e): cos(e+4φ)−sin(e+4φ) ≤ 1 < g(e)。
- f((s+2)φ) = g(δ) > g(sφ) = g(e): δ = 2φ−e > e (φ > e)、
  δ < 2φ < 2π/15 < π/4、g の増加性。
- f((s+2)φ) > f(sφ) = cos e−sin e:
  g(δ) − (cos e−sin e) = [sin δ+sin e] − [cos e−cos δ]
  = 2 sin((δ+e)/2)[cos((δ−e)/2) − sin((δ−e)/2)] > 0
  ((δ+e)/2 > 0、(δ−e)/2 = φ−e ∈ (0, π/4)、cos > sin)。
- f((s+2)φ) > f((s−2)φ): 機械区間認証 (s∈[8,30] allOK)。

7+7 比較はいずれも単調性の手証明または機械区間認証で成立
(certify: vmin/vmax 14 項目 × 12 s × 2 分岐、allOK)。

### 3.2 v-span の崩壊

- **ep>0**: vspan/M = g((s−2)φ) − f((s−4)φ) = g(2φ−e) − f((s−4)φ)
- **ep<0**: vspan/M = f((s+2)φ) − f((s−4)φ) = g(2φ−e) − f((s−4)φ)

よって **両分岐で box の v-span は統一形**:

> **Fourth = M·[g(2φ−e) − f((s−4)φ)]** (s≥8)

### 3.3 u-span < v-span [PROVED, 機械区間認証 s∈[8,30]]

- ep>0: u-原子の max = g((s−4)φ) = g(4φ−e)、min = f((s−2)φ)
  = cos(2φ−e)−sin(2φ−e) (順序は機械認証; s=8 は 4φ−e が π/4 を跨ぐが
  区間評価で場合分け不要)。uspan/M = g(4φ−e) − cos(2φ−e) + sin(2φ−e)。
- ep<0: u-原子の max = g((s−4)φ) = g(e+4φ)、min = g((s+2)φ)
  = cos δ−sin δ。uspan/M = g(e+4φ) − cos δ + sin δ。
- vspan − uspan > 0 を各 s の φ-窓で 64 分割の厳密有理数区間評価
  (certify `v_gt_u` 24 項目 allOK)。

**系 (Lemma Y1)**: box(Y 族 canonical) = vspan·M = Fourth。
鏡像は span を交換するだけで box 値不変なので、Y 族 4 集合がすべて
Fourth を達成する。

## §4 第四値の整数形

M·g((s−2)φ) = N^k·N^{−(s−2)/2}·[Re+Im](z^{s−2}) = N²·[Re+Im](z^{s−2})
(k−(s−2)/2 = 2)、M·f((s−4)φ) = N³·[Im−Re](z^{s−4}) (k−(s−4)/2 = 3)、
M·f((s+2)φ) = [Im−Re](z^{s+2}) (k−(s+2)/2 = 0) より:

- **ep>0**: Fourth = N²·[Re+Im](z^{s−2}) − N³·[Im−Re](z^{s−4})
- **ep<0**: Fourth = [Im−Re](z^{s+2}) − N³·[Im−Re](z^{s−4})

手計算による厳密検証:
(5,1) s=8 ep>0: 26²·22904 − 26³·4 = 15,483,104 − 70,304 = **15,412,800** ✓
(enum の vals[3] と一致)。
(16,3) s=8 ep<0: [Im−Re](z^10) − N³·[Im−Re](z⁴) = **1,700,824,736,754** ✓。

**s=6 (apex 族)**: k=4。第四値達成族は Y 族ではなく apex 族:

- **ep>0**: {apex±, a(k−3), c(k−3), b(k), d(k)} の 2 集合。
  その box 値 = box_q0 = 2·Im(z^{s+2}) (§6)。
- **ep<0**: {apex±, a(k−3), c(k−3), a(k−2), c(k−2)} の 2 集合。
  v-値 = {+1, −f(2φ), +g(2φ), −f(4φ), +g(4φ)} (M-normalized)。
  s=6 ep<0 では 2φ ∈ (2π/13, π/6) ⊂ (0, π/4) → f(2φ) < 0、
  4φ ∈ (4π/13, π/3) ⊂ (π/4, π/2) → f(4φ) > 0。
  v-max = g(4φ)、v-min = −f(4φ)、v-span = g(4φ)+f(4φ) = 2sin(4φ)。
  u-値 = {−1, −g(2φ), +f(2φ), −g(4φ), +f(4φ)}:
  u-max = f(4φ)、u-min = −g(4φ)、u-span = 2sin(4φ) (v-span と一致)。
  よって **Fourth(s=6, ep<0) = 2M·sin((s−2)φ) = 2N²·Im(z^{s−2})**。
  手計算: (4,1): 2·289·240 = **138,720** ✓、
  (15,4): 2·241²·50,160 = **5,826,685,920** ✓。

## §5 系 FOURTH (q0 rank ≥ 5) [PROVED]

### 5.1 ep<0 (s≥6): D < minV < V_X < Y < box_q0

- D < minV: K2682 第二値法則。
- minV < V_X = box(X 族) ≥ X = minV·g(2φ) > minV: K2687 (g(2φ) > 1)。
- **Lemma XY [PROVED, 全 s≥6 ep<0]**: X/M = 2sin(e+2φ)g(2φ) =
  g(e) − f((s−4)φ) (積和公式展開)、Y/M = g(δ) − f((s−4)φ) (§3)。
  Y − X = M·[g(δ) − g(e)] > 0 ⟺ δ > e (両者 ∈ (0, π/4)、g 増加)。
  δ = 2φ−e > e ⟺ φ > e: φ ≥ π/(2s+1) > π/(2(2s+1)) ≥ e ✓。
  δ < 2π/(2s−1) ≤ 2π/11 < π/4 ✓、e < π/26 < π/4 ✓。
  よって X < Y は単調性のみで全称成立 (機械不要)。
- **I4 (s≥8)**: box_q0 − Y = M·[g((s+2)φ) + g(2φ) − f((s+2)φ) + f((s−4)φ)]
  > 0 [機械区間認証 s∈[8,30]]。
  導出: box_q0(ep<0)/M = cos δ−sin δ+g(2φ) (K2685)、
  cos δ−sin δ = g((s+2)φ)、g(δ) = f((s+2)φ)、Y/M = f((s+2)φ)−f((s−4)φ)。

### 5.2 ep>0 (s≥8): D < min{minV,F4} < max{minV,F4} < Y < box_q0

- D < min{minV,F4}: K2682。minV ≠ F4: K2687 定理 NOCOLLIDE。
- **I1 (Y > F4)**: F4/M = 2sin2φ·g((s−2)φ) (K2686、g(2φ−e) = g((s−2)φ))。
  積和公式 2sin2φ·g((s−2)φ) = cos((s−4)φ)−cos(sφ)+sin(sφ)−sin((s−4)φ)
  により (s−4)φ 項が消えて
  **Y − F4 = M·[g((s−2)φ) + cos(sφ) − sin(sφ)]** > 0 [機械認証]。
- **I2 (Y > minV)**: minV/M = 2sin(2φ+e) = −2cos((s+2)φ) より
  **Y − minV = M·[g((s−2)φ) − f((s−4)φ) + 2cos((s+2)φ)]** > 0 [機械認証]。
- **I3 (box_q0 > Y)**: box_q0/M = 2cos(2φ+e) = 2sin((s+2)φ) より
  **box_q0 − Y = M·[2sin((s+2)φ) − g((s−2)φ) + f((s−4)φ)]** > 0 [機械認証]。

### 5.3 s=6 ep<0: D < minV < V_X < apex4th < box_q0

- apex4th = 2M·sin((s−2)φ) = 2M·sin4φ (§4)。
- **I6 (apex4th > X)**: X/M = 2sin(e+2φ)g(2φ) = 2cos4φ·g(2φ)
  (s=6: e+2φ = π/2−4φ)。cos4φ > 0 (4φ < π/3 < π/2) なので
  apex4th > X ⟺ sin4φ − cos4φ·g(2φ) > 0。積和公式で線形化:
  = sin4φ − ½sin6φ + ½sin2φ − ½cos6φ − ½cos2φ > 0
  [機械区間認証, φ ∈ [π/13, π/12)]。
- **I7 (box_q0 > apex4th) [PROVED, 積分論法]**:
  H := [box_q0 − apex4th]/M = cos(2φ−e)−sin(2φ−e)+g(2φ)−2sin4φ。
  e = π/2−6φ、2φ−e = 8φ−π/2 より
  H = sin8φ+cos8φ+sin2φ+cos2φ−2sin4φ (線形形)。
  ∂H/∂e = sin(2φ−e)+cos(2φ−e) = g(2φ−e) なので
  H(φ,e) = H(φ,0) + ∫₀^e g(2φ−t) dt。
  - H(φ,0) = cos2φ−sin2φ+g(2φ)−2sin4φ = 2cos2φ(1−2sin2φ) ≥ 0
    (2φ ∈ [2π/13, π/6): cos2φ > 0、sin2φ ≤ 1/2、等号は 2φ = π/6
    = 窓右端点のみで e = 0、非 spot)。
  - 積分項: t ∈ [0,e] で 2φ−t ∈ [2φ−e, 2φ] ⊆ (3π/26, π/6)。
    この区間で g は増加 (g' = cos−sin > 0 on (0, π/6)、
    cos(π/6)−sin(π/6) > 0 [機械認証]) かつ
    g(3π/26) > 5/4 [機械認証]。
    よって ∫₀^e g(2φ−t) dt ≥ e·g(3π/26) > 5e/4 > 0 (e > 0)。
  - H > 0 ✓ (e → 0 で H → 0 だが e > 0 で常に正。これが一様分割での
    機械認証ができない理由であり、積分論法が必要)。

### 5.4 系 FOURTH の主張

上記 chain の各値はすべて達成値 (D・minV・F4: K2682、X 族: K2687、
Y 族: Lemma Y1、apex 族: §4) であり、box_q0 未満の相異なる達成値が
4 つ以上存在する。よって:

> **系 FOURTH [PROVED]**: q0 族の box 値より小さい相異なる達成値は
> 4 つ以上、すなわち q0 rank ≥ 5。偶数 s ∈ [8, 30] 両分岐と s=6 ep<0。

RANK (K2685) + F4RANK (K2686) + THIRD (K2687) + FOURTH (本項) により、
**q0 族は勝者・第二値・第三値・第四値のいずれでもない**ことが
s ∈ [8,30] 両分岐 + s=6 ep<0 で確定した。s > 30 は本項では主張しない
(factor grid で I1〜I4 の下界は O(1/s²) > 0 で漸近的に正だが、
certify の対象外と正直に区別する)。

## §6 s=6 ep>0: 第四値 = box_q0、q0 rank = 4 exactly [COMPUTED]

- enum (s=6, B≤40 A≤400) の ep>0 161 spot **すべて**で
  vals[3] === box_q0 かつ第四値達成集合は apex 族 2 集合
  {apex+, a(1), c(1), b(4), d(4)} と y-鏡像
  {apex−, b(1), d(1), a(4), c(4)} のみ (achCount = 2)。
- sweep (B≤60 A≤1200) でも s=6 の 717 spot (両分岐) すべてで
  box5({apex, a(k−3), c(k−3), b(k), d(k)}) === box_q0
  (s=6 における q0 族の index 構造の特定; s≥8 ではこの集合は
  box_q0 を達成しないことを確認済み)。
- よって s=6 ep>0 では q0 rank = 4 exactly、
  **系 THIRD (K2687) の rank ≥ 4 は s=6 ep>0 で sharp**。
- 「第三値と box_q0 の間に達成値が存在しない」という gap 主張を
  含むため、rank = 4 の全称化は有限列挙 [COMPUTED] とする
  (794 + 9154 spot)。

## §7 達成族の完全特定・block containment [COMPUTED]

- **s≥8**: 第四値達成集合は 16 集合。すべて corner block
  {r(k−3), ..., rk} × {a, b} (8 点) の 5 点部分集合、またはその
  x-鏡像 (c/d 側 block)。canonical (§1) と Klein 軌道を含む。
  enum 475 spot (s=8: 316, s=10: 127, s=12: 32) で達成集合の
  全列挙と厳密一致。
- **s=6**: 2 集合 (apex 族、§6)。
- **block containment**: s≥8 では全盤面の第一〜第四値が block の
  56 部分集合の box 値と一致 (first-4 containment)。
  s=6 では第一〜第三値のみ (第四値は apex 族が block 外から達成、
  block 値ではない)。
- **第四値法則 [COMPUTED]**: fourth = §4 の閉形式が 794 spot 完全列挙
  (s=6,8,10,12) で成立。sweep 9154 spot (B≤60 A≤1200, 偶数 s 6..30)
  で canonical 集合の box5 が閉形式に BigInt 完全一致 (ground-truth pin)。
  box_q0 との比較: s≥8 と s=6 ep<0 で box_q0 > fourth
  (最小マージン 19,880 = (4,1) の s=6 ep<0)、s=6 ep>0 で box_q0 = fourth。

## §8 認証定数 (certify, 412 項目 allOK)

方法: すべての角度を aφ + kπ/2 (a ∈ {2,...,s+2}, k ∈ Z) の形に統一し、
k mod 4 で sin/cos を正確に ±sin(aφ)/±cos(aφ) に簡約。
aφ ∈ [0, 2.1] 上で sin/cos を Maclaurin 級数 (次数 10、
剰余 |R| ≤ x^{12}/12!) の区間評価で厳密有理数の上下界化
(単調性不要、π/2 跨ぎ不要)。π ∈ (333/106, 355/113)。
φ-窓 [π/(2s+1), π/(2s−1)] を 64 分割し、各区間で目的関数の
区間下界 > 0 を要求 (すべて K=64 で成功、適応細分化不要)。

- ep>0 (s = 8,10,...,30): v-原子順序 7、u-原子順序 7、v_gt_u、I1、I2、I3
  (各 s 17 項目)。
- ep<0 (s = 8,10,...,30): v-原子順序 7、u-原子順序 7、v_gt_u、I4
  (各 s 16 項目)。
- s=6 ep<0: I6 (窓 [π/13, π/12) 全域) と point 定数 3 件
  (g(3π/26) > 5/4、cos(π/6)−sin(π/6) > 0、sin(13/20) > 0)。

代表値 (認証下界): I1(s=8) ≈ 0.1556、I2(s=8) ≈ 0.1496、
I3(s=8) ≈ 0.4328、I4(s=8) ≈ 0.5282、I6 ≈ 0.0556、
g(3π/26) > 1.29 (5/4 認証)。ep>0 の下界は O(1/s²) で縮小
(s=30: I1 ≈ 0.0138) するがすべて正。

## §9 機械検証 [COMPUTED]

- **enum** (794 spot 完全列挙, s=6: 319 / s=8: 316 / s=10: 127 / s=12: 32):
  fourthLaw 794/794、達成集合数 (s≥8: 16 / s=6: 2) 794/794、
  canonical 一致 794/794、block containment 794/794、
  third < fourth 794/794、第二値法則・第三値法則の再検証 794/794、
  rank5 (s≥8) 475/475、rank4exact+rank5 (s=6) 319/319
  (ep>0 161 spot すべて rank = 4)、boxEqFourth (s=6 ep>0) 161/161。
- **sweep** (9154 spot): canonical pin 9154/9154、
  q0set pin (s=6) 717/717、third < fourth 9154/9154、
  box_q0 vs fourth (s≥8 + s=6 ep<0: >、s=6 ep>0: =) 9154/9154。
- **factor** (576 点, float): span 恒等式 (box = 閉形式) 576/576、
  u ≤ v 576/576、I1〜I4・I6・I7 の margin 事前確認 (すべて正)。
- **certify** (412 項目): allOK。
- 決定性: 全モード 2 回実行で出力 byte 一致。

## §10 既存成果との関係

- K2682 (第二値法則・F4 族): chain の左端と I1 で再使用。
- K2685 (rung 補題・box_q0 閉形式): (u,v) 値と box_q0 の両分岐形式。
- K2686 (F4RANK): I1 の F4/M 形式。
- K2687 (X 族・定理 XV・NOCOLLIDE・系 THIRD): chain の第三値要素
  (V_X)、minV ≠ F4、rank ≥ 4。本項は rank ≥ 5 への拡張と
  s=6 ep>0 での sharpness 特定。
- K2681 (SHARP-core): 順位構造の第四値までの完成。

## §11 慣例開示

repo checkout なし (check.py/build.py 未実施)、PC 到達不可 (scheduled task)、
11×11 空盤 UNKNOWN 不変、verdicts 不消費、手証明の形式検証未実施。
第四値法則・達成族特定・block containment・s=6 ep>0 rank=4 は
有限列挙 [COMPUTED]。系 FOURTH は s ∈ [8,30] 両分岐 + s=6 ep<0 に限定した
[PROVED] (s>30 は主張しない)。Lemma Y1 の原子順序のうち単調性で
示せない比較 (f((s+2)φ) vs f((s−2)φ) 等) と u<v は機械区間認証
(s∈[8,30]) に依存する [PROVED-machine-certified]。
