---
id: K3294-wtdist
kind: theorem-package
status: proved
topics: product-code, weight-distribution, weight-enumerator, arithmetic-optimization, kernel-orbit, free-action, rep-invariance, all-parity, general-k, complete-classification
aliases: [WTDIST, THM-WTDIST all-parity general k>=2 complete weight distribution of Prod E_d_i is pure arithmetic: each alpha-tuple (alpha_i in A_i = {d_i - 2s: s even}) contributes weight wt = (N - Prod alpha)/2 with multiplicity Pi C(d_i, s_i), counts divided by 2^max(e-1,0) (kernel free action), total identity Sigma_alpha Pi C = 2^dim 2^max(e-1,0), proof identical to K3293 MIXCEN (kernel free action + rep-invariance of Prod alpha) applied to all shells not just the min shell, K3293 (min shell) and K3292 COR-HAD (all-4 three-value distribution {0:1, N/2: 2^dim-2, N:1}) are special cases, weight enumerator of any product code is a function of finite arithmetic over A_i, complement symmetry x -> x+1 (1 in code iff any even dim) reproduced arithmetically, wtdist 20 cases 46128 words full-distribution agreement incl (3,3,3) {0:1, 12:27, 14:27, 18:9} and (6,6,3) palindromic {0:1, 36:33, 48:315, 52:675, 56:675, 60:315, 72:33, 108:1}, totals identity up to 2^30]
relations:
  - type: depends_on
    target: K3293
    note: "THM-MIXCEN の証明構造 (カーネル自由作用 + Πα の rep 不変性) を全シェルに適用。K3293 は min シェルの特例。"
  - type: depends_on
    target: K3290
    note: "THM-GENMIN (文字和積分解・wt = (N−Πα)/2 の全 rep 成立) を基盤に使用。"
  - type: depends_on
    target: K3289
    note: "LEM-KDIM (カーネル = F_2^e 偶数和定数・軌道サイズ 2^{max(e−1,0)}) を引用。"
  - type: related
    target: K3292
    note: "COR-HAD の 3 値分布 {0: 1, N/2: 2^dim−2, N: 1} が THM-WTDIST の特例として再導出される (all4dist)。"
  - type: related
    target: K3291
    note: "全奇での分布の対称性・シェル構造の算術化。min シェルの閉形式 (THM-ODD-MSTAR) は分布の最小シェルの特例。"
artifacts:
  - research/experiments/wtdist-2145z-20261225/README.md
  - research/experiments/wtdist-2145z-20261225/scripts/verify_wtdist.py
  - research/experiments/wtdist-2145z-20261225/outputs/verify_wtdist.json
  - research/experiments/wtdist-2145z-20261225/outputs/verify_wtdist.log
open_questions: "重量分布の対称性の一般則 (x ↦ x+1 が符号内移動になる条件 = 偶数次元の存在は確認済みだが、分布の鏡映性の完全な特徴付けは未整理)。MacWilliams 対偶性・他の符号との積構造への拡張は未着手。混合パリティでのシェルごとの族構造 (A/B1/B2/B3 の全シェル版) は未着手。"
date: 2026-12-25
session: 2026-12-25 2145z fastlane
---

# WTDIST: 積符号の完全重量分布の算術化（K3294）

K3293 THM-MIXCEN の証明構造 (カーネルの自由作用 + Πα の
rep 不変性) は min シェルに限らず**全シェル**に適用できる。
これにより Π E_{d_i} の完全重量分布 (重量 enumerator) が
純粋な算術で決まることを示す。K3290〜K3293 の系列の
完結編: min 値 (K3291/K3292 閉形式)・min 語数 (K3293)・
全分布 (本項目) がすべて算術に帰着した。

## THM-WTDIST (全称証明)

**主張**: Π_{i=1..k} E_{d_i} の重量分布は次で完全に決まる:
- 各 α-タプル (α_i ∈ A_i = {d_i − 2s: s 偶数, 0 ≤ s ≤ d_i})
  に重量 wt = (N − Πα)/2・重複度 Π_i C(d_i, s_i)
  (s_i = (d_i−α_i)/2) を対応させる。
- 各重量のカウントを 2^{max(e−1,0)} で割る。
- 総計: Σ_α Π C(d_i, s_i) = 2^{dim}·2^{max(e−1,0)}。

**証明**: K3293 と同一。カーネルはベクトルタプルに自由作用
(軌道サイズ一律 2^{max(e−1,0)})・Πα = N − 2·wt は rep 不変
(文字和積分解)。よって「重量 wt の語の個数」=
「Πα = N − 2wt のベクトルタプル数 / 2^{max(e−1,0)}」で
全シェルに対して成り立つ。∎

**帰着**: K3293 (min シェル)・K3292 COR-HAD (全 4 の 3 値
分布) は特例。偶数次元があれば 1 = 1_{d_i} 載せ が符号内
なので x ↦ x+1 で wt ↦ N−wt の鏡映対称性が分布に現れる
(検証でも (6,6,3) の鏡映分布 {36:33, ..., 72:33} などで再現)。

## 機械検証 (wtdist-2145z-20261225)

verify_wtdist.py (stdlib のみ・決定的) 4 チェック:
- wtdist: 20 案例 46,128 語の全語列挙分布が算術公式と完全
  一致。例: (3,3,3) {0:1, 12:27, 14:27, 18:9}・
  (5,5,7) 16 シェル・(3,3,6,6) 10 シェル。
- totals: 総計恒等式を大次元まで確認
  ((5,6,7,8,9): Σ = 2^30・(6,8,10,3): 2^23)。
- all4dist: (4,4)/(4,4,4)/(4,4,4,4) の 3 値分布を公式から
  再導出 (K3292 COR-HAD の分布版回帰)。
- obsreg5: (3,3,3) の分布を両経路で確認。
ALL PASS・決定性 (別 cwd 再実行・log byte-identical・0.2s)。

## エピステミックな位置づけ

- THM-WTDIST は**全称証明**。検証器は独立検証 (46,128 語の
  全分布一致・総計恒等式 10 案例)。
- これで ΠE の重量理論 (min 値・min 語数・全分布) が
  完全に算術化された。残る open は分布の対称性の一般則・
  他符号との積構造への拡張。
