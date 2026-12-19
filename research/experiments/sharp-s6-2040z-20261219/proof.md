# SHARP-core s>=6: 前提「s 偶数 >= 18」の「s 偶数 >= 6」への緩和 (fast lane s11, 2040z)

K2680 (1930z) が s 偶数 >= 18 (phi <= pi/35) で証明した定理 SHARP-core
(family spot で D = D(T)、等号集合は TOP3 の 4 変形のみ) の前提を
s 偶数 >= 6 (phi <= pi/11) まで緩和する。1930z log amend が次課題として指定したもの。

用語・記法・補題番号 (FAM/LAW/TOP3, [F]/[G]/[X], L1, T± など) は
K2680 kit `research/experiments/sharp-core-1930z-20261219/proof.md` を踏襲し、
本書では差分のみを証明する。machine check は `scripts/sharp_s6.js`
(mode trig, 40 check, allOK) が出力 `outputs/trig-s6.json` に残す。

判定ラベル: **[PROVED]** = 手証明 (本文)、**[COMPUTED]** = 有限範囲の厳密計算、
**[OBSERVED]** = 決定性・交差検証の運用記録。

## 0. 結果

**定理 (SHARP-core, s >= 6) [PROVED]**: t = A/B > 1 有理、gcd(A,B)=1、
phi = atan(B/A)、s = round(pi/(2phi)) が偶数かつ **s >= 6**、k = s/2+1
の family spot において:

1. D = D(T) = M・Δ、Δ = 2 sin2phi (cos e + sin e)、e = |s・phi − pi/2| <= phi/2。
2. box(S) <= D(T) なる 5 点集合 S は T−, T+, νT−, νT+ のいずれか。
   (等号集合は TOP3 の 4 変形のみ。)

K2680 は同じ結論を s >= 18 で証明済み。よって SHARP (inf minV/D = 1) が
s 偶数 >= 6 の family spot 全体で定理になる (§6)。

**域外 [COMPUTED]**: s in {2,4} は本定理に含まない。s24probe (B=1..24 の
190 spot) で s=2 は 67 spot 中 0 spot、s=4 は 123 spot 中 60 spot しか
D = D(T) にならず、130/190 spot が D != D(T) の反例
(outputs/s24-probe-digest.json)。s >= 6 という下界の計算的支持である
(s < 6 で定理が偽であることの証明ではない)。

## 1. s >= 18 の使用箇所の全数監査

K2680 proof.md の各節を s >= 6 で再検査した結果:

| 箇所 | s >= 18 をどこで使うか | s >= 6 での状況 |
|---|---|---|
| §2 点分類・σ/ν・q0 | 不使用 | そのまま成立 |
| §3 無理性補題 (a)-(g) | 不使用 (t 有理のみ) | そのまま成立 |
| §4 スペクトル順序 | σ5 の存在 (k >= 5) | s >= 8 は同じ。s = 6 は k = 4 で σ5 が無いが L1 は不要 (§5 C1) |
| §5 恒等式 [F][G][X] | 不使用 | そのまま成立 |
| §6 T2/Tj2/T5a/Δ<1 | φ_max = pi/35 での端点評価 | 全差し替え (§3)。s=6 群 T1/T3、s>=8 群 T2 |
| §7.1 C0 | Δ < 1 (窓)・Tj2 | s >= 8: 同じ議論が φ <= pi/15 で成立 (T2a/T2b)。s = 6: 窓拡大 + 候補 4 点 (§5) |
| §7.2 Pa/Pc 混在 | Δ < 1 | s >= 8: T2a。s = 6: Δ < 2 (T1a) で同じ |
| §7.3/7.4 C1/C2 | k >= 5 + T2 | s = 6: k = 4 < 5 で構造的不可能。s >= 8: 単調比較 (§4) |
| §7.5 C5a | Δ < 1 (A∪B⊆R) + T5a 最小化 | s >= 8: |R| 境界で (m,n) 列挙 (§4)。s = 6: 計数論法 (§5) |
| §7.6 C5b | Δ < 1 (case i) + σ4 < pi/4 | s >= 8: case (i) 同じ、case (ii) は σ4 で場合分け (§4)。s = 6: (i-a)/(i-b) 分割 (§5) |
| §7.7 等号・4 集合 | β_p1,p2,p3 < pi/4 | s = 6: 2.5phi <= 5pi/22 < pi/4 (T3b)。s >= 8: pi/6 < pi/4 (T2h)。他は不使用 |
| §8 系 SHARP | 不使用 (core のみ使用) | そのまま成立 (§6) |

