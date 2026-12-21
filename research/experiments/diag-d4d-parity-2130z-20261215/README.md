# diag-d4d-parity-2130z-20261215 (K2427): D4d族の奇偶全称構造 — 直交既約性の奇数全称・偶数m面構造の全称・パリティ定理

## スコープ

D4d_m = D4 + Z·(1/m)δ（δ=(1,1,1,1)）のVoronoi構造について、K2423
（diag-d4d-odd-sym・奇数m側の全称kit）を**verbatimで含んだ上で**偶数側を加え、
奇偶の対比を全称的に決着する。決着対象:

1. **K2423(d)決着 — 奇数m直交既約性の全称化**: K2423は
   「rel 26の直交splitがm∈{3..25}の12値で0」という有限censusだった。
   本kit Part Oは、(v,w)ペアのS/Rest所属と交叉積が**整数データでm非依存**
   （[rb|c]のrank・A = rb·rb' ∈ Z・B = c·c' ∈ Z）であることを利用し、
   676 ordered pairs全てについて「交叉積 A+B·u のu∈(0,1/9]共通零集合」を
   none / all / 単一点 u* に剛体分類。**全ペアでu*は1/m²（奇数m）になり得ない**
   ことを機械検証し、⟹ **0 orth splits for ALL odd m ≥ 3**
   （12値census→全称への格上げ）。
2. **K2469(b)決着 — 偶数m面構造の全称化**: K2469（D4D-FACE・偶数mの
   面relint on-set規約）とK2466（D4D-ALLM・偶数m∈{2..28}の14値census）を
   (b,t)座標のパターン引数で全称化:
   - **S1E/S3E**: rel = 8パターン {±b_i} ∪ {±(2/m)u} for ALL even m ≥ 2
     （E型 q = K + j'²u、K≥0補題・j'偶≠0ならq≥4u>0・j'=0ならK≥1。
     T型 q = |b_w|² + u·j'(j'−c)、j'(j'−c) = 4k(k∓1)≥0補題。
     逆は81点grid（β∈{−1,0,1}³・j∈{−2,0,2}）でu∈(0,1/4]区間実行可能性
     → feasible == 8パターン）。
   - **E2**: V = box {|β_i| ≤ 1/2} ∩ {|τ| ≤ 1/m}。16頂点のtight maskは
     m非依存（符号整合制約ちょうど4個）→ **f = (16,32,24,8) for ALL even m**
     （14値でmask multiset完全同一を機械検証）。
   - **E4**: 各頂点のon-set = 16 cell corners（閉形式 {Σ ε_i g_i},
     g_i = σ_i b_i, g_4 = σ'(2/m)u）でdist² = rho² = 3/4+1/m²。
     補題: (σ/2−b)² ≥ 1/4（等号iff b∈{0,σ}）・(σ'−j)²=1 iff j∈{σ'±1}・
     9/4 > rho² ≤ 1。
   - **E5**: dim-d面のrelint on-set = 2^(4−d)（product補題: pinned β_iは
     {0, 2c_i}（c_i=±1/2）・pinned τは{0, 2c_τ}（j∈{0,±2}）・freeは0。
     face hist {1d:8:32, 2d:4:24, 3d:2:8}・内部点on-set 1 →
     **spectrum {1,2,4,8,16} for ALL even m**）。
   - **E6**: 8パターンの64 ordered pairs全てがsplitし交叉積は**恒等的零**
   （A=B=0・m非依存）→ **64 splits for ALL even m**。
3. **Part C**: 偶数m∈{2..28}の14値per-m census（完全window・exact BigInt）。
   rho²・f・rel・ach・cells・onset hist・orth全項目がK2466（D4D-ALLM）の
   出版logとpin一致（相互検証）。rho² = 3/4+1/m²（m=6の7/9を含む全14値）。
