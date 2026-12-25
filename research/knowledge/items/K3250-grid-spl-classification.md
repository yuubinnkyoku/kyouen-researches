---
id: K3250-grid-spl-classification
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, grid, kernel, module-structure, splitting, extension-split, tau-invariant-complement, section, fiber, torsor, homogeneous-space, annihilator, invariant-factors, canonical-section, uniqueness-criterion, pairwise-coprime, tie-break, coordinate-symmetry, swap-invariant, census, closed-form, any-parity, k-factor
aliases: [H divides L always, K of L equals K, Hom(G,K) isomorphic to K, sections biject with the fiber of u, number of splittings equals 2^dimK, splittings form a torsor under K, unique splitting iff kernel zero, unique splitting iff pairwise coprime cofactors, canonical section is mu inverse, fiber equals section set, no swap-invariant section for symmetric k2, swap-invariant sections exist iff L divides L prime, tie-break always changes the section, argmax selector is never tie-break independent when ties exist]
relations:
  - type: resolves-open
    target: K3245
    note: "K3245 open「SPL分裂の標準性: argmax選択はtie-break依存の非標準的分裂。x同変分裂の選択独立な特徴づけ・全分裂の分類」を解決。(1) 全分裂の分類 → SPL-CLASS/FIBER: x同変セクション全体はファイバー μ⁻¹(u) と標準全単射（σ ↦ σ(u)）し、#splittings = |K| = 2^{dim K} = 2^{W−deg L}。鍵は補題HDIV（H | L が常に成立: u_φ = 第二最大値 ≤ 最大値 = v_φ(L)）で、これが K[L] = K・Hom_{F₂[x]}(G,K) ≅ K を導き、ファイバー上の well-defined 条件 L·m = 0 が自動化する（SPL-FIBER）。セクション全体は K の主等質空間（SPL-TORSOR）。(2) 標準性 → SPL-UNIQ: 一意 ⟺ K = 0 ⟺ cof_r 対ごとに互いに素 ⟺ H = 1。一意のとき正準セクションは μ⁻¹（μ が同型）。K ≠ 0 なら 2^{dim K} ≥ 2 個で選択不可避。(3) 非標準性の本質的確認 → SPL-FLIP（全称定理）: φ | L に argmax 同点があるとき最小/最大添字 tie-break は常に異なるセクションを与える（v_φ による φ-unit/非unit の対比で証明）。センサス 1487/1487。"
  - type: extends
    target: K3244
    note: "K3244 PAT（ann(K) = H = ∏φ^{u_φ}）の上に補題HDIV（H | L・u_φ ≤ max_r v_{φ,r} = v_φ(lcm cof) = v_φ(L)）を載せ、H の情報から分裂の分類までを従属させた。dim K = 0 ⟺ H = 1 の同値（uniq3・5800ケース）は PAT の直接の系。"
  - type: extends
    target: K3239
    note: "K3239 の不変因子分類 K^φ ≅ ⊕_i F₂[x]/(φ^{c_i}) を使った dim K の3ルート照合（直接核・W−degL・Σ degφ·Σc_i・5800ケース）と、K3245 mg=0 センサス（1511）と dim K=0 センサス（1511）の完全一致による交叉検証（mg = 0 ⟺ H = 1 ⟺ K = 0）。"
  - type: related
    target: K3238
    note: "k=2 では dim K = deg gcd(cof_1, cof_2)（k2dim・3816ケース）なので #splittings = 2^{deg gcd(cof_1,cof_2)}。K3238 の k=2 特異点解析の分裂側の完結。"
  - type: related
    target: K3245
    note: "K3245 SPL の argmax selector（gcd(w,XN1)=u・ann(m)=(L)・任意 tie-break で有効）は回帰検証で拡大確認（sel_gcd/sel_ann を K3245 が行列検証していなかった ext 2072ケース含む 5800ケース全て）。正規化は Bézout（c·w ≡ u mod XN1・pegcd）による: w/u は XN1 と素とは限らない（φ ∤ L でのキャンセルが v_φ(w) > M_φ を起こしうる・実例 (3,3,5) g=(3,3,1) で w = 38u・38 = x·Φ₁₅因子）。SPL-SYM2 は K3245 センサスの『対称ケースの挙動』に判定式 L | lcm(cof_r: r≥3) を与えた。"
artifacts:
  - research/experiments/grid-spl-classification-0945z-20261225/README.md
  - research/experiments/grid-spl-classification-0945z-20261225/scripts/grid_spl_classification_verify.py
  - research/experiments/grid-spl-classification-0945z-20261225/outputs/grid_spl_classification_verify.json
  - research/experiments/grid-spl-classification-0945z-20261225/outputs/grid_spl_classification_verify.log
open_questions: "swap 不変セクションの個数 2^{dim(K ∩ Fix)} の (n_r, g_r) からの直接閉形式（dim(K ∩ Fix) の組合せ的読み取り・線形代数での計算法は確立済み）。SPL-TORSOR の K ≅ Hom(G,K) 同型の『自然性』の精密化（どの構成が関手的か）。μ⁻¹(u) のファイバー構造の g 側（g_r の消費 u[φ][r]）からの直接特徴づけ（K3248（grid-gside-witness-consume）の GSIDE との接続: witness の消費が分裂の選択にどう効くか）。q点版・固定幅・r人対戦・d次元版への SPL-CLASS/UNIQ の移植（本項は1次元格子積コードの加群構造）。"
date: 2026-12-25
session: 2026-12-25 0945z fastlane
---

# x同変分裂の全分類・標準性判定・tie-break 全称分離（K3245残openの解決）

## 主張 (proved・全称・任意k≥2・任意g_r | x^{n_r}+1・任意パリティ)

