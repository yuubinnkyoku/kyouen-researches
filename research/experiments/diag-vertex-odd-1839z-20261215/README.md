# DIAG-VERTEX-ODD kit (2026-12-15 1839z)

奇数 m ≥ 3 の diagonal族 L_m = Z⁴ + (1/m)Z·δ のVoronoi頂点構造定理
（K2413）の機械検証キット。

## 検証する定理（手証明はK2413 item本文）

直交 (b,t)-座標（b₁ = π(e₁+e₂), b₂ = π(e₁+e₃), b₃ = π(e₁+e₄),
u = δ/2, h = 1/m, u² := h²）において、χ = +1 (m≡1(4)) / −1 (m≡3(4))、
σ(s) = χ·sgn(s₁s₂s₃) とおくと:

- **(R)** rel(L_m) = {±(0,2h)} (2) ∪ {±(e_i^b, ±h)} (12) ∪
  {±(½s, σh/2), ±(½s, −3σh/2): s ∈ {±1}³} (16) = 30個
- **(V)** V(L_m) = {|t| ≤ h} ∩ {|b_i| + h|t| ≤ ½ + h²/2} ∩
  {|b·s + σht| ≤ ¾ + h²/4} ∩ {|b·s − 3σht| ≤ ¾ + 9h²/4}
- **(X)** 頂点はちょうど120個 = 5 t-スライス×24:
  t=0: b = perm(±(1+h²)/2, ±(1−h²)/4, 0)・
  t=±h/2: b = perm(±½, ±(1+h²)/4, ±h²/2)（符号積 = −χ·sgn(t)）・
  t=±h: b = perm(±(1−h²)/2, ±(1−h²)/4, 0)
- **(I)** iso-vertex: 全頂点が norm² = (5m⁴+6m²+5)/16m⁴
  ⟹ **rho²(L_m) = (5m⁴+6m²+5)/16m⁴**（K2405予想・奇数mクラスの全称証明）
- **(F)** f-vector = [120, 240, 150, 30]（Euler 0）
- **(D)** 全Delaunay胞は5点（0と頂点距離²の格子点4点）・4単体

## 手法（census機械部品に依存しない独立計算）

- 純JS・依存なし・決定論的・BigInt有理数による厳密計算・整数Cramer。
- L_m membership は ambient 直接法（m·x ∈ Z⁴ かつ全座標が mod m で合同）。
- **検証は3層**:
  - **per-m層** (m ∈ {3,5,7,9,11,13,15,17}): window全列挙（|v|² ≤ 2）→
    coset最小性 → rel閉形式との集合一致・census pin（K2405 ambient
    relevant_set・rho2・f_vector・onset_hist・cell_types）照合・
    頂点Cramer全列挙（C(30,4)=27405）と予想120の双方向一致・
    アクティブ構造（各頂点ちょうど4タイト・rank 4・型パターン）・
    t-スライスヒストグラム・on-set・Delaunay 4単体・f-vector独立計算
    （f2 = rel対のco-active affine次元、f1 = 中点rank-3テスト）・
    facet型別頂点数（T:24, S₁:24, S₂:12, E:12）。
  - **記号層（全称・χ=±1両クラス）**: (S1) 30 rel の relevance を
    r/2 ∈ V₃₀ のSturm記号解析で h ∈ (0,1/3] 全体にわたり証明。
    (S2) 120予想頂点が各々ちょうど4制約タイト（多項式恒等）・
    アクティブ行列式 ≠ 0 at h=1/m for all odd m ≥ 3（整数根判定:
    R(y) = y^deg·det(1/y) の奇数根 ≥ 3 は R̃(0) の約数のみ）・
    残り26制約成立・iso恒等式。
  - **(S3) rel逆包含の全称機械証明**: relevant v は v ∈ L_m かつ
    v/2 ∈ V₃₀（(S1)より V_true ⊆ V₃₀）。格子点の (b,t) 座標は
    b ∈ (½)Z³・t ∈ (h/2)Z（補題: b = BMAT^T z・δ の b 成分 = 0・
    Z⁴ の t 座標 ∈ (½)Z = (m/2)(h/2)・(2j/m) = 4j(h/2)・gcd(m,4)=1）。
    L-membership は「β 全成分同パリティ かつ m·P + j ≡ 0 (mod 4)」
    （P = β₁+β₂+β₃）と特徴づけられ（(S3b) で全315格子候補×全m直接
    inL と照合）、χ クラス内で一様。候補 β ∈ {−2..2}³・j ∈ {−4..4}
    のうち閉形式30パターン以外で L に入る82個全てについて、
    v/2 ∈ V₃₀ の解 u = h² ∈ (0,1/9] が存在しないことを、制約が
    **P(u) = A + Bu（u について線形）** となる事実を用いた区間交差で
    厳密判定。→ rel ⊆ が全称機械証明される。
  - **(S4) rho²上界の恒等式検証**: 手証明（場合分け最大化）の
    3つの因数分解恒等式
    f−rho² = u(1+u)x(x−1)（χ=+1）・u(1+3u)x(x−½)（χ=−1, x∈[0,½]）・
    u(1+3u)(x−½)(x−1)（χ=−1, x∈[½,1]）を (u,x) 多項式として厳密検証。
- pin: K2405/K2406 census（Z4d奇数 m ∈ {3..17}）の relevant_set・rho2・
  f_vector・onset_hist・cell_types と分数/集合で一致確認。

## 実行方法

```
node --no-warnings scripts/diag_vertex_odd.js
```

（--no-warnings はサンドボックスnodeのUNDICI実験的警告抑制。
計算への影響なし。終了コード 0 = 全checks通過。--json で
@@JSON@@ マーカー付きのJSONログ。）

## 結果

- m ∈ {3,5,7,9,11,13,15,17}: rel=30・頂点120（スライス24×5）・
  iso-vertex・rho2 = 29/81, 41/125, 769/2401, 2081/6561, 4621/14641,
  8989/28561, 3181/10125, 26209/83521・f = [120,240,150,30]・
  on-set 5点・Delaunay胞 = 4単体。
- 記号層: (S1)(S2) 全称 PASS（両χ）・(S3) 全称 PASS
  （grid 315候補・in-L 82・閉形式30実行可能・残り52全て実行不可能）・
  (S3b) L-membership公式 直接inL照合 全m一致（不一致0）・
  (S4) 3恒等式 全称 PASS。
- **checks=204 failures=0**・3回実行 byte-identical
  （JSON sha256 a016c237…・stdout sha256 0a214b14…・stderr空）。
- rho2・f_vector・relevant_set は census pin と厳密一致
  （m ∈ {3..17} 奇数・全8値）。

## ファイル

- `scripts/diag_vertex_odd.js` — 検証器本体
- `output/diagvertexodd-log.json` — 正本ログ（checks/failures・per-m結果・
  rel (b,t)表現・頂点 (b,t)表現・記号層結果）
- `output/run{1,2,3}.{log,err}` — 3回実行のstdout/stderr
- `MANIFEST-sha256` — sha256 manifest
