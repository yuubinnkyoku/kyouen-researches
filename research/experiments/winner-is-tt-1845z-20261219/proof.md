# winner-is-TT 無条件証明 (1845Z fast lane s11)

claim: 2026-12-19-1845z-winner-is-tt-claim / kit: winner-is-tt-1845z-20261219

本書は以下の手証明と、機械検証 (scripts/wtt_verify.js、全数・厳密整数
BigInt・決定性 2 回バイト一致) の結果を記録する。

- 補題 SPEC (ψ スペクトル閉形式・正負 rung の特徴づけ) [PROVED]
- 命題 HPR/VPR (H/V-config rung 集合の予測) [PROVED]
- 補題 TOP3 (P ≥ 3 で minV = 2h_{p3} > D) [PROVED]
- 補題 2P (P = 2 ∧ N ≥ 2 で minV > minTT_H ≥ D) [PROVED]
- 補題 K3V (k = 3: P ≤ 2、V-config ⟺ t ∈ (1+√2, 2+√3)、そこは V-only) [PROVED]
- 構成 VXC (V-only 領域で minV > D の 5 点構成) [PROVED]
- 定理 V-EXCL (全スポットで minV > D — K2677 開放問題を解決) [PROVED]
- 定理 WTT (winner-is-TT、有理 t > 1 の全 k-ladder で無条件成立) [PROVED]
- 系 VFR (V-only 領域は failure-free) [PROVED]
- 補題 C3X (C3 failure 窓と V-only 領域の交差なし) [PROVED]

前提: K2677 (補題 PC・系 PC1・定理 EQ・定理 RED・系 k2・命題 T2V/VP)、
K2646 (定理 C3)、K2649 (モデル座標系・φ/π 無理性)。

## 1. 記法・前提 (K2677 から継承)

モデル・記号は 1815z proof.md §1 と同一。t = A/B > 1 有理、
φ = arctan(B/A)、rung r の座標 H_r + i·x_r = (A−iB)^{k+r}(A+iB)^{k−r}、
|H_r + i x_r| = M = (A²+B²)^k = H₀。X_r = |x_r|、h_r = |H_r|、
f_r = X_r − h_r、g_r = X_r + h_r。ε_r := dist(2rφ, πℤ) ∈ [0, π/2] とおくと
X_r = M sin ε_r、h_r = M cos ε_r (1815z §1)。φ/π ∉ ℚ (Conway–Jones)、
cross-rung 一致の排除、軸平行ペアは同 rung 水平/垂直のみ — すべて K2677
から継承。P = 正 rung 数 (X > h)、N = 負 rung 数、P + N = k。

**ψ_r := ε_r − π/4 ∈ [−π/4, π/4]**。本書で頻用する閉形式:

  X_r = M sin(ψ_r + π/4),  h_r = M cos(ψ_r + π/4),
  f_r = X_r − h_r = M√2·sin ψ_r,  g_r = X_r + h_r = M√2·cos ψ_r.

## 2. 補題 SPEC [PROVED]

**主張** (有理 t > 1、任意 k ≥ 2):

(a) rung r が正 (X_r > h_r) ⟺ 2X_r² > M²。境界 2X_r² = M² は生じない。
    実際 ψ ∈ (−π/4, π/4) は開区間である (両端点も φ/π ∈ ℚ を強制)。

(b) X = M sin(ψ+π/4) は ψ に関して狭義単調増加 → **X 順序 = ψ 順序**。
    f = M√2 sinψ は全 rung で X 順序狭義増加。
    g = M√2 cosψ は正 rung 間 (ψ ∈ (0, π/4)) で X 順序狭義減少。
    h = M cos(ψ+π/4) は全 rung で X 順序狭義減少 (負 rung 間でも)。

(c) 負 rung (ψ < 0): h > X、h > M/√2。正 rung (ψ > 0): X > M/√2、
    h < M/√2。よって任意の負 rung n と正 rung p で
    X_n < M/√2 < X_p かつ h_p < M/√2 < h_n。

