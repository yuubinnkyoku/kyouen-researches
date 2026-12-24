---
id: K3178
title: "SNF(M'_q) 完全表と CR3-K 予想 (奇数 q ノルム模型・q=3..61 で計算、SNF 理論枠組みは全称 proved): M'_q = [E[0]; (E[i]−E[0])/2] (h×h 整数行列、det M' = ±det C・Lemma CR) の Smith 標準形を全 17 奇素数 q=3..61 で完全計算。q=59 は SNF = [1^26, 2, 2, 17900, 17900] (17900 = 2²·5²·179 = 4·4475、E_q 族で初の 4 整除不変因子) で、CR3 ギャップの正体は 2 進指数の多重集合 e2 = [1,1,2,2]。枠組み (proved・初等): M' mod 2 の corank = 偶数不変因子の個数、ゆえ dim ker B = #{even d_i}、gap = v2(det C) − dim ker B = Σ(e_i−1)。新予想 CR3-K: dim ker2 B = 2k のとき e2 = [1,1,2,2,...,k,k]、すなわち v2(det C) = k(k+1)・gap = k(k−1) (k=0,1,2 の全データに適合。旧「gap∈{0,2}」予想は k≥3 で破綻するため置き換え)"
kind: proposition
status: computed (表) + proved (SNF 理論枠組み) + conjectured (CR3-K)
topics: oddq, cprime, z-kill, linear-algebra, determinant, smith-normal-form
aliases: [SNF table, CR3-K, invariant factor 2-adic structure]
relations:
  - type: derived_from
    target: K3162
    note: "Lemma CR (det M' = ±det C・ker2 一致) の上に SNF(M'_q) を直接計算。CR3 ギャップ (q=59 で 4≠6) を不変因子レベルで位置特定し、K3162 の残課題「q=59 の SNF 直接計算・2進SNF部分の次元解析」を解消"
  - type: related
    target: K3163
    note: "E3K 予想 (dim ker B = 2k・ker ≅ (E_3)^k) と CR3-K は相互に整合: #偶数不変因子 = 2k = dim ker B (枠組み proved)、v2(det C) = k(k+1)"
  - type: related
    target: K3164
    note: "q=61 行を追加 (3∤h=31・dim ker B=0・v2(det C)=0 で CR3-K の k=0 予測を確認)"
  - type: related
    target: K3177
    note: "q=59 の det C = 35800²・γ=δ=4475 (奇数部) を SNF 全体 [1^26,2,2,17900,17900] として確定"
artifacts:
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/scripts/snf_table.py
    role: verifier
    note: "SNF(M'_q) 完全表計算 (M' 構成・SNF・e2・gap・素因数分解、q=3..61)"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/snf2_all.json
    role: data
    note: "全 17 素数の SNF 表 (nonunit_snf・e2_even_factors・gap・detC・factorization)"
date: 2026-12-24
---

# SNF(M'_q) 完全表と CR3-K 予想

## 主張

1. **SNF 理論枠組み (proved、全称・初等)**: 任意の整数行列 M に対して
   M = UDV (U,V ユニモジュラー、D = diag(d_i)) とすると
   M mod 2 = (U mod 2)(D mod 2)(V mod 2) で U mod 2, V mod 2 ∈ GL_h(F_2)。
   ゆえに **corank(M mod 2) = #{i : d_i 偶数}**、
   **v2(det M) − corank(M mod 2) = Σ_{d_i 偶数} (e_i − 1)** (e_i = v2(d_i))。
   M = M'_q に適用すると (ker2 B(E_q) = ker2 M'_q、Lemma CR):
   **dim ker B = 偶数不変因子の個数**、**CR3 ギャップ = Σ(e_i−1)**。
   q=59 の「4 ≠ 6」は e2 = [1,1,2,2] (4 整除の不変因子 2 個) として
   完全に説明される。
2. **完全表 (computed、q=3..61 の全 17 奇素数)**: snf2_all.json。
   q=59: SNF(M'_59) = [1^26, 2, 2, 17900, 17900]、
   17900 = 2²·5²·179 = 4·4475。奇数部 4475 = 5²·179 は K3177 の
   γ=δ (奇数部レベル) と一致。
3. **CR3-K 予想 (conjectured)**: dim ker2 B(E_q) = 2k と書くとき
   **e2 = [1,1,2,2,...,k,k]**、すなわち
   **v2(det C_q) = k(k+1)**、**gap = k(k−1)**。
   適合データ: k=0 (12 素数、v2=0)、k=1 (q=11,17,41、v2=2)、
   k=2 (q=59、v2=6)。#偶数不変因子 = 2k = dim ker B は枠組み (proved)
   と整合。旧予想「gap ∈ {0,2}」は k=3 で gap=6 を予測し破綻する
   ため、CR3-K が置き換え。

## 意義

- K3162 の残課題「q=59 の SNF 直接計算と 2 進 SNF 部分の次元解析」を
  解消した。CR3 の反例は数値の不一致ではなく、SNF の 2 進構造の
  完全な記述に昇格した。
- E3K (K3163) と組み合わせると、影例外素数の ker/detC の 2 進構造に
  予言力がある: q=71 (3|h=36・E3K 予想 k=0) は v2(det C)=0 を予測。
- 奇数部の観察 (未説明・記録): 大半の q で最後の 2 不変因子の奇数部は
  等しい (d,d) だが、q=29 [5,25]・q=41 [127,635]・q=53 [22049,154343]
  は比 5,5,7、q=13 は単一非単元 [3]。det C が完全平方になるのは
  q ∈ {3,5,7,11,17,19,23,31,37,43,47,59} で非平方は {13,29,41,53}
  (全て ≡1 mod 4 だが 5,17 も ≡1 mod 4 で平方のため mod-4 法則ではない)。

## 根拠

- 枠組み: 初等 SNF 理論 (本文 1 の 3 行証明)。
- 表: snf_table.py (M' を抽出データから構成し整数 SNF を計算)。
  q ≤ 43 では 0400z の snf_core.json (SNF(C_q)・2 実装一致) と
  全件一致で独立検証済み。

## 限界・今後

- CR3-K は k ≤ 2 のみの適合で、k=3 テストは次の影例外素数まで未実施。
  q=71 は k=0 予測 (E3K と同じ予測・二重検証になる)。
- 奇数部の (d,d) 対称性の一般則は未確定 (q=13,29,41,53 の例外構造)。
- SNF の奇数部と γ=δ 型 (K3162) の関係: γ,δ は奇数部が等しいとき
  一致するため、本表は γ=δ 予想の SNF レベルでの確定でもある。