監査の結論: 差し替えが必要なのは §6 の機械不等式 4 本と
C0/C1/C2/C5a/C5b の 5 ケースのみで、いずれも本書で閉じる。

## 2. 記法の再確認 (差分のみ)

- s = 6: k = 4、rung r in {1,2,3,4}。β スペクトルは
  σ1 = e (rung 3 = p1)、σ2 = 2phi − e (rung 2 と 4 の一方)、
  σ3 = 2phi + e (他方)、σ4 = 4phi − εe = β1 (rung 1)。
  以下 rung 2 を β = 2phi − e 側、rung 4 を β = 2phi + e 側と固定して
  記す (ε の符号で入れ替わるだけ)。
- **Δmax6** := 2 sin(2pi/11)(cos(pi/22)+sin(pi/22)): s = 6 では
  sin2phi と cos e + sin e がともに増加 (2phi <= 2pi/11 < pi/2、
  e <= pi/22 < pi/4) なので Δ <= Δmax6。機械上界 1.2246581891 (T1a)。
- **Δ+ (phi)** := 4phi(1 + phi/2) >= Δ (sin2phi <= 2phi、cos e + sin e <= 1 + e)。
- **R** := {r : β_r > pi/4} = 低 rung (2rphi < pi/4) の初等区間
  (高 rung が R に入らない条件: 2kphi <= (s+2)phi <= pi/2 + 2.5phi。
  s = 6 は 8pi/11 < 3pi/4 (T3d)、s >= 8 は 2pi/3 < 3pi/4 (T2i))。

## 3. 機械不等式 (mode trig、40 check、allOK)

すべて厳密有理数計算。pi は 333/106 <= pi <= 22/7 で挟み、
sin/cos は交代級数の剰余評価で [下界, 上界] に挟む (scripts/sharp_s6.js)。
端点 x_max での 1 点評価で全区間を担保するものは margin 関数が
減少であることの初等検証に依存する (各条に明記)。

### 3.1 s = 6 群 (phi ∈ (pi/13, pi/11])

- **T1a**: Δmax6 < 2。sin2phi 増加 + cos e + sin e 増加。
- **T1b**: 2cos(2pi/11) > Δmax6 (下界 1.6822584268)。
- **T1c**: 2cos(5pi/22) > Δmax6 (下界 1.5111226934)。
- **T1d**: 2cos(3pi/11) > Δmax6 (下界 1.3092001334)。
- **T1e**: g̃(3pi/26) > Δmax6 (下界 1.2895604037)。
- **T1f**: 2sin(7pi/26) > Δmax6 (下界 1.4969917811)。
- **T1g**: f̃(pi/22) + 1 > Δmax6 (下界 1.8474415307)。
- **T1h**: 2sin(2pi/13) > 14143/10000 − 1 (> √2 − 1)。Δ >= 2sin2phi > 2sin(2pi/13)。
- **T1i**: f̃(2pi/11) + 1 > Δmax6 (下界 1.3002950001)。
- **T3a-T3l** (自明な分数比較、pi は消える): 2phi < pi/4 (T3a)、
  2.5phi <= 5pi/22 < pi/4 (T3b)、5pi/22 < pi/2 (T3c)、8pi/11 < 3pi/4 (T3d)、
  pi/13 > pi/16 (T3e)、pi/11 < pi/8 (T3f)、7pi/26 < pi/2 (T3g)、
  7pi/26 > pi/4 (T3h)、9pi/22 < pi/2 (T3i)、pi/11 < pi/5 (T3j)、
  3pi/26 < pi/4 (T3k)、5pi/26 < pi/4 (T3l)。

### 3.2 s >= 8 群 (phi <= pi/15)

- **T2a**: Δ+(pi/15) = 0.9258956916 < 1。よって Δ < 1。
- **T2b** (C0 用 Tj2): 6 − (32/3)x − (32/3)x² > 0 at x = pi/15 上界
  (3.2968102797)。減少関数なので x <= pi/15 で担保。