4. **Part U — パリティ定理**: rho² = 3/4 + 1/lcm(2,m)²（26 census値で検証。
   奇数はl=2m・偶数はl=m）。**「D4d_mが直交積（orthogonal product）⟺ m偶数」
   が全称定理に格上げ**（K2415のcensus-range観察→全称。奇数側はPart Oの
   0 splits全称・偶数側はE6の64 splits全称）。

## 奇偶対比（Part Uまとめ）

| | 奇数m ≥ 3 | 偶数m ≥ 2 |
|---|---|---|
| rel | 26 | 8 |
| f-vector | (56,144,114,26) | (16,32,24,8) |
| rho² | 3/4+1/(4m²) | 3/4+1/m² |
| relint on-set spectrum | {1,2,3,4,5,8}（K2469出版値） | {1,2,4,8,16}（本kit全称） |
| orth splits | 0（Part O全称） | 64（E6全称） |
| cells | {5:(5,10,10,5):40, 8:(8,24,32,16):16} | {16,32,24,8:16}（4-box） |

（奇数側のspectrum {1,2,3,4,5,8}はK2469の出版値の引用であり本kitでは
機械検証していない。偶数側はE5で全称機械証明。）

## 手法

K2423と同一の(b,t)座標・BigInt Frac・パターン列挙+区間実行可能性。
偶数側の格子特徴づけ: x ∈ D4d_m ⟺ β ∈ Z³, τ = j/m, **j偶**（m偶数・
m非依存の単一パターン）。u = 1/m² ∈ (0,1/4] で全relevance制約はu線形。
Part Oの零集合分類は純整数演算（fraction-free消去のintRank・Fracのu*）。

## K2423ベース部分（verbatim維持）

S0〜S6（26パターンrelevance・56頂点5型・rho²=3/4+1/(4m²)・頂点on-set
{5:40,8:16}・collapsed形）と奇数12値census（K2415 pin 6値・D4D-ALLM一致3値・
新規3値 {21,23,25}）は全て元のまま実行・全PASS（相互の回帰検証も兼ねる）。

## 検証・実行

- 純JS・依存なし・決定論的・BigInt Frac（float不使用）・自己sha256。
- **461 checks failures=0**。3回実行でstdout・log.jsonともbyte-identical
  （stdout sha256 e00f6107…・log.json sha256 d037cfd4…・69,367 bytes）。
  stderrは環境由来のnode [UNDICI-EHPA]警告のみ（PID部分でerrファイルの
  sha256はrun間で異なる・内容は警告のみ）。
- 実装上の注意（本kit開発中に発見・修正）: ベースのaffineHullCenterは
  Gram行列が正則な場合（単体面）のみ正しく、box面（8頂点facet等）では
  null解で先頭頂点にフォールバックする。偶数側の面中心は重心
  （(β,τ)座標でpinned一定・free ±対称を検証の上）で別計算した。
  奇数側は全て単体面のためベースのまま正しい。

## スコープの区別（エピステミック）

- **全称機械証明**: 奇数rel=26・rho²=3/4+1/(4m²)・頂点on-set {5:40,8:16}
  （K2423・S1〜S5）・**奇数直交既約性0 splits（Part O）**・
  **偶数rel=8・f=(16,32,24,8)・頂点on-set 16 cell corners・relint on-set
  2^(4−d)・spectrum {1,2,4,8,16}・64 splits（Part E）**・
  **rho²統一式とパリティ定理（Part U）**。
- **有限census**: 奇数12値（K2423）+ 偶数14値（Part C・全値K2466 pin一致）。
- **per-mのみ（全称未主張）**: 奇数側のf-vector・cells・ach・face-center hist
  （K2423と同じ残置）・奇数側spectrum {1,2,3,4,5,8}（K2469出版値の引用）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## ファイル

- scripts/d4d_parity.js: 検証kit本体（79,261 bytes・sha256 dceba0cf…）
- output/log.json: run3正本（69,367 bytes・3回byte-identical）+ run{1,2,3}.{log,err}
- MANIFEST-sha256: sha256 manifest
