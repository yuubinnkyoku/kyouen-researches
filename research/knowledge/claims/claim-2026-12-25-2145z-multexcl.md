# claim 2026-12-25 2145z: multexcl

- **status: CLOSED (proved・K3295)**
- session: 2026-12-25 2145z fastlane
- lane: product-code / automorphism-group（K3289 CONJ-MULT4
  の全称解決・COR-K6GEN ν_4 の証明昇格）

## claim

(Π S_{d_i}) ⋊ Mult（等次元軸置換）の mult 型元 (g, τ)・
τ ≠ 1 は grid 上で決して full cycle にならない、を
一般 k・全次元 d_i ≥ 3 で全称証明する。

**THM-MULT-EXCL** (全称):
- L = ord(τ) とすると π^L は座標ごと作用。
- τ-サイクル内の座標因子は互いに共役
  (G_{j+1} = σ_{j+1}G_jσ_{j+1}^{-1}・べきでも保存)。
- 証拠点の π^L-軌道 ≤ N/Π_g d_g^{c_g−1}。
- full cycle なら全軌道 = N/gcd(L,N) ≥ N/Π c_g。
- c_g < d_g^{c_g−1} (c=2: 2 < d・c≥3: c < 3^{c−1})
  が常に厳成立 → 矛盾。∎

K3288 の k=3 証明の位数評価 (|σ²| ≤ m) は Landau 関数
障害 (S_d の元の位数 > d) で一般には成り立たないが、
共役性による証拠点構成で回避し一般 k で成立させる。

並走注意: 反映前に最新 main を取り直す。11×11 空盤 UNKNOWN
不変・verdicts 不消費。

## 結果（CLOSE 時点）

- **K3295-multexcl (proved) として出版**。
  kit: research/experiments/multexcl-2145z-20261225/・
  検証器 verify_multexcl.py 4 チェック ALL PASS・決定性
  確認 (seed 固定・別 cwd 再実行で JSON 完全一致)。
- multexcl: 完全列挙 (3,3,3,3) 29,808 元・(3,3,3)
  1,080 元・(3,3,5) 4,320 元・(3,3,3,5) transposition
  77,760 元 + 標本 58,000 元、すべて full cycle 0 件。
- witness: 証拠点軌道 ≤ N/Π d_g^{c_g−1} を 272 標本で確認。
- arith: c < d^{c−1}・lcm ≤ 積 838 チェック。
- nu4: (3,4,5,7) coprime で full 計数 207,360 +
  N-cycle 標本確認。
- **K3289 CONJ-MULT4 解決・COR-K6GEN ν_4 が完全証明に
  昇格**。K3288 k=3 mult 除外の一般化。K3284 WREATH-FULL
  と合わせ clean regime ΠE Aut の full-cycle 構造が確定
  (full ⟺ τ = 1・全 σ_i が d_i-cycle・lcm(d_i) = N)。
