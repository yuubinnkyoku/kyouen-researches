---
id: K3245
title: "核のτ軌道構造ORB: 軌道長 = ord(x mod ann(c))（補題L1: x^jはM上可逆なのでx^i c = x^j c ⟺ ann(c) | x^{i−j}+1）・ann-exactセンサスのper-φ閉形式 N(A) = ∏_φ N_φ(a_φ)（N_φ(0)=1・N_φ(a) = 2^{degφ·Σmin(a−1,c_i)}·(2^{degφ·#{c_i≥a}}−1)・T_φ(a) = 2^{degφ·Σmin(a,c_i)}の階差として導出）+ 最小生成元定理GEN: min #gens_{F₂[x]}(K) = max_φ max(0, #{r: v_{φ,r}>0}−1)（CRT冪等元×ghのφ-unit部による明示構成 k_{φ,r}: 成分r = e_φ(r)・成分r* = e_φ(r*)·t・t = u_r·φ^{v*−v}·u_{r*}^{-1} mod φ^{v*}・μ(k)=0はφ-adic主導項キャンセル+他primary valuation ≥ M_ψ・ann(k_{φ,r}) = (φ^{v_r})・独立性はproj_r単元三角・Nakayama dim K^φ/φK^φ = degφ·n_φで下界）+ τ不変補空間定理SPL: 短完全列 0→K→M→G→0 は常にx同変に分裂（argmax selector m: 各φでr*(φ)=argmax v_{φ,r}・a_{r*} = XOR e_φ(r)・ann(m) = (L)・gcd(μ(m), x^N+1) = u・σ: x^i w ↦ x^i m はwell-defined・M = K ⊕ F₂[x]m・μ|_P同型）。K3239残open 3件（τ軌道構造・最小生成元・τ不変補空間の存在条件）をすべて解決。系: Σ_{A|H} N(A) = 2^dimK・N(A) ≡ 0 mod ord(x mod A)・#orbits = Σ_A N(A)/ord(x mod A)・Burnside照合・annは軌道上一定・τ = id ⟺ H | x+1。3728+2072+3649ケース ALL PASS・dim K≤8の2151ケースで全要素ann直接列挙が閉形式と完全一致・決定的・proved"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, kernel, module-structure, invariant-factors, annihilator, orbit-structure, orbit-length, census, closed-form, generators, minimal-generators, nakayama, crt-idempotent, splitting, tau-invariant-complement, direct-sum, extension-split, burnside, tau-action, order, any-parity, k-factor
aliases: [orbit length equals order of x mod annihilator, ann-exact census per-phi factorization, N_phi formula, orbit census closed form, minimal number of generators of grid kernel, explicit generator construction, nakayama minimality, tau-invariant complement always exists, splitting of the kernel extension, argmax selector, M equals K direct sum F2[x]m, ann of m equals L, gcd of mu m and x^N+1 equals u, sum of N(A) equals 2^dimK, divisibility of N(A) by orbit length, tau equals id iff H divides x+1, annihilator constant on orbits]
relations:
  - type: resolves-open
    target: K3239
    note: "K3239の残open 3件をすべて解決（同itemのopen_questionsに『τ軌道構造・生成元・τ不変補空間』として残っていたもの）。(1) 軌道構造 → ORB: 補題L1から軌道長 = ord(x mod ann(c))。annは軌道上一定（x^i が ann(c) を保つ可逆乗法）。census は primary 分解 c ↦ (c_φ)・ann(c) = ∏_φ ann(c_φ) で N(A) = ∏_φ N_φ(v_φ(A))。各因子は F₂[x]/(φ^{c_i}) で ann(y) = (φ^{c_i−v(y)})・v(0)=∞ から T_φ(a) := #{ann-exp ≤ a} = 2^{degφ·Σ_i min(a,c_i)}、階差が N_φ。A | H の約数のみ現れる（(H) ⊆ ann(c)）。(2) 最小生成元 → GEN: n_φ = max(0, #{r: v_{φ,r}>0}−1)（K3239不変因子の個数）で min #gens = max_φ n_φ。明示構成は μ(k_{φ,r}) = 0 の φ-adic キャンセル（e_r·gh_r ≡ φ^{M−v}u_r と a_{r*}·gh_{r*} ≡ t·φ^{M−v*}u_{r*} = φ^{M−v}u_r が打ち消し合う）で K の元を直接作り、proj_r による独立性と Nakayama 次元で最小性。φ 横断バッチ（g_j = XOR_φ k_{φ,j}）で mg 個の大域生成元。(3) τ不変補空間の存在条件 → SPL: 答えは『常に存在』（条件なし）。argmax selector で ann(m) = (L)・gcd(w, XN1) = u を示せば σ は well-defined で M = K ⊕ P。非標準的（argmax tie-break 依存）な分裂である点は明示"
  - type: extends
    target: K3244
    note: "K3244 PAT（ann(K) = H = ∏φ^{u_φ}）・POI（ord(τ|_K) = ord(x mod H)）の上に、要素ごとの ann（A | H）ごとの軌道センサスを完全決定し、K3244の『位数の全体像』を要素単位に分解した精密化。SPL は μ: M → G = ideal(u) ≅ F₂[x]/(L)（K3244記法）の拡大を扱う。core 3728 ケースは K3243/K3244 と同一ケース空間・同一ケース数で完全一致（独立な整合アンカー）"
  - type: extends
    target: K3238
    note: "K3238のk=2特異点解析の上に一般kでの明示構成を載せた。k=2では各φで v の正値は高々2座標なので n_φ ≤ 1・mg ≤ 1（回帰 k2_reg 3728ケース全PASS）"
  - type: related
    target: K3237
    note: "τ = id ⟺ H | x+1（ord(x mod H) = 1）の境界を tauid_reg 3728ケースで照合。ord(τ|_K) 観測最大16（Burnside cap 40以内）で全 d≥1 ケースを Burnside で独立照合"
