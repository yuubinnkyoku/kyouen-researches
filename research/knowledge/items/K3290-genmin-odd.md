---
id: K3290-genmin-odd
kind: theorem-package
status: proved
topics: product-code, minimum-weight, weight-formula, character-sum, arithmetic-optimization, all-odd-regime, census-formula, slice-recovery, general-k, complete-classification
aliases: [GENMIN-ODDCEN, THM-GENMIN min(ΠE_{d_i}) = (N−M*)/2 for all k and all dims N = Πd_i M* = max{Πα_i: α_i ∈ A_i, Πα_i < N} A_i = {d_i−2s: s even 0≤s≤d_i} = even d {d,d−4,...,−d} / odd d {d,d−4,...,2−d} proof by character-sum factorization wt(x) = #{c: Σu_i(c_i) odd} = (N−Πα_i)/2 valid for every rep nonzero ⟺ Πα < N every A-tuple achievable via C(d_i,s_i)>0 k=1 included reduces K3288 LEM-E3MIN and K3289 LEM-E4MIN min values to arithmetic, THM-ODDCEN all-odd regime kernel trivial (1_{d_i} odd weight outside E_{d_i}) word ↔ (u_i) bijection complete min-word census #min = Σ_{M*-tuples} Π_i C(d_i,s_i) s_i = (d_i−α_i)/2 slice-type = single axis s=2 tuple classification arithmetic mixed-beats-slice condition = M* achieved only by non-slice tuples (3,3,3)/(3,5,5) type tie condition = slice and mixed both achieve M* extras 30/35/70 derived, (3,3,3,3) min 36 with 54 mixed words derived (K3289 OBS-E4-ODD), xval 27 mixed-parity cases enumeration-vs-arithmetic agreement 2081280 words]
relations:
  - type: resolves-open
    target: K3288
    note: "open_questions「全奇混合 min 語の一般則 ((3,3,3)/(3,5,5) 型がスライス予測を下回る条件式) は K3235 レジームの観察のみで未整理」を THM-ODDCEN で解決。min 値・min 語数・スライス/混合分類がすべて A_i = {d_i−4t} 上の有限算術最適化に帰着し、観察 6 案例 (27/25/10+30/21+35/21+70/54 語) を算術のみで導出 (obsreg チェック)。"
  - type: depends_on
    target: K3289
    note: "LEM-KWP (一般 k 重量公式) の rep 依存形 wt = (N−Πα_i)/2 を文字和積分解で独立に再証明し全次元パリティで全称化。LEM-E4MIN の min 値部分は THM-GENMIN の算術特例 (xval で (3,3,3,6)/(3,3,6,6)/(3,5,6,8)/(3,5,6,10)/(3,3,7,6)/(5,5,6,8) 等が列挙と一致)。"
  - type: depends_on
    target: K3288
    note: "LEM-E3MIN の E1/E2/E3 min 値公式が THM-GENMIN で算術的に再導出されることを xval 15 案例 (k=3 混合パリティ) の全語列挙で機械整合。"
  - type: related
    target: K3235
    note: "全奇レジーム min 語の観察 ((3,3,3) 27 語等) の一般則。スライス予測を混合語が下回る条件は「M* を非スライス・タプルのみが達成」、tie は「スライス型と混合型が同時に M* を達成」にそれぞれ帰着。"
artifacts:
  - research/experiments/genmin-2145z-20261225/README.md
  - research/experiments/genmin-2145z-20261225/scripts/verify_genmin.py
  - research/experiments/genmin-2145z-20261225/outputs/verify_genmin.json
  - research/experiments/genmin-2145z-20261225/outputs/verify_genmin.log
open_questions: "M* を達成するタプルの閉形式構造 (どの因子を何段下げ・符号反転するかの一般則・混合語がスライスを下回る次元条件の陽な特徴付け) は有限最適化のまま未整理。偶数因子を含む一般次元での min 語センサス (カーネル軌道の重複計数・語 ↔ rep 全単射の喪失) は未着手。min 語の Aut 作用への接続 (K3235/K3288 の min-slice recovery が全奇でどう変わるか) は未着手。"
date: 2026-12-25
session: 2026-12-25 2145z fastlane
---

# GENMIN-ODDCEN: 積符号の最小重量の算術理論と全奇 min 語センサス（K3290）

Π_{i=1..k} E_{d_i} (E_d = 偶数重量符号) の最小重量が
**純粋な算術最適化**に帰着することを示し、全奇次元では
min 語の完全センサス (語数・タプル分類) まで算術で閉じる。
K3288 が open として残した「全奇混合 min 語の一般則」を解決し、
K3288/K3289 の min 関連観察をすべて導出する。

## THM-GENMIN (一般 k・一般次元・全称証明)

**主張**: min(Π_{i=1..k} E_{d_i}) = (N − M*)/2。ただし
N = Πd_i、M* = max{Πα_i: α_i ∈ A_i, Πα_i < N}、
A_i = {d_i − 2s: s 偶数, 0 ≤ s ≤ d_i}
    = (d_i 偶) {d_i, d_i−4, ..., −d_i}
    / (d_i 奇) {d_i, d_i−4, ..., 2−d_i}。

**証明** (2 ステップ):
1. x(c) = Σ_i u_i(c_i) mod 2 (u_i ∈ E_{d_i}) に対し
   wt(x) = #{c: Σ_i u_i(c_i) ≡ 1} = Σ_c (1 − (−1)^{Σu_i(c_i)})/2
   = (N − Π_i Σ_{c_i}(−1)^{u_i(c_i)})/2 = (N − Πα)/2。
   文字和が c 軸ごとに積分解する点が核。α_i = d_i − 2·wt(u_i)
   (偶重量性で偶数) であり、この式は **すべての rep** で成立
   (K3289 LEM-KWP の内在符号版の算術的源流)。
2. 語 x が非ゼロ ⟺ wt > 0 ⟺ Πα < N。ΠA_i の各タプルは
   C(d_i, s_i) > 0 で達成可能。よって非ゼロ語の重量の最小値は
   (N − max_{Πα<N} Πα)/2 に等しい。∎

k=1 でも成立 (min E_d = 2 = (d − (d−4))/2、d ≥ 3)。
K3288 LEM-E3MIN の E1/E2/E3 min 公式と K3289 LEM-E4MIN の
min 値はすべてこの算術特例であり、一般 k に拡張される。

## THM-ODDCEN (全奇次元・全称証明)

**主張**: d_i がすべて奇のとき、語 ↔ (u_i) は全単射
(1_{d_i} は奇重量で E_{d_i} 外のため定数 rep は 0 のみ。
Σ_i u_i(c_i) ≡ 0 を c_i 単独で動かせば各 u_i が定数 → 0)。
よって **min 語の完全センサス**:
#min = Σ_{M*-タプル (α_i)} Π_i C(d_i, s_i)、s_i = (d_i−α_i)/2。
タプル分類: s = (0,...,2,...,0) (1 軸のみ s=2) がスライス型
(ダブル族)、それ以外が混合型。スライス語数・混合語数も
タプルごとの算術で出る。

**帰結** (K3288 観察の導出・obsreg で機械確認):
- (3,3,3): M* = 3 は (3,−1,−1) 型のみ → min 12・27 語
  (スライス予測 18 を下回る)。
- (3,5,5): M* = 27 は (3,−3,−3) 型のみ → min 24・25 語。
- (3,3,5): M* = 9 を (3,3,1) [スライス] と (3,−1,−3)
  並べ替え [混合] が tie → 10 + 30 語。
- (3,5,7): M* = 45 を (3,5,3) [スライス] と (3,−3,−5)
  [混合] が tie → 21 + 35 語。
- (5,5,7): M* = 75 を (5,5,3) [スライス] と (5,−3,−5)/
  (−3,5,−5) [混合] が tie → 21 + 70 語。
- (3,3,3,3) (K3289 OBS-E4-ODD): M* = 9 は (3,3,−1,−1)
  並べ替え 6 タプル → min 36・54 語 (スライス予測 54 を下回る)。

混合語がスライスを下回る条件 ((3,3,3)/(3,5,5) 型) は
「M* を非スライス・タプルのみが達成する」こと、
extra が現れる条件は「スライス型と混合型が同時に M* を
達成する (tie)」ことにそれぞれ帰着する。これが
K3288 open の条件式の答えである。

## 機械検証 (genmin-2145z-20261225)

verify_genmin.py (stdlib のみ・決定的) 4 チェック:
- genmin: 24 案例 (k=2..5・偶奇混在) 204,920 語の全語列挙で
  min == (N−M*)/2。
- xval: 27 案例 (混合パリティ k=3/k=4・K3288/K3289 対象次元
  含む) 2,081,280 語の全語列挙と算術公式が独立経路で一致。
- oddcen: 24 案例 (全奇 k=2..5) 166,032 語で min 値・min 語数・
  タプル別センサス・スライス/混合分類が完全一致。
- obsreg: 上記 6 観察案例の算術再導出。
85 行すべて OK・MISMATCH 0。決定性: 別 cwd 再実行で
log byte-identical・JSON は meta.elapsed_sec 以外完全一致。

## エピステミックな位置づけ

- THM-GENMIN / THM-ODDCEN は**全称証明** (文字和積分解 +
  全単射)。検証器は独立検証 (有限案例での反例探索に 0 件)。
- M* 自体の閉形式 (どのタプルが達成するかの一般則) は
  有限最適化のまま open として分離。
- 偶数因子込みの一般次元では語 ↔ rep 全単射が失われる
  (カーネル 2^{e−1}) ため min 語センサスは直接適用できず
  open として分離 (min 値自体は THM-GENMIN で全次元成立)。
