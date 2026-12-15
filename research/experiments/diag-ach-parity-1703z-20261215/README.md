# diag-ach-parity-1703z-20261215 (K2406 kit)

diagonal族 L_m = Z^4 + Z(1/m)(1,1,1,1) の構造分類（fiber/phase）と
ach(L_m) census の検証kit。定理・予想の主張と手証明は知識item本文
（K2406）にある。本kitは構造恒等式の機械検証（S-*）と
m ∈ {2..24} ∪ {28,32} のcensus（L1-L4認証・K2393と同一枠組）で構成する。

**K2405 LAT4-DIAG-ALLM（17:02出版・並走レーン）との関係**: 同一課題
K2400次課題(b)がK2405として先に決着したため、本kitはcensus拡張ではなく
K2405が用いていないfiber/phase積構造の側面を主張する。censusは
K2405出版値（22共有点・rho2閉形式4本・Theorem A relevant個数16/24/30・
分類signature）の独立再現検証として機能する（driver・基底は異なるが
機械部品は同一系譜 K2393→K2400 のverbatim・開示どおり）。

## 内容

- `scripts/diag_ach_parity.js`: 検証器。census機械部品（Voronoi成長・
  on-set窓・面列挙・L1-L4認証・全積2^52ガード・決定論的LCG・sha256
  自己検査）は LAT4-D4G-SUPER-SWEEP kit（K2400）から verbatim コピー
  （同kitは LAT4-ACH-CENSUS（K2393）からのコピー。L1-L4の手証明は
  それらのitem参照）。ドライバは新規:
  - **S-CRAIG** (全m): mL_m = C'_{4,m} = {y ∈ Z^4: y1≡y2≡y3≡y4 (mod m)}
    の両側window検証。kitの基底表現に対するmembershipは alphaOf の
    整合性で判定（(a) mL_m ⊆ C' は合同性、(b) C' window ⊆ mL_m は
    係数解の整性）。
  - **S-ALIGN** (4|m): L_m = A3* ⊕ (2/m)Z·u の両側window検証
    （(a) 全てのxの分解 λ=π(x) ∈ A3*（Σλ=0・λ_i−λ_{i+1} ∈ Z）・
    τ=Σx/2 ∈ (2/m)Z、(b) 逆に全ての(λ,τ)がL_mに戻る・τ=2j/m復元）。
    Fraction厳密。
  - **S-TWIST** (m≡2 (4), m≥6): phase(τ) = (s(a)m+4k) mod 4 ∈ {0,2}、
    c = 2(s mod 2)、τ mod (2/m) = c/(2m) の分数検証・2相の出現。
  - **S-QUARTER** (m odd): 4相 {0,1,2,3}/(2m) が全て出現・
    phase = s(a)m mod 4・τ mod (2/m) = c/(2m) の分数検証。
  - **S-D4ROOT**: β = {(1,0,1,0),(1,0,-1,0),(0,1,0,1),(1,1,0,0)} ⊂ D4
    （偶和）・Gram(β) = 2·Gram(e1,e2,e3,d/2)（明示行列）・
    det = 4 = det Gram(D4) ⟹ βはD4のZ基底で L_2 ≅ D4/√2。
    census交叉確認: ach(L_2) = ach(D4) = {2,3,4,8}・f-vector・胞型も
    完全一致（rho2は1/√2スケールで 1 → 1/2）。
  - **S-BCC**: b-basis b1=π(e1+e2), b2=π(e1+e3), b3=π(e1+e4) の
    正規直交性（分数）・π(e_i) のb座標 {(±½,±½,±½)}（偶符号）復元・
    window集合恒等式 {n·π(e_i)} = {y ∈ ½Z³: 2y1≡2y2≡2y3 (mod 2)}
    = BCC。よって ach(A3*) = ach(BCC)（K2386型E {2,3,4} が適用可能）。
  - **S-UNIQ**: census(L_4) = {2,3,4,6,8} と K2383 PRODUCT-ACH から
    ach(A3*) は一意に決まる: {2..16} の部分集合 A のうち
    A ∪ 2A = {2,3,4,6,8} を満たすものを全列挙し、解が {2,3,4} の
    みであることを検証（K2386とは独立な第2ルート）。
  - **S-PROD** (4|m): census ach = {2,3,4,6,8} = ach(A3*)·ach((2/m)Z)
    の積公式（K2383）と一致。
  - **S-RHO** (4|m): census rho2 = 5/16 + 1/m² = rho²(A3*) + rho²((2/m)Z)
    （直交積の被覆半径）。8点全て一致 ⟹ rho²(A3*) = 5/16 も確認。
  - **census**: D4（pin {2,3,4,8}・K2393）と L_m（m ∈ {2..24}∪{28,32}）。
    期待値: m ∈ {2..16} は出版pin（K2395 CSV・K2400・K2399）、
    4|m ∈ {20,24,28,32} は定理値、その他（11,13,14,15,17,18,22）は
    予想値（censusによる予想テスト）。