artifacts:
  - research/experiments/grid-kernel-orbit-generators-complement-0755z-20261225/README.md
  - research/experiments/grid-kernel-orbit-generators-complement-0755z-20261225/scripts/grid_kernel_orbit_generators_complement_verify.py
  - research/experiments/grid-kernel-orbit-generators-complement-0755z-20261225/outputs/grid_kernel_orbit_generators_complement_verify.json
  - research/experiments/grid-kernel-orbit-generators-complement-0755z-20261225/outputs/grid_kernel_orbit_generators_complement_verify.log
evidence: "検証キット ALL PASS: core 3728（K3243/K3244同一ケース空間）+ ext 2072 + full 3649・fail 0・exit 0・決定的（byte-identical再実行2回+キット内1回・elapsed_sec除く）。全要素ann列挙: dim K ≤ 8の2151ケースで2^dimK個全要素のannをCRT冪等元射影で直接計算し N(A)・軌道長・軌道数が閉形式と完全一致（8 < dim K ≤ 14の64ケースは軌道長センサス完全列挙）。チェック件数: dim 3728・spectrum 2567・sumN 3728・divis 7739・burnside 2217・enum_full 2151・enum_len 64・gen_phi 2567・gen_span 3728・nakayama 2567・cyc_reg 2217・k2_reg 3728・spl_w/P/annw/direct/equiv/iso 各3507・spl_trivial 221・tauid_reg 3728・poly_sumN 5721・poly_divis 80210。worked examples 6件の明示的期待値一致: E3×E3 g=(3,3) {1:1,3:1}・4×4 g=1 {1:2,2:1,4:3}・3×6 g=(7,21) {1:2}・6×6×6 g=(7,27,21) {1:2,2:1,3:2,6:1}・3×5 {1:2}・2×4 g=1（L=x⁴+1・u=x⁴+1）"
open_questions: "SPL分裂の標準性: argmax選択はtie-break依存の非標準的分裂。x同変分裂の選択独立な特徴づけ・全分裂の分類。GENのg側特徴づけ: mg ≥ 2を強制する(n_r, g_r)の組合せ的判定（mg分布 0:1511, 1:1672, 2:445, 3:86, 4:12, 5:2 は有限データ）・K3244 TIGHT witnessのg側判定式との対応。N(A) ≡ 0 mod ord(x mod A) の整除性の組合せ論的説明（軌道等長分割以上の構造があるか）。C4逆写像（K3244 open）との接続: 不変因子からペアワイズgcdを復元できれば GEN/SPL の対象を組合せ的に読める。q点版・固定幅・r人対戦・d次元版へのORB/GEN/SPLの移植（本項は1次元格子積コードの加群構造）"
date: 2026-12-25
session: 2026-12-25 0755z fastlane
---