- **T2c/T2d/T2s** (C5a (3,2) 用 T5a32): 6 − 2x − (140/3)x² > 0 at
  x = pi/27, pi/31, pi/23 上界 (5.1348879744 / 5.3175759377 / 4.8553425151)。
- **T2e** (C5a (4,1) 用 T5a41): 6 − 2x − (260/3)x² > 0 at x = pi/31 上界
  (4.9064395789)。
- **T2q** (C1/C2 用 T2): 1 − 2x − (125/24)x² > 0 at x = pi/15 上界
  (0.3523053666)。§4 の単調比較の代替路 (belt-and-suspenders)。
- **T2f-T2p** (分数比較): pi/15 < pi/8 (T2f)、2pi/15 < pi/4 (T2g)、
  pi/6 < pi/4 (T2h)、2pi/3 < 3pi/4 (T2i)、pi/17 > pi/24 (T2j)、
  pi/21 > pi/24 (T2k)、pi/29 > pi/32 (T2l)、pi/33 > pi/40 (T2m)、
  pi/25 > pi/32 (T2r)、8pi/31 < pi/2 (T2n)、pi/30 < pi/4 (T2o)、
  pi/15 < pi/5 (T2p)。

## 4. s >= 8 (phi <= pi/15) のケース解析

前提: Δ < 1 (T2a)。以下、K2680 §7 のケース分類のうち差分のみ。

**§7.2 (Pa/Pc 混在)**: v-span >= 2 > Δ (Δ < 1)。同じ。

**C1/C2 (同型 5 点)**: k >= 5。L1 より β 広がり >= 6phi − 2e >= 5phi、
u-span = [F] 2 sin((βmax−βmin)/2) g̃((βmax+βmin)/2) >= 2 sin(5phi/2)
(g̃ >= 1、mid ∈ [0, pi/2])。K2680 は T2 (margin 多項式) を使うが、
s >= 8 では次の単調比較で直接閉じる:

  Δ = 2 sin2phi・g̃(e) <= 2 sin2phi・g̃(phi/2)      (e <= phi/2 <= pi/30 < pi/4、g̃ 増加: T2o)
    = 2 sin2phi cos(phi/2) + 2 sin2phi sin(phi/2)
    < 2 sin2phi cos(phi/2) + 2 cos2phi sin(phi/2)   (sin2phi < cos2phi: 2phi < pi/4、T2f)
    = 2 sin(2phi + phi/2) = 2 sin(5phi/2) <= u-span。

よって u-span > Δ 厳密。C2 も同様 (v-span)。不可。
(代替路: 2 sin(5phi/2) >= 5phi − (125/24)phi³ vs Δ+ = 4phi + 2phi²、
margin x(1−2x−(125/24)x²) は x について減少、x = pi/15 で正 (T2q)。)

**C5a ({Pb,Pc} 混在、{Pa,Pd} は σ 像)**: K2680 §7.5 の帰着
(box <= Δ ⟹ max_A f̃ <= Δ − G_B <= Δ − 1 < 0、max_B f̃ <= Δ − 1 < 0
⟹ A∪B ⊆ R) は Δ < 1 のみ使うので s >= 8 でそのまま成立。
A∪B ⊆ R = {1..r*} と m + n = 5、|A∪B| >= 3 (5 相異点、rung あたり 2 点) より
box >= sin2mφ + sin2nφ (K2680 と同じ導出)。可能な (m,n) を |R| で列挙:

- s = 8 (phi ∈ (pi/17, pi/15]): r = 3 ∈ R は phi < pi/24 が必要だが
  phi > pi/17 > pi/24 (T2j) ⟹ |R| <= 2 < 3。不可。
- s = 10 (phi ∈ (pi/21, pi/19]): pi/21 > pi/24 (T2k) ⟹ |R| <= 2。不可。
- s = 12 (phi ∈ (pi/25, pi/23]): pi/25 > pi/32 (T2r) ⟹ |R| <= 3 ⟹
  |A∪B| = 3、{m,n} = {3,2}。box >= sin6phi + sin4phi >= 10phi − (140/3)phi³
  vs Δ+、margin x(6 − 2x − (140/3)x²) は減少、x = pi/23 で正 (T2s)。不可。
