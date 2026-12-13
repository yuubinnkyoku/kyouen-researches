# parabola-ddim-moment-curve-s0-allbranch-1045z-20261213 — 単一交換 taxonomy と全レジッド family-min モデル

2026-12-13 1045z 高速レーンセッション。0845z レーン（K2264/K2265 出版）の継続。
開始時点の最新 main は 2e2bceeb（11:05Z 時点、六角形レーンの push）、
出版直前の HEAD は 041269ae（11:07:45Z・n11/六角形/放物線n=34 の各レーンと並走）。

## 位置づけ

K2265（amendment 2）は一般分支（4 ≤ m ≤ d−1, m = min(k, 2d−k)）で
family-min 予測モデルを d=2..50 全 2162 レジッド完全一致させたが、
promotion gap (a) として「被覆の全称化」と「m ≤ 3 分支・k=0/k=d 分支は
モデルの範囲外（データのみ）」を残していた。本セッションはこの残課題を解決した:

1. **単一 2-exchange の完全分類（taxonomy・普遍命題・紙証明 + 機械交叉検証）**
   — window-minus-hole 上の単一交換を 3 型 (A/B/C) に完全分類。
2. **新規 multi-exchange 族 5 族（F_U1/U2/V1/V2/V3・明示構成・閉形式 inc）**
   — m=1,2,3 分支の深い μ 値を実現する和保存構成。
3. **全レジッド family-min モデル（Ê ∪ F）**
   — μ₂..μ₇ = 6最小の distinct 値 of Ê∪F が **d=2..70 全 5037 レジッドで完全一致**。
   K2265 の一般分支モデル（J/H/I/R/b/sporadic）は Ê∪F に包含され、
   これまでデータのみだった m≤3・k=0・k=d 分支も同一モデルで被覆。
4. **分支別閉形式（k0/m1/m2/m3/kd・piecewise・d=2..70 全点から機械抽出）**
   — k=0 分支では単一交換側の普遍証明つき。

## 定理T（単一 2-exchange の完全分類・普遍）

d ≥ 2, k ∈ [0, 2d], s₀ = (d−k) mod 2d とし、
W₁ = 定理A の最小ノルム witness（0845z キット・K2241 一般化の s₀ 版）。
k = 0 のとき W₁ = [−d+1, d]（単一ブロック・h=−d は端）、
k ≥ 1 のとき W₁ = [−d, d] ∖ {h}, h = −d+k。
W₁ の任意の単一 2-exchange（{x,y} ⊂ W₁ を除去し {u,v} を追加、
u,v ∉ W₁ ∪ {x,y}, u ≠ v, x+y = u+v, inc = u²+v²−x²−y² > 0）は
ちょうど次の 3 型のいずれかである:

- **(A) 両側ギャップ型**: u ≤ −d−eps（eps=1 if k≥1, 0 if k=0）, v ≥ d+1。
  x = −d+a, y = d−b（a ∈ [1,2d], b ∈ [0,2d], (a,b) ≠ (k の穴)）と書くと
  u = x−p, v = y+p, **p ≥ max(a+eps, b+1)** が強制され、
  **inc = 2p(2d−a−b+p)**（閉形式・p について厳密増加）。
- **(B) hole+右ギャップ型 (k ≥ 1)**: {u,v} = {h, d+t}, 1 ≤ t ≤ 2d−k。
  x+y = k+t が強制され、**inc = (d−k)² + (d+t)² − x² − y²**。
- **(C) hole+左ギャップ型 (k ≥ 1)**: {u,v} = {h, −d−t}, 1 ≤ t ≤ k−1。
  x+y = k−2d−t が強制され、**inc = (d−k)² + (d+t)² − x² − y²**
  （x = −d+a, x′ = −d+a′, a+a′ = k−t のとき inc = k²+t²−a²−a′² に簡約）。

同側 2 点追加は不可能: 追加点が両方右側なら u+v ≥ 2d+2 > x+y（≤ 2d）、
両方左側なら u+v ≤ −2d−1 < x+y（≥ −2d+2 if k=0, ≥ −2d if k≥1）で和保存に反する。
追加される 2 点のうち最大 1 点だけが h になれる（穴は 1 個）。
h を含まない追加は (A)、含む追加は相手点の位置から (B)/(C) 以外あり得ない。

