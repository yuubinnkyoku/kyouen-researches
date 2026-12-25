---
id: K3282-raut-e2mnk
kind: theorem-package
status: proved
topics: permutation-group, automorphism-group, grid, product-code, parity-free-grid, wreath-product, full-cycle, sign-character, complete-classification, k4-generalization, minimum-weight, affine-group, rm-code-boundary
aliases: [RAUT-E2MNK, LEM-RMIN min-weight words of the parity-free 3-grid R_{m,n,p} = {a_x xor b_y xor d_z} = hyperplane indicators, |G| = mnD + W(p-2D) weight formula, THM-RAUT Aut(R_{m,n,p}) complete classification all parities m,n,p >= 3 = (Pi S_{size}) wreath (S_{multiplicity} per size class), COR-RAUT-PARITY all-odd sandwich Aut(E-code) <= Aut(R) consistent with K3235, THM-E2MNK Aut(E_2 x E_m x E_n x E_p) = C_2^{mnp} wreath Aut(Q''), R nonempty iff pairwise coprime (all odd), #full = (m-1)!(n-1)!(p-1)! 2^{mnp-1} = |Aut|/(2mnp) single class, sgn = (-1)^{sum eps}, R(Aut cap A_{2mnp}) empty, REMARK-RM1K R_{2,...,2} = RM(1,k) with Aut = AGL(k,2), K3297 merged open 2 k=4 E_2 all-odd family resolved]
relations:
  - type: resolves-open
    target: K3297
    note: "merged open 2「k≥3 で偶数因子を含む一般分類」の k=4 E_2 族 E_2×E_m×E_n×E_p の全奇ケースを THM-E2MNK で解決: Aut = C_2^{mnp}⋊Aut(R_{m,n,p})・R ≠ ∅ ⟺ pairwise coprime・#full = |Aut|/(2mnp) 単一類・R(∩A) = ∅。偶数因子を含む商 Aut(E_m×E_n×E_p) は K3235 open に帰着し未解決のまま（構造 C_2^{mnp}⋊Aut(E-code) のみ確定）。"
  - type: depends_on
    target: K3281
    note: "THM-QAUT（パリティなし 2-grid の Aut 分類）が面内制限符号として THM-RAUT の証明の中核（ρ_z ∈ Aut(Q_{m,n})・z-独立性は Q の点分離性）。THM-E2MN の fiber flip 機構の 4 因子版。R_{m,n} = Q_{m,n} で k=2 case は K3281 に帰着。"
  - type: depends_on
    target: K3235
    note: "全奇 E-code 3 因子の Aut = (Π S)⋊mult と cyclic ⟺ pairwise coprime を引用。COR-RAUT-PARITY の sandwich（Aut(E) ≤ Aut(R)・全奇で R = E⊕⟨1⟩）で両者の Aut が一致することを相互検証。E-code 側の偶数因子ケースは K3235 open のまま。"
  - type: depends_on
    target: K3280
    note: "THM-PRODA-R と整合（N = 2mnp 偶なので k=4 E_2 族は A 内で生存しない）。REMARK-RM1K の AGL(k,2) ≤ A_{2^k}（k ≥ 3）は COR-SQ-AGL の transvection 論法の d=3 適用（kit の brute で AGL(3,2) ≤ A_8 を直接確認）。"
  - type: depends_on
    target: K3223
    note: "criterion（cyclic ⟺ Aut が full cycle を含む）で THM-E2MNK の R ⟺ pairwise coprime が E_2×E_m×E_n×E_p の cyclic 性と結びつく。"
  - type: related
    target: K3236
    note: "k≥3 奇の gcd 境界・多重度構造の枠組み。本項目は偶数因子を含むパリティなし R 側を全パリティで確定した補完。"
  - type: related
    target: K3279
    note: "E_2 因子の fiber flip・wreath 機構の系列（2因子→3因子(K3281)→4因子(本項目)）。sgn = (−1)^{Σε} は COR-E2N-SIGN の一般化。"
artifacts:
  - research/experiments/ra2-2030z-20261225/README.md
  - research/experiments/ra2-2030z-20261225/scripts/verify_ra2.py
  - research/experiments/ra2-2030z-20261225/outputs/verify_ra2.json
  - research/experiments/ra2-2030z-20261225/outputs/verify_ra2.log
open_questions: "k=4 E_2 族の偶数因子ケース（商 Aut(E_m×E_n×E_p) が偶数因子を含む場合）は K3235 open に帰着し未解決（構造 C_2^{mnp}⋊Aut(E-code) は確定済み）。k ≥ 5 の E_2 族（E_2×E_m×...・商が 4 因子パリティなし grid R^{(4)} になり最小重量語の超平面構造が次元を上げて再帰すると予想: R^{(k)} の Aut = (Π S)⋊mult の一般 k 全称証明は未着手（LEM-RMIN の重量公式の k 因子版 |G| = ... の場合分けが再帰的に閉じるか）。R^{(4)}_{2,2,2,2} = RM(1,4)（K3280 の AGL(4,2) 322,560 と接続）の境界。E_2×E_2×E_m×E_n×E_p 型（E_2 因子 2 個・k=5）はスライス定数の 2 重化で未着手。"
date: 2026-12-25
session: 2026-12-25 1930z fastlane
---

# RAUT-E2MNK: パリティなし 3-grid の Aut 完全分類と E_2×E_m×E_n×E_p の Aut・R・A 交叉（K3282）

K3281（THM-QAUT・THM-E2MN）を k=4 E_2 族へ一般化する。途中で商符号
として現れるパリティなし 3-grid R_{m,n,p} の Aut が全パリティで
完全分類を持つことを確定する（THM-RAUT）。これにより K3235 の
全奇 E-code 3 因子分類と相互検証され、E-code 側で未解決の偶数因子
ケースに対してパリティなし側の答えが先に確定した形になる。

## 設定

**パリティなし 3-grid**: R_{m,n,p} = {a⊕b⊕d: a ∈ F_2^m,
b ∈ F_2^n, d ∈ F_2^p} ⊆ F_2^{mnp}（点 (x,y,z) ↦ x·np + y·p + z・
G(x,y,z) = a_x⊕b_y⊕d_z・dim m+n+p−2・カーネルは
(a,b,d) ~ (a⊕c, b⊕c', d⊕c⊕c') 型で次元 2）。1 ∈ R 常に成立。
E_m×E_n×E_p ⊆ R で **R = E-code⊕⟨1⟩ ⟺ 1 ∉ E-code ⟺ m,n,p
がすべて奇**（いずれかが偶なら 1 = 1_{size}⊗0⊗0 ∈ E-code）。

## 主結果

### LEM-RMIN（最小重量語・3 ≤ m ≤ n ≤ p・全称）

**d(R) = mn で、最小重量語はちょうど超平面指示語:**
- **m < n < p / m = n < p**: z-超平面（p 個・重量 mn）
- **m < n = p**: y∪z-超平面（2n 個・重量 mn = mp）
- **m = n = p**: 全 3m 個の超平面

証明: |G| = mnD + W(p−2D)（D = wt(d)・W = |a⊕b| は 2-grid 重量）。
- **D = 0**: |G| = pW: W ≥ d(Q_{m,n}) = m（K3281 LEM-QMIN）なので
  |G| ≥ pm ≥ mn（等号は p = n ∧ W = m: このとき a⊕b は
  Q_{m,n} の最小重量語 = 列（または行）指示語で G は y（または x）
  超平面）。
- **D = 1**: |G| = mn + W(p−2) ≥ mn（p ≥ 3）: 等号は W = 0
  （z-超平面）。
- **2 ≤ D ≤ p/2**: |G| ≥ mnD ≥ 2mn。
- **D > p/2（D ≤ p−1）**: |G| = mnD − W(2D−p) ≥ mnD − mn(2D−p)
  = mn(p−D) ≥ mn: 等号は D = p−1 ∧ W = mn（a⊕b = 1）で
  G = 1⊕d = z-超平面の補 = z-超平面。
- **D = p**: |G| = p(mn−W): 1⊕(a⊕b) の重量 = mn−W ≥ d(Q) = m
  なので |G| ≥ pm ≥ mn（等号は p = n ∧ mn−W = m: a⊕b = 1 の
  超平面補で G は超平面）。∎
（機械確認: raut_minwords で (3,5,7)/(3,3,5)/(3,5,5)/(3,3,3)/(4,5,7)
の全語走査と厳密一致・(4,5,7) で偶数因子をカバー）

### THM-RAUT（Aut(R_{m,n,p}) 完全分類・m,n,p ≥ 3・全パリティ）

**Aut(R_{m,n,p}) = (Π サイズの S) ⋊ (サイズ類ごとの S_{多重度})**:

- **m < n < p**: Aut = S_m×S_n×S_p
- **m = n < p**: Aut = ((S_m×S_m)⋊C_2)×S_p
- **m < n = p**: Aut = S_m×((S_n×S_n)⋊C_2)
- **m = n = p**: Aut = (S_m×S_m×S_m)⋊S_3

証明（m < n < p の場合・他は同型に）:
1. LEM-RMIN より π ∈ Aut は z-超平面の点集合を z-超平面に写す:
   π(x,y,z) = (ρ_z(x,y), τ(z))。
2. R 語の z = z₀ への制限は (a⊕b)⊕d_{z₀}: 制限符号は
   Q_{m,n} の coset（c 吸収で Q_{m,n} そのもの・1 ∈ Q）。
   π は制限符号を制限符号に写すので **ρ_z ∈ Aut(Q_{m,n})**
   （K3281 THM-QAUT: m ≠ n なら S_m×S_n）。
3. z-独立性: πG = ((a⊕b)∘ρ_z⁻¹) ⊕ d∘τ⁻¹ ∈ R には
   (a⊕b)∘ρ_z⁻¹ = F ⊕ c_z·1（F は z 非依存）が必要。
   a⊕b = 1（∈ Q）から 1 = F⊕c_z で F = 1⊕c_z: c_z = c は
   z 非依存。すると (a⊕b)∘ρ_z⁻¹⊕c が z 非依存 ∀a⊕b ∈ Q:
   Q が点を分離する（m,n ≥ 3・超平面指示語 ∈ Q）ので
   **ρ_z = ρ**（定置換）。
4. ゆえ π = (ρ, τ) ∈ Aut(Q_{m,n})×S_p で、逆にすべての
   (ρ, τ) ∈ Aut(Q)×S_p が R を保存する。∎
（m = n < p: ρ ∈ Aut(Q_{m,m}) = (S_m×S_m)⋊C_2。m < n = p:
y∪z-超平面の交差幾何（2 つの K_n）で転置まで決まる。m = n = p:
3 族の素交グラフで S_3 まで。転置は語の因子交換
T(a⊕b⊕d) = b⊕a⊕d 等で実際に Aut に入る。）
（機械確認: raut_membership で grid・転置・因子置換の membership）

### COR-RAUT-PARITY（全奇の sandwich・全称）

m,n,p がすべて奇のとき R = E-code⊕⟨1⟩ なので π·1 = 1 より
**Aut(E_m×E_n×E_p) ≤ Aut(R)**。K3235 の全奇 E-code 3 因子
Aut = (Π S)⋊mult と THM-RAUT は同形で一致（相互検証）。
**偶数因子を含む E-code 3 因子の Aut は K3235 open のまま**:
本項目はパリティなし R 側のみを全パリティで確定した。
（V4フリップ族・AGL 系のパリティ現象（K3281 COR-QAUT-PARITY）
の 3 因子版は E-code 側の分類が揃って初めて比較可能。）

### THM-E2MNK（E_2×E_m×E_n×E_p・m,n,p ≥ 3・全称）

点 (i,x,y,z) ↦ i·mnp + x·np + y·p + z・
X(i,x,y,z) = u_i⊕v_x⊕w_y⊕t_z（u ∈ E_2・v ∈ E_m・w ∈ E_n・t ∈ E_p）。

**(1) Aut = C_2^{mnp}⋊Aut(Q'')**: u_0 = u_1 ⟹ X(0,f) = X(1,f)
（全語・全 fiber f）⟹ fiber flip は全語を固定し C_2^{mnp} ≤ Aut。
R(p,q) ⟺ 同 fiber（分離: v = e_x⊕e_x'（m ≥ 3）等）。
π(i,f) = (i⊕ε(f), ρ(f)) で π ∈ Aut ⟺ ρ ∈ Aut(Q'')、ε は任意。
**Q'' = {c⊕v⊕w⊕t} = R_{m,n,p}（全奇）/ E-code（偶数因子あり）**
（1 ∈ E-code ⟺ いずれかの因子が偶）。∎

**(2) 全奇のとき R(Aut) ≠ ∅ ⟺ pairwise coprime**:
π = (ε,ρ) が full 2mnp-cycle ⟺ ρ が fiber 上 single mnp-orbit
∧ その軌道の ε 和が奇。
- ⟸: pairwise coprime なら grid (σ,τ,υ)（σ m-cycle・τ n-cycle・
  υ p-cycle）は single mnp-orbit（lcm = mnp）で ε = 単一 flip
  の持ち上げで full。
- ⟹: pairwise coprime でないなら全奇なのである 2 因子が
  奇素因子を共有し lcm ≤ mnp/3: grid 元の軌道 ≤ lcm < mnp・
  転置型は φ² が grid 元で軌道 ≤ 2·lcm ≤ 2mnp/3 < mnp。∎

**(3) #full = (m−1)!(n−1)!(p−1)!·2^{mnp−1} = |Aut|/(2mnp)・
単一類・C(c) = ⟨c⟩**: grid fulls は (m−1)!(n−1)!(p−1)! 個 ×
Σε 奇の 2^{mnp−1}。中心化群: ρ' ∈ ⟨σ⟩×⟨τ⟩×⟨υ⟩（order mnp）
に対し ε' の可換条件は線形系で各 ρ' にちょうど 2 解:
|C| = 2mnp = |⟨c⟩| ⟹ C = ⟨c⟩・類サイズ = |Aut|/(2mnp) = #full
⟹ 単一類。∎

**(4) sgn = (−1)^{Σε}・R(Aut∩A_{2mnp}) = ∅**: 商の持ち上げは
2-ブロック置換で sgn(ρ)² = +1（常に偶）・flip は互換なので
sgn(π) = (−1)^{Σε}。full は Σε 奇で全て奇置換:
**R(Aut∩A_{2mnp}) = ∅**（N = 2mnp 偶・K3280 THM-PRODA-R
「生存 ⟺ coprime ∧ 両奇」と整合: E_2 族は N 偶で A 内生存不可）。∎

偶数因子ありのとき: 構造 Aut = C_2^{mnp}⋊Aut(E_m×E_n×E_p) は
確定するが、商 Aut の分類（K3235 open）に帰着し R/fulls は未決。

### REMARK-RM1K（境界メモ・全称）

**R_{2,2,...,2}（k 因子すべて 2）= RM(1,k)**（F_2^k 上の
アフィン関数 c⊕α·x⊕...）: **Aut = AGL(k,2)**。k = 3 は
brute 確定（|Aut| = 1,344・全偶で AGL(3,2) ≤ A_8・K3280
COR-SQ-AGL の transvection 論法の d = 3 適用）。k = 4 は
RM(1,4) = AGL(4,2) = 322,560（K3280・K3234 と接続）。
一方 E_2×E_2×...×E_2（k 因子）は完全反復 {0,1} で Aut = S_{2^k}。

## 機械検証（kit: research/experiments/ra2-2030z-20261225/）

verify_ra2.py 6 checks ALL PASS・決定的（別 cwd 再実行で
log/JSON byte-identical）・~1.2s・stdlib のみ:

- raut_brute: (2,2,2) = RM(1,3)（重量 {0,4,8}・14 weight-4 語）
  brute |Aut| = 1,344 = |AGL(3,2)|・全偶
- raut_minwords: 5 ケースで LEM-RMIN 厳密一致（(4,5,7) で偶数因子）
- raut_membership: grid・転置・因子置換の membership 4 ケース
- e2mnk_357: (3,5,7) fiber-equality 8,192 語一括・商集合一致・
  criterion 標本違反 0・算術・中心化群 210 = ⟨c⟩ の巾
- e2mnk_335: (3,3,5) 商集合一致・full 90-cycle 標本 96 個で 0 件
- regressions: K3281・K3235・K3236・K3223・K3280・K3297

## K3297 merged open 2 との関係

k=3 E_2 族（K3281）に続き k=4 E_2 族の全奇ケースを解決した。
残る: k=4 の偶数因子ケース（商 Aut は K3235 open に帰着）・
k ≥ 5 の E_2 族（商が 4 因子パリティなし grid になり
LEM-RMIN の重量公式が再帰すると予想）・E_2 因子 2 個以上の族。
E_2 因子 1 個の限界では「商の Aut 分類」が本質的なボトルネックで
あり、全奇では THM-RAUT がそれを供給する構図が確立した。
