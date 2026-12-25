---
id: K3284-wreath-full
kind: theorem-package
status: proved
topics: permutation-group, wreath-product, full-cycle, conjugacy-class, centralizer, sign-character, complete-classification, closed-form, block-recovery, g-generalization
aliases: [WREATH-FULL, THM-WREATH-FULL S_m wreath S_n full mn-cycle complete determination, wreath cycle criterion tau n-cycle and cycle product m-cycle, #full = (m-1)! (m!)^{n-1} (n-1)! = |W|/(mn), single class C_W(c) = <c> |C| = mn, LEM-BLOCK-RECOVER block system recovered from c^n orbits, LEM-WREATH-SIGN sgn = (-1)^{m(n-#orbits(tau))} prod sgn(sigma_k), forced product prod sgn(sigma_k) = (-1)^{m-1}, R(W cap A_{mn}) empty iff mn even, COR-G-WREATH G wreath S_n #full = (n-1)! |G|^{n-1} c_G, full classes biject G-conjugacy classes of m-cycles, c_G = kappa_G |G| / m, K3283 open general S_m wreath S_n and general centralizer proof resolved]
relations:
  - type: resolves-open
    target: K3283
    note: "open_questions「一般の S_m≀S_n（m ≥ 3）の full mn-cycle 閉式（#full = (m−1)!·(m!)^{n−1}·(n−1)!・単一類予想）は未着手」と「S_4≀S_n の中心化群 |C(c)| = 4n の一般証明」を解決: 閉式・単一類とも全 m,n で全称証明（|C(c)| = mn は C_{S_{mn}}(c) = ⟨c⟩ から即時に一般証明され、n ≤ 3 センサス不要）。"
  - type: generalizes
    target: K3283
    note: "THM-E2E2N-FULL（m=4: #full = 6·24^{n−1}·(n−1)!・単一類・全奇）の全 m 一般化。criterion・閉式・単一類・符号のすべてが m=4 特殊化として回復（anchors (4,2)=144・(4,3)=6912 は本キットのセンサスと完全一致）。"
  - type: generalizes
    target: K3279
    note: "COR-E2N-FULL（m=2: Aut(E_2×E_n) = C_2≀S_n・#full = |Aut|/(2n)・単一類）の全 m 一般化。(2,n) センサス n=2..6 が 2^{n−1}(n−1)! で回帰。"
  - type: related
    target: K3280
    note: "THM-PRODA-R と整合: E_2×E_n（N=2n）・E_2×E_2×E_n（N=4n）は mn 偶なので full は全て奇置換で R(Aut∩A_N) = ∅（本項目の符号論の m=2/4 特殊化）。mn 奇（m,n とも奇）なら R(W∩A_{mn}) = R(W) ≠ ∅。"
  - type: related
    target: K3281
    note: "THM-E2MN（Aut(E_2×E_m×E_n) = C_2^{mn}⋊Aut(Q')）・COR-E2E2N（Aut = S_4≀S_n）とともに、S_m≀S_n 型の Aut を持つ符号族が本定理の適用先。E_2^k×E_n スライス定数族の S_{2^k}≀S_n 化（k ≥ 3）は未着手の残課題。"
artifacts:
  - research/experiments/wreath-full-2045z-20261225/README.md
  - research/experiments/wreath-full-2045z-20261225/scripts/verify_wreath.py
  - research/experiments/wreath-full-2045z-20261225/outputs/verify_wreath.json
  - research/experiments/wreath-full-2045z-20261225/outputs/verify_wreath.log
open_questions: "E_2×E_2×E_2×E_n 型スライス定数族の Aut = S_8≀S_n 化（k ≥ 3 の E_2^k 因子・E_2×E_2×E_m×E_n 型（K3281 open の継承））。G ≤ S_m が非推移的（m-cycle を持たない）場合の R(G≀S_n) の自明性は c_G = 0 で従属済みだが、imprimitive な入れ子（G ≤ S_a≀S_b の多段 wreath）への class 法則の拡張は未着手。11×11 探索への接続: R ≠ ∅ 判定の wreath 構造利用は長期レーンへの橋渡し候補。"
date: 2026-12-25
session: 2026-12-25 2030z fastlane
---

# WREATH-FULL: S_m≀S_n の full mn-cycle の完全決定と G≀S_n 一般化（K3284）

K3283 が m=4 特殊化として残した「一般の S_m≀S_n の full mn-cycle
閉式・単一類予想」と「|C(c)| = mn の一般証明」を解決し、
さらに G ≤ S_m に対する G≀S_n まで一般化する。
K3279（m=2）・K3283（m=4）は本定理の特殊化として回復する。

## 設定

W = S_m≀S_n（imprimitive 作用）: 点 (b,k) ∈ [m]×[n]
（点番号 b·n + k・N = mn）に
π(b,k) = (σ_k(b), τ(k)) と作用する。|W| = (m!)^n·n!。
G ≤ S_m に対する G≀S_n は同じ作用の部分群（|G|^n·n!）。
full = single N-cycle。R(G) = G 内の full N-cycle 全体。

## 主結果

### THM-WREATH-FULL（m,n ≥ 1・全称）

**(1) criterion**: π = (σ_0..σ_{n−1}, τ) が full ⟺
**τ が n-cycle かつ輪積
P = σ_{τ^{n−1}(0)}∘σ_{τ^{n−2}(0)}∘⋯∘σ_{τ(0)}∘σ_0 が m-cycle**。
（τ が n-cycle でないなら点 (b,k) の軌道の射影は τ-orbit に
閉じ m(n−1) 点未満。τ が n-cycle なら (b,0) の軌道は
n·(P の b の軌道) なので full ⟺ P が推移的 ⟺ P は m-cycle。）

**(2) 閉式**: **#full = (m−1)!·(m!)^{n−1}·(n−1)! = |W|/(mn)**。
（τ は (n−1)! 個。各 τ について σ を τ-orbit に沿って
k_0 = 0, k_1 = τ(0), … と並べると P = σ_{k_{n−1}}∘⋯∘σ_{k_0}。
σ_{k_0}..σ_{k_{n−2}} は自由（(m!)^{n−1}）で、σ_{k_{n−1}} は
P を m-cycle にする条件で決まる: Q = σ_{k_{n−2}}∘⋯∘σ_{k_0} に
対し σ_{k_{n−1}} = P∘Q^{−1} は m-cycle P と一対一（(m−1)! 個）。）

**(3) 単一類・中心化群**: **C_W(c) = ⟨c⟩（|C| = mn）**で
full は W 内で**ちょうど1つの共役類**（類サイズ = |W|/(mn) = #full）。
- C_{S_{mn}}(c) = ⟨c⟩（N-cycle の中心化群・標準）と ⟨c⟩ ⊆ W から
  C_W(c) = ⟨c⟩。**これは全 m,n で一般証明される**
  （K3283 open「|C(c)| = 4n の一般証明は n ≤ 3 センサス依存」の解決）。
- 単一類: **LEM-BLOCK-RECOVER** — c ∈ W が full なら
  block system {[m]×{k}} は c^n の軌道分解として c から正準復元
  される（c^n は各 block を安定化し、その block 上の作用は
  P の共役（m-cycle）なので各 block が c^n の軌道）。
  ゆえに任意の g ∈ S_{mn} が gcg⁻¹ = c′（c′ も full）を満たせば
  g は c^n の軌道を c′^n の軌道に写し block を block に保つので
  g ∈ W。S_{mn} 内で full 同士は共役だから W 内でも単一類。

**(4) 符号**: **LEM-WREATH-SIGN**:
sgn(π) = (−1)^{m(n−#orbits(τ))}·∏_k sgn(σ_k)
（π = ι∘ρ・ρ(b,k) = (b,τ(k)) は b ごとに τ-orbit のサイクルで
sgn(ρ) = (−1)^{m(n−#orbits(τ))}・ι は block 内で sgn(σ_k)）。
full では sgn = (−1)^{mn−1} なので
**∏_k sgn(σ_k) = (−1)^{m−1} が強制**され、
**R(W∩A_{mn}) = ∅ ⟺ mn 偶**（m or n 偶）。
mn 奇（m,n とも奇）では R(W∩A_{mn}) = R(W) ≠ ∅（criterion から
R(W) ≠ ∅ は常に成立・gcd 条件なし）。

境界: n = 1 では W = S_m・full = m-cycle（#full = (m−1)!）・
m = 1 では W ≅ S_n・full ⟺ τ n-cycle（#full = (n−1)!）で
閉式・単一類はそのまま成立。

### COR-G-WREATH（G ≤ S_m・m,n ≥ 1・全称）

G≀S_n ⊆ S_m≀S_n でも criterion は同値（作用の性質のみに依存）で:

- **#full = (n−1)!·|G|^{n−1}·c_G**（c_G = #{P ∈ G : P は m-cycle}）。
  計数は THM と同一（末尾 σ = P∘Q^{−1} ∈ G ⟺ P ∈ G）。
- **C_{G≀S_n}(c) = ⟨c⟩（|C| = mn）**（C_{S_{mn}}(c) = ⟨c⟩ ⊆ G≀S_n）。
- **full の共役類は G 内の m-cycle の G-共役類と一対一**
  （**#classes = κ_G**）:
  - 不変量方向: h = (γ, ρ) ∈ G≀S_n が π を π′ に共役すれば
    τ′ = ρτρ⁻¹ で、共役公式は
    σ′_{ρ(k)} = γ_{τ(k)}∘σ_k∘γ_k⁻¹（k = ρ⁻¹(m)・輪積の
    輪岳計算で P′ = γ_{k_0}·P·γ_{k_0}^{−1}・k_j = τ^j(0)）。
    よって P の G-共役類は共役不変量。
  - 構成方向: P′ = γPγ⁻¹ なら ρ(τ^j(0)) = τ′^j(0) と
    γ_{k_0} = γ・γ_{k_{j+1}} = σ′_{m_j}γ_{k_j}σ_{k_j}^{−1} の
    帰納的構成で h ∈ G≀S_n が得られる（輪周条件は
    P′ = γ_{k_0}Pγ_{k_0}^{−1} そのもの）。
  - **c_G = κ_G·|G|/m**: m-cycle P ∈ G の中心化群は
    C_G(P) = C_{S_m}(P) ∩ G = ⟨P⟩（位数 m）なので
    各 G-類のサイズは |G|/m。
- **S_m では κ = 1**（m-cycle は S_m 内単一類）で主定理の
  単一類が回復。一般の G では崩れる: A_3≀S_n は 2 類・
  C_4≀S_n は 2 類・C_5≀S_n は 4 類（アーベル群では P 自身が
  不変量）・A_5≀S_2 は 2 類（S_5 の 5-cycle 類は A_5 で分裂）・
  **A_4≀S_n は c_G = 0（4-cycle は奇置換）で #full = 0**
  （A_4 が推移的でも R = ∅ の例）。

## 機械検証（kit: research/experiments/wreath-full-2045z-20261225/）

verify_wreath.py **8 checks ALL PASS**・決定的（別 cwd 再実行で
log byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）・
~4.9 秒・stdlib のみ:

- **criterion_census**: S_m≀S_n 完全センサス 17 ペア
  （(1,3),(1,4),(2,2)..(2,6),(3,1)..(3,4),(4,1)..(4,3),(5,1),(5,2),(6,2)・
  最大 S_6≀S_2 = 1,036,800 元）: 全要素で full ⟺ criterion
  （両方向・違反 0）・#full = 閉式（(6,2) = 86,400 = 120·720）・
  sgn(full) = (−1)^{mn−1}・∏ sgn(σ_k) = (−1)^{m−1}。
- **single_class**: 共役 BFS（スライス内隣接互換 + 隣接 block 交換
  の生成元で共役軌道 g e g^{−1} を閉包）で全 17 ペア 類数 1・
  軌道 = full 全体。
- **centralizer**: |W| ≤ 200,000 の 16 ペアで C_W(c0) を直接
  数え上げ（g c0 = c0 g の全 g）て mn と一致。
- **block_recover**: c^n の軌道分解 = block 分解を各ペアの
  full 最大 3 本で確認。
- **wreath_sign**: LEM-WREATH-SIGN を全要素（|W| ≤ 20,000 の
  12 ペア）で・full の符号強制を全ペアで検証。
- **g_wreath**: G ∈ {S_2,S_3,S_4,A_3,A_4,C_4,A_5,C_5} × n ∈ {2,3}
  （15 センサス）: #full = (n−1)!|G|^{n−1}c_G・
  **類数 = κ_G**（G 内 m-cycle の G-共役類数を G の生成元での
  独立 BFS で計算して照合）・c_G·m = κ_G·|G|。
  A_5≀S_2: #full = 1,440 = 60·24・2 類・C_5≀S_3: 200 = 2·25·4・4 類。
- **arithmetic**: m,n ≤ 8 全 64 ペアで #full·mn = |W|・
  K3279 (m=2) センサス回帰（n=2..6）・K3283 anchors
  (4,2)=144・(4,3)=6912。
- **conj_constructor**: COR-G-WREATH 構成方向の直接検証:
  A_5≀S_2（同一 G-類 720 本）と C_4≀S_3（32 本）の全同一類 full
  で明示共役子を構成し h c0 h⁻¹ = π′ を作用タプルで検証
  （n=2 は ρ = id が強制されるため n=3 が共役公式
  σ′_{ρ(k)} = γ_{τ(k)}σ_kγ_k⁻¹ の実質的検証）。

## エピステミック状態

THM-WREATH-FULL・COR-G-WREATH は全称（初等証明・上記の証明は
検証器 docstring に同一内容）。機械検証は有限アンカー
（センサス・算術・回帰）であって証明の代わりではない。
K3279/K3283 の出版値との完全一致で m=2/m=4 特殊化の回帰を確認。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
