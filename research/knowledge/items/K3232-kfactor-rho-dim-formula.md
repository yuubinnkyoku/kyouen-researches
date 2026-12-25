---
id: K3232
title: "k因子grid積のρ次元公式（任意互いに素パリティ・k≥2・proved）: dim G = Σ_r dim C_r − Σ_r ρ_r + max_r ρ_r・ρ_r = val_{x+1}((x^{n_r}+1)/g_r) = 2^{v_2(n_r)} − val_{x+1}(g_r)（co-generatorのx+1付値）。K3231がopenとして残した『k≥3混合パリティの因子レベルdim公式』を解決しCRT積フレームワークを完成（閉形式K3230 + dim公式K3232・任意k・任意パリティ）。k=2ではκ1κ2（K3231）に・全奇数ではK3229のe式 dim = Σdim−(k−1)+Σe−∏e に正確に帰着（census: 全奇数タプルでe式失敗0）。カーネルは dim K = Σρ_r − max_r ρ_r で、k≥3ではペア積でなく『和から最大を引く』形が正しい不変量。1160組合せ（k=2/3/4・混合15タプル・N≤210・零/全符号込み）ALL PASS・決定的"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, crt, generator-polynomial, dim-formula, kernel, valuation, repeated-root, even-length, k-factor
aliases: [rho dim formula, sum-minus-max kernel formula, co-generator x+1 valuation, k-factor any-parity dimension, CRT product framework completion]
relations:
  - type: resolves-open
    target: K3231
    note: "K3231がopenとして記録した『k≥3混合パリティの因子レベルdim公式』の解決。K3231のκ式はk=2特殊化（Σρ−maxρ = min(ρ1,ρ2) = κ1κ2）。K3231の予想『単純なκの積にはならない見込み・包含除去の別解析が必要』に対し、正解はペア積でも包含除去でもなく『和から最大を引く』形だった"
  - type: extends
    target: K3230
    note: "任意パリティ閉形式（Lemma A'）に因子レベルdim公式を組み合わせ、(因子数k)×(パリティ)×{grid,tensor}の全マスが閉形式+次元公式で完成。彼らの720組に対し1160組でLemma A'の独立再検証（k=2/3/4）"
  - type: extends
    target: K3229
    note: "全奇数k因子e式 Σdim−(k−1)+Σe−∏e はρ式の正確な奇数特殊化（ρ_r = 1−e_r・場合分けでΣρ−maxρ = (k−1)−Σe+∏e）。censusで全奇数タプルのe式失敗は0・失敗288はすべて混合パリティ"
  - type: related
    target: K3227
    note: "k=2奇数のe式はK3229経由でρ式の特殊化"
  - type: related
    target: K3223
    note: "gcd≠1境界（E_3×E_3非cyclic）は引き続き範囲外・open"
artifacts:
  - path: research/experiments/oddq-kfactor-rho-dim-0050z-20261225/scripts/kfactor_rho_dim_verify.py
    role: verifier
    note: "15タプル（k=2奇数(3,5)回帰・k=2混合7タプル・k=3奇数(3,5,7)回帰・k=3混合5タプル・k=4混合(3,2,5,7)）×全生成多項式組合せ1160組で (A)生成元割り切れ (B)rank=N−deg g_pred (D)ρ式=rank 1160/1160・e式872一致/288不一致（全奇数で不一致0）・κ式回帰248/248。ALL PASS・exit 0・0.6秒・決定的"
  - path: research/experiments/oddq-kfactor-rho-dim-0050z-20261225/outputs/kfactor_rho_dim_verify.json
    role: data
    note: "タプル別集計・e式不一致分布・失敗サンプル（ALL PASSでは空）"
  - path: research/experiments/oddq-kfactor-rho-dim-0050z-20261225/README.md
    role: proof
    note: "ρ式の完全証明（Step 1-7・付値解析: val_φ(x^n+1) = 2^{v_2(n)}[f_φ|n]・f=ord_φ(x)は高々1個のn_rを割る・x^N+1 = (x+1)^E·∏φ^E・deg w_r = dim C_r）・特殊化の証明・census仕様"
date: 2026-12-25
---

# k因子grid積のρ次元公式

## 主張 (proved・全称)

n_1, …, n_k は互いに素（パリティ任意）・k ≥ 2・N = ∏n_r・
C_r = cyclic_{n_r}(g_r)（g_r | x^{n_r}+1・モニック・重根因子可）。
G = {x(t) = ⊕_r a_r(t mod n_r)} を grid 積とする。

**定理（ρ次元公式）**

  dim G = Σ_r dim C_r − Σ_r ρ_r + max_r ρ_r,
  ρ_r := val_{x+1}((x^{n_r}+1)/g_r) = 2^{v_2(n_r)} − val_{x+1}(g_r)

（w_r = (x^{n_r}+1)/g_r は co-generator で deg w_r = dim C_r。
κ_r = [ρ_r ≥ 1] は K3231 の κ と一致。）

