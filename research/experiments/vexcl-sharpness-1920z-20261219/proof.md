# V-EXCL 鋭敏性: minV/D の inf は 1 か (fast lane s11, 1920z)

K2678 (1845z) が無条件証明した minV > D (定理 V-EXCL) の**鋭敏性**を調べる。
inf minV/D は 1 に迫れるか、それとも 1+δ の壁があるか。

ラベル規約: [PROVED] = 手証明完備、[COMPUTED] = 有限インスタンスの
全数厳密整数 (BigInt) 検証、[OBSERVED] = 有限実験で見た規則性
(全称主張なし)、[CONJECTURE] = 未証明。

## 0. 結果一覧

1. **[PROVED] 恒等式 β**: β_r := π/2 − ε_r = dist(2rφ, π/2 + πℤ)、
   X_r = M cos β_r、h_r = M sin β_r。
2. **[PROVED] 補題 FAM (family top-3 特定)**: s = round(π/(2φ)) が偶数
   (s ≥ 6)、k = s/2+1 のとき (p1,p2,p3) = (s/2, s/2∓1, s/2±1) が
   β 距離の意味で厳密に特定でき、β_{p2} = 2φ−e、β_{p3} = 2φ+e
   (e = |δ|/2, δ = 2sφ−π, |δ| ≤ φ)。
3. **[PROVED] 法則 LAW**: family spot で
   minV = 2M sin(2φ+e)、D(T) = 2M sin2φ(cos e+sin e)、
   **minV − D(T) = 2M sin e(cos2φ − sin2φ)**、
   gap := minV/D(T) − 1 = sin e(cos2φ−sin2φ)/(sin2φ(cos e+sin e))。
4. **[PROVED] 系 DENSITY**: inf minV/D(T) = 1
   (有理 t > 1, k ≥ 2 上、D(T) は TOP3 構成値)。
5. **[COMPUTED] D = D(T)**: family spot 39/39 (t ≤ 80 偶数,
   k = floor(s/2)+1, 厳密 BigInt) で大域 D が TOP3 構成値 D(T) に一致。
   t = 904 (n=2846), t = 1808 (n=5686) でも float 精度で一致
   (相対差 ≤ 3.4e-14)。gap 法則は t = 904/1808 で厳密 BigInt 照合
   (相対誤差 ≤ 9.1e-10、float φ 精度由来)。
6. **[OBSERVED] レジーム REG**: k = 2..24 × t = 2..40 の P3 551 スポット
   全部で、floor(s/2)+1 ≤ k ≤ s−2 ならば D = D(T) (違反 0)。
   この外では D < D(T) が起こる (327/551; レジーム外でも 64 件は
   D = D(T)。含意は片方向)。崩壊機構: k = s で rung s が
   ε = 2e の準退化 TT rung ((0,±M) の近複製) を生み D が激減。
7. **[CONJECTURE] SHARP**: inf minV/D = 1 (有理 t > 1, k ≥ 2)。
   残るギャップ: レジーム内 (とくに k = s/2+1) での D ≥ D(T) の証明。

## 1. 設定 (K2678 から)

スポット (t, k): t = A/B > 1 有理、φ = atan(B/A)、M = (A²+B²)^k。
rung r (0 ≤ r ≤ k) は複素数 w_r = (A−iB)^{k+r}(A+iB)^{k−r} = M e^{−2irφ}
で、H_r = M cos 2rφ、x_r = −M sin 2rφ。モデル点は
(0, ±M) と (±x_r, ±H_r) (r = 1..k)。
スペクトル: X_r = M|sin 2rφ| = M sin ε_r、h_r = M|cos 2rφ| = M cos ε_r、
ε_r = dist(2rφ, πℤ)。f_r = X_r − h_r、g_r = X_r + h_r。
正 rung ⟺ 2X_r² > M² (補題 SPEC)。ψ_r = X_r/M。
p1, p2, p3 = 正 rung の ψ 上位 3 本。
K2678 補題 TOP3: P ≥ 3 なら minV = 2h_{p3} で、5 点構成 T が
D(T) = max(g₃−f₂, g₂−f₃) < 2h₃ を達成 (D(T) はモデル 5 点部分集合の
値なので D ≤ D(T)、minV > D(T) ≥ D)。

## 2. [PROVED] 恒等式 β