# 核のτ軌道構造・最小生成元・τ不変補空間（K3239残open 3件の解決）

## 主張 (proved・全称・任意k≥2・任意g_r | x^{n_r}+1・任意パリティ)

K3238/K3239/K3244設定（N = ∏n_r・cof_r = (x^{n_r}+1)/g_r・M = ⊕_r F₂[x]/(cof_r)・
μ: M → F₂[x]/(x^N+1)・K = ker μ・L = lcm(cof_r)・u = (x^N+1)/L・
G = im μ = ideal(u) ≅ F₂[x]/(L)・H = ann(K)・τ = x作用・
K^φ ≅ ⊕_i F₂[x]/(φ^{c_i})（K3239・{c_i}はv_{φ,r}からargmax 1個除去））で:

1. **ORB（軌道構造・K3239 open「τ軌道構造」の解決）**:
   c ∈ K・A = ann(c) のモニック生成元（A | H）に対し
   **|orbit_τ(c)| = ord(x mod A) = min{t ≥ 1: A | x^t+1}**。
   証明: x^j は M 上可逆（gcd(x, cof_r) = 1）で K を保つので
   x^i c = x^j c ⟺ (x^{i−j}+1)c = 0 ⟺ A | x^{i−j}+1（補題L1）。
   ann は軌道上一定。ann-exact センサスは
   **N(A) = ∏_φ N_φ(v_φ(A))**、N_φ(0) = 1、
   a ≥ 1: **N_φ(a) = 2^{degφ·Σ_i min(a−1,c_i)}·(2^{degφ·#{i: c_i≥a}} − 1)**。
   導出: R_i = F₂[x]/(φ^{c_i}) で ann(y) = (φ^{c_i−v(y)})（v(0)=∞・ann(0)=(1)）なので
   T_φ(a) := #{ann-exp ≤ a} = ∏_i 2^{degφ·min(a,c_i)}、N_φ = T_φ(a) − T_φ(a−1)。
   系: Σ_{A|H} N(A) = 2^dimK・N(A) ≡ 0 mod ord(x mod A)・
   #orbits = Σ_A N(A)/ord(x mod A)（Burnside で独立照合）・
   τ = id ⟺ H | x+1・ord(τ|_K) = ord(x mod H)（K3244 POI と一致）。
2. **GEN（最小生成元・K3239 open「生成元」の解決）**:
   **min #gens_{F₂[x]}(K) = max_φ n_φ**、n_φ = max(0, #{r: v_{φ,r}>0} − 1)。
   明示構成: r* = argmax_r v_{φ,r}（同点は最小添字）に対し各 r ≠ r*（v_r ≥ 1）で
   k_{φ,r} = (e_φ(r) at r, e_φ(r*)·t at r*)、
   t = u_r·φ^{v*−v_r}·u_{r*}^{-1} mod φ^{v*}、u_r = (gh_r/φ^{M_φ−v_r}) mod φ^{v_r}。
   μ(k) = 0（φ-adic 主導項キャンセル + 他 primary で valuation ≥ M_ψ）、
   ann(k_{φ,r}) = (φ^{v_r})、proj_r による単元三角で独立、
   |⊕F₂[x]k_{φ,r}| = 2^{degφ·Σc_i} = |K^φ| で K^φ を生成。
   φ 横断バッチ g_j = XOR_φ k_{φ,j}（j = 0..mg−1）で大域生成元。
   最小性: K^φ/φK^φ は F₂[x]/(φ) 上 n_φ 次元（Nakayama）なので
   任意の生成系は各 φ について n_φ 本必要。
3. **SPL（τ不変補空間・K3239 open「τ不変補空間の存在条件」の解決）**:
   短完全列 0 → K → M → G → 0 は**常に x 同変に分裂する**（存在条件なし）。
   構成: 各 φ | L で r*(φ) = argmax_r v_{φ,r}・a_{r*(φ)} = XOR e_φ(r*(φ))、
   m = (a_r)_r・w = μ(m) とすると
   gcd(w, x^N+1) = u（r* 項が φ-adic 主導桁を独占: v_φ(w) = M_φ − v_φ(L)、
   同点項は冪等元をもらえず v_φ ≥ M_φ）・ann(m) = (L)（L·a_r ≡ 0 で
   dim F₂[x]m = deg L）より σ: x^i w ↦ x^i m は well-defined な
   F₂[x]準同型で μσ = id、P = im σ は τ 不変、M = K ⊕ P、μ|_P: P ≅ G。
   帰結: M ≅ K ⊕ F₂[x]/(L)（τ の M 全体の構造は K 側と G 側に完全分離）。
   分裂は argmax tie-break 依存の**非標準的**選択。

## census anatomy（有限データ・core 3728）

mg 分布: 0: 1511, 1: 1672, 2: 445, 3: 86, 4: 12, 5: 2（k=2 は常に ≤ 1）。
ord(τ|_K) 分布: 1: 2690（τ=id・H | x+1）・2: 299・3: 341・4: 118・5: 73・
6: 59・7: 46・8: 27・9: 27・10: 10・11: 14・12: 4・13: 4・14: 1・15: 10・16: 5
（観測最大 16 ≤ Burnside cap 40・全 d ≥ 1 の 2217 ケースを Burnside 照合）。
SPL: deg L ≥ 1 が 3507・L = 1（K = M）が 221。軌道長 1（固定点）7225 軌道。

## 検証 (computed・有限ケース照合 + 上記の全称証明)

core 3728（K3243/K3244と同一ケース空間・同一ケース数で完全一致）+
EXT 2072（追加タプル・polyルート）+ FULL 3649（g_r = 1・polyルート）で
ALL PASS・決定的（byte-identical再実行）・stdlibのみ・約4〜90秒・exit 0。
最強チェックは dim K ≤ 8 の 2151 ケースでの全要素 ann 直接列挙
（2^dimK 個の ann を CRT 射影で計算し N(A)・軌道長・軌道数が閉形式と完全一致）。
GEN は明示生成元の μ=0・rank=span・Nakayama 次元を全ケースで直接照合、
SPL は gcd・ann・τ安定性・K∩P=0・同変性・単射を 3507 ケースで照合。
worked examples 6件は手計算可能な明示的期待値と一致
（E3×E3: K ≅ F₂[x]/(x²+x+1)・センサス {1:1, 3:1} など）。

## エピステミック状態

- 分類（K^φ の不変因子）は K3239の定理。本項の新規は ORB・GEN・SPL
  （K3239のopen 3件の解決）と系一式。
- 証明は紙レベルで全称（§主張・キットREADMEに全文）。コードは
  特殊ケースの機械照合であり、有限census（§anatomy）は有限データ。
- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。
- q点版・固定幅盤・r人対戦・d次元版には未到達（open_questionsに記録）。