K3238/K3239/K3244/K3245設定（N = ∏n_r・cof_r = (x^{n_r}+1)/g_r・
M = ⊕_r F₂[x]/(cof_r)・μ: M → F₂[x]/(x^N+1)・(a_r) ↦ Σ_r a_r·gh_r・
K = ker μ・L = lcm(cof_r)・u = (x^N+1)/L・G = im μ = ideal(u) ≅ F₂[x]/(L)・
H = ann(K) = ∏φ^{u_φ}（u_φ = v_φ(cof) 第二最大値）・W = Σ deg cof_r）で:

1. **HDIV（補題）**: **H | L が常に成立**（u_φ ≤ max_r v_{φ,r} = v_φ(L)）。
   系: K[L] = K（L は K を殺す）・**Hom_{F₂[x]}(G, K) ≅ K**（φ ↦ φ(u)）。

2. **SPL-CLASS / SPL-FIBER（全分裂の分類）**: x同変セクション σ: G → M の全体は
   **ファイバー μ⁻¹(u) そのもの**と σ ↦ σ(u) で標準全単射する
   （逆は m ↦ (p·u ↦ p·m)・well-defined 条件 L·m = 0 は HDIV により
   ファイバー上自動）。全ての m ∈ ファイバーは ann(m) = (L)（(L) ⊆ ann は
   HDIV・逆は a·m = 0 ⟹ L | a・a·u = 0）で、F₂[x]·m は τ 不変補空間
   （M = K ⊕ F₂[x]m）を与える。
   **#splittings = |K| = 2^{dim K} = 2^{W − deg L}**。
   セクション全体は **K ≅ Hom(G,K) の主等質空間（torsor）**（SPL-TORSOR）。

3. **SPL-UNIQ（標準性の完全判定）**: 分裂が一位 ⟺ K = 0 ⟺ dim K = 0 ⟺
   **cof_r が対ごとに互いに素** ⟺ H = 1。このとき μ: M ≅ G は加群同型で
   **正準（選択独立）セクションは μ⁻¹**。K ≠ 0 なら 2^{dim K} ≥ 2 個の分裂が
   存在し選択は不可避。K3245 の「標準的分裂が常に存在するとは限らない」示唆が
   確定: 存在条件は K = 0 のみ。

4. **SPL-SYM / SPL-SYM2（対称性との両立可能性）**: n_1 = n_2・g_1 = g_2
   （座標swapがケース自己同型）のとき、swap 不変セクションは
   **L | lcm(cof_r : r ≥ 3) のときのみ存在**。k = 2 では L' = 1 なので
   L ≠ 1 なら**存在しない**（no-go: swap と可換な分裂構成は不可能。
   証明: m = (a,a) ⟹ μ(m) = a(gh_1+gh_2) = 0 ≠ u）。
   一般 k の証明: swap 不変 m の μ 像は ideal(gh_r: r≥3) = ideal(XN1/L') に
   属し、XN1/L ∈ ideal(XN1/L') ⟺ L | L'（LL' | L' − cL の整除論）。

5. **SPL-FLIP（tie-break 全称分離・新定理）**: ある φ | L で argmax が同点のとき、
   最小添字 tie-break と最大添字 tie-break の argmax selector は（ファイバーへ
   正規化後も）**常に異なるセクション**を与える。証明: 正規化係数 c は
   v_φ(c) = 0（c·w ≡ u mod XN1 と v_φ(w) = v_φ(u) < M_φ から）、
   r₁ = min T に注目すると v_φ(m_A[r₁]) = 0（e_φ(r₁) が φ-unit で主導）に対し
   v_φ(m_B[r₁]) ≥ v_{φ,r₁} ≥ 1（φ の冪等元が r₂ に流れ、残る e_ψ は全て
   φ^{v_{φ,r₁}} 倍）で、剰余保存により矛盾しない。argmax 構成は同点がある限り
   tie-break に本質的に依存する。

## 検証

単一ファイル検証器（stdlibのみ・約3秒・決定的）で core 3728 + ext 2072 = 5800
ケース ALL PASS。core は K3243〜K3248 と同一ケース空間。
- 回帰アンカー: L=1 が core 221（K3245「221」完全一致）・dim K=0 が core 1511
  （K3245 mg分布「0: 1511」完全一致・mg=0 ⟺ K=0 の交叉検証）。
- ファイバー全列挙（core dim K≤14・ext dim K≤10・5796ケース）で
  L·m = 0・μ(m) = u・ann(m) = (L)（dim K≤8 は全要素 5729ケース）・
  M = K ⊕ F₂[x]m（rank 照合）。
- HDIV は多項式ルート（pmod(L,H) = 0・5800）と加群ルート（核基底で L·b = 0・5800）
  の二重検証。SPL-SYM2 は多項式ルート（L | L'）と線形代数ルート（Hom 計算）が
  305 対称ケース全てで一致、うち列挙可能 302 ケースで個数も一致。
- SPL-FLIP は同点 1487 ケース全てで flip がセクションを変える（定理の実装確認）。
- worked examples 8件（手計算期待値つき・WE4 (2,3) g=(3,9) は一意分裂で正準 μ⁻¹・
  WE6 (4,4,4,4) は #splittings 4096・swap 不変 256・WE8 (3,3,5) は swap 不変 0）。
- K3245 argmax selector の gcd/ann 回帰を ext 2072ケースに拡大
  （K3245 は core のみ行列検証だった）。

## not claimed

有限センサス（dim K ヒストグラム・同点 1487・対称 305/206 等）は有限データの
観察としてのみ提示。swap 不変セクション個数の閉形式は残 open。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout
なし・慣例開示）。q点版・固定幅への移植はスコープ外。