x ∈ [0, π) に対し dist(x, {0, π}) + dist(x, {π/2}) = π/2
(x ≤ π/2 では x + (π/2−x)、x ≥ π/2 では (π−x) + (x−π/2))。
π 周期性より任意の x で
dist(x, πℤ) + dist(x, π/2 + πℤ) = π/2。
よって β_r := π/2 − ε_r = dist(2rφ, π/2 + πℤ) ∈ [0, π/2]。
sin ε_r = cos β_r、cos ε_r = sin β_r より
**X_r = M cos β_r、h_r = M sin β_r**、
f_r = M(cos β_r − sin β_r)、g_r = M(cos β_r + sin β_r)。
ψ_r = cos β_r なので **ψ 順序 = β 逆順序**
(β が小さい rung ほど x 優勢)。正 rung ⟺ β_r < π/4
(cos β > sin β ⟺ β < π/4、境界は Conway–Jones 無理性で排除)。

## 3. [PROVED] 補題 FAM (family top-3 特定)

仮定: s := round(π/(2φ)) が偶数、s ≥ 6、k = s/2+1。
δ := 2sφ − π、e := |δ|/2。丸めより |π/(2φ) − s| ≤ 1/2 なので
|δ| ≤ φ、e ≤ φ/2。s ≥ 6 より π/(2φ) ≥ 5.5、φ ≤ π/11。

(a) **窓**: r ≤ k = s/2+1 に対し
2rφ ≤ (s+2)φ = sφ + 2φ ≤ π/2 + e + 2φ ≤ π/2 + (5/2)φ
≤ π/2 + 5π/22 < π。また 2rφ > 0。よって 2rφ ∈ (0, π) であり、
dist(2rφ, π/2+πℤ) = |2rφ − π/2|
(|2rφ − 3π/2| = 3π/2 − 2rφ > π/2 ≥ |2rφ − π/2| による)。
**β_r = |2rφ − π/2|** (r ≤ k)。

(b) **top-3 特定**: 2rφ は r とともに刻み 2φ で増加し、
r = s/2 で π/2 に最も近い (距離 e)。隣は r = s/2 ± 1 で
β = 2φ ∓ δ/2、すなわち **β_{s/2−1} と β_{s/2+1} は {2φ−e, 2φ+e}**
(δ > 0 なら β_{s/2−1} = 2φ−e、β_{s/2+1} = 2φ+e、δ < 0 なら逆)。
それ以外 (r ≤ s/2−2) は
β_r = π/2 − 2rφ ≥ π/2 − (s−4)φ = 4φ − δ/2 ≥ 4φ − e > 2φ + e
(φ > e による)。r = s/2+1 はこれで全 rung。
よって β の下位 3 本は厳密に {s/2−1, s/2, s/2+1} で
**p1 = s/2、β_{p2} = 2φ−e、β_{p3} = 2φ+e**。

(c) **正 rung**: β_{p3} = 2φ+e ≤ (5/2)φ ≤ 5π/22 < π/4 なので
3 本とも正 rung、P ≥ 3。他の rung は β > β_{p3} なので ψ が
p3 未満 (または負 rung)。よって (b) の 3 本が正 rung の ψ 上位 3 本。∎

## 4. [PROVED] 法則 LAW

補題 FAM のもとで (K2678 補題 TOP3 の minV = 2h_{p3} を使用):

minV = 2h_{p3} = 2M sin(2φ+e)。

D(T) = max(g₃−f₂, g₂−f₃)。§2 の閉形式で
g₃−f₂ = M[(cos β₃+sin β₃) − (cos β₂−sin β₂)]
      = M[cos(2φ+e)−cos(2φ−e) + sin(2φ+e)+sin(2φ−e)]
      = M[−2 sin2φ sin e + 2 sin2φ cos e] = 2M sin2φ(cos e − sin e)、
g₂−f₃ = M[(cos β₂+sin β₂) − (cos β₃−sin β₃)]
      = M[cos(2φ−e)−cos(2φ+e) + sin(2φ−e)+sin(2φ+e)]
      = M[2 sin2φ sin e + 2 sin2φ cos e] = 2M sin2φ(cos e + sin e)。
e > 0 なので max は g₂−f₃ 枝:
**D(T) = 2M sin2φ(cos e + sin e)**。

差: sin(2φ+e) = sin2φ cos e + cos2φ sin e より
**minV − D(T) = 2M[sin(2φ+e) − sin2φ(cos e+sin e)]
             = 2M sin e(cos2φ − sin2φ)**。