- s = 14 (phi ∈ (pi/29, pi/27]): |R| = 3 (r=3 は常に ∈ R、r=4 は
  pi/29 > pi/32 で ∉ R、T2l) ⟹ {m,n} = {3,2}、T2c (x = pi/27)。不可。
- s = 16 (phi ∈ (pi/33, pi/31]): |R| <= 4 (T2m: r=5 ∉ R) ⟹
  {m,n} ∈ {{3,2},{4,1}}。T2d / T2e (x = pi/31)。不可。
- s >= 18: K2680 T5a (sin は [0,8phi] ⊆ [0,2pi/7] で増加、最小 {1,4})。
  不可。

(sin6phi + sin4phi >= 10phi − (140/3)phi³ は sin x >= x − x³/6
(x <= 6pi/23 < pi/2)、sin8phi + sin2phi >= 10phi − (260/3)phi³ は
x <= 8pi/31 < pi/2 (T2n)。)

**C5b ({Pa,Pb} 混在、{Pc,Pd} は ν 像)**: 交差対 Q の閉形式
(Q(x,y) = g̃(min) − f̃(max) = [X] 2 sin((x+y)/2)・g̃(|x−y|/2) > 0) と
case (i) (max β >= pi/4: f̃(max) <= f̃(pi/4) = 0 より
Q >= g̃(min) >= 1 > Δ、Δ < 1) はそのまま。

case (ii) (両方 < pi/4): β_maxA >= σ_m、β_maxB >= σ_n (§3 (b)、m,n <= 4)。
K2680 は「σ_m, σ_n <= σ4 < pi/4」を使うが、s ∈ {8,...,16} では
σ4 = 4phi − εe が pi/4 を跨ぐ。そこで:

- σ4 >= pi/4 のとき: case (ii) で m = 4 なら β_maxA >= σ4 >= pi/4 と矛盾
  ⟹ m, n <= 3 ⟹ {m,n} = {3,2}。Q(σ2, σ3) = Δ 等号強制 (下記) ⟹ T±。
- σ4 < pi/4 のとき: (m,n) ∈ {(1,4),(4,1)} は K2680 の閉形式がそのまま
  (ε=+1: Q(σ1,σ4) = 2sin2phi・g̃(2phi−e) > Δ、g̃ は [e, 2phi−e] ⊆ [0, pi/4]
  で増加 (T2g)、2phi−e > e ⟺ phi > e。ε=−1: 2sin(2phi+e)・g̃(2phi) > Δ、
  sin は [2phi, 2phi+e] ⊆ [0, pi/6] で増加 (T2h)、g̃(2phi) > g̃(e))。
  (m,n) ∈ {(3,2),(2,3)} は下記の等号強制。

等号強制 (s 非依存): {m,n} = {3,2} のとき
box >= Q(β_maxA, β_maxB) >= g̃(min(σ_m,σ_n)) − f̃(max(σ_m,σ_n))
= g̃(σ2) − f̃(σ3) = [X] 2 sin2phi・g̃(e) = Δ
(g̃ は [0, pi/4] で狭義増加、f̃ は狭義減少、min/max(β_max) >= min/max(σ_m,σ_n))。
box <= Δ と合わせて全て等号となり、狭義単調性より
min(β_maxA, β_maxB) = σ2 かつ max(β_maxA, β_maxB) = σ3。
3 点側の max β = σ2 なら 3 本が {p1,p2} (β <= σ2 の rung は p1,p2 のみ) に
収まり矛盾。よって 3 点側 max = σ3、β <= σ3 の rung は {p1,p2,p3} のみ
(σ4 > σ3: 2phi > (1+ε)e) なので 3 点側 = {p1,p2,p3}、
2 点側 = {p1,p2}。A = Pa 側が 3 点側なら S = T−、B 側なら T+。∎

