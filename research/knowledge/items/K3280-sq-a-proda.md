---
id: K3280-sq-a-proda
kind: theorem-package
status: proved
topics: permutation-group, alternating-group, grid, product-code, automorphism-group, sign-character, full-cycle, square-case, affine-group, transvection, complete-classification, cross-thread-synthesis
aliases: [SQUARE-A, LEM-SQ-SIGN sgn_mn(sigma,tau) = sgn(sigma)^n sgn(tau)^m block sign formula, transpose sign (-1)^{m(m-1)/2}, COR-SQ-A square Aut cap A structure by m mod 4, m = 0 mod 4 square Aut entirely inside A_{m^2}, m = 2 mod 4 cap A = S_m x S_m, m odd cap A index 2 (m!)^2, COR-SQ-AGL AGL(4,2) inside A_16 via transvection generation, no 16-cycle in AGL(4,2), R(square cap A) empty for all m >= 3, THM-PRODA-R complete classification R(Aut cap A) nonempty iff coprime and both odd, K3278 open square case resolved, product-code A-intersection program completed]
relations:
  - type: resolves-open
    target: K3278
    note: "open「残るは m=n 正方の (S_m×S_m)⋊C_2 の A 交叉・転置の符号 (−1)^{m(m−1)/2} 次第」を解決: COR-SQ-A が m mod 4 で ∩A 構造を完全決定（m ≡ 0 mod 4 では Aut 全体が ≤ A_{m²}・COR-GN-EVEN の同型現象）し、R(∩A) = ∅ は K3276+K3223 で即決。m=4 は AGL(4,2) ≤ A_16（transvection 生成）で同じ m ≡ 0 mod 4 类に合流。あわせて THM-PRODA-R で積符号 Aut の A 交叉の R を全 (m,n) で分類完了（生存は gcd=1 かつ両奇のみ）。"
  - type: depends_on
    target: K3234
    note: "正方 Aut の完全決定（m=n ≥ 5 は (S_m×S_m)⋊C_2・(3,3) は 72・(4,4) は AGL(4,2)）を継承する。本項目はその A 交叉と R の精密化。"
  - type: depends_on
    target: K3276
    note: "THM-GCD-NONCYC（m,n ≥ 3・gcd>1 ⟹ 非 cyclic）+ K3223 criterion（cyclic ⟺ Aut が full cycle を含む）で正方 R(Aut) = ∅。THM-PRODA-R の gcd>1 枝。"
  - type: depends_on
    target: K3277
    note: "THM-GRID-A（grid∩A_{mn}・m,n 奇互いに素で full mn-cycle が偶・ratio 2・2 類）が THM-PRODA-R の正方向。LEM-SQ-SIGN はその符号計算の一般形。"
  - type: depends_on
    target: K3278
    note: "REMARK-EVEN-TRIVIAL（L 偶の full L-cycle は常に奇）が THM-PRODA-R の mn 偶枝。COR-GN-EVEN（G_n ≤ A_{4n}）と m ≡ 0 mod 4 正方の Aut ≤ A_{m²} は同型現象。"
  - type: depends_on
    target: K3279
    note: "COR-E2N-SIGN（(2,n) の full 全奇・∩A = {Σε 偶}）が THM-PRODA-R の min=2 枝。"
  - type: related
    target: K3223
    note: "cyclic 同値基準（cyclic ⟺ Aut が full cycle を含む）と (3,3) 境界（Aut 72・full なし）を引用・回帰。"
  - type: related
    target: K3297
    note: "R6 brute 値 (2,2)=24・(2,3)=48・(2,4)=384 回帰・(4,4) = RM(1,4) の AGL(4,2) membership（S7）を引用。"
artifacts:
  - research/experiments/sq-a-2030z-20261225/README.md
  - research/experiments/sq-a-2030z-20261225/scripts/verify_sqa.py
  - research/experiments/sq-a-2030z-20261225/outputs/verify_sqa.json
  - research/experiments/sq-a-2030z-20261225/outputs/verify_sqa.log
open_questions: "AGL(d,2) ≤ A_{2^d}（d ≥ 3）の一般 d での全称証明は transvection 生成で即座だが、d=2 例外（S_4）との境界の意味付け（RM(1,m) の Aut の偶性と m の関係: RM(1,4) = AGL(4,2) ≤ A_16 だが RM(1,3) = AGL(3,2) ≤ A_8・RM(1,2) = AGL(2,2) = S_4 ⊄ A_4）は未整理。正方 m ≡ 0 mod 4 の Aut ≤ A_{m²} と leak 族 G_n ≤ A_{4n}（K3278）の共通機構（2 で割れる点数での符号の自明性）の一般化。THM-PRODA-R の正方向での ∩A 内の類構造（K3277 は grid∩A で 2 類・Aut∩A 全体では未決定）。"
date: 2026-12-25
session: 2026-12-25 1930z fastlane
---