φ ≤ π/11 < π/8 なので 2φ < π/4、cos2φ > sin2φ、**minV > D(T)**
(K2678 の不等式の family における独立再導出)。

gap := minV/D(T) − 1 = **sin e(cos2φ−sin2φ)/(sin2φ(cos e+sin e))**
≈ e·cot2φ ≈ e/(2φ) (e → 0)。∎

**[COMPUTED] 機械照合** (outputs/law.json): t ∈ {14, 28, 42, 56, 70}
(s = 22, 44, 66, 88, 110)、k = s/2+2 の 5 スポットで厳密 BigInt の
minV・D(T)・D を直接計算し、minV = 2h_{p3} ✓、D = D(T) ✓、
gapExact vs 法則 gap の相対誤差 ≤ 4e-13 ✓ (lawRelErr 参照)。

## 5. [PROVED] 系 DENSITY: inf minV/D(T) = 1

f(u) := π/(2 arctan(1/u)) は u ∈ (1, ∞) で連続・狭義単調増加で
値域 (2, ∞) (u → 1⁺ で 2、u → ∞ で ∞)。

任意の ε > 0 を取る。偶数 s ≥ 6 で s > 2/ε·...(下で選ぶ) とし、
f(u*) = s なる u* ∈ (1, ∞) をとる (中間値定理)。
有理数の稠密性と f の連続性から、|f(t) − s| < 1/2 かつ
|f(t) − s| < η (任意指定の η > 0) なる有理 t > 1 が取れる。
このとき s = round(f(t)) (偶数)、k = s/2+1 は整数 ≥ 4、
e = |δ|/2 = φ|f(t) − s| < φη → 0 (η → 0)。
法則 LAW の gap 公式は (φ, e) について連続で e = 0 で 0 なので、
η → 0 で gap(t) → 0。よって
**inf{minV/D(T) : t ∈ ℚ, t > 1, k = s/2+1} = 1**。∎

注意: D(T) は構成値 (D の上界) なので、これだけでは inf minV/D = 1
は言えない。D 側は §6–7 の実験と予想に残る。

## 6. [COMPUTED] family spot での D = D(T)

- **sweep** (outputs/sweep.json): 偶数 t ∈ {4, ..., 80}、
  k = floor(s/2)+1 の 39 スポット (s 偶数 18、s 奇数 21 — 偶数 t
  でも s は奇数になり得る: t=8 では s=13)。**全 39 スポットで
  D = D(T) (厳密 BigInt)**。s 偶数の 18 スポットでは gap が法則と
  1e-12 以内で一致。最接近は (k,t) = (23,28)・(24,28) の 1.000459
  (K2678 grid の最接近値と一致)。
- **bigspot** (outputs/bigspot.json): t = 904 (s = 1420, k = 711,
  n = 2846) と t = 1808 (s = 2840, k = 1421, n = 5686)。
  family 構成 (p1 = s/2, {p2,p3} = {s/2±1}) は厳密 BigInt スペクトル
  整列で確認 ✓。D = D(T) は float (正規化モデル) で相対差 ≤ 3.4e-14
  ✓。minV/D(T) の gap は厳密 BigInt で 2.2880e-4・2.4196e-5、
  法則との相対誤差 ≤ 9.1e-10 (float φ の精度由来) ✓。
- **kscan** (outputs/kscan.json): t = 14 (s = 22) で k = 12..21 の
  全範囲で D = D(T) かつ gap 同一 (0.012095...)、k = 22 = s で崩壊
  (D < D(T)、gap 0.79 に跳躍)。崩壊機構: rung s は 2sφ ≈ π なので
  ε_s = 2e の**準退化 TT rung** — 点 (±X_s, ±h_s) ≈ (0, ±M) は
  rung 0 の点の近複製で、これを含む 5 点集合が D を激減させる。

## 7. [OBSERVED] レジーム REG と [CONJECTURE] SHARP

**regime** (outputs/regime.json): k = 2..24 × t = 2..40 の P3 スポット
551 個全部で予測「floor(s/2)+1 ≤ k ≤ s−2 ⟹ D = D(T)」を検定:
**違反 0** (レジーム内 160 スポットすべて D = D(T)、厳密 BigInt)。
片方向の含意であり、レジーム外でも D = D(T) は 64 件起こる
(逆は不成立。初期予測 k ≤ s−1 では 7 件の違反がすべて k = s−1 で
発生し、上界を s−2 に修正すると無違反化)。

