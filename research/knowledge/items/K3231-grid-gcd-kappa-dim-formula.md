---
id: K3231
title: "2因子grid積のκ次元公式（任意互いに素パリティ・proved）: dim G = dim1+dim2−κ1κ2・κ_i = [1_{n_i}∈C_i] = [g_i|(x^{n_i}+1)/(x+1)]。K3230が明示的に残した混合パリティの因子レベル次元ギャップを埋める。奇数ではκ_i=1−e_iでK3227のe式に厳密に帰着し、e式の失敗は472ケース（すべて偶因子+偶カーネル・old_only=0）に正確に一致＝κ式はe式の厳密な一般化。K3230の境界反例 grid(cyclic_3(x²+x+1), cyclic_4((x+1)²)) を dim 2 と正確に予測。閉形式自体はK3230 Lemma A'(k=2)の独立再証明+2048組独立機械検証（新規主張として再出版しない）。K3225重根生成元 E4xE3/E4xE5/E6xE5 を2因子閉形式で多項式完全一致再現（K3230 E_2コラプスの補完）・E3×R31 (N=93) grid gcd = 出版済み929クラス生成元 bit-exact"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, crt, generator-polynomial, dim-formula, repeated-root, even-length, kernel, valuation
aliases: [kappa dim formula, grid product dimension closed form, even kernel, e-formula correction, valuation analysis, x+1 valuation]
relations:
  - type: fills-gap
    target: K3230
    note: "K3230 Lemma A' は任意パリティの閉形式（k因子）を証明したが、因子レベルのdim公式は『偶因子を含む場合は gcd 閉形式から次元を計算する』と明示的に未解決のまま残した。本項がそのk=2の場合を埋める（κ式・付値解析による全称証明）。K3230の境界反例はκ式で正確に予測され、本項の2048組censusはK3230 Lemma A'(k=2)の彼らの720組と独立な機械検証にもなっている"
  - type: extends
    target: K3227
    note: "k=2奇数の閉形式+e-dim公式の任意パリティへの拡張。κ_i=1−e_iで奇数では厳密に一致（old_only=0）"
  - type: related
    target: K3229
    note: "k因子奇数dim公式 Σdim−(k−1)+Σe−∏e のk=2偶数側の正しい代替がκ式。e式の失敗分布（472/2048・old_only=0）を全列挙censusで確定。k≥3混合パリティのdim公式はopenのまま"
  - type: reproduces
    target: K3225
    note: "E4xE3→(x+1)Φ3³・E4xE5→(x+1)Φ5³・E6xE5→(x+1)Φ5Φ15² を2因子閉形式で多項式完全一致で再現。K3230のE_2コラプス（長さ2因子）の補完（これらは長さ4/6偶因子）"
  - type: related
    target: K3226
    note: "E3×R31 (N=93) のgrid gcd が出版済み929クラス生成元（reps {0,1,5,7,9,11,15,17,21,23,33}・deg 81）とbit-exact一致。閉形式機構と929クラス実データの整合を独立確認"
artifacts:
  - path: research/experiments/oddq-grid-gcd-parity-census-0050z-20261225/scripts/census_even_grid_gcd.py
    role: verifier
    note: "全互いに素対 n≤16・N≤90（偶数込み）×全重根約数対2048組で (A)全生成元がg_predで割り切れる (B)rank=N−deg g_pred・κ式/e式両検証・K3225 3例・E3×R31 bit-exact。ALL PASS・exit 0・0.4秒・決定的（再実行でJSON byte-identical）"
  - path: research/experiments/oddq-grid-gcd-parity-census-0050z-20261225/outputs/census_even_grid_gcd.json
    role: data
    note: "2048組の要約・e式失敗472のサンプル20件・K3225 specials・E3×R31生成元比較"
  - path: research/experiments/oddq-grid-gcd-parity-census-0050z-20261225/README.md
    role: proof
    note: "閉形式の独立証明（Step 1-3）・κ式証明（Step 4-5・カーネル≅イデアル交わり+付値解析 val_{x+1}(x^n+1)=2^{v_2(n)}）・census仕様"
date: 2026-12-25
---

# 2因子grid積のκ次元公式

## 主張 (proved・全称)

n_1, n_2 ≥ 2 は互いに素（パリティ任意）・N = n_1n_2・
C_i = cyclic_{n_i}(g_i)（g_i | x^{n_i}+1・モニック・重根因子可）・
h_i = (x^N+1)/(x^{n_i}+1)。G = {a⊕b} を CRT relabel した grid 積とする。

**定理1（κ次元公式・本項の主成果）**

  dim G = dim C_1 + dim C_2 − κ_1·κ_2,
  κ_i := [1_{n_i} ∈ C_i] = [g_i | (x^{n_i}+1)/(x+1)]