### 証明の骨子

追加点は W₁ の外、すなわち (−∞, −d−1] ∪ {h} ∪ [d+1, ∞) に落ちる
（k=0 では −d も外: W₁ = [−d+1,d]）。和保存 x+y ∈ [−2d, 2d] と
同側 2 点の和の範囲から同側追加は排除される。h を使わない追加は
左 1 点・右 1 点のみ ⟹ (A)。h を使う追加は相手点が [−d,d] 内なら占有と
衝突し、d より大なら (B)、−d 未満なら (C)。型内の inc 式は直接計算。
p の下界は u, v が W₁ 外である条件そのもの。(B)/(C) の t の範囲は
x+y ∈ [−2d, 2d] から強制される。

### 機械交叉検証（T1）

`model_check.py` T1: d=2..12 全 165 レジッドで、parametric Ê（3型の閉形式全列挙・
CAP=13d+40 以下の値）と brute-force 全単一交換列挙（full_E・窓 [−4d−10, 4d+10]）
の値集合が完全一致。ALL PASS（`output/model_check.log`）。

K2264 の J/H/I/R 族・既知族（b-family・4d+2）の値は全て (A)/(B)/(C) の
特定パラメータとして Ê に包含される（例: k=0 の SB 族 = (A) の a=1,b=0,p=1 で 4d）。

## 系T-k0（k=0 分支の単一交換スペクトル・普遍・d ≥ 5）

k = 0 では W₁ は単一ブロックなので (B)/(C) は空で、単一交換の値は
(A) のみから生じる。p₀ = max(a, b+1) を固定したとき inc は p について
厳密増加なので、各 (a,b) の最小値は p = p₀ で達成される。inc ≤ 12d−6
となる (A) の値は、d ≥ 5 のときちょうど

```
{4d, 8d−4, 8d, 8d+4, 12d−12, 12d−6}
```

である（この 6 値は d ≥ 5 で狭義増加列をなす）。

**証明**: (A) の inc = 2p(2d−a−b+p), p ≥ p₀ = max(a, b+1), a ≥ 1, b ≥ 0,
y−x = 2d−a−b ≥ 1。
- p₀ = 1 ⟹ (a,b) = (1,0) ⟹ inc = 4d。
- p₀ = 2 ⟹ (a,b) ∈ {(1,0),(1,1),(2,0),(2,1)} ⟹ {8d+4, 8d, 8d, 8d−4}。
- p₀ = 3 ⟹ (a,b) ∈ {(1,2),(2,2),(3,0),(3,1),(3,2)} ⟹ {12d, 12d−6, 12d, 12d−6, 12d−12}。
- p₀ ≥ 4: a+b ≤ min(2p₀−1, 2d−1)。p₀ ≤ d なら inc ≥ 2p₀(2d+1−p₀) は
  p₀ ∈ [4,d] で凸（上放物線）なので最小は端点: min(8(2d−3), 2d(d+1)) = 16d−24（d ≥ 4）。
  p₀ ≥ d+1 なら y−x = 1 が強制され inc = 2p₀(1+p₀) ≥ 2(d+1)(d+2) > 16d−24（d ≥ 4）。
  いずれも 16d−24 ≥ 12d−6 に必要なのは d ≥ 4.5、特に d ≥ 5 で 12d−6 より大。
∎

したがって **k=0 分支の μ₂..μ₇ の安定形（d ≥ 5）は単一交換だけで
普遍的に決定される**: 6 値が全てスペクトル値であることは (A) の
明示構成（(a,b,p) = (1,0,1), (1,1,2), (2,1,2), (1,0,2), (3,2,3), (2,2,3)）から全称的。
被覆側（この 6 値未満のスペクトル値が他に存在しない）は単一交換に限り全称的。
multi-exchange を含む被覆は d ≤ 70 で機械検証（T3・下記）。

## 系T-m1・系T-m2（m=1・m=2 分支の単一交換スペクトル・全称・d ≥ 6）

同じスライス解析が m = 1（k=1・鏡映 2d−1）と m = 2（k=2・鏡映 2d−2）にも
適用できる。機械交叉: `scripts/corollary_m12_check.py`（d=6..70・violations=0・
`output/corollary_m12_check.log`）。

