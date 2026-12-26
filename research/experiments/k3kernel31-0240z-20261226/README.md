# k3kernel31-0240z-20261226: B3 (3,1) カーネルの全称閉包 (K3324)

K3321 (K3-KERNEL・(3,0))・K3322 (XGAP-BAD) の続き。K3322 が残した
B3 (3,1) 形（z = −2, D_x = 3, D_y = 1）を全称排除した。
結論: **奇数帯 k=3 type d 類に B3 (3,1) 形 bad config は存在しない**。
これで **B3 の残りは (0,1) のみ、K3-RED の残る bad config は
D_x = 0 端点形（B1 (0,1..4)・B2 (0,1..3)・B3 (0,1)）と偶数帯のみ**。

## 還元チェーン（K3321/K3322 と同一構造）

1. **XGAP-SPLIT (K3322)**: D_x = 3 ⟹ split (3,0)/(0,3) ⟹ x 距離 3
   ペア（R-gap 9）を強制。
2. **Q3-C (K3320)**: q0 = 3・c ∈ {1/3, 2/3}。
3. **AO (K3320) + TYPE-LEM (K3321)**: M = p²q・p ≡ 2 (mod 3)・
   q ≡ 1 (mod 3)（p⁵ と p ≡ 1 は統一型で gap-9 不可能）。
4. **GAP-FACT (K3321)**: gap pair (z₁,z₂)/(z₂,z₃)（(z₁,z₃) 不可能）・
   8 つの因数分解方程式 ⟹ α−β ∈ {1,3,9} または α+β ∈ {3,9}。
5. **鏡映被覆 (K3321)**: P-a/P-b 解析で全パターン被覆。

## (3,1) の shape 条件

D_y = 1 ⟺ (上位2つの S の和) − (S_p + S_q) = 3（S = 3y）。
第3点 tr（役割上の残り点）が S 3位なら左辺 = 0 なので矛盾し、
tr が 1 位 or 2 位なら左辺 = S_tr − min(S_p, S_q)。よって

> **D_y = 1 ⟺ S_tr − min(S_p, S_q) = 3**

を k3grind31.js の shape 条件として実装した（k3grind.js の
「Sv[tr] ≤ Sv[pp] && Sv[tr] ≤ Sv[qq]」（D_y = 0）の差し替え）。
それ以外の全フィルタ（gap = top-2 x・P-a/P-b 役割・v_p argmax・
u_q argmin・P-b の bottom-pair gap 9・integrality・domain・type・
r_j mod 3・σ-consistency・abs-sign・q prime）は K3321 と同一。
z target は 3z = −6 のみ（B4 は D_y = 0 定義なので (3,1) に
z = −4 は存在しない）。

## 機械 grind（完了・0 サバイバー）

- **bounded**（Cauchy bound は K3321 と同じ最大 1,195,691:
  det/num の構造は zt に依存しない次数解析で boundedness は
  同一、zt = −6 は K3321 の ztargets に含まれていた bound の
  部分集合）:
  - d = 1: 109.2s・solves 63,293,952・**SURVIVORS 0**
  - d = 3: 215.0s・solves 127,036,416・**SURVIVORS 0**
  - d = 9: 210.6s・solves 126,669,312・**SURVIVORS 0**
  - (8,1),(7,2),(5,4)（α+β = 9 族）は各 d 実行に同梱。
- **dependent**: k3line31.js（k3line2.js を zt = −6 に制限）。
  shape 条件なしのスーパーセット解析: feasible 144・無効
  (α,β) 80・**64 直線すべて空**（passing points 0・t ∈ ±150,000・
  正準特殊解）。空なら shape 条件はさらに制約を課すだけなので
  (3,1) も自動的に閉じる。K3321 の 128 直線 = 64 (zt=−6) +
  64 (zt=−12) と整合。
- **数値**: E-ENDPT（K3322 追伸）で M ≤ 1e7・20,434 クラス中
  (3,1) 形出現 0。

## スクリプト

| ファイル | 役割 |
|---|---|
| `scripts/k3grind31.js` | (3,1) bounded grind 本体（K3321 k3grind.js の zt/shape 条件差し替え版） |
| `scripts/k3line31.js` | (3,1) dependent 直線解析（zt=−6 制限・スーパーセット） |

## 再現

```sh
node scripts/k3grind31.js 1195691 grind 1  # ~110s, SURVIVORS 0
node scripts/k3grind31.js 1195691 grind 3  # ~215s, SURVIVORS 0
node scripts/k3grind31.js 1195691 grind 9  # ~210s, SURVIVORS 0
node scripts/k3line31.js 150000            # 64 lines all empty
```

## エピステミック状態

K3-KERNEL-31 は全称定理（手証明の還元チェーン K3321/K3322 を
継承 + 記号サブケース有限閉包 grind）。数値検出は独立確認で証明の
代替ではない。**K3-RED 不等式（D ≥ 6）自体は未証明**: 残る
D_x = 0 端点形（B1 (0,1..4) 非対称枝・B2 (0,1..3)・B3 (0,1)）と
偶数帯。実測下界（E-ENDPT: z=2 で min D_y = 4・z=4 で 14・
z=−2 で 8）は必要下界（4, 5, 2）を上回っており、弦の高さの
精密化で閉じる見込み。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（checkout なし）。
