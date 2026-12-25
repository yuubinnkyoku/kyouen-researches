---
id: K3277-agrid-hol-a-intersect
kind: theorem-package
status: proved
topics: permutation-group, alternating-group, grid, holomorph, conjugacy-class, full-cycle, lerch-formula, jacobi-symbol, orbit-structure, multiplier-image, crt, equality-family, d-dimensional, fiber-parity
aliases: [A-INTERSECT, THM-GRID-A grid cap A full mn-cycle class structure, G_{m,n} = (S_m x S_n) cap A_{mn} ratio exactly 2 and exactly 2 classes, LEM-FIBER mu-fiber sign constancy, im mu = E_N for grid cap A, grid cap A orbit count 1+[N square], COR-GRID-A-D d-dimensional grid cap A generalization, THM-HOL-A Hol(C_N) cap A_N R invariance, Hol cap A ratio doubling non-square, translation-type component split criterion, COR-ALTN-LB equality infinite family, grid A_N embedding via Lerch sign, Hol(C_27) cap A 5 orbits {1,1,1,3,3} ratio 18]
relations:
  - type: resolves-open
    target: K3261
    note: "open「COR-ALTN-LB の等号特徴づけ（grid 群の A_N 内埋め込み可能性との接続）」を解決: 等号の無限族 (S_m×S_n)∩A_{mn}（m,n ≥ 3 奇互いに素、全て ratio ちょうど 2・類数 2）を供給し、grid の A_N 埋め込みの類構造を Lerch 符号で完全決定（軌道 1+[N 平方]・im μ = E_N・分裂規則）。等号群の完全特徴づけは open のまま残す。"
  - type: related
    target: K3262
    note: "[2026-12-25 2030z 訂正] open「1+p^jZ ⊆ E_{p^k} の軌道論的な意味（Hol ∩ A の多軌道構造）は未整理」の解決の優先権は K3264 THM-EVHOL（1315z・13:49Z 出版・当項目の約 6 時間前）にある。当項目の THM-HOL-A は同一内容（R 不変性・per-orbit 分裂規則・ratio 倍化・im μ = im μ ∩ E_N）の独立再導出だった。分裂規則の表現は異なるが同値（sf-被覆 ⟺ 全 translation 型素冪成分の指数偶）。数値は完全一致（N=27 の {1,1,1,3,3}・ratio 18 等）で相互証拠。"
  - type: related
    target: K3264
    note: "THM-HOL-A は THM-EVHOL 2-4 の独立再導出（優先権は K3264）。当項目の hol_a_census（奇 N 3..81 完全センサス・40 値）は K3264 census_evenhol（奇 3..49 + {63,75,81,125}）と重複範囲で完全一致。K3264 独自の資産は N=675 類空間ルート・当項目独自の資産は grid 側（THM-GRID-A・COR-GRID-A-D・LEM-FIBER・(9,25) 27000 元全偶実測）。"
  - type: depends_on
    target: K3260
    note: "THM-COUNT（#full = (|G|/N)Σφ/|im μ|）・EQUAL-CHAR・LEM-MU・COR-POW・COR-ALTN（m=1 回収）・R の定義を継承する。"
  - type: depends_on
    target: K3261
    note: "THM-LERCH・COR-E（E_N = ker(a ↦ (a/sf(N)))・N 奇）・LEM-CRT-SIGN・COR-ALTN-LB・COR-ALTN-UNIV を引用する。"
  - type: depends_on
    target: K3262
    note: "COR-PK・COR-CRT（Hol(C_N) の軌道タイプ分類・im μ_j = 1+p^jZ）を回帰・引用する。"
  - type: related
    target: K3253
    note: "GRID-CYC（grid の full mn-cycle は (m-cycle, n-cycle) 型・gcd=1 ⟺ full cycle 存在）が THM-GRID-A (i) の入力。d 次元版の CRT 対角シフト全 cycle 条件（互いに素）も K3253/K3225 機構。"
  - type: related
    target: K3276
    note: "grid 族の cyclic 分類（gcd=1 ⟺ cyclic・単一類）の A_N 内精密化として位置づく: Γ レベルの類構造（K3260 COR-GRID）に対し Γ∩A_N レベルの類構造を与える。"
  - type: extends
    target: K3260
    note: "open #3 の一般部（Hol 以外の推移群での多軌道例）に寄与: grid∩A_{mn} は N = mn が奇平方（例 (9,25)・N=225）のとき 2 軌道×1類の多軌道欠陥を持ち、Hol(C_N) と同じ E_N = U(N) 機構で制御される。"