**証明** (a) X > h ⟺ sinε > cosε ⟺ ε > π/4 ⟺ sin²ε > 1/2 ⟺ 2X² > M²。
境界 ε = π/4 は 2rφ ≡ ±π/4 (mod π)、端点 ε = π/2 (ψ = π/4, h = 0) は
2rφ ≡ π/2 (mod π) — いずれも φ/π ∈ ℚ を強制し、Conway–Jones 無理性で排除。
(b) dX/dψ = M cos(ψ+π/4) > 0 (ψ+π/4 ∈ (0, π/2))。df/dψ = M√2 cosψ > 0。
dg/dψ = −M√2 sinψ < 0 on (0, π/4)。dh/dψ = −M sin(ψ+π/4) < 0 on (−π/4, π/4)。
(c) ψ < 0 ⟺ ψ+π/4 < π/4 ⟺ cos > sin ⟺ h > X。h > X ∧ X²+h² = M² より
h > M/√2 > X。正 rung は鏡像。∎

**機械検証 [COMPUTED]**: grid 897 スポット全 rung で pythag・境界 0・
f_mono・pos_g_dec・pos_h_dec・neg_h_dec・neg_h_gt_X 違反 0 件。
crosscheck 429 スポットで H₀ = M・X²+h² = M² 再検証。

## 3. 命題 HPR・VPR (config rung 予測) [PROVED]

