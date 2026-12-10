---
id: K2044
title: "3×m・q=5 解供給上界と無条件 δ 上界 — 2V²=U²+W²+8 の解は O(N log²N) 個（(Y,d) パラメータ化 + ρ(d) 因子分解計数の初等証明）、ゆえに N₅=O(m² log²m)・δ ≤ δ₁ = O(log²m/m³)（K1671 の O(1/m²) を無条件に log² を除き m 倍改善）"
kind: proposition
date: 2026-12-10
experiment: research/experiments/three-row-q5-deficiency-ie-20261210/
topics: [rectangles, number-theory, asymptotics, maximal-safe, verification]
aliases: [q5 supply upper bound, q5 unconditional delta bound, 解供給上界]
relations:
- type: extends
  target: K1671
  note: "K1671 の一般上界 δ_q=O(1/m^{q−3})（q=5 では O(1/m²)）を 3×m・q=5 に限れば O(log²m/m³) に無条件改善（log 以外で指数を1改善）。証明は K1671 の IE 枠組みの δ ≤ δ₁（union bound）と本項の N₅ 上界の合成"
- type: depends_on
  target: K2043
  note: "円構造定理（≥5 点円 = 2V²=U²+W²+8 の解テンプレート + 平行移動・5 点円は接線型/境界クリップ型・完全パラメータ化 (V−X)(V+X)=Y²+4）を計数の入力として使用"
- type: depends_on
  target: K2042
  note: "δ₁ = N₅·C(m−2,2)²·C(m−1,3)/C(m,4)³ 閉形式と N₅=N₅c+6N₆c 恒等式（42/42 機械検証済み）を使用"
- type: related
  target: K2043
  note: "K2043 アメンド1 の構成的下界（テンプレート供給 Ω(√m)・N₅ ≥ 4m^{3/2}−O(m)）と本項の上界（テンプレート供給 O(m log²m)・N₅ ≤ O(m² log²m)）で挟撃。真値は Θ(m²)・Θ(m) と予想（N₅/m² 台地 1.28–1.33・供給/m ≈ 0.49 で m ≤ 2000 安定）"
artifacts:
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/scripts/verify_supply_bound.py, role: verification-script}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/output/supply_bound_verification.json, role: primary-output}
---

## 主定理

**3×m・q=5 レーンにおいて、真の欠損率 δ(m) は無条件に**

**δ(m) ≤ δ₁(m) = O(log²m / m³)**

である。K1671 の一般上界 δ_q = O(1/m^{q−3})（q=5 では O(1/m²)）を、
このレーンに限り log² を除いて m 倍改善する。証明は初等的
（最深の入力は Σ_{d≤D} τ(d) = D log D + O(D) と Σ_{d≤D} τ(d)/d = ½log²D + O(log D)）。

## 証明の構造（紙証明・全有限構成要素は機械検証済み）

### Lemma 1（ρ の公式）

ρ(d) := #{x mod d : x² ≡ −4 (mod d)} とする。ρ は乗法的で:

- ρ(1)=1・ρ(2)=1・ρ(4)=ρ(8)=2・**ρ(2^a)=0 (a ≥ 4)**
  （x² ≡ −4 mod 16: x² ∈ {0,1,4,9} mod 16 ∌ 12）
- 奇素数 p について **ρ(p^a) = 0 if p ≡ 3 (4)**（x² ≡ −4 → (x·2⁻¹)² ≡ −1 が
  QR 判定で p ≡ 1 (4) を要求）・**ρ(p^a) = 2 if p ≡ 1 (4)**（Hensel で
  mod p の 2 根が各 p^a に一意持ち上がり）

従って **ρ(d) ≤ 2·2^{ω(d)} ≤ 2τ(d)** かつ ρ(d) = 0 は d の奇部分の素因数が
すべて ≡ 1 (4) のときに限る。機械検証: d ≤ 2000 全数で brute force と公式が
完全一致・Σ_{d≤2000} ρ(d) = 1436 ≤ 2·Σ τ(d) = 8908。

### Lemma 2（因子和）

Σ_{d≤D} ρ(d) ≤ 2Σ_{d≤D} τ(d) = O(D log D)・
Σ_{d≤D} ρ(d)/d ≤ 2Σ_{d≤D} τ(d)/d = O(log²D)。
（古典的な τ の因子和。鋭い評価: 奇部分が ≡1(4) 素因数のみという
Landau–Ramanujan 型条件下では Selberg–Delange から Σρ(d) = O(D)・
Σρ(d)/d = O(log D) が従い、以下がすべて O(N log N) に改善される。）

### Lemma 3（解供給上界・本項の核）

S(N) := #{(U,V,W) ∈ Z_{≥1}³ : 2V² = U² + W² + 8, max(U,V,W) ≤ N} とすると

**S(N) = O(N log²N)**。

証明: U = W とすると V² = U²+4、(V−U)(V+U) = 4 は V−U = V+U = 2 のみで
U = 0 — 不可能。ゆえに各解は U ≠ W であり、鏡映 (W,V,U) で U > W 側に
全射できる: S(N) ≤ 2·#{解 : U > W}。