artifacts:
  - research/experiments/agrid-hola-1930z-20261225/README.md
  - research/experiments/agrid-hola-1930z-20261225/scripts/verify_agrid.py
  - research/experiments/agrid-hola-1930z-20261225/outputs/verify_agrid.json
  - research/experiments/agrid-hola-1930z-20261225/outputs/verify_agrid.log
open_questions: "ratio = 2 in A_N の等号群の完全特徴づけ（A_N・grid∩A_{mn}・Hol∩A の ratio(Hol)=1 cases（N=15,21,33,35,...）以外に存在するか）。grid∩A_{m,n} の 11×11 接続: G_{m,n} ≤ Aut(E_m×E_n) の部分群として重量枚挙子に与える制約。[2026-12-25 2030z 更新: 「N 偶での A_N 交叉族」と「leak 族の A_N 交叉の類構造」は K3278 で解決（N 偶は REMARK-EVEN-TRIVIAL・L 偶の full cycle は常に奇なので交叉は空。E_N = {a ≡ 1 mod 4}（4|N）の軌道論は存在しない。leak は LEM-HN-SIGN で奇 n の H_n∩A が指数 2・偶 n で G_n ≤ A_{4n}・R は ∅）。THM-HOL-A の優先権は K3264（relation 訂正済み）。]"
date: 2026-12-25
session: 2026-12-25 1930z fastlane
---

# K3277: A-INTERSECT — A_N との交叉族の full N-cycle 類構造（grid∩A と Hol∩A）

## 主張（proved・全称）

以下、N ≥ 3・sgn は置換の符号・E_N は K3261 COR-E の偶乗数群
（N 奇: E_N = ker(a ↦ (a/sf(N)))）・sf は平方核・R(G) は K3260 の
正則巡回部分群集合（full N-cycle の生成する ⟨c⟩ 型）とする。

### LEM-FIBER（μ-ファイバー符号一定性）
Γ ≤ S_N・c ∈ Γ を full N-cycle・N 奇とする。このとき:
- ⟨c⟩ ≤ A_N（c^k の符号 = (−1)^{N−gcd(N,k)} = +1）。
- μ: N_Γ(⟨c⟩) → U(N)（xcx⁻¹ = c^{μ(x)}）の核は C_Γ(c) = ⟨c⟩
  （full cycle の中心化群）なので、各ファイバー μ⁻¹(a) = x_a⟨c⟩ 上で
  符号は一定。sgn(a) := sgn(x_a) は well-defined。
- G := Γ∩A_N に対し **im μ_G = im μ_Γ ∩ E_N**（N 奇で sgn が Lerch 型の
  場合: im μ_G = {a ∈ im μ_Γ : (a/sf(N)) = +1}）。

### THM-GRID-A（grid∩A の類構造）
m, n ≥ 1 奇・gcd(m, n) = 1・N = mn ≥ 3・Γ = S_m×S_n（grid 作用）・
G := Γ∩A_N とする。このとき:

1. Γ の full N-cycle はちょうど (m-cycle, n-cycle) 型（K3253 GRID-CYC）
   で、sgn = (−1)^{(m−1)n+(n−1)m} = +1（m,n 奇）。**全て G に入り**
   #full(G) = (m−1)!(n−1)!。
2. |G| = m!n!/2（符号写像 (σ,τ) ↦ sgn(σ)^n sgn(τ)^m = sgn(σ)sgn(τ)
   は全射）。**ratio = #full/(|G|/N) = 2 であり、G-共役類はちょうど 2 類**
   （各類サイズ |G|/N・K3260 THM-COUNT/EQUAL-CHAR）。
   N 非平方では K3261 COR-ALTN-LB の下界とちょうど一致（等号）。
   N 平方でも ratio は 2 のまま（倍化は強制されない）。
3. sgn(x_a) = (a/sf(N))（x_a は μ-ファイバーの代表: x_a =
   (σ₀^i π_{a_m}, τ₀^j υ_{a_n})・sgn(π_{a_m}) = (a_m/sf(m)) は
   Zolotarev/Lerch・sf(m)sf(n) = sf(mn)）。ゆえに **im μ_G = E_N**。
4. R(Γ) は単一 Γ-軌道（|N_Γ(⟨c⟩)| = N·φ(N) = |Γ|/|R|）。
   **G-軌道数 = 1 + [N が完全平方]**: N 平方 ⟺ E_N = U(N) ⟺
   N_Γ(⟨c⟩) ⊆ A_N（全ファイバー偶）⟺ R が G で 2 軌道に分裂。
   非平方では N_Γ(⟨c⟩) に奇元があり単一 G-軌道。
5. c^a ~_G c ⟺ a ∈ E_N（K3260 COR-POW）。
6. m = 1 では G = A_N であり、K3260 COR-ALTN・K3261 COR-ALTN-UNIV の
   精密化（類数 2・軌道 1+[N 平方]・im μ = E_N・|N_{A_N}(⟨c⟩)| = N|E_N|）
   を回収する。THM-GRID-A は COR-ALTN の自然な一般化。