**系（カーネル）** 和写像 C_1×…×C_k → G のカーネルは
dim K = Σ_r ρ_r − max_r ρ_r。k ≥ 3 ではペア積でも包含除去でもなく
「和から最大を引く」形が正しい。

## 特殊化（すべてcensusで確認）

- **k=2（K3231）**: Σρ−maxρ = min(ρ_1,ρ_2)。odd-oddではρ_r∈{0,1}=κ_r
  で min = κ1κ2。even-oddでも min(ρ_even, ρ_odd) = κ1κ2（ρ_odd∈{0,1}）。
- **全奇数（K3229）**: ρ_r = 1−e_r で Σρ−maxρ = (k−1)−Σe+∏e
  （全e=1か否かの場合分けで max(1−e_r) = 1−∏e_r）。
  dim = Σdim−(k−1)+Σe−∏e に正確に一致。
- **k=2奇数（K3227）**: 上两者が一致する場合。

e式が偶因子で失敗する機構: e_r は val_{x+1}(g_r) = 1 と full重複度
2^{s_r} を区別できず ρ_r を見られない。ρ（co-generatorのx+1付値）が
 パリティ非依存の正しい不変量。

## 証明（完全版は kit README・Step 1-7）

K3230 Lemma A' により G = cyclic_N(g_G)・g_G = gcd(g_1h_1,…,g_kh_k,
x^N+1)・dim G = N − deg g_G。よって deg g_G の付値計算で十分。

1. φ ≠ x+1 不可約・f = ord_φ(x)（奇）: φ | x^n+1 ⟺ f | n・そのとき
   val_φ(x^n+1) = 2^{v_2(n)}（x^n+1 = (x^u−1)^{2^s}・u奇でx^u−1は
   squarefree）。特に val_φ(x^N+1) = E = 2^{v_2(N)}・
   x^N+1 = (x+1)^E·∏_{f|N} φ^E。
2. f > 1 奇と互いに素性より f | n_r は高々1個のr。
3. f | n_s（一意）なら val_φ(g_sh_s) = E − val_φ(w_s)・r≠s は E。
   f | n_r がどのrにも起きなければすべて E。
4. val_φ(g_G) = min_r = E − val_φ(w_s)（f|n_s）または E。
5. Σ_{φ≠x+1} degφ·val_φ(g_G) = E(N/E−1) − Σ_s(deg w_s − ρ_s)
   （{f|n_s}の類は非交差・x^N+1のφ≠x+1成分の次数和はN/E−1・
   w_sのφ≠x+1成分の次数付値和 = deg w_s − ρ_s）。
6. val_{x+1}(g_G) = min_r(a_r + E − 2^{s_r}) = E − max_r ρ_r。
7. deg g_G = N − Σ_s dim_s + Σρ − maxρ（deg w_s = dim C_s・E·(N/E) = N）
   ⟹ dim G = Σ dim_r − Σρ_r + max_r ρ_r。∎

## 検証 (computed・有限)

15タプル × 全生成多項式組合せ（重根約数・零符号・全符号込み）1160組:
- (A) 全grid生成元が g_pred で割り切れる: 1160/1160。
- (B) rank = N − deg g_pred: 1160/1160（K3230 Lemma A' の k∈{2,3,4}
  での独立再検証・彼らの720組と独立）。
- (D) ρ式 = rank: **1160/1160**（混合パリティ784組を含み因子レベル
  公式が存在しなかった全領域で成立）。
- (C) K3229 e式（逐語）: 872一致/288不一致・**全奇数タプルで不一致0**
  （e式の有効範囲 = 奇数 が再確認・不一致はすべて混合パリティ）。
- (E) k=2 κ式（K3231）回帰: 248/248。

決定的（再実行で JSON byte-identical・sha256 cba6ee73…）・0.6秒・
exit 0・外部依存なし・check.py/build.py 未実施（repo checkout なし・
慣例開示）。

## エピステミック状態

ρ式は全称証明（構成的・kit README Step 1-7）。1160組は有限サンポート
（N ≤ 210・k ≤ 4）。open: **gcd ≠ 1 境界**（K3223 E_3×E_3 非cyclic・
cyclic になる条件の分類）・**k ≥ 3 カーネルの符号構造**（dimは閉形式化
済みだがkernel自体の符号論的記述は未着手）。11×11 空盤は UNKNOWN 不変・
verdicts 不消費。K 番号は仮番号扱い (AGENTS.md)。

## CRT積フレームワークの完成

K3232により互いに素cyclic因子の積は (因子数 k) × (パリティ) ×
{grid, tensor} の全マスで閉形式+次元公式が確定:
grid: 生成元 gcd(g_1h_1,…,g_kh_k, x^N+1)（K3230）+ dim = Σdim−Σρ+maxρ
（K3232）。tensor: dim T = ∏dim_r（K3229 B / K3230 B'・パリティ非依存）。
残る境界は gcd ≠ 1（K3223）のみ。