U > W の解に対し Y = (U−W)/2 ≥ 1・X = (U+W)/2 ≥ 1 とおくと
（U ≡ W mod 2 は U²+W²+8 の偶性から強制され、V も同パリティ — K2043）:
X² + Y² = (U²+W²)/2 = V² − 4、ゆえに **(V−X)(V+X) = Y²+4**。
d = V−X ≥ 1（V > X: V²−X² = Y²+4 > 0）・e = V+X は整数で d < e
（X ≥ 1）・de = Y²+4。写像 (U,V,W) → (Y,d) は単射（(Y,d) から
X=(e−d)/2, V=(e+d)/2, U=X+Y, W=X−Y が復元される）。さらに
V ≤ N より U² = 2V²−W²−8 < 2V² ≤ 2N²、ゆえに Y ≤ U ≤ √2N。

従って（M = ⌈√2N⌉ として）

#{解 : U > W, max ≤ N} ≤ #{(Y,d) : 1 ≤ Y ≤ M, d | Y²+4, d ≤ √(Y²+4)}
≤ Σ_{Y≤M} #{d ≤ Y+1 : d | Y²+4}
≤ Σ_{d≤M+1} #{Y ≤ M : Y² ≡ −4 (mod d)}
≤ Σ_{d≤M+1} ρ(d)(⌊M/d⌋+1)
≤ M·O(log²M) + O(M log M) = O(N log²N)。∎

機械検証: N = 45,100,200,400,800,1200,2000 で (Y,d) 写像の単射性・
d | Y²+4・d ≤ √(Y²+4)・Y ≤ √2N を全解で確認。
実測 S(N)/N（鏡像込み）は 0.49–0.50 で安定（真のオーダーは Θ(N) と
予想されるが、本項では上界のみを主張）。

### Lemma 4（円計数の上界）

3×m 盤・q=5（K2043 の構造定理より ≥5 点円はすべてテンプレート+平行移動）:

- **(a) N₆c(m) ≤ m·S(m−1) = O(m² log²m)**。
  6 点円 ↔ (テンプレート, cx) は単射で、テンプレートは max ≤ m−1 の解、
  cx 窓は長さ m−1−max ≤ m。
- **(b) 接線型 5 点円は O(m log m)**。
  零座標は行 0/2 のみ（(U,0,W) は 0 = U²+W²+8 で不可能）。テンプレート
  (0,V,W): W²−2V² = −8 の Pell 型方程式の解は基本単位 3+2√2 の軌道で
  幾何級数的 → max ≤ 2(m−1) の解は O(log m) 個、各 ≤ m 配置。
- **(c) 境界クリップ型 5 点円 ≤ 6m·S(⌈√2m⌉) = O(m² log²m)**。
  各クリップ円は (テンプレート, cx, クリップ行 ∈ {0,1,2}, 側 σ ∈ {±1})
  を単射に決定する。2 点行の span は両点盤内より ≤ m−1。クリップ行の
  span c は方程式から c² ≤ 2·(m−1)²（端クリップ）または
  c² ≤ (m−1)²+4 ≤ m²（中央クリップ）で c ≤ √2·m。cx 窓は長さ ≤ m。
- **(d) N₅(m) = N₅c + 6N₆c = O(m² log²m)**（K2042 の恒等式・42/42 検証済み）。

機械検証: m=4..45 のカタログ全 5 点円（174 個 @ m=45）で
接線/クリップ二分法（cx = a または鏡像点 2cx−a が盤外）・方程式成立・
2 点行 span ≤ m−1・大きい span ≤ √2(m−1)・クリップ数 ≤ 6m·S(⌈√2(m−1)⌉)
を全点確認。

### 定理の完成

δ ≤ δ₁ は union bound（Bonferroni 上側・K2042 で有限検査済み:
δ/δ₁ = 0.70→0.86 at m=12..20）。δ₁ 閉形式（K2042・42/42 直接一致）:

δ₁ = N₅·C(m−2,2)²·C(m−1,3)/C(m,4)³

で、C(m−2,2) = Θ(m²)・C(m−1,3) = Θ(m³)・C(m,4)³ = Θ(m¹²) より
δ₁ = Θ(N₅·m⁷/m¹²) = O(m² log²m·m⁻⁵) = **O(log²m/m³)**。∎

## 数値（supply_bound_verification.json）

- S(N)（U>W 側）: N=45→9, 100→24, 200→46, 400→99, 800→196,
  1200→297, 2000→492。N log²N に対する比は 0.0138→0.0043 と単調減少
  （O(N log²N) どころか O(N) と整合）。
- Σ_{d≤2000} ρ(d) = 1436（2Στ = 8908 の 16%）。
- N₅/m² は m=27..45 で 1.28–1.33 の台地（上界 O(log²m) と真値 Θ(1) の
  ギャップは log² のみ）。

## エピステミック状態

- 主定理 δ = O(log²m/m³) は**無条件の数学的定理**（紙証明・上記構成要素の
  有限機械検証つき。全称は証明本文による）。
- N₅ = Θ(m²)・δ₁ = Θ(1/m³)・δ/δ₁ → 1 は引き続き条件付き予想
  （本項は上界側のみを確定させた。下界側は K2043 アメンド1 の
  N₅ ≥ 4m^{3/2}−O(m) が最良）。
- Selberg–Delange 適用で O(N log N)/O(m² log m)/O(log m·m⁻³) に
  改善可能（Remark として記録・本項では初等版のみを主張）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）。
- K2044 は仮番号（main 反映時に空きを確認して付番）。
