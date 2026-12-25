---
id: K3237
title: "k因子grid積カーネルの完全記述（互いに素・任意パリティ・k≥2・proved）: K = {偶パリティのall-ones選択}（ε ∈ F_2^k, Σε_r=0, supp(ε) ⊆ {r : 1_{n_r} ∈ C_r}）。カーネルの元はすべて同時シフト不変（τ = id on K）で各座標は 0 か all-ones。dim K = max(0, #κ−1) = Σρ_r − max ρ_r（K3232 の次元公式の独立再導出と恒等式化）。構造: K = ⊕_{r≠s*} K_{r,s*}（星分解・s* ∈ argmax ρ）・各ペアカーネル K_{r,s} ≅ F_2[x]/((x+1)^{min(ρ_r,ρ_s)})（τ-加群・単一ジョルダン塊）で、互いに素性が min ≤ 1 に潰すため反復符号に崩壊。ρ_r の新しい解釈: ρ_r = dim(C_r の (x+1)-primary 部分符号 K_r = cyclic(u_r(x+1)^{e_r}))。K3232 がopenとして残した「k≥3カーネルの符号構造」を解決し、「和から最大を引く」次元公式の機構（(x+1)-成分のイデアル鎖 (x+1)^{E−ρ_r}）を説明。2156組合せALL PASS・決定的"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, kernel, explicit-description, all-ones-word, simultaneous-shift, valuation, x-plus-one-primary, star-decomposition, pair-kernel, jordan-block, repetition-code, dimension-formula, k-factor, any-parity
aliases: [grid kernel explicit description, even-parity all-ones selection theorem, kernel star decomposition, pair kernel Jordan structure, tau-identity collapse, rho as primary-subcode dimension, sum-minus-max mechanism]
relations:
  - type: resolves-open
    target: K3232
    note: "K3232がopenとして記録した『k≥3カーネルの符号構造（dimは閉形式化済みだがkernel自体の符号論的記述は未着手）』を完全解決。カーネルは偶パリティall-ones選択に完全決定され、dim K = Σρ−maxρ は Lemma 3+5（νの像がイデアル鎖の和 (x+1)^{E−maxρ}・星分解）で独立に再導出される。『和から最大を引く』形の機構は (x+1)-成分の像イデアル (x+1)^{E−ρ_r} が鎖をなすこと"
  - type: extends
    target: K3231
    note: "k=2で dim K = #κ−1 = κ1κ2（#κ≤1のとき両辺0）がK3231のκ式の再導出。κ_r = [1_{n_r} ∈ C_r] の解釈『all-ones語を含むか』がカーネルの完全な不変量になることを一般kで確定"
  - type: extends
    target: K3230
    note: "grid積=和写像μの像というK3230の定式化の上で、成分ごとの像の完全決定（Lemma 1: (x+1)成分はイデアル(x+1)^{E−ρ_r}・f_φ∤n_r成分は0・f_φ|n_r成分はイデアル(φ^{j_r})）を追加"
  - type: related
    target: K3229
    note: "全奇数では κ_r = 1−e_r なので dim K = max(0, k−Σe_r−1) がK3229のe式 dim G = Σdim−(k−1)+Σe−∏e と整合（census E2回帰）"
  - type: related
    target: K3223
    note: "gcd≠1境界（E_3×E_3非cyclic）は本項の仮定外。非互いに素では f_φ|n_r が複数rに起こりφ≠x+1成分でもカップリングが発生するため、Lemma 1(iii)（他因子の像が0）が崩れる。カーネル構造のgcd≠1拡張はopen"
artifacts:
  - path: research/experiments/oddq-grid-kernel-structure-0320z-20261225/scripts/grid_kernel_structure_verify.py
    role: verifier
    note: "19タプル×全生成多項式組合せ2156組（k=2/3/4・偶因子2,4,6,8,16×奇因子3,5,7,9・N≤420・零/全符号込み）でR1/R2/R3（次元式・κ計数・恒等式）S1-S8（all-ones座標・明示スパン・τ=id・K_r局所化・ペア次元・星分解・制約集合・像イデアル）E1/E2（K3231/K3229回帰）ALL PASS・stdlibのみ・決定的・1.5秒・exit 0"
  - path: research/experiments/oddq-grid-kernel-structure-0320z-20261225/outputs/grid_kernel_structure_verify.json
    role: data
    note: "タプル別集計（combos・kappa_hist・nonzero_K・deep_even=996組のρ≥2ケース）・決定的（再実行でbyte-identical）"
  - path: research/experiments/oddq-grid-kernel-structure-0320z-20261225/README.md
    role: proof
    note: "主定理+Lemma 1-6の完全証明（成分ごとの像・座標局所化・x+1結合・ペアカーネルのJordan構造・星分解・互いに素性による崩壊）・Assembly・仮定の使用箇所・open境界の記録"
  - path: research/experiments/oddq-grid-kernel-structure-0320z-20261225/outputs/grid_kernel_structure_verify.log
    role: data
    note: "クリーン実行のstdout（RESULT: ALL PASS 2156/2156・exit 0）"
  - path: research/experiments/oddq-grid-kernel-structure-0320z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/oddq-grid-kernel-structure-0320z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README Lemma 1-6 + Assembly（初等・K3230の和写像定式化のみ利用）。機械検証: 2156/2156 ALL PASS・決定的。回帰: K3232次元式・K3231 κ式・K3229 e式。非自明部分の実証: ρ_r≥2の偶因子を含む996組でも K_r は {0,1} より大きいのにカーネルは all-ones 選択に崩壊"