（1_{n} ∈ cyclic_n(g) ⟺ g | 1+x+…+x^{n−1} = (x^n+1)/(x+1) なので
2つのκ_i定義は同値）。

**定理2（奇数特殊化）** n_i が奇のとき val_{x+1}(x^{n_i}+1) = 1 により
κ_i = 1 − e_i（e_i = [(x+1)|g_i]）であり、定理1は K3227 の
dim1+dim2−1+e1+e2−e1e2 に厳密に一致する。κ式は e式の任意パリティへの
正しい一般化（census で old_only = 0・e式が成り立つ全ケースでκ式も成立）。

**定理3（閉形式・K3230 Lemma A' の k=2 に対する独立再証明）**
G = cyclic_N(g)・g = gcd(g1h1, g2h2, x^N+1)。これは K3230 (0110z) が
k 因子で証明済みの閉形式の k=2 場合であり、本項は独立の証明と
2048 組の独立機械検証を与える（新規主張ではない・K3230に功帰属）。

## 証明（完全版は kit README・Step 1-5）

- Step 1-3（閉形式）: rowlift 恒等式 R_a(x) = a(x)h_1(x) は
  (y+1)Σ_{k<n} y^k = y^n+1（char 2・任意 n）のみを使いパリティ非依存。
  {R_a} = (g_1h_1)・{S_b} = (g_2h_2)・F_2[x]/(x^N+1) は PID の商環なので
  主イデアル環（重根無関係）で G = (g_1h_1)+(g_2h_2) = (gcd)。
- Step 4（カーネル）: (a,b) ↦ a⊕b のカーネル ≅ (g_1h_1)∩(g_2h_2)
  （a ↦ a·h_1 は C_1 上単射）。dim K = N − deg lcm(d_1,d_2)。
- Step 5（付値解析）: φ ≠ x+1 不可約は f = ord_φ(x)（奇）が高々一方の
  n_i を割るので交わりの φ 付値は常に full。x+1 のみが寄与し
  val_{x+1}(x^n+1) = 2^{v_2(n)}。WLOG n_2 奇として場合分けで
  dim K = κ_1κ_2 が従う（両奇も同様）。∎

## K3230 境界反例の検証

K3230 (0110z) の反例 grid(cyclic_3(x²+x+1), cyclic_4((x+1)²)):
C_1 = {000,111}（dim 1・1_3 ∈ C_1 ⟹ κ_1 = 1）・
C_2 = {0000,0101,1010,1111}（dim 2・1_4 ∈ C_2 ⟹ κ_2 = 1）。
κ式: dim = 1+2−1 = 2。実測 2・K3229 e式は 3 で失敗。
本項 census の (3,4) タプルに含まれ、e式失敗472ケースの1つ。

## 検証 (computed・有限)

全互いに素対（n ≤ 16・N ≤ 90・偶数込み・順序なし）× 全重根約数対:
- (A)(B)（閉形式）: 2048/2048 PASS。even-involved 1776/1776・odd-odd 272/272。
  K3230 Lemma A'（k=2）の彼らの720組と独立な機械検証。
- κ式: 2048/2048。e式: 1576/2048（失敗472 = すべて偶因子+偶カーネル・
  old_only = 0 ⟹ κ式は e式の厳密な一般化）。
- K3225 再現: E4xE3 → (x+1)Φ3³ (deg 7)・E4xE5 → (x+1)Φ5³ (deg 13)・
  E6xE5 → (x+1)Φ5Φ15² (deg 21) が多項式完全一致。
- E3×R31 (N=93): grid gcd 予測 = 出版済み929クラス生成元（deg 81）と
  bit-exact。

決定的（再実行で JSON byte-identical・sha256 70d17d7b…）・0.4秒・exit 0・
外部依存なし・check.py/build.py 未実施（repo checkout なし・慣例開示）。

## エピステミック状態

定理1-3は全称証明（構成的・本文・kit README）。2048組検証は量化範囲への
網羅的有限サンポート（n≤16・N≤90 で全列挙）。K3225 3例・E3×R31 929一致は
有限計算による再現（全称主張ではない）。open: **k ≥ 3 混合パリティの
因子レベル dim 公式**（Step 5 の付値解析は k イデアル交わり (= lcm) に
拡張可能だが、k ≥ 3 の和写像のカーネルは多重線形構造で単純なκの積に
ならない見込み・包含除去の別解析が必要）。gcd ≠ 1 境界
（K3223 E_3×E_3 非cyclic）は範囲外。11×11 空盤は UNKNOWN 不変・
verdicts 不消費。K 番号は仮番号扱い (AGENTS.md)。