K2677 定理 EQ より、H-config rung = partner を持つ rung
{R : ∃r ≠ R, f_r ≤ f_R ∧ g_r ≤ g_R}、V-config rung =
{R : #{c ≠ R: f_c ≥ f_R ∧ g_c ≤ g_R} ≥ 2}。補題 SPEC の閉形式のみから:

**HPR**: H-config rung 集合 = {正 R: ∃負 c, g_c ≤ g_R} ∪ {負 R: ∃c ≠ R, f_c ≤ f_R}。
**VPR**: V-config rung 集合 = {正 R: #{c ≠ R: f_c ≥ f_R} ≥ 2} ∪
{負 R: #{正 c: f_c ≥ −f_R} ≥ 2}。

**証明** HPR: R 正 (f_R > 0) のとき c 正なら f_c ≤ f_R ⟺ ψ_c ≤ ψ_R、
g_c ≤ g_R ⟺ |ψ_c| ≥ |ψ_R| (cos は偶関数で |ψ| 増加に従い減少)。
ψ_c ≤ −ψ_R < 0 は c 正 (ψ_c > 0) と矛盾し、ψ_c ≥ ψ_R ∧ ψ_c ≤ ψ_R は
c = R (排除)。よって c は負のみ可能で、f_c < 0 < f_R は自動 → 残る条件は
g_c ≤ g_R。R 負 (f_R < 0) のとき f_c ≤ f_R < 0 から c も負。ψ_c ≤ ψ_R < 0
なら |ψ_c| ≥ |ψ_R| ⟹ g_c = M√2 cosψ_c ≤ M√2 cosψ_R = g_R は自動 →
残る条件は f_c ≤ f_R。
VPR: R 正なら f_c ≥ f_R > 0 から c 正。f_c ≥ f_R ⟺ ψ_c ≥ ψ_R、
g_c ≤ g_R ⟺ |ψ_c| ≥ |ψ_R| ⟺ ψ_c ≥ ψ_R (両正) — f 条件で自動。
R 負なら c 負は f_c ≥ f_R ⟺ ψ_c ≥ ψ_R かつ g_c ≤ g_R ⟺ |ψ_c| ≥ |ψ_R| ⟺
ψ_c ≤ ψ_R (両負) で ψ_c = ψ_R ⟹ c = R (排除)。c 正は f_c > 0 > f_R が自動、
g_c ≤ g_R ⟺ |ψ_c| ≥ |ψ_R| ⟺ ψ_c ≥ −ψ_R ⟺ f_c = M√2 sinψ_c ≥
M√2 sin(−ψ_R) = −f_R。∎

**機械検証 [COMPUTED]**: grid 897 スポットで定義と予測 (Hcfg ≡ Hpred、
Vrungs ≡ Vpred) の不一致 0 件。

## 4. 補題 TOP3: P ≥ 3 [PROVED]

p₁, p₂, p₃ を正 rung の ψ 降順上位 3 本 (ψ_{p₁} > ψ_{p₂} > ψ_{p₃} > 0、
X 降順と同順) とし、f_i, g_i, X_i, h_i は rung p_i の値とする。

**主張**:
(a) minV = 2h_{p₃}。
(b) 5 点集合 T = {(X₁,h₁),(X₁,−h₁),(X₂,h₂),(X₂,−h₂),(X₃,−h₃)} は
  D(T) = max(g₃−f₂, g₂−f₃) < 2h₃。よって minV > D(T) ≥ D。

**証明** (a) VPR より正 R の V-config ⟺「ψ_R より大きな ψ の正 rung が
2 本」で、該当するのは ψ 順 3 番目以下の正 rung のみ。正 rung 間で h は
ψ 減少に従い増加 (補題 SPEC (b)) するので、正 V-config の中で 2h は p₃ で
最小。負 rung の V-config は 2h > M√2 (SPEC (c)) > 2h_{p₃} (正 rung は
h < M/√2)。よって minV = 2h_{p₃}。
(b) T の u = x−y 値は {f₁, g₁, f₂, g₂, g₃}、v = x+y 値は {g₁, f₁, g₂, f₂, f₃}。
正 rung 間の単調性 (SPEC (b)) より f₁ > f₂ > f₃ > 0、g₁ < g₂ < g₃、
h₁ < h₂ < h₃。また任意の正ペア (i, j) で ψ_i + ψ_j < π/2 より
f_j < g_i (sinψ_j < cosψ_i)。よって:
- max u = g₃ (g₃ > g₂ > g₁ > f₂、g₃ > f₁: ψ₁ < π/4 < π/2−ψ₃)、
  min u = f₂ (f₂ < f₁、f₂ < g₂、f₂ < g₃、f₂ < g₁: ψ₁+ψ₂ < π/2)
  → uspan = g₃ − f₂。
- max v = g₂ (g₂ > g₁、g₂ > f₁: ψ₁+ψ₂ < π/2、g₂ > f₂ > f₃)、
  min v = f₃ → vspan = g₂ − f₃。
D(T) = max(uspan, vspan) = max(g₃−f₂, g₂−f₃)。
不等式 (2 行):
- g₃ − f₂ < 2h₃ ⟺ X₃ + h₂ < X₂ + h₃ — X₃ < X₂ かつ h₂ < h₃ で真。
- g₂ − f₃ < 2h₃ ⟺ X₂ + h₂ < X₃ + h₃ ⟺ g₂ < g₃ — 正 rung 間の g 狭義減少で真。
T はモデルの 5 点部分集合なので D ≤ D(T) < 2h₃ = minV。∎

**機械検証 [COMPUTED]**: grid 551 P3 スポットすべてで minV = 2h_{p₃}・
D(T) = max(g₃−f₂, g₂−f₃) (構成 formula 一致)・D(T) < minV・D ≤ D(T)。
minV/D 最接近は (23,28), (24,28) の 1.00046 (両方 P3 ケース —
TOP3 のマージンが最も薄い帯)。

## 5. 補題 2P: P = 2 ∧ N ≥ 2 [PROVED]

負 rung を ψ 昇順 (X 昇順) に n₁ (最深), n₂, … とする。

**主張**:
(a) minTT_H = 2X_{n₂}。
(b) 正 rung は V-config を持たない。
(c) V-config が存在するなら minV = 2h_{n*} > minTT_H
  (n* = V-config 負 rungの ψ 最大)。よって minV > minTT_H ≥ D。

**証明** (a) HPR より H-config 負 rung = {n₂, n₃, …}: n₁ は全体の ψ 最小
なので f_c ≤ f_{n₁} なる c は存在せず、n_j (j ≥ 2) は c = n₁ で成立。
負 rung は X < M/√2、正 rung は X > M/√2 (SPEC (c)) なので、H-config rung
の 2X 最小は 2X_{n₂} (負 rung 間で X 昇順)。
(b) VPR: 正 R の V-config は「ψ_R 以上の正 rung 2 本」を要求するが
P = 2 では p₁ は 0 本、p₂ は 1 本 (負 rung は f < 0 < f_R で数に入らない)。
(c) VPR より V-config 負 rung の partner は正 rung のみ。2h は負 rung 間で
ψ 増加に従い減少 (SPEC (b): h の X 順序狭義減少) するので
minV = 2h_{n*} (n* = V-config 負 rung の ψ 最大 = X 最大)。
h_{n*} > X_{n₂}: sin(ψ_{n₂}+π/4) = cos(π/4−ψ_{n₂}) なので
cos(ψ_{n*}+π/4) > cos(π/4−ψ_{n₂}) ⟺ (両角 ∈ (0, π/2) で cos 狭義減少)
ψ_{n*}+π/4 < π/4−ψ_{n₂} ⟺ ψ_{n*}+ψ_{n₂} < 0 — 両負ゆえ真。
最後に (n₁, n₂) は (T1) を満たすタイである: f_{n₁} < f_{n₂} は明らか、
g_{n₁} ≤ g_{n₂} ⟺ |ψ_{n₁}| ≥ |ψ_{n₂}| ✓ (n₁ が最深)。よって TT クラスター
{同側 rung-0 点, pair@n₁, pair@n₂} は値 2X_{n₂} の H 型等号部分集合
(K2677 定理 EQ) で、D ≤ 2X_{n₂} = minTT_H。∎

**機械検証 [COMPUTED]**: grid 39 P2N2 スポットすべてで
minTT_H = 2X_{n₂}・正 rung V-config 0・minV = 2h_{n*} > minTT_H ≥ D。

## 6. 補題 K3V: k = 3 [PROVED]

θ := 2φ mod π ∈ (0, π/2) (φ ∈ (0, π/4))、ε_r = dist(rθ, πℤ) とする。

**主張**:
(a) P ≤ 2。
(b) V-config が存在 ⟺ θ ∈ (π/6, π/4) ⟺ φ ∈ (π/12, π/8) ⟺
  t ∈ (1+√2, 2+√3) (tan(π/8) = √2−1 = 1/(1+√2)、tan(π/12) = 2−√3 = 1/(2+√3))。
(c) その領域では neg = {1}、pos = {2, 3} で H-config rung は空 (V-only)。

**証明** (a) P = 3 と仮定。ε₁ > π/4 ⟺ θ ∈ (π/4, π/2)。このとき
2θ ∈ (π/2, π) で ε₂ = π−2θ > π/4 ⟺ θ < 3π/8。3θ ∈ (3π/4, 9π/8):
θ ∈ (π/4, π/3) なら ε₃ = π−3θ ∈ (0, π/4)、θ ∈ [π/3, 3π/8) なら
ε₃ = 3θ−π ∈ [0, π/8) — いずれも rung 3 は負で矛盾。θ = π/2 は ε₂ = 0。
(b) (a) と VPR より、V-config は「負 R 1 本 + その上位に正 2 本」型のみ
(正 R は上位正 2 本を要求)。neg の候補で場合分け:
- neg = 1 (⟺ θ ∈ (π/8, π/4)、ε₁ = θ < π/4、ε₂ = 2θ > π/4、
  ε₃ = 3θ (3θ ≤ π/2) or π−3θ > π/4): V-config ⟺ f_{p₂} ≥ −f₁
  ⟺ ε_{p₂} + ε₁ ≥ π/2 (VPR・閉形式)。θ ∈ (π/8, π/6]: p₂ = 2 (2θ < 3θ)、
  条件 3θ ≥ π/2 は θ < π/6 で不成立。θ ∈ (π/6, π/5): p₂ = 2、
  条件 3θ ≥ π/2 ✓。θ ∈ (π/5, π/4): p₂ = 3 (π−3θ < 2θ)、
  条件 (π−3θ)+θ = π−2θ ≥ π/2 ⟺ θ ≤ π/4 ✓。
  よって neg=1 型の V-config ⟺ θ ∈ (π/6, π/4)。
- neg = 2 (⟺ θ ∈ (5π/12, π/2)): ε₁ = θ、ε₂ = π−2θ、ε₃ = 3θ−π、
  p₂ = 3 (3θ−π < θ ⟺ θ < π/2)。条件 ε₃+ε₂ = θ ≥ π/2 — 不成立。
- neg = 3 (⟺ θ ∈ (π/4, 3π/8)): θ ∈ (π/4, π/3) では ε₃ = π−3θ、
  条件 ε₁+ε₃ = π−2θ ≥ π/2 ⟺ θ ≤ π/4 — 反。θ ∈ [π/3, 3π/8) では
  ε₃ = 3θ−π、ε₁+ε₃ = 4θ−π ≥ π/2 ⟺ θ ≥ 5π/16 ✓ だが
  ε₂+ε₃ = θ < π/2 — 反 (partner は 2 本とも必要)。
- θ ≤ π/8 では P ≤ 1 (ε₁, ε₂ < π/4、ε₃ = 3θ ≤ π/2 で θ > π/12 のとき
  正でも 1 本) で V-config 不可 (VPR)。
(c) 領域内: ε₁ = 2φ ∈ (π/6, π/4) → ψ₁ < 0 (rung 1 負)、
ε₂ = 4φ ∈ (π/3, π/2) → 正、ε₃ = π−6φ ∈ (π/4, π/2) → 正。
H-config (HPR): 正 R ∈ {2,3} は g₁ ≤ g_R を要求するが
g₁ ≤ g₂ ⟺ |ψ₁| ≥ ψ₂ ⟺ π/4−2φ ≥ 4φ−π/4 ⟺ φ ≤ π/12 (反)、
g₁ ≤ g₃ ⟺ |ψ₁| ≥ ψ₃ ⟺ π/4−2φ ≥ 3π/4−6φ ⟺ φ ≥ π/8 (反)。
負 R = 1 は f_c ≤ f₁ < 0 を要求するが f₂, f₃ > 0。よって Hcfg = ∅。∎

**機械検証 [COMPUTED]**: vonly モード (k=3 Farey B ≤ 40、1 < t < 10、
gcd(A,B)=1、4409 点): region 述語
(A−B)² > 2B² ∧ A > 2B ∧ (A−2B)² < 3B² (⟺ t ∈ (1+√2, 2+√3)) の両方向 —
region 645 点すべて V-only 構造 (neg={1}, pos={2,3}, Hcfg 空)・minV > D・
failure 0、region 外 3764 点すべて V-config 0、P > 2 は 4409 点で 0 回。
grid でも k=3 は P2N1 3 点 + Vonly 1 点 ((3,3)) のみ。

## 7. 構成 VXC (V-only 領域) と系 VFR [PROVED]

**主張 (VXC)**: V-only 領域 (k = 3, t ∈ (1+√2, 2+√3)) で、
pos の上位 2 本を p₁, p₂ (ψ 降順)、n = rung 1 として、
T₂ = {(X₁,h₁),(X₁,−h₁),(X₂,h₂),(X₂,−h₂),(X_n,−h_n)} は
D(T₂) = max(g_n−f₂, g₂−f_n) < 2h_n = minV。よって minV > D。

**証明** minV = 2h_n: V-config は rung 1 のみ (K3V (b)(c): 正 rung は
P = 2 で不可、負 rung は rung 1 のみ)。
D(T₂): u 値 = {f₁, g₁, f₂, g₂, g_n}、v 値 = {g₁, f₁, g₂, f₂, f_n}。
g_n ≥ g₁, g₂: |ψ_n| = π/4−2φ、ψ₂ = 4φ−π/4、ψ₃ = 3π/4−6φ で
|ψ_n| ≤ ψ₂ ⟺ φ ≥ π/12 ✓、|ψ_n| ≤ ψ₃ ⟺ φ ≤ π/8 ✓ (領域内)。
両方成立するので |ψ_n| ≤ min(ψ₂, ψ₃) ≤ ψ_{p_i} ⟹
cosψ_n ≥ cosψ_{p_i} ⟹ g_n ≥ g_{p_i} (cos は偶関数で |ψ| 増加に減少)。
正 rung 間で ψ₁ > ψ₂ より g₁ < g₂、f₁ > f₂ > 0、f_n < 0、
任意の正ペアで f_j < g_i (ψ_i+ψ_j < π/2)。よって:
- max u = g_n (g_n ≥ g₁ > f₁、g_n ≥ g₂ > f₂)、min u = f₂
  (f₂ < f₁ < g₁、f₂ < g₂ < g_n) → uspan = g_n − f₂。
- max v = g₂ (g₂ > g₁、g₂ > f₁ (ψ₁+ψ₂ < π/2)、g₂ > f₂ > f_n)、
  min v = f_n (f_n < 0 < 他) → vspan = g₂ − f_n。
D(T₂) = max(g_n−f₂, g₂−f_n)。不等式 (2 行):
- g_n − f₂ < 2h_n ⟺ X_n + h₂ < X₂ + h_n — X_n < M/√2 < X₂ かつ
  h₂ < M/√2 < h_n (SPEC (c)) で真。
- g₂ − f_n < 2h_n ⟺ g₂ < g_n ✓ (上記)。
D ≤ D(T₂) < 2h_n = minV。∎

**系 VFR**: V-only 領域に failure は存在しない。
証明: failure なら D-winner は等号部分集合 (K2677 系 PC1)。H 型は
コーナー rung R の partner r (f_r ≤ f_R ∧ g_r ≤ g_R) を要求するが
Hcfg = ∅ (K3V (c))。V 型なら D = D(S) = 2|H_R| ≥ minV > D で矛盾。∎

**機械検証 [COMPUTED]**: vonly region 645 点すべてで D(T₂) formula 一致・
D(T₂) < minV・minV > D・failure 0 (VFR)。grid の Vonly スポット (3,3):
W = 1152、D = 1488、minV = 1600、fail = false。

## 8. 定理 V-EXCL [PROVED] — K2677 開放問題の解決

**主張**: 有理 t > 1、任意 k ≥ 2 の全 k-ladder スポットで、V-config が
存在するなら minV > D (垂直値 2|H_R| は D を達成しない)。

**証明** (場合分け、全ケース):
- P ≥ 3: 補題 TOP3。minV = 2h_{p₃} > D(T) ≥ D。
- P = 2, N ≥ 2: 補題 2P。V-config なしなら自明、あれば
  minV = 2h_{n*} > minTT_H = 2X_{n₂} ≥ D。
- P = 2, N = 1: P + N = k = 3。補題 K3V: V-config は V-only 領域のみ、
  そこでは構成 VXC で minV > D。領域外は V-config なし。
- P = 2, N = 0: k = 2。V-config 不可 (VPR: 正 R は上位正 2 本を、
  負 R は正 partner 2 本を要求するが、負 rung が存在しない)。
- P ≤ 1: VPR より正 R も負 R も V-config 不可 (負 R は正 partner 2 本、
  正 R は上位正 2 本を要求)。
全ケースで minV > D または V-config 不存在。∎

**補題 C3X [PROVED]**: K2646 (定理 C3、全称機械証明済み): k = 3 の
failure は t ∈ (α, β) のみ (α = 1.342923…、β = √(1+2√3/3) = 1.467890…)。
β < 3/2 (2√3/3 < 5/4 ⟺ √3 < 15/8、(15/8)² = 225/64 > 3) < 1+√2。
よって (α, β) ∩ (1+√2, 2+√3) = ∅ — C3 failure 窓と V-only 領域は交わらない。
これは系 VFR と独立に、k = 3 の failure がすべて H 型であることを
C3 側からも保証する (二重の独立経路)。

## 9. 定理 WTT: winner-is-TT 無条件証明 [PROVED]

**主張**: 有理 t > 1 (整数スポット t ≥ 2 を含む)、任意 k ≥ 2 の
k-ladder スポットが failure (W = D) なら、W = D = minTT かつ TT クラスター
{同側 rung-0 点, pair@r, pair@R} は W と D の同時勝者である (tt_winner)。
すなわち winner-is-TT 予想は有理 t > 1 で無条件に成立する。

**証明**: failure とする。任意の D-winner S* は等号部分集合 (K2677 系 PC1)。
K2677 定理 EQ より S* は H 型または V 型。V 型なら
D = D(S*) = 2|H_R| ≥ minV > D (定理 V-EXCL) — 矛盾。よって S* は H 型。
K2677 定理 RED より W = D = minTT かつ TT クラスターは W/D 同時勝者。∎

これにより K2677 が open として残した V-EXCL は解決され (定理 V-EXCL)、
winner-is-TT は無条件証明となった。K2673/K2674 が open と明記した
「非 TT failure の不可能性 (D 側窓理論)」も完全に閉じる
(failure はすべて TT 同時勝者)。

**機械検証 [COMPUTED]**:
- failures モード: 518 census failure (K2672: k=2 t=5..500 の 496 +
  sparse 22) すべてで W = D 再現・tt_winner・RED 証明書 (win-tie クラスター
  の直接スパン = W = D)。k=2 family 496 は V-config 0・すべて P1。
  sparse 22 はすべて P3 ケース (TOP3 帯と整合)。
- grid モード: 897 スポット (k = 2..24 × t = 2..40) で 46 failure
  (k=2 36 + 非 k2 10、非 k2 はすべて P3) すべて tt_winner・RED 証明書。
  minV > D は V-config 存在 572 スポットすべてで成立
  (最接近 (23,28), (24,28): minV/D = 1.00046)。
- vonly モード: k=3 Farey 4409 点で region 述語の両方向・V-only 構造・
  minV > D・failure 不在 (VFR)・領域外 V-config 0・P ≤ 2・
  63 failure はすべて領域外で RED 証明書付き。
- crosscheck モード: WD_core ≡ 全 C(n,5) 列挙 45 ペア・
  Pythagoras/H₀=M 429 スポット。
- anchors モード: 出版アンカー 8/8 (1815z の 7 件 +
  claim アンカー (3,10/7) = 4255440)。

## 10. 検証環境と制約 (慣例開示)

- 検証器は JavaScript (Node v22) 実装・全演算 BigInt 厳密整数・決定性。
  各モード 2 回実行バイト一致。grid モードは sandbox JS 実行 (run()
  直接呼び出し) と native Node CLI 実行のクロス環境バイト一致
  (djb2 = 2002840690, len = 9217) も確認済み。
- モデル機械語 (cipow/rung_coords/model_points/WD_core/tt_ties/
  structure_spans/mags/vconfigs) は 1815z kit paircorner_verify.py
  (モデル機械語の正本) からの verbatim 論理翻訳。crosscheck モードで
  全 C(n,5) 列挙と再照合、anchors モードで出版アンカーと再照合。
  翻訳時に 2 件のバグ (三項演算子の分岐逆転、structure_spans の返り値
  アリティ誤り) を発見・修正済み (出版済み Python キットは無傷)。
- repo checkout なし (scheduled task 環境、PC 到達不可)。
  check.py / build.py 未実施。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- 手証明は本 proof.md に全文。機械検証は証明で使った全称命題の有限
  インスタンス検証であり、証明の代替ではない (ラベル区分: [PROVED]
  手証明、[COMPUTED] 機械検証、[OBSERVED] 観察)。
