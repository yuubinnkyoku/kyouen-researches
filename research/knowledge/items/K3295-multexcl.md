---
id: K3295-multexcl
kind: theorem-package
status: proved
topics: product-code, automorphism-group, semidirect-product, mult-type, full-cycle, orbit-bound, conjugacy-witness, general-k, universal-proof, axis-permutation
aliases: [MULT-EXCL, THM-MULT-EXCL general k all dims >= 3: no element (g, tau) with tau != 1 of (Prod S_{d_i}) semidirect equal-dim axis-permutation group is a full cycle on the N-grid, proof: L = ord(tau), pi^L = g g^tau ... g^{tau^{L-1}} is coordinatewise (tau^L = 1), within each tau-cycle of length c_g the coordinate factors G_j are mutually conjugate (G_{j+1} = sigma_{j+1} G_j sigma_{j+1}^{-1}, preserved under powers), so a witness point exists whose pi^L-orbit is at most (Prod_fixed d_i)(Prod_g d_g) = N / Prod_g d_g^{c_g-1}, but a full cycle forces every pi^L-orbit to be N/gcd(L,N) >= N/L >= N/Prod c_g, and c_g < d_g^{c_g-1} holds strictly for all c_g >= 2, d_g >= 3 (c=2: 2 < d; c>=3: c < 3^{c-1} <= d^{c-1}), giving lcm(c_g) <= Prod c_g < Prod d_g^{c_g-1} hence contradiction, avoids the Landau-function obstruction (order of S_d element can exceed d) via witness-point conjugacy instead of order bounds, resolves K3289 CONJ-MULT4 (85536-element finite enumeration 0 full cycles), upgrades COR-K6GEN nu_4 = Prod (d_i-1)! [pairwise coprime] to fully proved, generalizes K3288 k=3 mult exclusion (pi^2 orbit inequality) to all k, verified: multexcl complete enumerations (3,3,3,3) mult=S_4 29808 elements + (3,3,3) 1080 + (3,3,5) 4320 + (3,3,3,5) transpositions 77760 all 0 full cycles, samples (3,3,3,5) 3-cycles 40000 + (3,3,5,5) 18000 all 0, witness 272 samples orbit <= bound, arith 838 checks, nu4 (3,4,5,7) count 207360 + 50-sample N-cycle, ALL PASS deterministic]
relations:
  - type: resolves-open
    target: K3289
    note: "CONJ-MULT4 (mult 型元は full cycle にならない・有限列挙 85,536 元 0 件で分離されていた予想) を一般 k・全次元 ≥ 3 で全称証明。これにより COR-K6GEN の ν_4 = Π(d_i−1)!·[pairwise coprime] が完全証明に昇格。"
  - type: depends_on
    target: K3288
    note: "k=3 mult 除外 (π² 軌道長不等式) の一般 k への拡張・単純化。E3AUT-EVEN の mult 除外は本定理の k=3 特例。"
  - type: depends_on
    target: K3289
    note: "4-fold product Aut 構造 (THM-E4AUT-EVEN) と CONJ-MULT4 の分離を前提に、予想部分を証明で埋めた。"
  - type: related
    target: K3284
    note: "WREATH-FULL (full cycle の計数側) と本定理 (mult 除外側) で ΠE の Aut full-cycle 構造が確定。"
artifacts:
  - research/experiments/multexcl-2145z-20261225/README.md
  - research/experiments/multexcl-2145z-20261225/scripts/verify_multexcl.py
  - research/experiments/multexcl-2145z-20261225/outputs/verify_multexcl.json
  - research/experiments/multexcl-2145z-20261225/outputs/verify_multexcl.log
open_questions: "本定理は (ΠS)⋊Mult の元の mult 除外のみを扱う。Aut がこの半直積より真に大きい場合 (H-type 例外・E_2 因子の wreath 構造・より大きな対称性) の full-cycle 分類は別途。τ の作用が等次元軸に限らない一般化 (非等次元軸置換は作用として定義されないため本設定では出現しない) は不要。k = 1 (自明)・d_i = 2 の境界は本定理の適用範囲外 (K3289 の wreath 計数が別扱い)。"
date: 2026-12-25
session: 2026-12-25 2145z fastlane
---

