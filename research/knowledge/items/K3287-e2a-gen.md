---
id: K3287-e2a-gen
kind: theorem-package
status: proved
topics: permutation-group, automorphism-group, wreath-product, full-cycle, product-code, cell-canonicity, quotient-code, complete-classification, closed-form, parameter-unification, gcd, degenerate-boundary
aliases: [E2A-GEN, THM-E2A Aut(E_2^a x E_m x E_n) = S_{2^a} wreath Aut(Q') via 2^a-cell canonicity for all a >= 1 m,n >= 3 (separation words a-independent), cell code Q' identical to k=3/k=4 quotient dim = m+n-1-[m even]-[n even], |Aut| = ((2^a)!)^{mn} |Aut(Q')|, #full = (2^a-1)!((2^a)!)^{mn-1} nu via K3284 WREATH-FULL at m = 2^a, classes biject Q'-classes of mn-cycles, C(c) = <c>, cyclic iff gcd(m,n) = 1, COR-E2AN Aut(E_2^a x E_n) = S_{2^a} wreath S_n #full = (2^a-1)!((2^a)!)^{n-1}(n-1)! = |Aut|/(2^a n) single class always cyclic n >= 3, degenerate boundary E_2^{a+1} repetition code Aut = S_{2^{a+1}} #full = (2^{a+1}-1)! cell fusion, K3286 deferred boundary E_2^3 x E_n resolved S_8 wreath S_n #full = 7!(8!)^{n-1}(n-1)!, K3279 K3283 K3281 K3286 unified as a in {1,2} regressions]
relations:
  - type: resolves-open
    target: K3286
    note: "open_questions「境界 m or n = 2（E_2×E_2×E_2×E_n 族・E_2³×E_m×E_n 族）は未着手」の E_2³×E_n 側を解決: COR-E2AN a=3 で Aut = S_8≀S_n・#full = 7!·(8!)^{n−1}·(n−1)! = |Aut|/(8n) 単一類・常に cyclic。E_2³×E_m×E_n (m,n ≥ 3) 側は THM-E2A a=3。"
  - type: depends_on
    target: K3281
    note: "a=1 回帰 (THM-E2MN = C_2^{mn}⋊Aut(Q'))・商 Q' と分離語の構成を継承。"
  - type: depends_on
    target: K3286
    note: "a=2 回帰 (THM-E2E2MN = S_4≀Aut(Q'))・下側 G wreath full criterion (τ mn-cycle ∧ 輪積 P single cycle) を m = 2^a に一般化。"
  - type: depends_on
    target: K3284
    note: "WREATH-FULL 全称定理 (任意 m) の m = 2^a 適用で #full = (2^a−1)!·((2^a)!)^{mn−1}·ν・類対応・C(c) = ⟨c⟩ を引用。nc=1 センサス (S_8 の 8-cycle = 5040) で anchor 確認。"
  - type: depends_on
    target: K3283
    note: "COR-E2AN a=2 回帰 (E2E2N-FULL: #full = 6·24^{n−1}·(n−1)!)。"
  - type: depends_on
    target: K3279
    note: "COR-E2AN a=1 回帰 (E_2×E_n: Aut = C_2≀S_n)。"
  - type: depends_on
    target: K3223
    note: "criterion (cyclic ⟺ Aut ∋ full cycle)。"
  - type: depends_on
    target: K3276
    note: "THM-GCD-NONCYC で gcd>1 枝の Q' 非 cyclic → ν = 0 (E-case)。"
  - type: depends_on
    target: K3234
    note: "E_m×E_n の Aut 分類と cyclic ⟺ gcd=1 を継承。"
  - type: related
    target: K3280
    note: "THM-PRODA-R と整合: N = 2^a·mn は常に偶なので full は全て奇置換で R(∩A) = ∅。"
artifacts:
  - research/experiments/e2agen-2115z-20261225/README.md
  - research/experiments/e2agen-2115z-20261225/scripts/verify_e2agen.py
  - research/experiments/e2agen-2115z-20261225/outputs/verify_e2agen.json
  - research/experiments/e2agen-2115z-20261225/outputs/verify_e2agen.log
open_questions: "k ≥ 5（E_2^a×E_m×E_n×E_p 型・E_2 因子と 3 つの非自明因子の併用）は未着手: 細胞正準性の分離語は同様に a 非依存と予想されるが、商が ⟨1⟩+E_m×E_n×E_p 型になる新規ケース。4 ∈ {m,n} 枝の ν は K3275 H_n 引用のまま（生成元レベル機械検査は未実施・K3286 と同一の繰越）。下側 G wreath の一般 S_m≀G 未項目化 (K3284 COR-G-WREATH との対) は K3286 から引き続き open。"
date: 2026-12-25
session: 2026-12-25 2100z fastlane
---

# E2A-GEN: E_2^a×E_m×E_n / E_2^a×E_n の Aut 統一分類（K3287）

E_2 因子の個数 a をパラメータ化し、K3279 (a=1, k=1)・K3281 (a=1,
k=2)・K3283 (a=2, k=1)・K3286 (a=2, k=2) を a ∈ {1,2} 回帰として
統一する。K3286 の繰越境界 E_2³×E_n を解決する。

## 設定

E_2^a×E_m×E_n (a ≥ 1・m,n ≥ 3): 点 (i,j,k) ∈ [2^a]×[m]×[n]
(計 2^a·mn 点)。E_2^a = 反復符号 {0,1} の語は a 番目までの座標 i に
依存しないので **全語は 2^a 点細胞 C_{j,k} = {(i,j,k)} 上定数**。
細胞符号 Q' = ⟨1_{mn}⟩ + E_m×E_n は k=3 (K3281) / k=4 (K3286) と
完全に同一・dim = m+n−1−[m 偶]−[n 偶]。

## 主結果

### THM-E2A（a ≥ 1・m,n ≥ 3・全称）

**(1) 細胞正準性**: 等値類 = 細胞。分離語は k=4 と同一の
u = e_0+e_{j''} (m ≥ 3) / v = f_0+f_{k''} (n ≥ 3) で、これらは
細胞内座標 i に触れないため **a に依存しない**。これが全称性
(a 任意) の根拠。∎

**(2) Aut = S_{2^a} ≀ Aut(Q')**: 細胞系保存 → 細胞内 S_{2^a} と
誘導細胞置換 ρ ∈ Aut(Q')。|Aut| = ((2^a)!)^{mn}·|Aut(Q')|。
Aut(Q') は K3281 THM-QAUT / K3234 の既分類 (m≠n なら S_m×S_n
(4 ∉ {m,n}) / H_n・m = n なら (S_m×S_m)⋊C_2)。

**(3) full 2^a·mn-cycle**: K3286 criterion (τ single mn-cycle
∧ 輪積 P single (2^a)-cycle) は K3284 WREATH-FULL の全称証明
(任意 m・G ≤ S_{nc}) の m = 2^a・G = Aut(Q') 適用そのもので、
**#full = (2^a−1)!·((2^a)!)^{mn−1}·ν**・類 ⟷ Aut(Q') の
mn-cycle 類・C(c) = ⟨c⟩・|C| = 2^a·mn。coprime・m≠n・4 ∉ {m,n}
では単一類 #full = |Aut|/(2^a·mn)。full は偶長 single cycle
→ 全て奇置換 → R(∩A_{2^a·mn}) = ∅。

**(4) cyclicity**: K3223 criterion + K3276 THM-GCD-NONCYC +
K3281 より **cyclic ⟺ gcd(m,n) = 1** (k=3/k=4 と同一・
a 非依存)。

### COR-E2AN（a ≥ 1・n ≥ 3）

E_2^a×E_n: 細胞符号 = ⟨1⟩+E_n (n 偶なら E_n・n 奇なら
F_2^n) で Aut(Q') = S_n (全 1 ベクトルは全置換不変)。
**Aut = S_{2^a}≀S_n・#full = (2^a−1)!·((2^a)!)^{n−1}·(n−1)!
= |Aut|/(2^a·n) 単一類・ν = (n−1)! > 0 で常に cyclic**
(gcd 条件なし)。a=3: E_2³×E_n は S_8≀S_n・#full =
7!·(8!)^{n−1}·(n−1)! = K3286 繰越境界の解決。

### 退化境界（n = 2）

E_2^a×E_2 = E_2^{a+1} = 反復符号 {0,1} (dim 1): 分離語
f_0+f_{k''} に必要な第 3 座標が消え細胞は融合 (等値類 = 全点)。
**Aut = S_{2^{a+1}}・#full = (2^{a+1}−1)!・cyclic**。
COR-E2AN の n ≥ 3 仮定は本質的。

## 検証 (verify_e2agen.py・決定的・ALL PASS・0.4s)

1. prod_k1 (18 案例): a ∈ {1,2,3} × n ∈ 3..8 で次元・細胞正準性
   (等値類 = 2^a 点細胞の機械計算)・細胞符号 = ⟨1⟩+E_n・
   重量 hist[2^a·w] = hist_Q'[w] (全語列挙)・細胞内 S_{2^a}
   隣接交換生成元の基底所属。
2. prod_k2 (18 案例): a ∈ {1,2,3} × (m,n) ∈ {(3,3),(3,4),(3,5),
   (4,4),(4,5),(5,5)} で次元公式・細胞正準性・細胞符号ランク・
   重量分布・Aut 生成元 (細胞内 S_{2^a}・行/列隣接交換・m=n 転置)。
   a=1 は K3281・a=2 は K3286 の回帰。
3. degenerate (3 案例): E_2^b (b ∈ {2,3,4}) で dim 1・全点単一類
   (細胞融合) を機械確認。
4. nc1_census: S_m (m ∈ {2,4,8}) 完全列挙で full m-cycle = (m−1)!
   (S_8 = 5040・WREATH-FULL 公式の nc=1 anchor)。
5. arith (39 案例): #full = |Aut|/(2^a·n) (a ∈ 1..4)・
   coprime #full = |Aut|/(2^a·mn) (a ∈ 1..3) 恒等式。

決定性: 別 cwd 再実行で log byte-identical・JSON は meta.elapsed_sec
以外一致。

## エピステミック状態

細胞構造は a ∈ {1,2,3} で機械検証・分離語の a 非依存性により
THM-E2A は全称 (証明)。full 計数は K3284 全称定理の適用 (引用)。
k ≥ 5 と 4 ∈ {m,n} 枝の生成元レベル検査は open_questions 参照。
