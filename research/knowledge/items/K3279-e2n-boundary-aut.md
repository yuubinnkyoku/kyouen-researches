---
id: K3279-e2n-boundary-aut
kind: theorem-package
status: proved
topics: permutation-group, wreath-product, product-code, automorphism-group, full-cycle, alternating-group, sign-character, boundary-case, single-conjugacy-class, full-cycle-counting, cross-thread-reconciliation
aliases: [E2N-BOUNDARY, COR-E2N-AUT Aut(E_2 x E_n) = C_2 wr S_n for n >= 3 with |Aut| = 2^n n!, E_2 x E_2 repetition-code exception Aut = S_4, COR-E2N-FULL full 2n-cycle iff tau n-cycle and sum eps odd, #full = (n-1)! 2^{n-1} = |Aut|/(2n) single conjugacy class with C_Aut(c) = <c>, COR-E2N-SIGN sgn(eps,tau) = (-1)^{sum eps} Aut cap A_{2n} index 2, full 2n-cycles all odd so R(Aut cap A) empty, K3297 merged open 4 resolved not present in K3222/K3225, m <= 2 boundary of product-code Aut classification completed]
relations:
  - type: resolves-open
    target: K3297
    note: "merged open 4「E_2×E_n の Aut = C_2≀S_n（n ≥ 3）と #full = (n−1)!·2^{n−1} = |Aut|/(2n) 単一類の既存扱い確認（K3222/K3225 に既にあるか要照合）」を解決: K3221-K3225（oddq スレッド）を照合し、E_2×E_n の cyclic 構造（生成多項式・像の記述）はあるが Aut 同定・#full 計数・単一類は含まれないことを確認（新規領域）。本項目が COR-E2N-AUT/COR-E2N-FULL/COR-E2N-SIGN として全称確定する。R6 brute 値 (2,2)=24・(2,3)=48・(2,4)=384 は回帰として一致。"
  - type: depends_on
    target: K3259
    note: "FULL-CYC-CLASS 枠組み（#full = |Aut|/N ⟺ 単一類・C_Aut(c) = ⟨c⟩ による類サイズ計数）を (m,n) = (2,·) 境界に適用する。"
  - type: depends_on
    target: K3260
    note: "単一類計数の EQUAL-CHAR 枠組み（R 推移 + μ 全射）の計数による検証（本項目は直接の中心化群計算で単一類を確定）。"
  - type: related
    target: K3225
    note: "既存扱い照合の対象: E_2×E_n の cyclic 構造（全 n で cyclic・統一生成多項式 (x^n+1)(x+1)^[n偶]・像 = [w;w] 型）を確立済み。本項目はその Aut 側（wreath 同定・full 計数・符号）を新規に確定し、K3223 の cyclic 同値基準（cyclic ⟺ Aut が full cycle を含む）と #full > 0 で整合。"
  - type: related
    target: K3223
    note: "境界ケースの先例: E_3×E_3 の Aut = (S_3×S_3)⋊C_2（位数 72・full 9-cycle なし）と cyclic 同値基準。E_2×E_n は gcd(2,n)=2 でも cyclic（K3225）で、本項目の #full = |Aut|/(2n) > 0 がその Aut 側の機構。"
  - type: related
    target: K3278
    note: "REMARK-EVEN-TRIVIAL（L 偶の full L-cycle は常に奇）と整合: 2n 偶なので全 full は奇で R(Aut∩A_{2n}) = ∅。COR-E2N-SIGN はその精密化（Aut∩A_{2n} = {Σε 偶}・指数 2・LEM-HN-SIGN の C_2≀S_n 類似: 列 flip が H_n の GL(2,2) 因子に対応）。"
  - type: related
    target: K3276
    note: "THM-GCD-NONCYC（m,n ≥ 3・gcd>1 ⟹ 非 cyclic）の m ≤ 2 境界を完成: (2,n) は gcd>1 でも全 n で cyclic で、本項目の単一類 #full = |Aut|/(2n) が full cycle の存在機構を明示する。"
artifacts:
  - research/experiments/e2n-boundary-2030z-20261225/README.md
  - research/experiments/e2n-boundary-2030z-20261225/scripts/verify_e2n.py
  - research/experiments/e2n-boundary-20261225/outputs/verify_e2n.json
  - research/experiments/e2n-boundary-2030z-20261225/outputs/verify_e2n.log
open_questions: "E_{2^d}×E_n（d ≥ 2）では Aut は wreath 型でなく V4/GL(2,2) 族（K3234/K3273）になるが、wreath 構造が E_2（反復長 2）固有か、一般の 2 次拡大機構があるかは未整理。k≥3 積で E_2 因子を含む場合の Aut と #full（K3297 merged open 1/2 の接続）。C_2≀S_n の共役不変量（per-cycle flip-sum）による μ 全射の直接構成（K3260 EQUAL-CHAR の (ii) を計数でなく構成で示す）は未記録。"
date: 2026-12-25
session: 2026-12-25 1930z fastlane
---

# E2N-BOUNDARY: E_2×E_n の Aut 同定・full 2n-cycle 計数・単一類・A 交叉（K3279）

K3297 merged open 4 の確認事項「E_2×E_n の Aut = C_2≀S_n と #full = |Aut|/(2n)
単一類の既存扱い」を解決する。K3221-K3225（oddq スレッド）を照合した結果、
E_2×E_n の **cyclic 構造**（全 n で cyclic・統一生成多項式・像 = [w;w] 型・
K3223 境界 2 の n 奇拡張）は既存だが、**Aut の群論的同定・full 2n-cycle の
判定基準・計数・単一類・符号**は未着手だった。本項目はこれらを全称確定する。

## 設定

E_2 = {00, 11}・E_n = 偶重量語（長さ n）。E_2×E_n は 2n 点
（番号 2j+i・i ∈ {0,1}・j ∈ [n]）上の符号で X(2j+i) = u_i ⊕ v_j
（u ∈ E_2・v ∈ E_n）。

**LEM-E2N-MODEL**: E_2×E_n = **{[w;w] : w ∈ W}**（[w;w](2j+i) = w_j）で、
W = F₂^n（n 奇）/ E_n（n 偶）。**dim = n − [n 偶]**。
証明: u_0 = u_1 なので X(1,j) = X(0,j)、X = [w;w]・w_j = u_0⊕v_j。
像は v ↦ u_0⊕v: n 奇では E_n と E_n+（奇重量・n−偶 = 奇）で F₂^n 全体、
n 偶では E_n+ = E_n（補語も偶重量）で E_n。|C| = 2^n（n 奇）/
2^{n−1}（n 偶）。（K3225 の像記述と一致。）

## 主結果

### COR-E2N-AUT（Aut 同定・全称）

**n ≥ 3 で Aut(E_2×E_n) = C_2≀S_n**（ペア保存置換群
π(2j+i) = 2τ(j) + (i⊕ε(j))・ε ∈ F₂^n・τ ∈ S_n）で **|Aut| = 2^n·n!**。
**n = 2 は例外**: E_2×E_2 = 反復符号 {0,1} で Aut = S_4 = 24
（≠ 2²·2! = 8）。n = 1 は C_2 = S_2（wreath と整合）。

証明: 二項関係 R(p,q) ⟺ X(p) = X(q) ∀X ∈ C を置く。
n ≥ 3 で **R(p,q) ⟺ p・q が同列**（同じ j のペア {(0,j),(1,j)}）。
(⇐) は [w;w] の定義。(⇒) 異列 j ≠ j' なら w_j ≠ w_{j'} なる w ∈ W が
存在: n 奇は w = e_j、n 偶 ≥ 4 は w = e_j + e_{j''}（j'' ∉ {j,j'}・
n ≥ 4 で存在）。R は Aut 不変（π ∈ Aut なら X ∈ C ⟺ πX ∈ C かつ
(πX)(πp) = X(p) より R(p,q) ⟺ R(πp,πq)）。ゆえに π は R-類（列）を
R-類に写し、π(2j+i) = 2τ(j)+(i⊕ε(j)) の形: **Aut ≤ C_2≀S_n**。
逆にペア保存 π は [w;w] を [w∘τ⁻¹; w∘τ⁻¹] に写す（(πX)(2j+i) =
w_{τ⁻¹(j)} で i に依存しない）。n 奇は W = F₂^n が τ 不変、n 偶は
重量保存で W = E_n が τ 不変なので **C_2≀S_n ≤ Aut**。∎

### COR-E2N-FULL（full 2n-cycle の判定・計数・単一類・全称）

n ≥ 3 で π = (ε,τ) ∈ C_2≀S_n が full 2n-cycle ⟺
**[τ は n-cycle ∧ Σ_j ε(j) 奇]**。
**#full = (n−1)!·2^{n−1} = |Aut|/(2n)** で **単一共役類**。

証明: τ のサイクル（長さ ℓ）上の 2ℓ 点の軌道構造: flip-sum
s = Σ_{サイクル内} ε(j) が偶なら 2 つの ℓ-cycle、奇なら 1 つの
2ℓ-cycle（ℓ=1 は ε(j)=0 で 2 固定点・ε(j)=1 で 2-cycle）。
単一軌道かつ長さ 2n ⟺ τ が単一 n-cycle でその flip-sum が奇。
計数: τ の選択 (n−1)!・Σε 奇の ε は 2^{n−1} 個。
中心化群: full 2n-cycle c の S_{2n} 内中心化群は ⟨c⟩（N-cycle の
中心化群は C_N・標準）で、c ∈ Aut より **C_Aut(c) = ⟨c⟩**（位数 2n）。
類サイズ |Aut|/(2n) = #full で、full cycle の共役は full なので
**全 full が一つの類に集まる**（K3259 FULL-CYC-CLASS: #full = |Aut|/N
⟺ 単一類）。∎

### COR-E2N-SIGN（符号公式・A 交叉・全称）

**sgn(ε,τ) = (−1)^{Σ_j ε(j)}**。**Aut ∩ A_{2n} = {Σε 偶}**（指数 2・
|Aut ∩ A| = 2^{n−1}·n!）。full は Σε 奇なので**全て奇置換**で
**R(Aut ∩ A_{2n}) = ∅**。

証明: π = (列 flip 積) ∘ (列置換 σ_τ)。σ_τ は 2 点ブロックの置換で
sgn(σ_τ) = sgn(τ)² = +1。列 j の flip は互換 (2j, 2j+1) で奇。
積として sgn = (−1)^{Σε}。A 交叉は Σε 偶の条件でちょうど半分。
full の Σε 奇と合わせて R(∩A) = ∅（2n 偶なので K3278
REMARK-EVEN-TRIVIAL と整合・その精密化）。LEM-HN-SIGN（K3278・
sgn(A,g,τ) = sign(A)^n）の C_2≀S_n 類似: 列 flip が GL(2,2) 因子に
対応し、いずれも「full は全て奇」を導く。∎

## 既存扱いの照合結果（K3297 merged open 4）

- **K3222/K3223/K3225（oddq スレッド）**: E_2×E_n の cyclic 側
  （生成多項式 x^n+1（n 奇）/ (x^n+1)(x+1)（n 偶）・像 = [w;w] 型・
  全 n で cyclic）を確立。**Aut 同定・#full・単一類・符号は含まない**。
- **K3223**: cyclic 同値基準（cyclic ⟺ Aut が full cycle を含む）と
  E_3×E_3 境界（Aut 72・full なし）。本項目の #full > 0（n ≥ 3 全数）
  は K3225「E_2×E_n は全 n で cyclic」と整合。
- **K3297 R6**: brute (2,2)=24・(2,3)=48・(2,4)=384 は本項目の
  |Aut|（n=2 例外 S_4・n=3,4 は 2^n n!）と一致（回帰）。

## 機械検証（verify_e2n.py・5 checks ALL PASS・決定的・約 0.3 秒）

1. **code_model** — n=2..6: 生成元モデルの全列挙像が {[w;w] : w ∈ W}
   と完全一致・dim = n − [n 偶]。
2. **aut_brute** — n=2,3,4: S_{2n} 完全列挙（24/720/40320 置換全部）
   で |Aut| = 24/48/384。n ≥ 3 は構成 C_2≀S_n と集合一致。
3. **full_census** — n=3,4,5: wreath 全列挙（48/384/3840 元）:
   criterion 両方向完全一致・#full = 8/48/384・全 full 奇・
   C_Aut(c) = ⟨c⟩（中心化群 = 冪集合・完全一致）・共役軌道サイズ =
   #full（単一類の直接確認）。
4. **sign_formula** — n=3,4,5: 全要素で sgn = (−1)^{Σε}（違反 0）・
   |Aut∩A| = 2^{n−1}n!。
5. **regressions** — emxenreconcile R6 値・K3225/K3223 cyclic 整合・
   K3278 REMARK-EVEN-TRIVIAL・K3259 枠組みとの接続。

決定性: stdlib のみ・乱数なし・別 cwd 再実行で log/JSON byte-identical
確認済み。11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なし運用（repo 慣例開示）。全称主張の紙証明は本文。
本キットは有限アンカー（n ≤ 6 完全列挙）で、全称は初等証明で独立に成立。

## 境界の位置づけ

- **K3276 THM-GCD-NONCYC の m ≤ 2 境界**: gcd>1 で非 cyclic なのは
  m,n ≥ 3 の場合のみ。(2,n)（gcd = 2）は全 n で cyclic で、その Aut 側
  機構が本項目の #full = |Aut|/(2n) > 0（単一類）。
- **wreath 構造の固有性**: E_4×E_n（d=2）は V4/GL(2,2) 族（K3234/K3273）
  で wreath 型ではない。ペア保存 wreath は E_2 の反復機構に固有と
  見られる（open）。