- `output/diag-parity-log.json`: 実行ログ（JSON・構造検証カウント・
  D4ROOT・BCC window点数・S-UNIQ解・全格子のbasis・ach・f_vector・
  rho2・relevant_count・cell_types・parity表・skipped・notes）。
- `output/run{1,2,3}.{log,err}`: 3回実行のstdout/stderr。

## 実行方法

```sh
node scripts/diag_ach_parity.js 1 "" .
```

約30秒/回。stdout最終行 → `DIAGPARITY_OK checks=170212 failures=0`。
3回実行して byte-identical（log sha256 175c6709…）・stderr空。

## 結果（要約）

- **定理 (4|m, m≥4)**: L_m = A3* ⊕ (2/m)Z·u（直交直和・S-ALIGN）なので
  K2383 PRODUCT-ACH と ach(A3*) = {2,3,4}（K2386型E BCC・S-BCC経由。
  S-UNIQによる独立確認付き）から
  **ach(L_m) = {2,3,4,6,8} が全ての m ≡ 0 (mod 4) で成立**。
  これは K2405 Theorem B（relevant set閉形式からの手証明）の
  **第2証明**（構造側経路）であり、f-vector (48,96,64,16) =
  切頭八面体×区間の積・胞 (8,16,14,6)×48 = BCC四面体胞のprism・
  relevant 16 = BCCの14+2・rho2 = rho²(A3*)+1/m² も積構造から導出
  （K2405 signatureの構造的説明）。censusは m ∈ {4,8,12,16,20,24,28,32}
  の8点で定理値を機械確認。
- **rho²(A3*) = rho²(BCC) = 5/16**: 直交積の被覆半径²の加法と
  K2405 Theorem B の rho2 = 5/16+1/m²（独立証明）から証明
  （S-RHO・census 8点でも分数厳密確認）。
- **m=2 例外**: L_2 ≅ D4/√2 ≅ D4*（S-D4ROOT明示等長）⟹ ach = {2,3,4,8}。
  K2399のpinの説明であり、K2405の「D4*型」signatureの格子論的同定。
- **K2405出版値の独立再現（22点）**: Z4d m ∈ {2..18,20,22,24,28,32} で
  ach・f_vector・relevant_count・胞型が分類signatureと全点一致。
  rho2閉形式4本（odd (5m⁴+6m²+5)/16m⁴・≡2(4) (5m⁴+8m²+16)/16m⁴・
  4|m 5/16+1/m²）を22点全てで分数厳密一致（K2405の2独立計算に対する
  第3計算経路）。Theorem A relevant個数 16/24/30 も全点一致。
- **予想（census観察・未証明）**: m odd → {2,3,4,5}（m ∈ {3,5,7,9,11,13,15,17}）。
  m ≡ 2 (4), m≥6 → {2,3,4,5,6}（m ∈ {6,10,14,18,22}）。
  m=19,21,23 は機械部品の全積2^52ガードでSKIPPED（K2405のguard境界解析
  によれば onset R2d サイトは基底非依存に odd≤17 が限界・整合）。
- **出版pin完全再現**: K2395 CSV（m=2,3,4,5）・K2400（m=6..16）・
  K2393 D4 の ach・f_vector・rho2・relevant_count・cell_types 全一致。
- open13 不変（{11,13,14,15} は本族でも不実現・13のwitnessなし）。

## スコープの区別（重要）

- 4|m クラスの ach = {2,3,4,6,8} は**全称定理**（構造証明＋K2383＋K2386。
  K2386のBCC値はper-lattice censusとして無条件・5型分類前提は
  rank-3全体の主張にのみ必要）。K2405 Theorem Bの第2証明。
  census 8点は定理の有限確認。
- odd / m≡2(4) クラスの値は**予想**（本kit 13点・K2405 26点のcensus観察・
  全称主張ではない）。各格子のach(L)はL1-L4認証によりその格子上で全称。
- verdicts不消費。check.py/build.py未実行（repo checkoutなし・
  fast-lane慣例・開示）。PC到達不可（scheduled task実行）。