**C0 (rung 0 込み)**: Δ < 1 (T2a) と窓補題で Pb/Pc/q0' 排除、
Pa/Pd@r は f̃_r <= Δ − 1 < 0 ⟹ β_r > pi/4 ⟹ 低 rung 2rphi < pi/4
(高 rung は 2kphi <= 2pi/3 < 3pi/4、T2i)。低 rung では
f̃_r = sin2rphi − cos2rphi、d(r) := 1 + f̃_r = 1 − cos2rphi + sin2rphi は
2rphi ∈ (0, pi/4] で増加。d(1) = 1 − cos2phi + sin2phi <= 2sin2phi <= Δ
(1 <= cos2phi + sin2phi、cos e + sin e >= 1)。d(2) > Δ:
1 − cos4phi + sin4phi >= 8phi² − (32/3)phi⁴ + 4phi − (32/3)phi³
(1 − cos x >= x²/2 − x⁴/24、sin x >= x − x³/6、x = 4phi <= 4pi/15 < pi/2)
なので d(2) − Δ+ >= 1 + phi²(6 − (32/3)phi − (32/3)phi²) > 0 (T2b)。
r >= 3 ⟹ d(r) >= d(2) > Δ。よって候補 {q0, Pa@1, Pd@1} の 3 点 < 5。
不可。(K2680 と同一、評価点のみ pi/35 → pi/15。)

## 5. s = 6 (phi ∈ (pi/13, pi/11]) のケース解析

s = 6 では Δ <= Δmax6 ≈ 1.2247 で Δ < 1 が失効する。代わりに:

- **Δ < 2** (T1a)、**Δ >= 2sin(2pi/13) > √2 − 1** (T1h)。

**§7.2 (Pa/Pc 混在)**: v-span >= 2 > Δ (Δ < 2)。同じ。不可。

**C1/C2 (同型 5 点)**: k = 4 < 5 本の相異なる rung が取れない。構造的不可能。

**C5a ({Pb,Pc} 混在、{Pa,Pd} は σ 像) [新規論法]**:
A := Pc 側 rung 集合 (m >= 1)、B := Pb 側 (n >= 1)、m + n = 5。
交差対 (a,b) ∈ A×B について u(Pc@a) = −f̃_a、u(Pb@b) = g̃_b >= 1、
v(Pc@a) = −g̃_a、v(Pb@b) = f̃_b より

  u-span >= g̃_b + f̃_a、v-span >= g̃_a + f̃_b。

box <= Δ なら全ての a ∈ A で f̃_a <= Δ − g̃_b <= Δ − 1 <= Δmax6 − 1、
全ての b ∈ B で f̃_b <= Δ − 1。ここで (f̃ は [0, pi/2] で減少):

- rung 3 (= p1、β = e <= pi/22): f̃(e) >= f̃(pi/22) > Δmax6 − 1 (**T1g**)。
- rung 2 (β = 2phi − e <= 2pi/11): f̃(2phi−e) >= f̃(2pi/11) > Δmax6 − 1 (**T1i**)。

よって A ⊆ {1,4} かつ B ⊆ {1,4}。rung は 2 本しか残らず
|A| <= 2、|B| <= 2 ⟹ m + n <= 4 < 5。矛盾。不可。
(この論法は Δ < 1 を使わず、窓の閾値を Δmax6 − 1 に置き換えた点が
K2680 との差分。σ 像の {Pa,Pd} も同じ。)

**C5b ({Pa,Pb} 混在、{Pc,Pd} は ν 像)**: 交差対 Q の閉形式はそのまま。
s = 6 では β >= pi/4 の rung は rung 1 のみ
(β1 = 4phi − εe >= 7pi/26 > pi/4 (T3h)、他は 2phi + e <= 5pi/22 < pi/4 (T3b))。

(i) **max(β_maxA, β_maxB) >= pi/4**: 該当 rung は rung 1。
WLOG 1 ∈ A (σ 対称)。

- (i-b) 1 ∈ A ∩ B: Pa@1, Pb@1 ∈ S で
  u-span >= g̃1 − f̃1 = 2 sin β1 >= 2 sin(7pi/26) > Δmax6 (**T1f**)。不可。