# SQUARE-A: 正方ケースの A 交叉と積符号 Aut の R 完全分類（K3280）

K3278 open の最後の残件「m = n 正方の A 交叉」を解決し、積符号
E_m×E_n の Aut の A 交叉における full N-cycle の生存 R の完全分類
THM-PRODA-R にまとめる。これで K3277（grid 奇奇）・K3278（leak・偶自明）・
K3279（(2,n) 境界）・本項目（正方）が揃い、全 (m,n) ≥ 2 で R の生存が
決定完了した。

## 設定

E_m = 偶重量語（長さ m）。E_m×E_n は mn 点（flat = i·n+j）上の符号で
X(i·n+j) = u_i ⊕ v_j（u ∈ E_m・v ∈ E_n）。S_m×S_n ≤ Aut は常に成り立つ
（(σ,τ)X = u_{σ⁻¹i}⊕v_{τ⁻¹j} ∈ C）。正方 m = m では転置 T も Aut に入る。

## 主結果

### LEM-SQ-SIGN（ブロック符号公式・全称）

**(σ,τ) ∈ S_m×S_n の mn 点符号は sgn_{mn}(σ,τ) = sgn(σ)^n·sgn(τ)^m**。
証明: (σ,τ) = (σ,id)∘(id,τ) で、(σ,id) は大きさ n の m ブロックの置換
（sgn = sgn(σ)^n）・(id,τ) は各ブロック内の同一置換（sgn = sgn(τ)^m）。
**転置 T の符号は sgn(T) = (−1)^{C(m,2)}**（対角 m 点固定・残り
m(m−1)/2 互換）。∎

### COR-SQ-A（正方 m ≥ 3・m ≠ 4・全称）

Aut = (S_m×S_m)⋊C_2（K3234）とするとき:

- **m 奇**: grid 部の符号は sgn(σ)sgn(τ) なので
  **∩A = {(σ,τ): sgnσ = sgnτ} ⊔ T·{(σ,τ): sgnσ·sgnτ = sgn(T)}**
  （指数 2・|∩A| = (m!)²）。sgn(T) = +1（m ≡ 1 mod 4）/ −1（m ≡ 3）。
- **m ≡ 2 (mod 4)**: grid 部は sgn^m = +1 で全偶・T は奇なので
  **∩A = S_m×S_m**（指数 2）。
- **m ≡ 0 (mod 4)**: grid 部全偶・sgn(T) = +1 なので
  **Aut ≤ A_{m²}**（K3278 COR-GN-EVEN「G_n ≤ A_{4n}」と同型の
  「Aut 全体が偶」現象）。
- **R(Aut∩A_{m²}) = ∅（全 m ≥ 3）**: gcd(m,m) = m > 1 なので K3276
  THM-GCD-NONCYC で非 cyclic、K3223 criterion（cyclic ⟺ Aut が
  full cycle を含む）で R(Aut) = ∅。∎

### COR-SQ-AGL（m = 4・全称）

Aut(E_4×E_4) = AGL(4,2)（= RM(1,4) の Aut・K3234/K3297）とするとき:

- **AGL(4,2) ≤ A_16**: GL(d,2) は transvection（x ↦ x+f(x)v・
  f(v) = 0）で生成され、各 transvection の固定集合は ker f（2^{d−1} 点）
  なので 2^{d−1} 点が動き **2^{d−2} 個の 2-cycle = 偶置換**（d ≥ 3）。
  並進 x ↦ x⊕b は 2^{d−1} 個の 2-cycle = 偶（d ≥ 2）。
  ゆえに **AGL(d,2) ≤ A_{2^d}（d ≥ 3）**（d = 2 は AGL(2,2) = S_4 で例外）。
- **16-cycle なし**: (A,b)^{ord A} = (I, Sb)・(I,Sb)² = I なので
  ord(A,b) ∈ {ord A, 2·ord A}。GL(4,2) の Sylow-2 = UT(4,2) は
  exponent 4（(I+N)⁴ = I）で order 8 の元がなく、ord A ∈
  {1,2,3,4,5,6,7,12,15} なので order 16 は不可能。
