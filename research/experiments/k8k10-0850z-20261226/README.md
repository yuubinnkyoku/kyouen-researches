# k8k10: q0 ∈ {8,10} kernel 側 D ≤ 5 の完全理論パッケージ（EQ-GAP2-GEN・EQ-MOD2Q0・KERNEL-SPACE・ALL-SPLIT-K8K10・GAP-FAM・E-CENSUS-1E9）

session: 2026-12-26 0850Z fastlane（kyouen k3 class-invariant レーン）
対象: q0 ∈ {4, 6, 8, 10}（焦点は 8, 10）の k = 3 クラス（3点同一円・有理中心 c = w0x/q0）

## クラスの定義（census 準拠・K3341/K3328 と同一）

中心 c = w0x/q0（0 < c < 1, gcd(w0x, q0) = 1）の円上の 3 点
(x_i, y_i)（x_i ∈ ℤ, y_i ∈ ℤ_{>0}）で (q0·x_i − w0x)² + (q0·y_i)² = M。
クラス不変量は kx（A = q0x − w0x ≡ kx (mod q0), gcd(kx, q0) = 1）で
w0x = (q0 − kx) mod q0。鏡映類 kx と q0 − kx は同サイズ。
D = 2·max(X,T) − U_full = |X−T| + Dx + Dy（Dabs 恒等式）、
Dx = X − (x_p − x_q), Dy = T − (y_p + y_q), z = a_p − b_q
（p = argmax(x+y), q = argmin(x−y), analyze() は K3328 キット
k3eqlow.js から逐語移植・idfail 検査で Dpred/Dabs と照合）。
kernel 側 = Dx > 0、端点側 = Dx = 0。

## 成果 1: EQ-GAP2-GEN（全称・初等証明・新規）

**主張**: q0 = 2h・原始類（gcd(kx, q0) = 1）のクラスに属する任意の
2 点の x-gap は h の倍数。k = 3 に限らず任意の k ≥ 2 で成立。

**証明**: 2 点 i, j に対し A_i = q0·x_i − w0x とおくと
A_i² ≡ M (mod q0²)（A_i² + q0²y_i² = M より）なので
A_i² − A_j² ≡ 0 (mod 4h²)。A_i − A_j = q0(x_i − x_j) = 2h·w
（w = x_i − x_j ∈ ℤ、A ≡ kx mod q0 より）。また
A_i + A_j ≡ 2kx (mod 2h) なので A_i + A_j = 2kx + 2h·m（m ∈ ℤ）。
ゆえに (A_i − A_j)(A_i + A_j) = 4h·w·(kx + hm) ≡ 0 (mod 4h²)
⟹ w·(kx + hm) ≡ 0 (mod h) ⟹ w·kx ≡ 0 (mod h)
⟹ w ≡ 0 (mod h)（gcd(kx, h) = 1）。∎

q0 = 4（h = 2）の場合が K3328 EQ-GAP2（x-gap 偶数）。
q0 ∈ {6, 8, 10} への一般化は本成果。機械検証: census 1e9 で
4,634,320 k=3 クラス・全点対で xgapFail = 0。

**系（EQ-GAP2-GEN から即時）**: Dx ≡ 0 (mod h)（Dx = X − (x_p − x_q)
は 2 つの x-gap の差）。kernel 側は Dx ≥ h。

## 成果 2: EQ-MOD2Q0 / EQ-8 / EQ-10（全称・初等証明）

**EQ-MOD2Q0**: クラスの任意の点で M ≡ w0x² (mod 2q0)。
証明: M = (q0x − w0x)² + (q0y)² で q0²x² と 2q0·x·w0x と q0²y² は
すべて 2q0 の倍数 ⟹ M ≡ w0x² (mod 2q0)。∎（原始性不要）

**EQ-8**（q0 = 8, 原始類）: M mod 16 ∈ {1, 9}。
M ≡ 1 (mod 16) ⟺ w0x ∈ {1, 7}、M ≡ 9 ⟺ w0x ∈ {3, 5}
（w0x² mod 16: 1²=1, 7²=49≡1, 3²=9, 5²=25≡9）。

**EQ-10**（q0 = 10, 原始類）: M mod 20 ∈ {1, 9}。
M ≡ 1 (mod 20) ⟺ w0x ∈ {1, 9}、M ≡ 9 ⟺ w0x ∈ {3, 7}
（w0x² mod 20: 1, 81≡1, 9, 49≡9）。

機械検証: census 1e9 で modFail = 0（全 k3 クラス）。

## 成果 3: KERNEL-SPACE（無条件・純算術完全列挙）

制約: D = 2·max(Dy, Dx+z) − z ≤ 5、Dx, Dy ≥ 0、(Dx,Dy) ≠ (0,0)
（L-CONC）、|z| ≤ 5（L-AUTO）、Dx ≡ 0 (mod h)（成果 1 で無条件化）。
(z, Dx, Dy) を全走査した完全列挙（shape モード・決定的）:

| q0 | h | kernel D≤5 形状数 | 形状 (z, Dx, Dy) |
|----|---|------|------|
| 4  | 2 | 17 | Dx∈{2,4}: (−5,2,0)(−5,4,0)(−4,2,0)(−4,4,0)(−3,2,0)(−3,2,1)(−3,4,0)(−3,4,1)(−2,2,0)(−2,2,1)(−1,2,0)(−1,2,1)(−1,2,2)(1,2,0)(1,2,1)(1,2,2)(1,2,3) |
| 6  | 3 | 9  | (−5,3,0)(−4,3,0)(−3,3,0)(−3,3,1)(−2,3,0)(−2,3,1)(−1,3,0)(−1,3,1)(−1,3,2) |
| 8  | 4 | 4  | (−5,4,0)(−4,4,0)(−3,4,0)(−3,4,1) |
| 10 | 5 | 1  | (−5,5,0) |
| ≥12| ≥6| 0  | （EQ-LEQ5-GEN: kernel 側 Dx ≥ h ≥ 6 > 5）|

端点側 D ≤ 5 は 23 形で q0 非依存（Dx = 0 は h 制約を受けない）。
K3328 の D ≤ 3 kernel 13 形（(−2,2,0)(−1,2,0)(−1,2,1) を含む）と
交差検証 ALL PASS（d3Check = true, missing/extra 空）。

**EQ-LEQ5-GEN（系・無条件）**: kernel 側 D ≤ 5 ⟹ q0 ≤ 10
（Dx ≥ h かつ Dx ≤ D ≤ 5）。q0 ≥ 12 の kernel D ≤ 5 は存在しない。

## 成果 4: ALL-SPLIT-K8K10（全称・初等証明）

**主張**: q0 ∈ {8, 10} で kernel 側 D ≤ 5 のクラスの M は
不活性平方部分 c = 1（all-split）。q0 = 6 では c ∈ {1, 3, 9}。

**証明**: kernel 側 D ≤ 5 で h ∈ {3,4,5} なら Dx = h（Dx ≡ 0 mod h、
Dx ≥ h、2h > 5）。3 点の x 座標は两端込みで隣接 gap を g1, g2
（g_i ≥ h、同一類内で x 座標はすべて相異なる: A = q0x − w0x が
2 点で等しければ o² = M − q0²y² も等しく y も等しくなり同点）。
p = q（bb 最大と aa 最小が同一点）なら Dx = X ≥ g1 + g2 ≥ 2h > 5
で D ≤ 5 に矛盾するため p ≠ q。
Dx = X − (x_p − x_q) = h なので x_p − x_q = X − h ∈ {±X, ±g1, ±g2}。
X = g1 + g2 ≥ 2h より ±X は不成立（X = h/2 < 2h または h = 0）、
−g_i も不成立（X = h − g_i ≤ 0）。ゆえに x_p − x_q = g1 または g2
で、もう一方の gap が h。すなわち **x-gap h の点対が存在し、
その A-gap は q0·h = 2h²**。
D-SCALING（K3412・q0 と c は互いに素で適用可）で A = c·A′ より
c | 2h²。c は奇数（不活性部分）なので c | h²。
- q0 = 8: h² = 16、c 奇 ⟹ c = 1。
- q0 = 10: h² = 25、c | 25 で c の素因子は ≡ 3 (mod 4)、5 ≡ 1 ⟹ c = 1。
- q0 = 6: h² = 9、c ∈ {1, 3, 9}（3 は不活性）。∎

q0 = 4（h = 2）の Dx = 4 形では gap = 2h = 4 の可能性があり
この議論では c = 1 が出ない（Dx = 2 形のみ A-gap 8）。q0 = 4 の
低 D 側の c = 1 は K3412 INERT-LOW（別経路）で既出。

## 成果 5: GAP-FAM（全称・構成的族補題）

**主張**: q0 = 2h・t ≡ b (mod 2) の整数 t, b に対し
M = (t² + h²)(b² + h²) は、円 |z|² = M 上の 2 つの格子点
z1 = α·β̄ = (h² + tb) + h(b − t)i、z2 = αβ = (tb − h²) + h(b + t)i
（α = t + hi, β = b + hi）を持つ。N(z1) = N(z2) = M・
**A-gap（実部差）= 2h²**・y 座標 = (b−t)/2, (b+t)/2 ∈ ℤ。

**証明**: N(α)N(β) = M、z1 = αβ̄ と z2 = αβ はノルム M。
Re(z1) − Re(z2) = (h² + tb) − (tb − h²) = 2h²。t ≡ b (mod 2) により
y ∈ ℤ。∎

既知 2 族の一般化: h = 2 は K3330 PQ2-FAMILY、h = 3 は K3339
dx3-family。**既知の kernel 低 D witness 5 つすべてが族内分解**:

| M | q0 | h | (t, b) | 形状 |
|---|----|----|--------|------|
| 6929 = (3²+4)(23²+4) | 4 | 2 | (3, 23) | (−11,2,0) D=11（K3395 FAM-KILL-D11 sharp witness・K3411 と同じ M を族分解で説明）|
| 12325 = (4²+9)(22²+9) | 6 | 3 | (4, 22) | (−4,3,0) D=4 |
| 166225 = (17²+16)(23²+16) | 8 | 4 | (17, 23) | (−4,4,0) D=4 |
| 9968425 = (73²+16)(43²+16) | 8 | 4 | (43, 73) | (−5,4,0) D=5 |
| 331409 = (12²+25)(44²+25) | 10 | 5 | (12, 44) | (−5,5,0) D=5 |

機械検証（witness モード）: 5 witness・鏡映類込み 10 クラスすべてで
gapPair の A-coords が族点 (Re z1, Im z1), (Re z2, Im z2) と
（|A| 正規化付きで）一致・normCheck = true・allOk = true。

## 成果 6: E-CENSUS-1E9（有限・完全列挙）

焦点 census（K3341 の 2e7 版を 50× 拡張・全 M ≤ 10⁹ を漏れなく、
2 パス分節方式・SEG = 25M・メモリ約 1GB 制約内）:

| q0 | k3 クラス数 | minD | minKerD | kernel D≤5 | 端点 D≤5 |
|----|------------|------|---------|-----------|---------|
| 4 | 2,107,686 | 4 | 11 | 0（D ≤ 10 まで真空） | 2（M=425 の B2 形 (2,0,3)） |
| 6 | 1,049,154 | 4 | 4 | 2（M=12325・(−4,3,0)） | 0 |
| 8 | 1,191,724 | 4 | 4 | 4（M=166225・(−4,4,0)、M=9968425・(−5,4,0)） | 0 |
| 10 | 285,756 | 5 | 5 | 2（M=331409・(−5,5,0)） | 0 |

- **kernel D ≤ 5 実現形は M ≤ 10⁹ で上記 8 クラス（4 M × 鏡映 2）のみ**。
  すべて fam fit + 機構一致（gapPair = 族点）。2e7 → 2e8 → 1e9 で
  実現形集合は不変（新規ゼロ）。
- **q0 = 4 kernel D ∈ {6..10} 真空が M ≤ 10⁹ で維持**（K3411
  KERNEL-D11-SCAN の all-split 有限掃引と独立な exhaustive-M 検証。
  K3412 INERT-LOW により D ≤ 11 は c = 1 なので all-split 帰着と
  整合）。
- 全 4,634,320 クラスで idfail = 0・xgapFail = 0・modFail = 0
  （EQ-GAP2-GEN・EQ-MOD2Q0 の大規模交差検証）。
- 2e7 での回帰: k3 per-Q0 が K3341 published 値
  (56180, 23494, 26538, 5516) と完全一致・既知 10 違反クラスを
  完全再現。
- **kernel D ≤ 15 名簿（kernelMid）**: 62 クラス（31 M × 鏡映 2）。
  2e8 → 1e9 で名簿不変（新規ゼロ）。全 62 クラスが Dy = 0・
  Dx ≡ 0 (mod h)（EQ-GAP2-GEN と整合）。q0 = 10 は D ∈ {5, 10, 15}
  すべて 5 の倍数、q0 = 8 は Dx ∈ {4, 12}、q0 = 6 は Dx ∈ {3, 9, 15}、
  q0 = 4 は D ∈ {11, 13}（M = 6929, 2873 で K3414 KERNEL-LOWD-SCAN2
  の D ≤ 26 名簿 {11,13,17,19,21,22,25} の D ≤ 15 部分と完全一致）。

## エピステミック区分

- **EQ-GAP2-GEN・EQ-MOD2Q0/EQ-8/EQ-10・KERNEL-SPACE・EQ-LEQ5-GEN・
  ALL-SPLIT-K8K10・GAP-FAM**: 手証明（全称・初等）+ 機械交差検証
  （1e9 census・witness grounding）。KERNEL-SPACE は有限形状空間の
  完全算術列挙（EQ-GAP2-GEN の無条件化により前提なし）。
- **E-CENSUS-1E9**: 有限計算（M ≤ 10⁹）。全称主張しない。
  kernel D ≤ 5 実現形の完全性（「この 8 クラスしかない」）は
  M ≤ 10⁹ の有限言明であり、全称言明ではない（ALL-SPLIT-K8K10 +
  GAP-FAM により候補は族インスタンスに制限されるが、族内の
  D ≤ 5 完全分類は未解決の次課題）。
- kernel D ≤ 15 名簿の安定性・Dy = 0 集中は有限観測。

## 検証・再現

- `node scripts/k8k10.js shape`（形状空間 + K3328 13 形交差検証）
- `node scripts/k8k10.js witness`（5 witness grounding）
- `node scripts/k8k10.js census <MMAX>`（焦点 census・2e7 で 3 秒・
  1e9 で 57 秒・Node.js stdlib のみ）
- 決定性: census 2e8 を別 cwd で再実行し byte-identical
  （elapsedSec のみ除外）。census のメモリ改良（クラス処理の
  セグメント内化・SEG 25M）で 2e7 結果は変更なし（回帰一致）。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。