### 系T-m1（d ≥ 6）: Ê(k=1) ∩ [1, 8d+2] = {4d−2, 4d+2, 8d−8, 8d−4}

h = 1−d。型C は空（t ≤ k−1 = 0）。

- **型A**（u=−d+a−p, v=d−b+p, p ≥ max(a+1, b+1), a ≠ 1）:
  - p=1 ⟹ (a,b)=(0,0) ⟹ inc = 2(2d+1) = **4d+2**。
  - p=2 ⟹ a=0, b ≤ 1 ⟹ {8d+8, 8d+4} > 8d+2。
  - p=3 ⟹ a ∈ {0,2}, b ≤ 2, a+b ≤ 4 ⟹ inc ≥ 6(2d−1) = 12d−6 > 8d+2。
  - p ≥ 4, p ≤ d ⟹ a+b ≤ 2p−2 ⟹ inc ≥ 2p(2d+2−p) ≥ 16d−16 > 8d+2（d ≥ 3）。
  - p ≥ d+1 ⟹ y−x = 2d−a−b ≥ 1 ⟹ inc ≥ 2p(1+p) ≥ 2(d+1)(d+2) > 8d+2。
- **型B**（{u,v} = {h, d+t}, 1 ≤ t ≤ 2d−1, x+y = 1+t; 和固定の下で x²+y² は
  端寄りで最大なので y = d−c, x = 1+t−d+c, 2c ≤ 2d−2−t と参数化）:
  ```
  inc(t,c) = 2t(2d−1) + 2c(2d−c−t−1)
  ```
  有効域（c ≤ (2d−2−t)/2）で c について単調増。よって 2t(2d−1) ≤ 8d+2 が必要で
  t ≤ 2。
  - t=1: c=0 → **4d−2**, c=1 → **8d−8**, c ≥ 2 → ≥ 12d−18 > 8d+2（d ≥ 6）。
  - t=2: c=0 → **8d−4**, c ≥ 1 → ≥ 12d−12 > 8d+2（d ≥ 4）。

∴ 単一交換で 8d+2 以下の値はちょうど上の 4 値。残る安定 2 値
8d−2, 8d+2 は F_U1/F_U2 が全 d ≥ 2 で全称供給（S1–S4b）。
**m=1 の安定 6 値集合 {4d−2, 4d+2, 8d−8, 8d−4, 8d−2, 8d+2} は
d ≥ 6 で値側・被覆（単一交換側）とも全称的に決定される**。

### 系T-m2（d ≥ 6）: Ê(k=2) ∩ [1, 8d−8] = {4, 4d−4, 4d+2, 8d−12, 8d−8}

h = 2−d。

- **型C**（{u,v} = {h, −d−t}, t ≤ k−1 = 1）: t=1 のみ。x+y = k−2d−t = 1−2d で
  x, y ∈ [−d,d]∖{h} とすると y ≥ −d より x ≤ 1−d、ゆえ順序対は
  x ∈ {−d, 1−d} のみで、集合として**唯一の対 {−d, 1−d}**。
  ```
  inc = (d−2)² + (d+1)² − d² − (d−1)² = 4
  ```
  （−d, 1−d とも h = 2−d と異なり常に占有）。**μ₂(m=2) = 4 は
  この単一 witness により全 d ≥ 2 で全称**。
- **型B**（x+y = 2+t; y = d−c, x = 2+t−d+c, 2c ≤ 2d−3−t）:
  ```
  inc(t,c) = t(4d−4) + 2c(2d−2−t−c)
  ```
  - t=1: c=0 → **4d−4**, c=1 → **8d−12**, c ≥ 2 → ≥ 12d−24 > 8d−8（d ≥ 5）。
  - t=2: c=0 → **8d−8**, c ≥ 1 → ≥ 12d−18 > 8d−8（d ≥ 3）。
  - t ≥ 3 → ≥ 12d−12 > 8d−8。
- **型A**（p ≥ max(a+1, b+1), a ≠ 2）:
  - p=1 ⟹ (a,b)=(0,0) ⟹ **4d+2**。
  - p=2 ⟹ a ≤ 1, b ≤ 1 ⟹ {8d+8, 8d+4, 8d} の全て > 8d−8。
  - p=3 ⟹ a ≤ 1, b ≤ 2, a+b ≤ 3 ⟹ inc ≥ 6(2d) = 12d > 8d−8。
  - p ≥ 4 ⟹ ≥ 16d−16 > 8d−8（d ≥ 2）。

