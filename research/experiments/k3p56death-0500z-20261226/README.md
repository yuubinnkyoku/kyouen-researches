# k3p56death (2026-12-26 0500z fastlane)

K3330 が OPEN として残した p⁵/p⁶ cross-type 12 本の「Thue 型」gap-8 方程式を
全滅させ（**P56-DEATH**）、あわせて p⁵/p⁶ クラスの goodness が
3 ペア一斉に反転すること（**GOODNESS-UNIFORMITY**）を初等的に証明した。

## 結果

1. **P56-DEATH〔全称・初等〕**: q0 = 4 の p⁵/p⁶ クラスにおける
   24 本の gap-8 ペア方程式（same-type 12 + cross-type 12・各 form 6+6）
   は、cross-type も含めてすべて
   **（整数 1 次因子）×（整数 4 次因子）= ±8**
   の形を持つ。1 次因子（または小因子積）は 8 の約数に限られ、約数を固定する
   と 4 次因子は一変数双二次方程式 a·u⁴ + b·u² + c = 0 に帰着し、
   整数解は u² | c（u²(au²+b) = −c）から完全列挙できる。
   全 24 方程式の整数解は **(m,n) = (±1,±1)（p = 2 退化）のみ**で、
   p ≡ 1 (mod 4) の奇素数 p ≥ 5 を与える解は 0 件。
   よって **M = p⁵ または p⁶ の q0=4 クラスは gap-8 ペアを 1 つも持たず、
   特に D_x ≠ 2**。
   K3330 FORM-REDUCTION と合わせて
   **q0 = 4・k = 3・D_x = 2 ⟹ M = p·q²** が確定し、
   EQ-LOW の残る 3 つの q0=4 kernel 形 (−2,2,0), (−1,2,0), (−3,2,0) は
   すべて pq² 側に還元された。
2. **GOODNESS-UNIFORMITY〔全称・初等〕**: M = p⁵ では 3 つの共役ペアの
   goodness が一斉に決まり、**k ∈ {0, 3}（k = 1, 2 は不存在）**:
   - rep (m,n)・m 奇 n 偶（Re-flavor）: 3 ペアとも Im = n·(奇) (mod 4) で
     n ≡ 0 (mod 4) なら全 good・n ≡ 2 (mod 4) なら全 bad。
   - rep (m,n)・m 偶 n 奇（Im-flavor）: 3 ペアとも回転後の偶座標
     Re = m·(奇) (mod 4) で m ≡ 0 (mod 4) なら全 good・m ≡ 2 (mod 4) なら全 bad。
   - p = m²+n² ≡ 1 (mod 4) の偶座標は一意なので、
     **k = 3 ⟺ p ≡ 1 (mod 8)**（偶座標 ≡ 0 (mod 4)・両順序で good）、
     **k = 0 ⟺ p ≡ 5 (mod 8)**（両順序で bad・w0x 両方で空クラス）。
   - M = p⁶ では π̄² = (m²−n²) − 2mn·i が両 parity で Re 奇・Im ≡ 0 (mod 4)
     （2mn は m,n の一方が偶なら常に ≡ 0 (mod 4)）で、π̄⁴・π̄⁶ とその
     p 倍も同値を保つため **常に k = 3**。
   - 各ペアが点を高々 1 個与えること（w と −w̄ の Re は A, −A で
     A 奇 ⟹ ちょうど一方が kx ≡ 1,3 (mod 4) に一致）も同時に示す。
   - 整合: クラス点は A 奇・S ≡ 0 (mod 4) より M ≡ 1 or 9 (mod 16)。
     p ≡ 5 (mod 8) では p⁵ ≡ 5 or 13 (mod 16) となり、FORM-REDUCTION の
     前提条件と整合して k = 0 が必然。