- (i-a) B 側に rung 1 なし: B ⊆ {p1,p2,p3} (β < pi/4 はこの 3 rung)、
  n = |B| ∈ {1,2,3}、β_maxB >= σ_n。
  box >= Q(β1, β_maxB) = g̃(β_maxB) − f̃(β1) >= g̃(β_maxB) (f̃(β1) <= f̃(pi/4) = 0)。
  - n ∈ {2,3}: g̃(β_maxB) >= g̃(σ2) = g̃(2phi−e) >= g̃(3pi/26) > Δmax6
    (2phi − e >= 1.5phi > 3pi/26、g̃ は [0, pi/4] で増加、T3k/T3l) (**T1e**)。不可。
  - n = 1: B = {b}。β_b >= σ2 なら上と同じ。β_b = e のとき
    box >= Q(β1, e) = [X] 2 sin((β1+e)/2)・g̃((β1−e)/2):
    ε=+1: = 2 sin2phi・g̃(2phi−e) > 2 sin2phi・g̃(e) = Δ
    (g̃(2phi−e) > g̃(e) ⟺ 2phi−e > e ⟺ phi > e、両方 [0, pi/4] (T3a))。
    ε=−1: = 2 sin(2phi+e)・g̃(2phi) > Δ
    (sin(2phi+e) > sin2phi (2phi+e <= 5pi/22 < pi/2、T3c)、g̃(2phi) > g̃(e) (T3a))。
    いずれも box > Δ 厳密。不可。

(ii) **両方 < pi/4**: s = 6 では σ4 = β1 > pi/4 必発 (T3h) なので
(m,n) = (1,4)/(4,1) は case (ii) で矛盾 (4 点側の max β >= σ4 >= pi/4)。
|m|,|n| <= 3 と m + n = 5 より {m,n} = {3,2}。§4 の等号強制がそのまま
動き (β_maxA >= σ_m は m 本の相異なる β < pi/4、σ4 > pi/4 より m <= 3 で
昇順 m 番目 = σ_m)、T± 以外不可。∎

**C0 (rung 0 込み) [新規解析]**: q0 ∈ S、box <= Δ。
窓: u(q0) = −1、v(q0) = 1 より u ∈ [−1−Δ, Δ−1]、v ∈ [1−Δ, 1+Δ]。

- Pb@r: u = g̃_r >= 1 > Δ − 1 (Δ < 2、**T1a**)。排除。
- Pc@r: v = −g̃_r <= −1 < 1 − Δ (Δ < 2)。排除。
- q0': u = 1 > Δ − 1。排除。
- Pa@r: u = f̃_r <= Δ − 1 が必要 (f̃_r >= −1 >= −1−Δ は自明)。
  v = g̃_r <= 1 + Δ は g̃_r <= √2 <= 1 + Δ (Δ >= √2 − 1、**T1h**) で自動。
- Pd@r: v = −f̃_r >= 1 − Δ ⟺ f̃_r <= Δ − 1 (Pa と同値)、
  u = −g̃_r >= −1−Δ ⟺ g̃_r <= 1 + Δ (自動)。

よって候補は f̃_r <= Δ − 1 を満たす Pa@r / Pd@r のみ。rung 3 は
f̃(e) >= f̃(pi/22) > Δmax6 − 1 (**T1g**) で、rung 2 は
f̃(2phi−e) >= f̃(2pi/11) > Δmax6 − 1 (**T1i**) で除外。
残るのは rung 1 (f̃1 ∈ [−0.676, −0.086]) と rung 4
(f̃4 = f̃(2phi+e) ∈ [0.101, 0.421]、Δ − 1 <= 0.2247 との交差あり)。
候補は 4 点 {A1, D1, A4, D4} (Ar := Pa@rung r、Dr := Pd@rung r)。

S = {q0} + 候補から 4 点 = {q0, A1, D1, A4, D4} (一通り)。
この S は対 (A4, D4) を含み、

  u-span >= |u(A4) − u(D4)| = f̃4 + g̃4 = 2cos(β4) = 2cos(2phi+e)
  >= 2cos(2.5phi) >= 2cos(5pi/22) > Δmax6 >= Δ    (**T1c**)

(2phi + e <= 2.5phi <= 5pi/22 < pi/2、cos は減少)。よって box > Δ で
C0 は不可。∎

(参考 [COMPUTED]: c0orbits モードは、窓を f̃_r <= Δ−1 のみで絞った
6 候補 {A1,D1,A2,D2,A4,D4} の 15 部分集合すべてについて
(φ,e,ε) グリッド 161×81×2 で box > Δ を float 確認しており
(min margin/Δ = 0.2347、outputs/c0orbits-s6.json)、
上の 4 候補議論のスーパーセット検証になっている。)

