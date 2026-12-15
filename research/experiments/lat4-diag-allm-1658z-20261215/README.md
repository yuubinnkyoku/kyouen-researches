# lat4-diag-allm-1658z-20261215 — Z4/D4 対角cyclic族の全 m 一括census (LAT4-DIAG-ALLM)

K2400 で m∈{6,7,8,9,10,12,16}（Z4+diag）・{8,16}（D4+diag）のみだった
対角cyclic族 Z4d_m = Z4 + Z(1/m)(1,1,1,1)・D4d_m = D4 + Z(1/m)(1,1,1,1) を、
guard上限までの全 m で一括censusした kit。
L_m の ambient 表現は Λ_m = m·L_m = {y ∈ Z⁴ : y_i ≡ y_j (mod m)}。

## スコープと結果

43 defs = repro12（K2393 出版12行・D4Gは訂正値）+ Z4d 27値 + D4d 4値。
RAN 42・SKIPPED 1（Z4d48・intrinsic guard・下記）・
checks=236224・failures=0・3回 byte-identical（JSON sha256 一致・stderr 空）。

| クラス | m（走破） | rel | ach | rho2 閉形式（全点一致） |
|---|---|---|---|---|
| odd | 1,3,5,7,9,11,13,15,17 | 8 or 30 | {2,4,8,16} (m=1), {2,3,4,5} | (5m⁴+6m²+5)/(16m⁴) |
| m≡2(4) | 2,6,10,14,18,22 | 24 | {2,3,4,8} (m=2), {2,3,4,5,6} | (5m⁴+8m²+16)/(16m⁴) |
| 4\|m | 4,8,12,16,20,24,28,32,36,40,44 | 16 | {2,3,4,6,8} | 5/16 + 1/m²（Theorem B） |
| D4d 2^k | 2,4,8,16 | 8 | {2,4,8,16} | 3/4 + 1/m² |

ACH_UNION [2,3,4,5,6,7,8,9,10,12,16]・MISSING {11,13,14,15}・OPEN13 なし。
rank-4 open は不変（族の掃引は有限census）。

## 主要成果

1. **Theorem A（relevant set の閉形式・全 m で機械検証）**:
   Λ_m (m≥2) の Voronoi relevant set は
   {±δ} ∪ {±(m e_i − gδ) : g ∈ {⌊m/4⌋,⌈m/4⌉}}（4|m では g=m/4 のみ）∪
   pair型（m 偶数: ±((m/2)δ − m e_a − m e_b)・m 奇数: ±(hδ − m e_a − m e_b)、
   h ∈ {(m−1)/2,(m+1)/2}）で、個数は 4|m→16・m≡2(4)→24・odd→30。
   - 代数側: relevant は 2Λ_m コセットの厳密最小（Lemma A1・手証明）かつ
     v=v1+v2 (v1·v2 ≥ 0) という分解を持たない（Lemma A2・手証明）。
     16コセットの最小ベクトル（rounding 計算）から A2 で除外すると
     予測集合がちょうど残る（odd: 等号・偶数: 余分は全て予測relevant
     2本の直交和 v1+v2, v1·v2=0）。→ relevant ⊆ 予測（全 m で一様）。
   - 幾何側: census（Voronoi 成長 + L1-L4 認証）が予測集合と各ベクトル単位で
     一致。→ 予測 ⊆ relevant（スコープ内全 m）。
   - δ の relevance は全 m≥2 で手証明付き
     （x=δ/2 に対し |x−w|²−|x|² = Σ(w_i²−w_i) > 0、w ∈ Λ_m\{0,δ}）。
2. **Theorem B（4|m・手証明+2重機械検証）**:
   ach={2,3,4,6,8}・f=(48,96,64,16)・rho2 = 5/16 + 1/m²・48胞は四面体プリズム
   (8,16,14,6)。Voronoi 胞の 48 頂点は全て原点から距離² ちょうど
   5m²/16+1（iso-vertex）で、頂点座標は 2x_i = c + (m/2)j_i（j は連続4整数、
   c = m/4 ± 1）の S4 順列と符号。被覆半径² = max 頂点 norm²（凸関数の
   最大は頂点で達成）として rho2 が閉形式で出る。
   m=48 は numT·m⁶/4 > 2^52 で如何なる基底でも t2 guard を超える
   （Cauchy-Schwarz: Σw=m ⟹ |w|² ≥ m²/4 ⟹ adjG ≥ m⁶/4）ため
   census対象外（intrinsic skip・JSONに記録）。
