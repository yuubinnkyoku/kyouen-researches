---
id: K3281-qaut-e2mn
kind: theorem-package
status: proved
topics: permutation-group, automorphism-group, grid, product-code, parity-free-grid, wreath-product, full-cycle, sign-character, complete-classification, k3-generalization, minimum-weight, cross-thread-synthesis
aliases: [QAUT-E2MN, LEM-QMIN min-weight words of the parity-free grid Q_{m,n} = {a_j xor b_k} = cols (m<n) / rows+cols (m=n), THM-QAUT Aut(Q) complete classification S_m x S_n (m!=n, m,n>=3) / (S_m x S_m) wreath C_2 (m=n>=3) / C_2 wreath S_n ((2,n), n>=3) / S_4 ((2,2)), COR-QAUT-PARITY Aut(Q) = Aut(E_m x E_n) iff 4 not in {m,n} for m,n >= 3, V4-flip family and AGL(4,2) are parity phenomena dying in Q, THM-E2MN Aut(E_2 x E_m x E_n) = C_2^{mn} wreath Aut(Q') with Q' = Q (both odd) / E-code (else), R nonempty iff gcd(m,n)=1, #full = |Aut|/(2mn) single class C(c) = <c>, sgn = (-1)^{sum eps} lift always even, R(Aut cap A_{2mn}) empty, COR-E2E2N slice-constant E_2 x E_2 x E_n Aut = S_4 wreath S_n, K3297 merged open 2 first family resolved]
relations:
  - type: resolves-open
    target: K3297
    note: "merged open 2「k≥3 で偶数因子を含む一般分類」の第一族 E_2×E_m×E_n（m,n ≥ 3）を THM-E2MN で解決: Aut = C_2^{mn}⋊Aut(Q')・R ≠ ∅ ⟺ gcd(m,n)=1・#full = |Aut|/(2mn) 単一類・R(∩A) = ∅。境界の E_2×E_2×E_n も COR-E2E2N で確定。残るは k ≥ 4 と E_2 因子を 2 つ以上含む族・4 を 2 つ以上含む族。"
  - type: depends_on
    target: K3234
    note: "商符号 Q' = E_m×E_n（両奇以外）の Aut 完全分類と cyclic ⟺ gcd=1 を継承。COR-QAUT-PARITY の比較対象。"
  - type: depends_on
    target: K3279
    note: "E_2×E_n の Aut = C_2≀S_n と (2,n) の Q-Aut が完全一致（48/384 brute 回帰）: E_2 因子の wreath 機構がパリティ非依存であることの傍証。THM-E2MN はその 3 因子一般化。"
  - type: depends_on
    target: K3275
    note: "4 ∈ {m,n} の商 Aut(E_4×E_n) = H_n の full 4n-cycle 計数 3(n−1)!·4^n/2 と単一類を THM-E2MN の #full = |Aut|/(2mn) 算術（4 を含む枝）で引用。"
  - type: depends_on
    target: K3280
    note: "THM-PRODA-R（R(Aut∩A) ≠ ∅ ⟺ coprime ∧ 両奇）と整合: k=3 E_2 族は N = 2mn 偶なので A 内で生存しない。sgn = (−1)^{Σε} は COR-E2N-SIGN の 3 因子版。"
  - type: depends_on
    target: K3223
    note: "criterion（cyclic ⟺ Aut が full cycle を含む）と (3,3) 境界 72 を引用。"
  - type: depends_on
    target: K3276
    note: "THM-GCD-NONCYC（gcd>1 ⟹ 非 cyclic）で gcd>1 枝の R = ∅。"
  - type: related
    target: K3235
    note: "thread B の k=3 pairwise-coprime 分類。E_2 因子を含まない k=3 は本項目の対象外（R の fiber 機構が E_2 特有）。"
  - type: related
    target: K3236
    note: "thread B の k≥3 奇因子分類。偶数因子を含む残族（K3297 merged open 2 の継承）。"
artifacts:
  - research/experiments/qe2-2030z-20261225/README.md
  - research/experiments/qe2-2030z-20261225/scripts/verify_qe2.py
  - research/experiments/qe2-2030z-20261225/outputs/verify_qe2.json
  - research/experiments/qe2-2030z-20261225/outputs/verify_qe2.log
open_questions: "k ≥ 4 の偶数因子族（E_2×E_m×E_n×E_k 等）と E_2 因子 2 個以上（E_2×E_2×E_m×E_n: スライス定数の 2 重化で Aut = ?）・4 を 2 つ以上含む族は未着手（K3297 merged open 2 の残り）。混合パリティ (3,4) 型の E2MN 完全センサス（|Aut| = 2^{12}·2304 = 9.4M・商が V4フリップ族）は機械未検証（構成と算術のみ紙証明）。Q_{m,n} 自体の cyclic 分類（CRT 対角シフトで gcd=1 ⟸ は自明・⟸ のみ K3223 criterion 経由）は E-code 側（K3234）の完全対応物として未独立項目化。S_4≀S_n（COR-E2E2N）の #full の閉式と類構造は未計算。"
date: 2026-12-25
session: 2026-12-25 1930z fastlane
---

# QAUT-E2MN: パリティなし grid の Aut 完全分類と E_2×E_m×E_n の Aut・R・A 交叉（K3281）

K3297 merged open 2「k≥3 で偶数因子を含む一般分類」の第一族
E_2×E_m×E_n（m,n ≥ 3）を解決する。途中で商符号として現れた
パリティなし grid Q_{m,n} = {a_j⊕b_k} の Aut が独立の完全分類
（THM-QAUT）を持つことが判明したので、まずそれを確定する。
これにより K3234 の Aut 表のうち V4フリップ族・AGL(4,2) が
**パリティ現象**であることが構造的に分離される。

## 設定

E_m = 偶重量語（長さ m）。**パリティなし grid**:
Q_{m,n} = {a⊕b: a ∈ F_2^m, b ∈ F_2^n} ⊆ F_2^{mn}
（点 (j,k) ↦ j·n+k・G(j,k) = a_j⊕b_k・dim m+n−1・
カーネル (a,b) ~ (a⊕1, b⊕1)）。1 ∈ Q 常に成立
（a = 1_m, b = 0）。E_m×E_n ⊆ Q（u⊕v は a = u, b = v）で
**Q = E_m×E_n ⊕ ⟨1⟩ ⟺ 1 ∉ E_m×E_n ⟺ m,n がともに奇**
（m または n が偶のとき 1 = 1_m⊗0 ∈ E-code で ⟨1⟩ が吸収される）。

## 主結果

### LEM-QMIN（最小重量語・3 ≤ m ≤ n・全称）

**m < n のとき Q_{m,n} の最小重量は m で、最小重量語はちょうど
n 個の列指示語 c_k = 1_m⊗e_k。m = n ≥ 3 のとき最小重量語は
m 行 + n 列の指示語（2m 個）。**

証明: |a⊕b| = t(n−s) + (m−t)s（t = wt(a), s = wt(b)）。
- t = 0: |G| = ms: s = 1 で最小値 m（列指示語）。
- t = 1: |G| = n + (m−2)s ≥ n（m ≥ 3）: m < n なら > m。
  等号は s = 0（行指示語）で m = n のときのみ。
- t ≥ 2: m ≥ 2t なら |G| ≥ tn ≥ 2n > m。m < 2t なら
  s = n で最小化して |G| = (m−t)n ≥ n > m（t ≤ m−1）。
  t = m は s = n−1 で |G| = m（1⊕(1⊗b) = 列指示語の再出現）。
∎（機械確認: qaut_minwords で (3,5)/(4,5)/(5,5)/(2,5) 全語厳密一致）

### THM-QAUT（Aut(Q_{m,n}) 完全分類・全称）

- **m,n ≥ 3, m ≠ n（WLOG m < n）: Aut(Q) = S_m×S_n**
- **m = n ≥ 3: Aut(Q) = (S_m×S_m)⋊C_2**
- **(2,n), n ≥ 3: Aut(Q) = C_2≀S_n**
- **(2,2): Aut(Q) = S_4**（Q = 長さ 4 の偶重量語全体）

証明:
1. **m < n, m ≥ 3**: 最小重量語 = 列指示語（LEM-QMIN）で、
   重量は点置換で不変なので π ∈ Aut は列の点集合を列に写す:
   π(col k) = col τ(k)・ゆえ π(j,k) = (ρ_k(j), τ(k))。
   G = a⊕b に対し πG(j',k') = a_{ρ_{τ⁻¹k'}⁻¹(j')} ⊕ b_{τ⁻¹k'}。
   a = e_j（j 任意）を代入すると πG の a 部は
   e_{ρ_{k'}⁻¹(j)} でなければならず、k' に依存しないことが
   全 j で強制される ⟹ ρ_k = ρ（定置換）⟹ π ∈ S_m×S_n。
   逆は明らか（(σ,τ)(a⊕b) = a∘σ⁻¹ ⊕ b∘τ⁻¹ ∈ Q）。∎
2. **m = n ≥ 3**: 最小重量語 = 行∪列の 2m 本の線分。π は線分の
   系を保存し、交差パターン（同行・同列は互いに交わらない、
   行と列は 1 点で交わる）を保つ。素交グラフは K_m ⊔ K_m で
   π は 2 成分を保つか交換し、各点は「その行と列」の交点として
   線分の像から決まる。ゆえ Aut ≅ (S_m×S_m)⋊C_2（転置 T は
   T(a⊕b) = b⊕a で実際に Aut に入る）。∎
3. **(2,n), n ≥ 3**: 最小重量語 = 列指示語（重量 2）で π(j,k) =
   (ρ_k(j), τ(k))・ρ_k ∈ S_2。S_2 の非自明元は F_2² 上の
   **補語化**（a∘ρ⁻¹ = a or ā）なので
   πG = a ⊕ (ε_{τ⁻¹·}·1 ⊕ b∘τ⁻¹) ∈ Q
   （ε_k = [ρ_k ≠ id] の k 依存部が定数として b' に吸収）。
   ゆえ C_2≀S_n ≤ Aut であり、逆方向は 1 と同様に全ての形が
   これで尽きる。∎
4. **(2,2)**: Q = Even₄ なので Aut = S_4。∎
（機械確認: qaut_brute で (2,2)=24・(2,3)=48・(2,4)=384・(3,3)=72
が S_{mn} 完全列挙と構成群の集合一致で確定）

### COR-QAUT-PARITY（パリティ現象の分離・m,n ≥ 3・全称）

**Aut(Q_{m,n}) = Aut(E_m×E_n) ⟺ 4 ∉ {m,n}。**

- m,n ≥ 3, m ≠ n, 4 ∉: 両側 S_m×S_n（K3234）。
- m = n ≥ 3, m ≠ 4: 両側 (S_m×S_m)⋊C_2（K3234）。
- 4 ∈ {m,n}: Aut(E) ≫ Aut(Q)（例: (4,5) は 737,280 vs 2,880・
  (4,4) は AGL(4,2) = 322,560 vs 1,152・(3,4) は 2,304 vs 144）。
- **構造的理由**: m,n 両奇では 1 ∉ E-code なので
  Q = E⊕⟨1⟩ かつ π·1 = 1 より **Aut(E) ≤ Aut(Q)**。
  4 では E_4 = F_2² 上のアフィン関数（dim 3）というパリティ構造
  が V4フリップ（大域 A ∈ GL(2,2) + 列ごとの並進 g(k)）を許すが、
  Q の一般語 a ∈ F_2^4 はアフィンでないため
  a∘(A⁻¹x ⊕ h_k) の k 依存部は定数に潰れず、V4フリップは
  Q を保存しない。**V4フリップ族・AGL(4,2) はパリティ現象**。∎
- (2,n) では両者 C_2≀S_n で一致（K3279 と brute 回帰）:
  E_2 因子の wreath 機構（補語化）はパリティ非依存。

### THM-E2MN（E_2×E_m×E_n・m,n ≥ 3・全称）

点 (i,j,k) ↦ i·mn + j·n + k・X(i,j,k) = u_i ⊕ v_j ⊕ w_k
（u ∈ E_2 = {(0,0),(1,1)}・v ∈ E_m・w ∈ E_n）。

**(1) Aut = C_2^{mn}⋊Aut(Q')**:
u_0 = u_1 ⟹ X(0,j,k) = X(1,j,k)（全語）⟹ fiber flip
F_{j,k}: (i,j,k) ↔ (i⊕1,j,k) は全語を固定し C_2^{mn} ≤ Aut。
R(p,q)（全語で等値）⟺ 同 fiber: 同 fiber は自明、異 fiber は
v = e_a⊕e_b（m ≥ 3）または w = e_a⊕e_b（n ≥ 3）で分離。
ゆえ Aut は fiber 分割を保存: π(i,j,k) = (i⊕ε(j,k), ρ(j,k))。
πX = u_i ⊕ (X̄∘ρ⁻¹)（X̄(j,k) = X(0,j,k) = u_0⊕v_j⊕w_k）なので
π ∈ Aut ⟺ ρ ∈ Aut(Q')、ε は任意。ここで
**Q' = {c⊕v⊕w} = Q_{m,n}（両奇）/ E_m×E_n（それ以外）**
（両奇: 1 ∉ E-code で c が独立に残り dim 一致・それ以外:
1 ∈ E-code で c が吸収）。|Aut| = 2^{mn}·|Aut(Q')|。∎

**(2) R(Aut) ≠ ∅ ⟺ gcd(m,n) = 1**: π = (ε,ρ) が full
2mn-cycle ⟺ ρ が fiber 上 full mn-cycle かつ 1 つの ρ-軌道に
沿った ε の和が奇。
- ⟸: gcd = 1 のとき商 Aut は full mn-cycle を持つ
  （両奇: (σ,τ) が σ m-cycle・τ n-cycle・gcd=1 で single
  mn-cycle。混合: K3234 の cyclic 場合。4 ∈ {m,n}:
  K3275 の H_n full 4n-cycle）。ε = 単一 flip（Σε = 1）で持ち上げ。
- ⟹: gcd > 1 のとき商 Aut に full mn-cycle はない
  （両奇: S_m×S_n（m≠n）の軌道は lcm 以下 < mn・m = n は
  転置型 ρ も φ² = (σ∘τ, τ∘σ) が grid 写像で軌道 ≤ 2m < m²。
  それ以外: K3276 THM-GCD-NONCYC + K3223 criterion）。∎

**(3) #full = |Aut|/(2mn)・単一類・C_Aut(c) = ⟨c⟩**:
full ρ の個数 × 2^{mn−1}（Σε 奇の半分）。grid 商では
#full(S_m×S_n) = (m−1)!(n−1)! なので
#full = (m−1)!(n−1)!·2^{mn−1} = (2^{mn}·m!·n!)/(2mn)。
4 商では K3275 の 3(n−1)!·4^n/2 から同様に |Aut|/(8n) と一致
（2^{4n}·6·4^n·n!/(8n) = 3(n−1)!·2^{6n−2}・両者一致）。
中心化群: ρ' ∈ C_{Aut(Q')}(ρ)（grid 商では ⟨(σ,τ)⟩・order mn）
に対し ε' の可換条件は線形系で軌道一周の整合性が自動的に
成立し、各 ρ' にちょうど 2 解: |C| = 2mn = |⟨c⟩| ⟹ C = ⟨c⟩。
類サイズ = |Aut|/(2mn) = #full ⟹ **単一類**。∎

**(4) sgn(ε,ρ) = (−1)^{Σε}・R(Aut∩A_{2mn}) = ∅**:
fiber 分割の 2-ブロック構造より商の持ち上げは
sgn(ρ)^2 = +1（常に偶）。flip は互換なので
**sgn(π) = (−1)^{Σε}**。ゆえ Aut∩A = {Σε 偶}（指数 2）で、
full は Σε 奇を要求するので全て奇置換:
**R(Aut∩A_{2mn}) = ∅**（N = 2mn が偶であることと二重に整合:
K3280 THM-PRODA-R の「生存 ⟺ coprime ∧ 両奇」で k=3 E_2 族は
N 偶のため A 内で生存しない）。∎

### COR-E2E2N（E_2×E_2×E_n・境界・全称）

E_2×E_2 = 反復（dim 1）なので X(i,i',k) = c⊕w_k は k だけに
依存（スライス定数符号・k スライス 4 点）。
**n ≥ 3: Aut = S_4≀S_n**（R ⟺ 同スライスで Aut はスライス
分割を保存し、スライス内は任意）。wreath cycle criterion
（σ_{n−1}···σ_0 が 4-cycle なら full）で R ≠ ∅・full は 4n 偶で
全て奇・R(∩A) = ∅。**n = 2 は完全反復 {0,1}^8 で Aut = S_8**。∎

## 機械検証（kit: research/experiments/qe2-2030z-20261225/）

verify_qe2.py 6 checks ALL PASS・決定的（別 cwd 再実行で
log/JSON byte-identical）・~2.2s・stdlib のみ:

- qaut_brute: (2,2)=24・(2,3)=48・(2,4)=384・(3,3)=72
  （S_{mn} 完全列挙 + 構成群集合一致）
- qaut_minwords: (3,5)/(4,5)/(5,5)/(2,5) で LEM-QMIN 厳密一致
- e2mn_33: (3,3) 36,864 元完全センサス（生成元 membership・
  full 18-cycle = 0・符号公式違反 0・|∩A| = 18,432）
- e2mn_35: (3,5) 標本（flip 15/15・criterion 48×128 違反 0・
  算術・中心化群 30 = ⟨c⟩ の巾と一致）
- e2e2n: (2,2,2) brute 40,320 = |S_8|・(2,2,3) R 前提 +
  S_4≀S_3 = 82,944 完全 membership
- regressions: K3279・K3234/K3223・K3275/K3273・K3276・K3280・K3297

## K3297 merged open 2 との関係

第一族 E_2×E_m×E_n（m,n ≥ 3）と境界 E_2×E_2×E_n が本項目で
確定した。残る族: k ≥ 4（E_2×E_m×E_n×E_k 等）・E_2 因子 2 個
以上（E_2×E_2×E_m×E_n）・4 を 2 つ以上含む積。E_2 因子 1 個の
k=3 では fiber flip C_2^{mn} 機構が本質で、商が Q か E-code かの
二通りに帰着する点が本項目の構造的な貢献である。