3. **scan 記簿の訂正**: 0358z form scan（と本キット初回）は
   `pts.length === 0` のクラスを黙って飛ばしていた。訂正版 scan では
   k = 0 クラスを別カウントする。p ≤ 5000:
   - 点を持つクラス 3,920（すべて k = 3・badk = 0）+ **k = 0 クラス 1,344**
     （すべて p⁵・p ≡ 5 (mod 8)・p⁶ は 0 件）。
   - 個数は補題と厳密一致: k3 = 161(p≡1 mod 8)×8 + 329×8(p⁶) = 3,920、
     k0 = 168(p≡5 mod 8)×8 = 1,344。
   - **D_x = 2 は 0 件（不変）**・dx2list 空。

## 24 方程式と kill の完全性

- p⁵ reps: π̄⁵, pπ̄³, p²π̄ / p⁶ reps: π̄⁶, pπ̄⁴, p²π̄²（π̄ = m − ni・p = m²+n²）。
  クラス内の 3 点は同 flavor（p⁵ は π̄^a p^b の Re/Im parity が a の奇偶で
  一致、p⁶ は π̄² 起点で全 good）なので、ペア (i,j) の gap-8 条件は
  |X_i ± X_j| = 8（X = Re または Im・± は共役の向き）の 12 本/form に尽きる。
- 各 F(m,n) の因数分解は formulas mode で 4,032 検査
  （24 式 × |m|,|n| ≤ 6 の 168 サンプル・直接ガウス算法と 0 不一致）。
- kill mode は各方程式を約数束縛で完全列挙:
  1 次因子 L | 8（または小因子積の各因子 | 4）、
  固定後は solveBiquadratic（u² | c による全列挙）と
  solveDiffSquares（(m−n)(m+n) = d の因数対全列挙）。
  p を含む 6 本（d12/s12 型）は p ≥ 5 > 4 で即死。
  報告解はすべて |F| = 8 で再検証され、badVerification 3 件
  （p5-re-d01, p5-im-s01, p6-im-s02 の意図的過剰追加がフィルタされたもの・
  手証明の「m²−n² = 0 で矛盾」に対応）を除きすべて p = 2 退化。
  **primeCandidateSolutions = 0・verdict ALL-DEAD**。
- brute mode（B = 60・|m|,|n| ≤ 60 の全 (m,n) で |F| = 8 直探索）: 0 hits。
  約数列挙の交差検証。
- scan mode（p ≤ 5000・329 素数 × 4 rep × 2 w0x × 2 form = 5,264 クラス）:
  上記のとおり。D_x = 2 クラス 0 件は 0358z の p ≤ 50000 結果と整合。

## K3330 との関係

- K3330 P56-PARTIAL の「REMAINING: 12 cross-type Thue-type equations」を
  完全に閉じる。Thue の一般論は不要で、1 次因子束縛による初等完全解で足りた。
- same-type 12 本も同じ枠で再キル（K3330 の |m|,|n| ≤ 4 全数に依存しない
  完全列挙に置き換わる）。
- K3330 FORM-REDUCTION（q0=4・k=3・D_x=2 ⟹ M ∈ {p⁵, p⁶, pq²}）と合わせ、
  p⁵/p⁶ が死んだことで **M = pq² が強制**。EQ-LOW オープンコアは
  (−3,3,0)@q0=6（K63 側）と pq² 側 3 形（PQ2-FAMILY は族内 z ≤ −11 で
  kernel 不可済み・非標準パターン・|s| ∈ {1,4} 族・(A,B)/(A,C) ペア型が OPEN）。

## ファイル

- `scripts/p56death.js`: 4 モード検証器（formulas / kill / brute / scan）。
  Node.js 標準ライブラリのみ・決定的。
- `outputs/p56death-formulas.json`: 24 方程式テーブル + 4,032 検査・0 不一致。
- `outputs/p56death-kill.json`: 24 方程式の完全解列挙・ALL-DEAD。
- `outputs/p56death-brute-60.json`: B=60 直探索・0 hits。
- `outputs/p56death-scan-5000.json`: p ≤ 5000 全クラス・k0 訂正カウント付き。
- `MANIFEST-sha256`: 上記のハッシュ。

## エピステミック状態

P56-DEATH と GOODNESS-UNIFORMITY は手証明（初等・全称）。機械検証は
決定的・stdlib のみ。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py は repo checkout なし（慣例開示）。
