# w85: E0 による N_T1 の独立閉形式と k=6 計数系の全称完結（K1558）

高速レーン w85。着手時 HEAD = `2147995`（w84 第2成果・D12ns 鏡映定数の
初等全称証明）。K1557 が限界として残した「N_T1 の独立閉形式」と
「型和 = Burnside 差の最終恒等式は機械照合のみ」を解決し、k=6 の
計数系を全称閉形式で完全に閉じた。

## 成果

1. **E0（subset-partition 恒等式、全称）**:
   C(q+1,6) = |PGL|·(N_T1 + Σ_{c≠T1} N_c/|K_c|)。軌道分割と軌道安定化群
   定理からの自明だが強力な二重計数で、**N_T1 = (q−2)(q−3)(q−4)/720 −
   Σ_{c≠T1} N_c/|K_c|** という残差を経由しない独立閉形式を与える
   （proof.md §1）。N_c（c≠T1）は K1557/K1553 の全称閉形式だから
   N_T1 も全称閉形式。
2. **最終恒等式の全称証明（定理F1/F2、proof.md §2）**:
   型和 = N6PGL は E0 + 標準二重計数
   Σ_{g≠1}fix(g) = Σ_O |PGL|(|K_O|−1)/|K_O| から、
   G_split 明示式 = N6PSL − N6PGL は分裂則（K1557 §6）+ 指数 2 の
   軌道細分（K1543 定理1）から、それぞれ全称証明になる。
   K1557 の「9700 体機械照合・全称証明でない」は解消。
3. **定理Q: quasipolynomiality（一般 k ≥ 5、proof.md §3）**:
   位数 > k の元は k 部分集合を固定しない（補題Q2）ので Burnside 類和は
   位数 ≤ k の元のみで閉じ、char p > k では N_k^PGL は
   q mod lcm(2..k) ごとの次数 k−3・首項 1/k! の多項式
   （PSL 側は周期 2 倍）。k=6 で機械確定: **N6PGL・N_T1 の周期は
   60 を割る、G_split・N6PSL の周期はちょうど 120**
   （32 類の明示 3 次式の厳密比較・走査全点 314,268 再照合 0 不一致。
   有限回の厳密比較なので走査範囲に依存しない定理）。
4. **定理P1（全称）: k=6 に全分裂・全不分裂の剰余類は存在しない**:
   すべての奇素数冪 q ≥ 9 で 0 < G_split(6,q) < N6PGL(6,q)。
   38 クラス（char∉{2,3,5} の q mod 120 既約 32 類 + char 3 の f mod 4
   4 類 + char 5 の f mod 2 2 類）の類別 3 次式を臨界点解析
   （b²−3ac ≤ 0 → 単調増加・p(Q0) 厳密評価、2 次式は有理頂点、
   一般には √ の有理括弧と p(R)−p′(R)w 下界）で認証。
   **全クラスで G_split は cubic-monotone、h = N6PGL−G_split は
   quadratic-monotone**（単調増加で正）。類点再照合 157,186 件
   0 不一致。k=5（q≡1(8) 全分裂、K1556 定理W(a)）・k=7（q≡1(4)
   全分裂、K1555）との構造的対比を確定（偶数 k では V4/D12/S4 の
   分裂条件が割れるため全分裂が起きない）。
5. **k=5 の独立再検証**: K1556（定理W・系1）を類和 Burnside の
   独立実装（BFS 不使用）で全素数冪 q ≤ 10⁶（78,734 体）+
   既刊 census 15 体（q=625 含む）で再確認。0 不一致。

## 実行記録

- **levelA**（`outputs/w85_levelA.txt`）: 全素数冪 q ≤ 10⁵（9,700 体）を
  271ms で PASS。N_T1(E0) の整数性・非負性、N_T1(E0) = N_T1(Burnside
  残差)、型和 = N6PGL、G_split 明示 = N6PSL − N6PGL、char 2 で
  N6PSL = N6PGL。範囲内最大 N_T1 = 1,388,180,677,215。
- **census**（`outputs/w85_census.txt`）: w84 全数 census 19 体
  （q ≤ 47）+ w74/w75 の q=49（軌道レベルから集計・分裂計 139 が
  C2s=35/V4A=4/S3(2,2)=2 を独立に固定）の 20 体 174 検査 PASS。
  T1 を E0 経由で含む全型・NPGL・NPSL・G_split が一致。
- **fits**（`outputs/w85_fits.txt`）: q ≤ 10⁶ + 小標数延長
  （2⁴⁰/3²⁰/5³⁰）78,785 体で恒等式を再検査しつつ類別 3 次フィット。
  314,268 + 200 評価 0 不一致。周期 60/120 確定。
- **positivity**（`outputs/w85_positivity.txt`）: 38 クラスの
  臨界点解析認証（定理P1）。全クラス単調増加で正。
- **k5**（`outputs/w85_k5.txt`）: K1556 再検証 78,734 体 0 不一致。

## 数値（代表値）

- N_T1 例: q≡1 (120): 1/720 q³ − 1/30 q² + 67/240 q − 449/360、
  q≡119 (120): 定数項のみ相違（−247/360）。N_T1(121) = 2005。
- q=49（w74 全数 census と一致）: NPGL=185, NPSL=324, split=139、
  T1=96, C2s=35, C2n=36, V4A=4, V4B=6, D12sp=1, S4=1,
  S3(2,2)=2, S3(2,0)=4。
- q=127: G_split=2652, N6PGL−G_split=331（positivity の r=7 類
  Q0=127 での認証値と一致）。

## 実装（w85.js）

- BigInt 有理数 Frac による閉形式計算（K1557 §5 + K1553 nExact +
  吸収定数を全て再実装）+ E0 + G_split 明示式。
- 類和 Burnside（独立実装・BFS 不使用）: unipotent/split/nonsplit
  類の fix 計数、PSL 所属は d | (q∓1)/2、k=5/k=6 両対応。
- 厳密有理数 3 次フィット（solveLinear ピボット選択）。
- certifyPositive: 3 次式の臨界点解析（整数平方根による √ の有理
  括弧、p(q2) ≥ p(R) − p′(R)w の認証下界、桁拡大で精密化）。

モード: `node w85.js levelA [QMAX]` / `fits [QMAX]` / `types q...` /
`census` / `k5 [QMAX]` / `positivity`。

## 限界・開示

- 定理F1/F2/Q/P1 は K1557/K1553/K1549/K1552/K1550/K1543/K1541/K1542
  （すべて proved）の上の全称証明。機械照合は独立検証。
- census は q ≤ 47 の 19 体 + q=49。fits 走査は q ≤ 10⁶。
  char 2 は G_split ≡ 0 で定理P1 の定義域外。q=5,7 は q < 9 で
  実際 G_split = 0。
- k=7 との対比は K1555 の引用（本項では再検証せず）。
- 11×11 標準盤・19 roots・二石 root・第三手・全 closure class は
  すべて UNKNOWN・verdict 不消費。本項は PGL/PSL 計数の理論面のみ。
- check.py / build.py は sandbox に repo 全体がないため未実行
  （慣例的開示）。generated 領域は編集していない。

## publications

`research/knowledge/items/K1558-k6-nt1-closure.md` +
`research/log/2026-12-03-w85-k6-nt1-closure.md` + 本 experiment。
K1557 の限界欄「N_T1 の独立閉形式は未解決」を K1558 解決済みに更新。