3. **rho2 閉形式 4本**（上表）: 全点で2独立計算（census 成長機構 vs
   代数relevant集合からの厳密頂点列挙・BigInt Cramer）が一致。
   odd/≡2(4)/D4d の一般 m は予想（有限検証）、4|m は Theorem B。
4. **分類**: m-parity 3分類（K2400 の7点観察を26点に拡大・決定）。
   クラス内で signature（ach・f・rel・胞型）一定（≡2(4) の m=2 のみ例外）。
5. **基底工学（開示された変更2件）**:
   - census() が relevant_set を返すよう拡張（計算内容の変更なし・Theorem A
     等式照合用）。機構部は K2400 kit（sha256 da0d8b06…・MANIFEST検証済み）
     から verbatim。
   - driver側: Z4d 族の def を Hermite 基底 {m e_i, δ} から平衡基底
     z4dBalanced(m)（双対行 N = {(1,−1,0,0),(0,1,−1,0),(0,0,1,−1),w},
     w = ⌊m/4⌋/⌈m/4⌉ 平坦ベクトル・Σw=m の余因子行列 B = cof(N),
     B·Nᵀ = m·I ⟹ B 行は Λ_m 所属・det B = m³）に変更。
     全 census 量（ach・f・rho2・relevant set・胞型）は基底非依存で、
     基底は per-m 検証（Λ_m 所属 + det=m³）+ 出版 pin（m≤16）+
     Theorem A 等式（全 m）で交叉検証。zRowBasis/superlatDef は
     verbatim 残置（D4d・repro12 で使用）。

## guard 境界解析（3サイト・SKIPPED の原因特定）

census の全積 2^52 xm() guard の overflow サイトは3つ:
- **onset() R2d = xd²·4m²**（真座標分母 xd = 16m⁴・基底非依存）:
  odd m ≤ 17（m=19 は 1024·19¹⁰ ≈ 6.3e15 > 2^52）。
- **candidates() d2 = denT·detG**（detG = m⁶・中間成長の頂点分母
  ~0.16m⁶・基底非依存）: m≡2(4) は m ≤ 22。
- **candidates() t2 = numT·adjG[j][j]**（基底依存・唯一改良可能）:
  Hermite 基底は adjG_44 = m⁶（双対 u=(0,0,0,m)）。平衡基底は
  adjG_jj = m⁶·|N_j|²/m² で max = m⁶·|w|²/m²: w=(m/4)平坦なら m⁶/4。
  4|m ≤ 44 まで通る（m=44: 2346436·1814078464 ≈ 4.26e15 < 2^52）。
  m=48 は numT·m⁶/4 ≈ 2.03e16 で本質的に不可能（上記）。
  奇数・≡2(4) は t2 以外のサイトが先に当たるため基底変更の利得なし。

## 検証

- 3回 byte-identical・決定論的（LCG は reverifyDefs の RND 基底再生成のみ・
  K2393/K2400 と同一 seed）・sha256 自己検査。
- pin: repro12 全行・K2400 出版 diagonal 行（Z4d{3..16}・D4d 全部）・
  Theorem B pin（4|m 全値で ach・f・rho2・rel・胞型を機械照合）。
- 独立検証器2本（上記）: RHO2XCHECK 1222 checks・COSETXCHECK 26 checks・
  いずれも failures=0。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
- check.py/build.py は repo checkout なし（fast-lane 慣例・開示）。

## ファイル

- `scripts/diag_allm_census.js` — census 本体（機構部 verbatim + driver）
- `scripts/rho2_vertex_xcheck.js` — 独立検証器1（厳密頂点列挙・rho2）
- `scripts/coset_minima_xcheck.js` — 独立検証器2（コセット最小値・Theorem A）
- `output/diagallm-log.json` — run1 正本（42格子・per-lattice 全データ）
- `output/run{1,2,3}.log/.err` — 実行ログ
- `output/rho2-vertex-xcheck.txt`・`output/coset-minima-xcheck.txt` — 検証器出力
- `output/receipts.txt` — 上記全成果の receipt
- `MANIFEST-sha256` — sha256 manifest（manifest 自身を除く）