# MULT-EXCL: mult 型元の full cycle 不可能性の一般 k 全称証明（K3295）

## THM-MULT-EXCL（全称証明・一般 k・全次元 d_i ≥ 3）

**主張**: G = (S_{d_1}×…×S_{d_k}) ⋊ Mult（Mult =
等次元軸置換群 Π_d S_{k_d}）の grid
[d_1]×…×[d_k]（N = Πd_i 点）への自然作用において、
mult 部 τ ≠ 1 の元 π = (g, τ) は決して full cycle
（N-cycle）にならない。

**証明**:
1. L = ord(τ) とおくと τ^L = 1 なので
   π^L = g·g^τ·…·g^{τ^{L−1}} は座標ごと作用
   （各座標因子 G_j ∈ S_{d_j}）。
2. τ の長さ c_g のサイクル内では座標因子が互いに共役:
   G_{j+1} = σ_{j+1}G_jσ_{j+1}^{-1}（べきを取っても
   共役性は保存される）。よって「サイクル内の全座標が
   同一サイクル長 a ≤ d_g の点に対応する証拠点」が存在し、
   その π^L-軌道は
   ≤ (Π_fixed d_i)·(Π_g d_g) = N/Π_g d_g^{c_g−1}。
3. π が full cycle なら π^L の全軌道は
   N/gcd(L,N) ≥ N/L ≥ N/Π_g c_g。ところが
   c_g < d_g^{c_g−1} はすべての c_g ≥ 2・d_g ≥ 3 で
   厳密に成立し（c=2: 2 < d・c≥3: c < 3^{c−1} ≤ d^{c−1}）、
   lcm ≤ 積より L ≤ Π c_g < Π d_g^{c_g−1}。
   よって証拠点の軌道 < N/gcd(L,N) となり矛盾。∎

**K3288 の k=3 証明との違い**: k=3 証明は
「|σ²| ≤ m」型の位数評価を使っていたが、S_d の元の
位数は Landau 関数 g(d) で d を超え得る
（例: S_8 の (123)(45678) の 2 乗は位数 15 > 8）。
本証明は軌道の評価を「点の軌道」に取り、共役性から
証拠点を構成することでこの障害を回避し、かつ一般 k で
成立する。c=2 では証拠点の軌道 ≤ d_g（K3288 の
pair 軌道 ≤ d²/4 評価を改善）、c ≥ 3 では
Π d_g^{c_g−1} の指数利得が効く。

## 帰結

- **CONJ-MULT4 解決**（K3289 が有限列挙 85,536 元・
  0 件で分離していた予想）。**COR-K6GEN の
  ν_4 = Π(d_i−1)!·[pairwise coprime] が完全証明に昇格**
  （mult 除外が唯一の予想部分だった）。
- K3288 の k=3 mult 除外（π² 軌道長不等式）の一般 k
  への拡張。E3AUT-EVEN の mult 除外は k=3 特例。
- K3284 WREATH-FULL（計数側）と合わせ、clean regime
  の ΠE Aut の full-cycle 構造が完全に確定:
  full cycle ⟺ τ = 1 かつ全 σ_i が d_i-cycle かつ
  lcm(d_i) = N。

## 検証（verify_multexcl.py・stdlib のみ・決定的）

- **multexcl**: 完全列挙 (3,3,3,3) mult=S_4
  29,808 元・(3,3,3) 1,080 元・(3,3,5) 4,320 元
  （K3288 列挙規模と一致）・(3,3,3,5) transposition
  77,760 元、標本 (3,3,3,5) 3-cycle 40,000 元・
  (3,3,5,5) 18,000 元。すべて full cycle 0 件。
- **witness**: 補題 2（証拠点の π^L-軌道 ≤
  N/Π d_g^{c_g−1}）を 272 標本で機械確認。
- **arith**: c < d^{c−1} バッテリー（d ≤ 60・c ≤ 12）
  ・lcm ≤ 積、838 チェック。
- **nu4**: (3,4,5,7)（pairwise coprime）で
  full cycle 計数 = Π(d_i−1)! = 207,360（算術）+
  50 標本で N-cycle 性確認。

ALL PASS・決定性（RNG seed 固定・別 cwd 再実行で
JSON は meta.elapsed_sec 以外完全一致）。