**census** (outputs/census.json): 同 551 スポットの minV/D マージン:
最小は (23,28), (24,28) の 4.5915e-4 (family 記録)、次点は
(k,t) = (5,5), (6,5) の 0.0116。family 記録帯以外ではマージン ≥ 0.0116。
D(T) が大域 D と一致しない 327 スポットでも minV/D − 1 ≥ 4.59e-4
は不変 (D < D(T) は minV/D を悪化させない — D が小さいほど
minV/D は大きくなるため、鋭敏性の下から支えるのは D の大きい側)。

**[CONJECTURE] SHARP**: inf{minV/D : t ∈ ℚ, t > 1, k ≥ 2} = 1。
根拠: (i) 系 DENSITY で inf minV/D(T) = 1 [PROVED]、
(ii) family spot で D = D(T) が t ≤ 80 厳密 39/39・t = 904/1808
float・レジーム REG で無違反 [COMPUTED/OBSERVED]、
(iii) 記録系列 (outputs/predict.json, 法則予測):
t = 28: 1.000459 (厳密検証済) → 904: 1.0002288 (float D=D(T) 検証)
→ 1808: 1.0000242 → 66430: 1.0000016 → 729826: 1.000000065
(D = D(T) 未検証、法則 gap のみ)。
残る課題: **レジーム内で D ≥ D(T) を証明する** (競合 5 点集合の
ケース解析。§6 の崩壊機構はレジーム境界の外なので、レジーム内
では rung 0..s−2 のみで、準退化 rung が存在しないことが使える)。

**算術的機構 (漸近的導出、参考)**: t = 2m では
δ ≈ 2(πm + π/(12m) − s)/t (atan 展開 φ = 1/t − 1/(3t³) の補正込み)、
gap ≈ ½|πm + π/(12m) − s|。よって記録は「πm + π/(12m) が偶数に
近い m」で生じ、大 m では π の収束分数の分母 (偶数分子) が支配:
m = 7 (22/7)、33215 (104348/33215)、364913 (1146408/364913)。
m = 14 は 22/7 の 2 倍スケール。小 m では atan 補正 (π/(12m)) が
効く (m = 14 で残差 0.001 → gap 4.6e-4 ✓)。

## 8. 11×11 への接続

family 記録帯 (t ≈ 28, k ≈ 23..24) は K2678 の sparse failure 探索の
優先帯と一致 (「minV/D 最接近 = P3 帯の t ≈ 28」)。レジーム REG の
結果は「k ≤ s−2 では TOP3 構成が大域最適」を示すので、この帯の
failure 探索では D の評価を D(T) の閉形式 (法則 LAW) で代替でき、
WD_core の O(n³) を省ける枝刈りになる。崩壊機構 (k = s の準退化
TT rung) は k が大きい sparse 探索で D が急落する理由の説明にもなる。

## 9. 制約 (慣例開示)

repo checkout なし (check.py/build.py 未実施)。PC 到達不可
(scheduled task)。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
[COMPUTED] は有限範囲 (t ≤ 1808) の厳密検証で全称ではない。
bigspot の D = D(T) は float 精度 (1e-14) で family 構成と gap は
厳密 BigInt。手証明 (§2–5) は本ファイル全文。

## 7bis. [OBSERVED] near-miss 全列挙 (競合空間の完全分類)

outputs/nearmiss.json (mode nearmiss, float・枝刈り全列挙):
(23,28) (n=94) と (13,14) (n=54) で box ≤ 1.02·D(T) の 5 点集合は
**それぞれ 12 個のみ**:

- 4 個 = TOP3 構成 T = {p1×2, p2×2, p3×1} の符号変形
  (box = D(T) 厳密、D = D(T) と整合)。
- 8 個 = 鏡像構造 {p3×2, p1×2, p2×1}・{p3×2, p1×1, p2×2} の符号変形
  (box = minV = 2h_{p3})。

すなわち family spot では **D と minV の間に box を持つ 5 点集合は
存在せず**、2 番目に小さい box は minV である ([OBSERVED]、
t=28・t=14 で確認)。SHARP 証明 (レジーム内 D ≥ D(T)) の戦略:
u 値の並び (f₄, f₃, f₂, f₁, g₁, g₂, g₃, ...) で長さ < D(T) の窓が
5 点を含むのは [f₂, g₃] 周辺のみであることを示し、そこでの
v 窓のケース解析で box ≥ D(T) を閉じる。競合は T と鏡像の
2 構造のみ。