- ゆえに **m = 4 も m ≡ 0 (mod 4) 类に合流**: m ≡ 0 (mod 4)（m ≥ 4）で
  一様に **Aut ≤ A_{m²}・R = ∅**。∎

### THM-PRODA-R（積符号の R 完全分類・m,n ≥ 2・全称）

**R(Aut(E_m×E_n)∩A_{mn}) ≠ ∅ ⟺ gcd(m,n) = 1 ∧ m,n がともに奇。**

- **(⇐)** gcd = 1・m,n 奇（⟹ m,n ≥ 3）: (σ,τ) = (m-cycle, n-cycle) は
  軌道長 lcm(m,n) = mn の full mn-cycle で、
  sgn = (−1)^{(m−1)n+(n−1)m} = (−1)^{m+n} = +1（m,n 奇）で偶。
  K3277 THM-GRID-A（grid∩A で ratio 2・2 類）が既に確立済み。
- **(⇒)** R ≠ ∅ とする。full mn-cycle g ∈ Aut∩A が存在。
  - min(m,n) = 2: K3279 COR-E2N-SIGN で full は Σε 奇で全奇
    （(2,2) も S_4 の full 4-cycle 全奇）: g ∉ A: 矛盾。
  - m,n ≥ 3・gcd > 1: K3276 + K3223 criterion で R(Aut) = ∅: 矛盾。
  - m,n ≥ 3・gcd = 1・mn 偶: full L-cycle（L = mn 偶）は常に奇
    （K3278 REMARK-EVEN-TRIVIAL）: g ∉ A: 矛盾。
  - m = n ≥ 3: 本項目 COR-SQ-A/COR-SQ-AGL で R(Aut) = ∅: 矛盾。
  残るは gcd = 1 ∧ mn 奇 ⟺ ともに奇。∎

**帰結**: 積符号 Aut の A 交叉の full-cycle 生存は「互いに素かつ両奇」
のみ。4 つの既確立結果（K3276/K3277/K3278/K3279）と本項目の正方
ケースで全 (m,n) ≥ 2 が隙間なく覆われる。

## 機械検証（verify_sqa.py・7 checks ALL PASS・決定的・約 4 秒）

1. **sq_sign_factors** — m=3,5,6,8: (σ,id)/(id,τ) の完全符号センサス
   （S_8 40,320×2 全部）・T 符号直接計算・乗法性の (3,3)/(5,5) 完全検証。
2. **sq_census_33** — S_9 完全列挙: |Aut| = 72（K3223 回帰）・構成一致・
   |∩A| = 36 = (3!)²・構造一致・full 0。
3. **sq_census_55** — 28,800（K3234 回帰）完全符号センサス:
   #even = 14,400 = (5!)²・構造一致・full 0。
4. **sq_census_66** — 因子完全センサスから grid 518,400 全偶・T 奇・
   ∩A = S_6×S_6・full 0（grid/T余剰の完全走査）。
5. **sq4_agl** — GL(4,2) 20,160 **全偶**（transvection 生成の直接
   アンカー）・GL(3,2) 168 全偶・並進全偶・AGL(4,2) 322,560 完全走査で
   16-cycle 0。
6. **proda_r** — 分類各枝のアンカー: (3,5)/(5,7) full 偶・(3,4)
   full 12-cycle 奇・(2,2)/(2,3)/(2,4) full 全奇・(3,6) 完全走査 full 0・
   正方 4 ケース full 0。
7. **regressions** — K3223/K3234/K3297 R6/K3276/K3277/K3278/K3279。

決定性: stdlib のみ・乱数なし・別 cwd 再実行で log/JSON byte-identical
確認済み。11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なし運用（repo 慣例開示）。全称主張の紙証明は本文。
本キットは有限アンカーで、全称は初等証明（ブロック符号・transvection
生成・既確立定理の組み合わせ）で独立に成立。

## 位置づけ

- **K3278 open 完全解決**: 正方ケースの ∩A 構造（m mod 4 による
  4 分類）と R = ∅。m ≡ 0 (mod 4) では Aut 全体が偶という新しい
  「entirely-even Aut」現象（COR-GN-EVEN の類似物）。
- **AGL(d,2) ≤ A_{2^d}（d ≥ 3）**は本項目の副産物の一般補題
  （transvection 生成・d=2 例外）で、RM(1,m) 系の偶性の背景説明。
- **THM-PRODA-R** で積符号 A 交叉プログラム（K3277 から続く）が
  完結。次の自然な問いは ∩A 内の類構造（K3277 は grid∩A のみ）と
  11×11 接続（G_{m,n} の重量枚挙子制約）。
