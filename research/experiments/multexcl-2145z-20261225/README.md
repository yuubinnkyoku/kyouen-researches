# multexcl-2145z-20261225 — MULT-EXCL 検証キット (K3295)

## 目的

K3289 が有限列挙 (85,536 元・0 件) で分離していた
CONJ-MULT4「mult 型元は full cycle にならない」を
**一般 k・全次元 ≥ 3 で全称証明**した K3295
(THM-MULT-EXCL) の機械検証。

## 主張

**THM-MULT-EXCL** (全称・一般 k・d_i ≥ 3):
G = (S_{d_1}×…×S_{d_k}) ⋊ Mult（等次元軸置換群）の
mult 部 τ ≠ 1 の元 (g, τ) は grid [d_1]×…×[d_k]
(N = Πd_i 点) 上で決して full cycle にならない。

証明の骨子:
1. L = ord(τ) で π^L = g·g^τ···g^{τ^{L−1}} は座標ごと作用。
2. τ-サイクル (長さ c_g・次元 d_g) 内の座標因子は互いに
   共役 (G_{j+1} = σ_{j+1}G_jσ_{j+1}^{-1}・べきでも保存)。
   証拠点の π^L-軌道 ≤ (Π_fixed d_i)(Π_g d_g)
   = N/Π_g d_g^{c_g−1}。
3. full cycle なら全軌道 = N/gcd(L,N) ≥ N/L ≥ N/Π c_g。
   c_g < d_g^{c_g−1} (c=2: 2 < d・c≥3: c < 3^{c−1} ≤
   d^{c−1}) が常に厳成立し lcm ≤ 積なので矛盾。∎

K3288 の k=3 証明の位数評価 (|σ²| ≤ m) は Landau 関数
(S_d の元の位数は d を超え得る) で一般には成り立たない。
共役性による証拠点構成で回避したのが本証明の核心。

## 検証 (verify_multexcl.py・stdlib のみ・決定的)

- **multexcl**: 完全列挙 (3,3,3,3) mult=S_4 29,808 元・
  (3,3,3) mult=S_3 1,080 元・(3,3,5) mult=S_2 4,320 元
  (K3288 列挙規模と一致)・(3,3,3,5) transposition
  77,760 元、標本 (3,3,3,5) 3-cycle 40,000 元・
  (3,3,5,5) 18,000 元。すべて full cycle 0 件。
- **witness**: 補題 2 (証拠点の π^L-軌道 ≤
  N/Π d_g^{c_g−1}) を 272 標本で機械確認。
- **arith**: c < d^{c−1} (d ≤ 60・c ≤ 12)・
  lcm ≤ product の 838 チェック。
- **nu4**: (3,4,5,7) pairwise coprime で full cycle
  計数 = Π(d_i−1)! = 207,360 (算術) + 50 標本で
  N-cycle 性確認 (full-cycle σ の積は coprime なら
  自動的に N-cycle)。

結果: ALL PASS (outputs/verify_multexcl.json)。決定性:
RNG seed 12345 固定・別 cwd 再実行で JSON は
meta.elapsed_sec 以外完全一致。

## 実行方法

```sh
python3 scripts/verify_multexcl.py outputs
```