**§7.7 (等号と D = D(T))**: T± の u 値が全正であることは
β_p1, β_p2, β_p3 <= 2.5phi <= 5pi/22 < pi/4 (**T3b**) から K2680 と同じ。
box(T−) = Δ、4 集合の相異なり、D = min box = MΔ = D(T) は
s に依存しない恒等式の列。∎

## 6. 系 SHARP (s >= 6)

inf{minV/D : t 有理、s 偶数 >= 6、k >= 2、P >= 3} = 1。
K2680 §8 と同じ論法: K2678 V-EXCL により各 spot で minV > D = D(T)、
K2679 DENSITY は f(u) = pi/(2 arctan(1/u)) と有理数の稠密性を使い
s 偶数 >= 6 の制限でも同じに動く (K2680 §8 が明記済み)、
本定理が s >= 6 での SHARP-core を閉じたので SHARP が s 偶数 >= 6 で成立。

## 7. 機械検証 [COMPUTED]

- **trig** (outputs/trig-s6.json): 40 check allOK (§3)。決定性 2 回実行
  バイト一致 [OBSERVED]。
- **family 120** (outputs/family-t120.json): 整数 t ∈ [4,120]、s 偶数 >= 6 の
  60 spot (s ∈ {6,8,10,14,16} が 5 spot、s >= 18 が 55 spot)。
  全行で D = D(T) (WD_core = extreme-pair、BigInt 厳密)、等号 4 集合分類、
  minV > D、minV = 2h_{p3} 法則 (LAW)。1930z kit の 60 行と整数欄全一致、
  margin は 1930z 側が k >= 79 で null/0 (double オーバーフロー) の 13 行を
  本 kit が BigInt スケール除算で補完 [OBSERVED]。
- **rational 6 60 6 1000** (outputs/rational-B6-A60.json): B <= 6, A <= 60 の
  94 spot。1930z の 94 spot と同一ドメイン、全行 D = D(T)、1930z 出力と
  t,s,k,P,D_eq_DT 全一致、margin <= 1e-12 rel [OBSERVED]。
- **rational 30 130 6 16** (outputs/rational-newdomain-B30-A130-digest.json):
  新ドメイン 526 spot (s=6:180, 8:131, 10:84, 12:59, 14:41, 16:31)。
  全行 D = D(T)・minV > D・LAW。s=6 の 180 spot は本定理の s=6 主張の
  有限サンプル検証。
- **s24probe 24** (outputs/s24-probe-digest.json): B=1..24 の s ∈ {2,4} 190 spot。
  s=2: 67 行中 0 行、s=4: 123 行中 60 行のみ D = D(T)。
  130/190 が D != D(T)。下界 s >= 6 の計算的支持。
- **c0orbits** (outputs/c0orbits-s6.json): §5 C0 のスーパーセット検証
  (6 候補 15 部分集合、(φ,e,ε) グリッド 161×81×2、min margin/Δ = 0.2347)、
  恒等式 idA-idD 誤差 <= 1e-15、rung 3 は窓に入らない (T1g の float 確認)、
  σ4 > pi/4 常成立 (T3h の float 確認)。
- **決定性**: 全 6 モード 2 回実行バイト一致 [OBSERVED]。
- **交差検証**: 1930z kit (sharp-core-1930z-20261219) の
  family-t120.json・rational-B6-A60.json との照合 (inputs/*-digest.txt、
  FNV-1a 検証済み)。

## 8. 制約と未実施

- repo checkout なし (check.py / build.py 未実施、慣例開示)。
- PC 到達不可 (scheduled task)。GitHub は github_app コネクタ経由。
- 11×11 空盤 UNKNOWN 不変。verdicts 不消費。
- float は s・e・φ の定義値の計算・スペクトル照合・c0orbits グリッドにのみ
  使用し、D・box・等号判定・trig check はすべて厳密 BigInt/有理数。
- [COMPUTED] は有限範囲の厳密検証であり無限族の直接検証ではない。
  s ∈ {2,4} の 130 反例も「s < 6 で定理が偽」の証明ではなく、
  証明対象外であることの計算的支持である。
- 手証明の形式検証 (Lean 等) は未実施。
