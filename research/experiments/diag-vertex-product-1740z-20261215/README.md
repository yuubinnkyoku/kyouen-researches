# diag-vertex-product-1740z-20261215 (K2407 kit)

4|m diagonal族 L_m = Z^4 + Z(1/m)(1,1,1,1) のVoronoi頂点の積構造検証kit。
K2406 DIAG-ACH-PARITY の直交直和崩壊（4|m ⟹ L_m = A3* ⊕ (2/m)Z·u）から
**K2405 Theorem B の iso-vertex パターン
（2x_i = c + (m/2)j_i・c = m/4±1・j = 連続4整数）を導出・証明する**。
主張と手証明は知識item本文（K2407）にある。

**他kitとの関係**: census機械部品（K2393系譜）を使わない独立の列挙
検証器（純JS・依存なし・決定論的・乱数なし・有理数厳密）。K2405の
rho2_vertex_xcheck.js（relevant set閉形式からBigInt Cramerで頂点列挙）
に対し、本kitは積構造預言の頂点48個と全平面列挙 C(16,4)=1820 の
突き合わせで独立に同じ頂点集合を導く。

## 内容

- `scripts/diag_vertex_product.js`: 検証器。Frac（厳密有理数）と
  整数Cramer（値域解析済み: |det| < 2^27・safe integer）で:
  - **[A3*] (m非依存・1回)**
    - W1: rel(A3*) = 14（±b_i 6個 norm²=1 + ½(±b1±b2±b3) 8個
      norm²=3/4・b-basisはK2406 S-BCCと同一定義）。
    - W2: window検証。|w|² < 5/4 なる A3* ベクトル（b-coords
      z ∈ [−2,2]³・両coset・全列挙）はちょうど rel14。
      rho²(A3*)=5/16（K2406系2）+ Cauchy-Schwarz（|w|² ≥ 5/4 の
      制約は胞内の全点で自動充足）で V(A3*) の完全決定が閉じる。
    - W3: 予想頂点24個（X = 8λ・X_i = 1+2j_i・j = perm(−2,−1,0,1)）
      は全14平面内側かつ各点 ≥3 平面上。
    - W4: 全平面列挙 C(14,3)=364（+H制約 ΣX=0）の頂点集合が
      予想24個と完全一致。
    - W5: iso（全頂点 |λ|² = 5/16）。
    - W6: 各14平面が ≥3 頂点で active（facet性・実測min=4）。
  - **[m-family] m ∈ {4,8,12,16,20,24,28,32} 各々**
    - V1: rel(Λ_m) = {±d} ∪ m·rel14（16個・|w|²偶数）。
    - V2: rel(Λ_m) が K2405 Theorem A の4|m閉形式
      （{±δ} ∪ ±(me_i−(m/4)δ) ∪ ±((m/2)δ−me_a−me_b)・
      pair型は(12|34),(13|24),(14|23)の3類に縮退）と集合一致。
      対応: δ↔u方向・e_i型↔m·(½111型)・pair型↔m·(±b_i)。
    - V3: 予想頂点48個（y = mλ ± ½d）は全16平面内側かつ各点
      ≥4 平面上。
    - V4: 全平面列挙 C(16,4)=1820 の頂点集合が予想48個と完全一致。
    - V5: iso（全頂点 |y|² = 5m²/16+1・真座標 rho2 = 5/16+1/m²）。
    - V6: パターン検証。各頂点が 2y_i = (m/4±1) + (m/2)j_i・
      j = perm(−2,−1,0,1) の形を持つ（K2405の「連続4整数」の
      精密化: j は必然的に {−2,−1,0,1}）。
    - V7: rho2 が K2406 kit census値と分数厳密一致
      （m=4: 3/8・m=8: 21/64・…・m=32: 321/1024）。
    - V8: 各16平面が ≥4 頂点で active（facet性・実測min=8）。
- `output/vertexprod-log.json`: 実行ログ（JSON・5444 bytes・
  sha256 93881aa0…・checks=132 failures=0）。
- `output/run{1,2,3}.{log,err}`: 3回実行のstdout/stderr。

## 実行方法

```sh
node --no-warnings scripts/diag_vertex_product.js 1 "" .
```

1回約1秒。stdout最終行 → `DIAGVERTPROD_OK checks=132 failures=0`。
3回実行して byte-identical（log sha256 951e1ca1…）・stderr空。
（--no-warnings はサンドボックスのnodeがproxy環境変数に対して
出すUNDICI実験的警告の抑制用・計算には影響しない）

## 結果（要約）

- **A3* 側**: V(A3*) の頂点はちょうど24個
  λ_i = 1/8 + j_i/4（j = (−2,−1,0,1)の順列）で、全て
  |λ|² = 5/16（切頭八面体の外接球・Archimedean性）。W2のwindow検証が
  rel14以外にVoronoi制約を与えるベクトルが存在しないことを閉じる
  （Cauchy-Schwarz: |w| ≥ √5/2 の制約は自動充足）。
- **m-family 側**: 全8値のmで、予想48個（積構造: 24×2）と
  全平面列挙の頂点集合が完全一致。iso-vertex（全頂点
  |y|² = 5m²/16+1）・パターン 2y_i = (m/4±1)+(m/2)j_i・
  j = perm(−2,−1,0,1)・rho2 = 5/16+1/m²（census一致）。
  K2405 Theorem B の記述する頂点座標
  「2x_i = c + (m/2)j_i（j = 連続4整数・c = m/4 ± 1）の S4 順列と符号」
  は積構造から完全に導出され、「連続4整数」は {−2,−1,0,1} と確定。
- **rel(Λ_m) の型対応**: Theorem A の e_i型 ↔ m·(½111型BCC relevant)、
  pair型 ↔ m·(±b_i)、δ ↔ u方向。積構造がTheorem A（4|mクラス）の
  別証明を与える。

## スコープの区別（重要）

- 本kitの主張（積構造→頂点48個→パターン）はK2406の構造定理
  （手証明）+ 本itemの補題（Voronoi胞の直積・頂点の直積・
  relの直和閉包・いずれもitem本文で手証明）に基づく**全称定理**
  （全ての m ≡ 0 (mod 4)）。census・列挙は有限確認。
- odd / m≡2(4) クラスの頂点構造は本itemでは扱わない
  （K2405次課題(b)の残り・次課題）。
- 11×11空盤はUNKNOWN（不変）。verdicts不消費。
  check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）。
  PC到達不可（scheduled task実行）。