### COR-GRID-A-D（d 次元一般化）
n_1, ..., n_d ≥ 1 奇・互いに素・N = Π n_i ≥ 3・
Γ = S_{n_1}×...×S_{n_d}・G = Γ∩A_N でも同一の証明が通り、同一の結論:
full N-cycle は (n_i-cycle) 型で全て偶・#full = Π(n_i−1)!・|G| = Πn_i!/2・
ratio 2・類数 2・各類サイズ |G|/N・im μ_G = E_N・軌道数 1+[N 平方]。
（入力: CRT 対角シフト c = (shift, ..., shift) が full ⟺ 互いに素・
sgn = Π sgn(σ_i)^{N/n_i} = Π sgn(σ_i)（N/n_i 奇）・LEM-FIBER 不変。）
d = 2, m = 1 は COR-ALTN。例 (3,5,7): N = 105・#full = 34560・
|G| = 259200・ratio 2・im μ = E_105。

### THM-HOL-A（Hol∩A の類構造・N 奇）

（2026-12-25 2030z 開示: 本節は K3264 THM-EVHOL 2-4（1315z 出版・先行）
の独立再導出である。数値は完全一致で相互証拠。解決優先権の詳細は
relations の K3262/K3264 訂正ノートを参照。）

N ≥ 3 奇・G' := Hol(C_N)∩A_N とする。

