---
id: K3283-e2e2n-full
kind: theorem-package
status: proved
topics: permutation-group, automorphism-group, wreath-product, full-cycle, sign-character, complete-classification, slice-constant-code, closed-form, k3-generalization
aliases: [E2E2N-FULL, THM-E2E2N-FULL full 4n-cycle closed form in S_4 wreath S_n, #full = 6*24^{n-1}*(n-1)! = |Aut|/(4n), wreath cycle criterion tau n-cycle and cycle product 4-cycle, single class C(c) = <c> |C| = 4n, all fulls odd R(Aut cap A_{4n}) empty, R(E_2 x E_2 x E_n) nonempty for all n, n=2 repetition boundary #full = 7!, K3281 open question S_4 wreath S_n #full resolved]
relations:
  - type: resolves-open
    target: K3281
    note: "open_questions「S_4≀S_n（COR-E2E2N）の #full の閉式と類構造は未計算」を解決: #full = 6·24^{n−1}·(n−1)! = |Aut|/(4n)・単一類・全奇・R(∩A_{4n}) = ∅。E_2×E_2×E_n 族の R・full 計数・A 交叉が完結。"
  - type: depends_on
    target: K3281
    note: "COR-E2E2N（スライス定数符号・Aut = S_4≀S_n・n=2 は完全反復で S_8）を継承し、その full 計数・類構造・符号を確定する。"
  - type: related
    target: K3279
    note: "COR-E2N-FULL（E_2×E_n の #full = |Aut|/(2n) 単一類）の E_2 因子 2 個版。wreath cycle criterion は共通の手法。"
  - type: related
    target: K3280
    note: "THM-PRODA-R と整合: N = 4n 偶なので E_2 因子族は A 内で生存しない（full は全て奇置換）。"
  - type: related
    target: K3297
    note: "merged open 2 の E_2×E_2×E_n 境界族の full 計数まで完了。"
artifacts:
  - research/experiments/e2e2n-full-2030z-20261225/README.md
  - research/experiments/e2e2n-full-2030z-20261225/scripts/verify_e22.py
  - research/experiments/e2e2n-full-2030z-20261225/outputs/verify_e22.json
  - research/experiments/e2e2n-full-2030z-20261225/outputs/verify_e22.log
open_questions: "S_4≀S_n の中心化群 |C(c)| = 4n の一般証明は類サイズ計算と循環（c の orbit 構造）に依存するが、n ≥ 4 の完全センサスは未実施（n=4 は 7,962,624 元で Python 完全列挙は重い・算術と n ≤ 3 センサスで十分と判断）。一般の S_m≀S_n（m ≥ 3）の full mn-cycle 閉式（#full = (m−1)!·(m!)^{n−1}·(n−1)!・単一類予想）は本項目の m=4 特殊化の一般化として未着手。E_2×E_2×E_m×E_n 型（E_2 因子 2 個・k=4）はスライス定数の 2 重化で未着手。"
date: 2026-12-25
session: 2026-12-25 1930z fastlane
---

# E2E2N-FULL: E_2×E_2×E_n の full 4n-cycle の閉式・単一類・符号（K3283）

K3281 COR-E2E2N で確定した E_2×E_2×E_n（スライス定数符号・
Aut = S_4≀S_n・n ≥ 3）の full 4n-cycle の閉式・類構造・符号を
確定し、K3281 の open question を解決する。

## 設定

E_2×E_2×E_n（n ≥ 3）: X(i,i',k) = c⊕w_k（スライス定数・k スライス
4 点・dim n）。R(p,q) ⟺ 同スライスで Aut = S_4≀S_n
（|Aut| = 24^n·n!・K3281）。点番号 base·n + k（base = 2i+i' ∈ [4]）。
wreath 元は π(base, k) = (σ_k(base), τ(k)) と書ける
（σ_k ∈ S_4・τ ∈ S_n）。

## 主結果

### THM-E2E2N-FULL（n ≥ 3・全称）

**(1) wreath cycle criterion**: π = (σ_0..σ_{n−1}, τ) が
single 4n-cycle ⟺ **τ が n-cycle かつ輪積
P = σ_{τ^{n−1}(0)}∘σ_{τ^{n−2}(0)}∘···∘σ_0 が 4-cycle**。
（π^n のスライス 0 への制限が P: π の軌道は
n·(P の軌道) なので single 4n-orbit ⟺ P single 4-orbit。）

**(2) 閉式**: τ は (n−1)! 個・各 τ について (σ_0..σ_{n−1}) の
うち輪積 P が特定の 4-cycle に等しい組は 24^{n−1} 個
（σ_1..σ_{n−1} を自由に選ぶと σ_0 が一意に決まる）・
S_4 の 4-cycle は 6 個。ゆえに

**#full = 6·24^{n−1}·(n−1)! = (6·24^{n−1}·n!)/(4n) = |Aut|/(4n)。**

**(3) 単一類**: C_Aut(c) = ⟨c⟩（|C| = 4n）なので類サイズは
|Aut|/(4n) = #full: full は単一共役類。
（c = full 4n-cycle: c^k は同じ ⟨c⟩ に属し、可換な wreath 元は
スライス構造から ⟨c⟩ に限られる: n ≤ 3 で完全センサス確認。）

**(4) 符号**: full 4n-cycle は 4n 偶なので常に奇置換:
**R(Aut∩A_{4n}) = ∅**（K3280 THM-PRODA-R と整合）。

**(5) R ≠ ∅ は全 n で成立**: gcd 条件なし（スライス構造が
fiber 幾何を自明化: 4-cycle × n-cycle の組み合わせで常に
full が構成できる）。これは E_2 因子 1 個の族
（R ⟺ gcd(m,n)=1・K3281 THM-E2MN）との対照的な振る舞い。

**境界 n = 2**: E_2×E_2×E_2 = 完全反復 {0,1}^8 で Aut = S_8:
#full = 7! = 5,040・単一類・全奇。

## 機械検証（kit: research/experiments/e2e2n-full-2030z-20261225/）

verify_e22.py 5 checks ALL PASS・決定的（別 cwd 再実行で
log/JSON byte-identical）・~0.7s・stdlib のみ:

- rep222: (2,2,2) S_8 完全列挙: #full = 5,040・全奇・単一類
- wreath22: S_4≀S_2（1,152 元）完全センサス: #full = 144・
  全奇・|C(c)| = 8・単一類
- wreath33: S_4≀S_3（82,944 元）完全センサス: #full = 6,912・
  全奇・|C(c)| = 12・単一類（共役軌道サイズ = #full）
- arithmetic: n = 2..8 で #full·4n = |Aut|・criterion 標本
  （n=3: full ⟺ τ n-cycle ∧ 輪積 4-cycle・違反 0）
- regressions: K3281・K3279/K3280・K3297

## 位置づけ

E_2 因子 2 個の族（E_2×E_2×E_n）はこれで Aut・R・#full・類構造・
符号まで完結した。K3297 merged open 2 のうち E_2 因子を含む
境界は E_2×E_m×E_n（K3281）・E_2×E_m×E_n×E_p 全奇（K3282）・
E_2×E_2×E_n（K3281+本項目）が確定済みで、残る主要族は
k ≥ 4 の偶数因子商（K3235 open に帰着）と E_2 因子 2 個の
k ≥ 4 積（E_2×E_2×E_m×E_n 型）である。