∴ 単一交換で 8d−8 以下の値はちょうど上の 5 値。残る安定 1 値
4d+8 は F_V1 が全 d ≥ 2 で全称供給（S1–S4b）。
**m=2 の安定 6 値集合 {4, 4d−4, 4d+2, 4d+8, 8d−12, 8d−8} は
d ≥ 6 で値側・被覆（単一交換側）とも全称的に決定される**。

## 新規 multi-exchange 族（明示的 window-minus-holes 構成）

各族は window 区間から holes を除いた 2d 相異整数集合 X（と鏡映 −X）で、
sum(X) = s₀・2d 相異・inc = norm(X) − norm(W₁) = 閉形式値 を満たす。
妥当性は `model_check.py` T2 が d=2..70 の各 (d,k) で「sum==s₀・2d相異・
inc==claimed」を機械検証（該当レジッドでのみ値を追加・F-errs=0）。

| 族 | window | holes | inc（閉形式） | 主レジッド |
|---|---|---|---|---|
| F_U1 | [−d−1, d+1] | {−d, −d+2, d−1} | **8d−2** | m=1（k=1, 2d−1）|
| F_U2 | [−d−1, d+2] | {−d, −d+2, d, d+1} | **8d+2** | m=1 |
| F_V1 | [−d−2, d+1] | {−d−1, −d, −d+1, d} | **4d+8** | m=2 |
| F_V2 | [−d−1, d+1] | {−d+1, −d+2, d} | **4d+6** | m=3 |
| F_V3 | [−d−2, d+1] | {−d−1, −d, −d+2, d} | **4d+10** | m=3 |
| F_m4 | [−d−1, d+1] | {−d+1, −d+3, d} | 4d+8 | m=4（K2264 から再掲）|
| F_m6 | [−d−3, d] | {−d−2, −d−1, −d+1, −d+2} | 40 | m=6（K2264 から再掲）|

sporadic（小 d・明示集合・`model_check.py` SPORADICS に同一覧）:

- (d,k)=(2,2): X={−5,0,2,3} → 28（μ₇）
- (d,k)=(3,3): X={−4,−3,0,1,2,4} → 18（μ₅）・X={−5,−2,0,1,2,4} → 22（μ₆）
- (d,k)=(4,4): X={−6,−3,−2,0,1,2,3,5} → 28（μ₇）
- (d,k)=(3,2): X={−5,−1,0,1,2,4} → 20（μ₇）
- (d,k)=(4,2): X={−5,−3,−2,0,1,2,4,5} → 28（μ₇）

### F 族の全称性（記号検証・`scripts/f_family_symbolic.py`）

各 F 族の構成要素は d のアフィン式なので、count・sum・norm は d の多項式
（次数 ≤ 3）であり、厳密な係数演算（Fraction）で以下が**恒等式として**
検証できる（`output/f_family_symbolic.log`・SYMBOLIC ALL PASS）:

- **S1**: |X(d)| = 2d（恒等式）
- **S2**: sum(X(d)) = d − k（族の目標レジスタ k: U1/U2→1, V1→2, V2/V3→3, m4→4, m6→6）
- **S3**: norm(X(d)) − norm(W₁(d)) = 宣言された inc 閉形式（恒等式）
- **S4**: holes 相互の衝突解は d < 2 にのみ存在（d ≥ 2 で相異）
- **S4b**: holes は window [L,R] 内（全 d ≥ 2 のアフィン不等式）

したがって **各 F 族は全 d ≥ 2 で有効な 2d 相異整数集合**であり、
sum(X) = d−k なので目標レジスタ (d,k)（k ≤ d）と鏡映レジスタ (d, 2d−k)
（−X・sum = k−d）で値 inc がスペクトル値であることが**全称的**に従う
（sporadic 6 は固定小 d 集合で最初から自明に厳密）。これにより
K2267 の昇格課題 (a)（F 構成の値側の全称化）は解決した。
被覆側（6最小一致）は引き続き d ≤ 70 の機械検証。

## 全レジッド family-min モデル

**モデル**: μ₂..μ₇ = 6最小の distinct 値 of Ê(d,k) ∪ F(d,k)。
Ê = 定理T の 3 型 parametric 値集合（CAP=13d+40）、F = 上表の族 + sporadic
（該当レジッドのみ発火）。