1. **R(G') = R(Hol(C_N))**: Hol の full N-cycle m_{a,b} は
   ord(a) | N（m^N = id より a^N ≡ 1）を満たし、各 p | sf(N) で
   ord_p(a) | gcd(N/p^{v_p(N)}, p−1) | (p−1)/2（N 奇 ⟹ gcd は奇
   ⟹ (p−1)/2 の奇部分に含まれる）ゆえ (a/p) = +1、すなわち
   **a ∈ E_N**。並進 t_b は N 奇で偶。よって full cycle は全て
   A_N に入り、sgn(m_{a,b}) = (a/sf(N)) = +1。
2. |G'| = |Hol|/[U(N):E_N] ゆえ
   **ratio(G') = ratio(Hol)·(1 + [N 非平方])**（類数も同値・
   #full は 1 で不変）。N 平方では G' = Hol（K3261 COR-ALTN-UNIV
   「Hol ≤ A_N ⟺ N 平方」と整合）。
3. **per-orbit 分裂規則**: Hol の R-軌道 O（K3262 COR-CRT の成分
   タイプ (j_q)_q・j_q = v_q(ord(a mod q^{k_q}))）に対し:
   O が 2 つの G'-軌道に分裂 ⟺ N 非平方 かつ im μ_O ⊆ E_N
   ⟺ N 非平方 かつ 全ての translation 型成分（j_q = 0）の指数 k_q が偶。
   - 非 translation 成分は im μ = 1+p^jZ ⊆ 1+pZ ⊆ E（局所）で常に分裂安全
     （**K3262 open の包含 1+p^jZ ⊆ E_{p^k} の軌道論的意味はこれ**）。
   - translation 型成分は im μ = U(q^k) で、U(q^k) ⊆ E_{q^k} ⟺
     sf(q^k) = 1 ⟺ k 偶。
4. im μ_{G'} = im μ_O ∩ E_N（LEM-FIBER）・各 G'-軌道の類数寄与は
   φ(N)/|im μ_{G'}|・合計 = ratio(G')（THM-COUNT 軌道レベル）。

例: N = 27: 軌道 {1, 2, 6} → G' では **{1, 1, 1, 3, 3}**
（translation 軌道は k=3 奇で分裂せず・j=1,2 軌道は分裂）・
ratio 9 → **18**・類数 18。
N = 45: 軌道 {1, 2} → {1, 2}（9-translation は k=2 偶で安全だが
5-translation が k=1 奇で両軌道の分裂を妨げる）・ratio 3 → 6。
N = 15: {1} → {1}・ratio 1 → 2（COR-LB-EQ の等号例）。

### COR-LB-EQ（COR-ALTN-LB 等号族・部分解）
N 奇非平方で ratio = 2 を達成する G ≤ A_N の既知の無限族:
(a) A_N 自身（K3260 COR-ALTN）・
(b) grid∩A_{mn}（THM-GRID-A・m,n ≥ 3 奇互いに素）・
(c) Hol(C_N)∩A_N で ratio(Hol) = 1 の N（full cycle が並進のみの
N = 15, 21, 33, 35, 39, 51, ... 型）。完全特徴づけは open。

## 証明の骨子

- LEM-FIBER: ker μ = C_Γ(c) = ⟨c⟩（full cycle の中心化群は ⟨c⟩）と
  ⟨c⟩ ≤ A_N（N 奇）からファイバー = x_a⟨c⟩ 上符号一定。
- THM-GRID-A: (i) K3253 + LEM-CRT-SIGN。(ii) 類数 = ratio は
  THM-COUNT。(iii) ファイバー内の σ₀^i の寄与は (−1)^{i(m−1)} = +1
  （m 奇）で、π_a の符号のみ残る。(iv) 軌道数 = [Γ : G·N_Γ(⟨c⟩)] ∈ {1,2}
  で、G ⊴ Γ（指数 2）より N_Γ(⟨c⟩) ⊆ A のときちょうど 2。
- THM-HOL-A: (1) の位数評価は素朴な gcd 論法。(3) は
  im μ_O = Π_i im μ_{O_i}（CRT）と sgn(u) = Π_i (u_i/sf(q_i^{k_i}))
  （N/n_i 奇）の積評価: 全選択で積が +1 ⟺ 各成分の im μ_i が局所 E に
  含まれる。

## 検証（computed・有限アンカー）

`scripts/verify_agrid.py`（stdlib のみ・決定的・約 9 秒）が
**5 checks ALL PASS**:

1. **grid_a_small**（(1,3),(1,5),(1,7),(1,9),(3,5),(3,7) の Γ 全列挙）:
   #full・|G|・類数 2・類サイズ |G|/N・軌道数 1+[N 平方]・im μ = E_N・
   Σφ/|im μ| = 類数・ratio 2。(1,9) は K3260 出版値（2 軌道 × 3360・
   |N_{A_9}(⟨c⟩)| = 54・#full 40320・im μ = U(9)）と完全一致。
2. **grid_a_structural**（正規化群ルート・任意 d・12 ケース）:
   (3,5),(3,7),(5,7),(5,9),(7,9),(3,25),(9,25),(1,9),(1,15),(1,21),
   (3,5,7),(1,3,25): |N_Γ(⟨c⟩)| = N·φ(N)・μ(x_a) = a（全要素:
   N ≤ 120、(9,25) は正規元+97每標本で直接検証）・ファイバー符号一定・
   sgn(x_a) = Lerch(a,N)・im μ_Γ = U(N)・im μ_G = E_N・
   N_Γ(⟨c⟩) ⊆ A ⟺ N 平方（(9,25): 27000 元が全て偶を実測）。
3. **hol_a_census**（奇 N 3..81 全 40 値の完全センサス）:
   full cycle 全偶・R(G') = R(Hol)・per-orbit で
   分裂予言（im μ_O ⊆ E_N）= 成分タイプ予言（translation 型 k 偶）
   = 実測分裂・im μ_{G'} = im μ_O ∩ E_N・
   ratio(G') = ratio(Hol)·(1+[非平方])・類数 = ratio・THM-COUNT 整合。
   N=27（{1,2,6}→{1,1,1,3,3}・18 類）・N=45（{1,2}→{1,2}）・
   N=63/75（混合成分）・N=81（4 軌道・ratio 27・平方で不変）。
4. **lerch_cross**: K3261 THM-LERCH の直接サイクル分解 vs 閉形式
   （触れた全 N・1,572 組）+ grid 符号公式（10 ペア・433,578 組）。
5. **regressions**: K3260 A_9・K3262 Hol(C_9)/(C_25)/(C_27) 軌道データ
   （出版値と完全一致）・Hol(C_27)∩A per-orbit（translation 軌道は
   分裂せず j=1,2 軌道は分裂）・COR-ALTN m=1（A_3/A_5/A_7 類数 2）。

決定性: 別 cwd 再実行で log byte-identical・JSON は meta.elapsed_sec
以外 byte-identical。

## エピステミック状態

- LEM-FIBER / THM-GRID-A / COR-GRID-A-D / THM-HOL-A / COR-LB-EQ は
  **全称証明**（紙・初等。引用構成要素 K3260 THM-COUNT/COR-POW・
  K3261 THM-LERCH/COR-E・K3262 COR-PK/COR-CRT・K3253 GRID-CYC は
  いずれも全称証明済み）。
- 機械検証は有限アンカー（Γ 全列挙は (3,7)（|Γ| = 30240）まで・
  正規化群ルートは (9,25)（27000 元）と d=3 (3,5,7) まで・
  Hol センサスは N ≤ 81）であり、定理の本体は紙の上にある。
- m = 1 回収により K3260 COR-ALTN・K3261 COR-ALTN-UNIV との完全整合を
  機械確認（A_9 は 2 ルートで同一データ）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費・check.py/build.py
  は repo checkout なし運用の慣例開示。