open_questions: "gcd≠1でのカーネル構造（f_φ|n_r が複数rに起こる場合のφ≠x+1カップリング・E_3×E_3が最初の対象・星分解のmin(ρ_r,ρ_s)≥2ケースが現れるか）、テンソル積側は単射でカーネル自明（grid側のみが非自明）、μの像イデアル鎖の非互いに素一般化"
date: 2026-12-25
---

# k因子grid積カーネルの完全記述

## 主張 (proved・全称)

n_1,…,n_k ≥ 2 は互いに素（パリティ任意）・k ≥ 2・N = ∏n_r・
C_r = cyclic_{n_r}(g_r)（g_r | x^{n_r}+1）。grid積の和写像
μ: C_1×…×C_k → F_2[x]/(x^N+1), (a_r) ↦ Σ_r a_r h_r
（h_r = (x^N+1)/(x^{n_r}+1)）のカーネル K について:

**K = { (ε_r·1_{n_r})_r : ε ∈ F_2^k, Σ_r ε_r = 0, ε_r = 0（κ_r = 0 の r）}**

κ_r = [1_{n_r} ∈ C_r] = [ρ_r ≥ 1]（1_n = (x^n+1)/(x+1) は all-ones 語）。

## 帰結

- **dim K = max(0, #κ − 1) = Σ_r ρ_r − max_r ρ_r**（K3232 の次元公式の
  独立再導出 + 互いに素性下での恒等式）。
- K ≠ 0 ⟺ all-ones 語を含む因子が2つ以上。
- **τ = id on K**（同時シフトで全カーネル元が不変・各座標は 0 か all-ones）。
- K = span{(1_r, 1_s) : κ_r = κ_s = 1}。μ(1_{n_r} at r) = (x^N+1)/(x+1) が
  全 r 共通なので、grid積が同一視するのは all-ones 語どうしのみ。
- k=2: dim K = κ1κ2（K3231 再導出）。全奇数: dim K = max(0, k−Σe_r−1)
  （K3229 e式と整合）。

## 構造（崩壊の前段階）

- **座標局所化**: K ⊆ ∏_r K_r, K_r = cyclic_{n_r}(u_r·(x+1)^{e_r}) =
  C_r ∩ (x+1-primary 部分符号), dim K_r = ρ_r
  （u_r = (x^{n_r}+1)/(x+1)^{2^{v2(n_r)}}, e_r = val_{x+1}(g_r)）。
  **ρ_r = 「C_r の (x+1)-primary 部分符号の次元」** という解釈。
- **x+1結合**: K = ker ν, ν: ∏K_r → F_2[x]/((x+1)^E)（E = 2^{v2(N)}）,
  im ν = (x+1)^{E−maxρ}。K_r → (x+1)^{E−ρ_r} は加群同型。
- **ペアカーネル**: K_{r,s} = K ∩ (C_r×C_s) は dim = min(ρ_r,ρ_s) で
  τ-加群として F_2[x]/((x+1)^{min(ρ_r,ρ_s)})（単一ジョルダン塊）。
- **星分解**: K = ⊕_{r≠s*} K_{r,s*}（s* ∈ argmax ρ）。
- **崩壊**: 互いに素性 → 高々1つの偶 n_r → 高々1つの ρ_r ≥ 2 →
  min(ρ_r,ρ_s) ≤ 1 → 各 K_{r,s*} は反復符号（τ = id）→ K 全体が all-ones 偶パリティ選択に崩壊。

## 証明の骨格（完全版は kit README）

1. 成分ごとの像の完全決定（Lemma 1）: (x+1)成分はイデアル (x+1)^{E−ρ_r}、
   f_φ ∤ n_r 成分は 0（互いに素性で f_φ | n_r は高々1つの r）、
   f_φ | n_r 成分はイデアル (φ^{val_φ(g_r)+E−2^{v2(n_r)}})。
2. φ ≠ x+1 成分では単一因子しか寄与しない → カーネル条件が座標ごとに
   u_r | a_r と局所化（Lemma 2）。
3. 残るカップリングは (x+1)成分のみで、像イデアルが鎖 (x+1)^{E−ρ_r} をなす
   ことが「和から最大を引く」次元公式の機構（Lemma 3）。
4. ペアカーネルの Jordan 構造と星分解（Lemma 4-5）。
5. 互いに素性による min ≤ 1 の崩壊と Fix(τ) ∩ cyclic_n = {0, 1_n} による
   all-ones 特定（Lemma 6）。

## 検証 (computed・有限)

19タプル（k=2/3/4・偶因子 2,4,6,8,16・奇因子 3,5,7,9・N ≤ 420）×
全生成多項式組合せ（零符号・全符号込み）2156組で R1-R3/S1-S8/E1-E2
ALL PASS（決定的・再実行で JSON byte-identical・1.5秒・exit 0）。
ρ_r ≥ 2 の偶因子を含む 996 組では K_r は {0,1} より大きいにもかかわらず
カーネルは all-ones 選択に崩壊する（主定理の非自明部分の実証）。

## エピステミック状態

主定理・Lemma 1-6 は全称証明（kit README・初等）。2156 組は有限サポート。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。K 番号は仮番号扱い（AGENTS.md 規約）。