**検証（`output/model_check.log`・全 ALL PASS）**:

- **T1** taxonomy 交叉 d=2..12（165 レジッド）: parametric == brute-force。
- **T2** F 構成 d=2..70 全 (d,k): 484 value-adds、閉形式 inc 完全一致・errs=0。
- **T3** 全レジッド d=2..70（**5037 レジッド**・k=0..2d 完全）:
  6最小 distinct(Ê∪F) == μ₂..μ₇ が**完全一致 fail=0**。
  μ表は層別BFS depth6（K2258 包含定理で μ₇ まで厳密）。
- **T5** 鏡映不変性: table[(d,k)] == table[(d,2d−k)]（K2250 と整合）。
- **T4** CAP 正当化: 全レジッド max μ₇ = 834 < 13d+40。

**エピステミック区分**:

| 主張 | 根拠 | 範囲 |
|---|---|---|
| 定理T（3型分類） | 紙証明 + T1 機械交叉 | **全称** |
| 系T-k0（6値集合・値側・被覆・単一交換側） | 上の証明 | **全称（d ≥ 5）** |
| 系T-m1・系T-m2（m=1,2 分支の6値集合・値側・被覆・単一交換側。μ₂(m=2)=4 は全 d≥2） | 上の証明 + corollary_m12_check.py 交叉 | **全称（d ≥ 6）** |
| F 族の値はスペクトル値 | T2 構成検証 + 記号検証 S1–S4b（多項式恒等式） | **全称（全 d ≥ 2）** |
| 6最小一致（被覆含む） | T3 | 機械 d=2..70 のみ。d > 70 は未知 |
| μ₂..μ₇ 表の値そのもの | K2258 包含（全称定理）+ 実装 | 厳密。d≤50 は既出版表とバイト一致、d=51..70 は P₇ 境界監査つき |

μ 値の厳密性の補強（本セッション追加）:

- **projection match**: 自前再計算（`compute_mu_table.py 50`）と既出版
  mu67_spectrum.tsv（0845z）の投影 (d,k,mu2..mu7) が 2597/2597 バイト一致
  （`output/projection_match.log`）。
- **P₇ 境界監査**: d=51..70 全 2440 レジッドで depth7 の層 P₇ に
  P₁..P₆ に現れない μ₇ 未満の値が存在しないことを確認（violations=0・
  `output/p7_boundary_all.log`）。K2258 の depth6 厳密性の境界を
  拡張レンジで直接機械検証したもの。

## 分支別閉形式（branch_formulas）

`scripts/branch_formulas.py` が d=2..70 全点の μ₂..μ₇ から
piecewise 線形閉形式を機械抽出（`output/branch_formulas.tsv`・
`.txt` は witness 差分つき）。分支 = k0（k=0）, m1/m2/m3
（m = min(k,2d−k) = 1,2,3）, kd（k=d）。一般分支（4 ≤ m ≤ d−1）の
閉形式は K2262/K2263/K2265 参照（本モデルで被覆）。

大きな d での安定形（抽出値・観察として提示。**k0 を除き全称未主張**）:

| 分支 | μ₂ | μ₃ | μ₄ | μ₅ | μ₆ | μ₇ |
|---|---|---|---|---|---|---|
| k0 | 4d | 8d−4 | 8d | 8d+4 | 12d−12 (d≥5) | 12d−6 (d≥4) |
| m1 | 4d−2 | 4d+2 | 8d−8 (d≥3) | 8d−4 (d≥3) | 8d−2 (d≥3) | 8d+2 (d≥4) |
| m2 | 4 | 4d−4 (d≥3) | 4d+2 (d≥4) | 4d+8 (d≥5) | 8d−12 (d≥6) | 8d−8 (d≥6) |
| m3 | 6 | 12 (d≥5) | 4d−6 (d≥5) | 4d+2 (d≥5) | 4d+6 (d≥6) | 4d+10 (d≥7) |
| kd | 2d | 4d−4 (d≥4) | 4d (d≥4) | 4d+2 (d≥4) | 6d−12 (d≥8) | 6d−6 (d≥9) |

小 d の遷移帯の piecewise 全形は TSV 参照（例: kd μ₇ は d=8..9 で 8d−24、
d=7..8 で 40 などの遷移片をもつ）。branch witness 差分（R→A の交換内容）の
サンプル（d=12, 15 の全分支）が `.txt` にある。これにより各 μ 値が
(A)/(B)/(C) のどの型の単一交換か、F 族の multi-exchange かが確認できる
（例: m1 d=12 の μ₆=94・μ₇=98 は F_U1/F_U2 の 3 点交換、m2 d=12 の
μ₆=84・μ₇=88 は Type A の 2 点交換、m3 d=12 の μ₃=12 は Type C）。

## ファイル

```
scripts/
  s0_minnorm_theorem.py    依存: candidate/norm_of/all_sets_norm_le/blocks_of
                           （0845z 公開版と同一ロジックの再取得コピー）
  mu4_hierarchy_check.py   依存: exchanges_of/layers/mus_from_layers（同上）
  compute_mu_table.py      μ表生成（層別BFS depth6・d と出力パスを引数に）
  model_check.py           主検証器 T1/T2/T3/T5/T4（usage: model_check.py DMAX MU_TSV）
  branch_formulas.py       分支別 piecewise 閉形式抽出 + witness 差分
  p7_boundary_check.py     K2258 境界監査（usage: p7_boundary_check.py D_FROM D_TO）
  f_family_symbolic.py     F 族の全称記号検証（S1–S4b・Fraction 厳密係数）
  corollary_m12_check.py   系T-m1/系T-m2 の機械交叉（usage: corollary_m12_check.py DMAX）
output/
  model_check.log          T1–T5 ALL PASS（d=2..70・5037 レジッド）
  mu_allbranch_d70_ext51_70.tsv  μ表拡張 d=51..70（2440 行・列 d,k,m,s0,mu2..mu7）
                           ※ d≤50 は既出版 mu67_spectrum.tsv とバイト一致なので再掲しない
  projection_match.log    既出版表との 2597/2597 バイト一致の記録
  p7_boundary_all.log     d=51..70 全 2440 レジッド・violations=0
  branch_formulas.tsv/.txt  分支別閉形式（全 piecewise）・witness 差分
  f_family_symbolic.log   F 族 S1–S4b SYMBOLIC ALL PASS
  corollary_m12_check.log 系T-m1/系T-m2 d=6..70 violations=0
```

## 再現手順

```sh
python3 compute_mu_table.py 70 mu_all_d70.tsv        # 約18分（分割実行可: dmax 指定）
python3 model_check.py 70 mu_all_d70.tsv             # 約10秒 → T1–T5 ALL PASS
python3 branch_formulas.py 70 mu_all_d70.tsv         # 1秒未満
python3 p7_boundary_check.py 51 70                   # 約11分（chunk 推奨）
python3 f_family_symbolic.py                          # 1秒未満 → S1–S4b SYMBOLIC ALL PASS
python3 corollary_m12_check.py 70                     # 1秒未満 → violations=0
```

d ≤ 50 の μ表は 0845z キットの mu67_spectrum.tsv（列 d,k,mu2..mu7）と
投影比較で等価（projection_match.log）。本キットの表は m, s0 列を追加。

## 残課題（次回候補）

1. **m=3, kd 分支の安定形の全称化**: m=1, m=2 は系T-m1・系T-m2 で
   全称化済み（本キット README）。同じ型A/B/C スライス解析の反復で
   m=3（安定形 {6, 12, 4d−6, 4d+2, 4d+6, 4d+10}）と
   kd（{2d, 4d−4, 4d, 4d+2, 6d−12, 6d−6}）も全称決定できる見込み。
   kd の μ₂ = 2d は型C（k=d: t ≤ d−1）由来と推察される。
2. **μ₈ 以降への拡張**: depth を 8 以上にした表と K2263 (j=8) データとの接続。
3. **被覆の全称化（d > 70）**: multi-exchange の体系的一般下界
   （値側は F 族記号検証で全称化済み。残るは「他の multi-exchange が
   第6最小未満を作らない」ことの一般証明）。
4. kd 分支 μ₆/μ₇ の遷移帯（mod 周期に見えた抽出は 6d−12/6d−6 安定形で解消済み）
   の構造説明、D∞ 漸近則、d=4 レジッド走査、r 人対戦版・円・直線整数論。
