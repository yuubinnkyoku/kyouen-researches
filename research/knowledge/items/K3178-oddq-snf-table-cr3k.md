---
id: K3178
title: "SNF(M'_q) 完全表と CR3-K 予想 (奇数 q ノルム模型・q=3..83 で計算、SNF 理論枠組みは全称 proved): M'_q = [E[0]; (E[i]−E[0])/2] (h×h 整数行列、det M' = ±det C・Lemma CR) の Smith 標準形を全 22 奇素数 q=3..83 で完全計算 (1850z に q=73, 79 を追加し q ≤ 83 全素数で完成)。q=59 は SNF = [1^26, 2, 2, 17900, 17900] (17900 = 2²·5²·179 = 4·4475、E_q 族で初の 4 整除不変因子) で、CR3 ギャップの正体は 2 進指数の多重集合 e2 = [1,1,2,2]。q=83 (1730z・K3203) は SNF(M'_83) = [1^40, 2150066, 2150066]・e2 = [1,1] で CR3-K の k=1 予測 (v2(det C)=2・gap=0) 的中 (4 番目の k=1 点)。枠組み (proved・初等): M' mod 2 の corank = 偶数不変因子の個数、ゆえ dim ker B = #{even d_i}、gap = v2(det C) − dim ker B = Σ(e_i−1)。新予想 CR3-K: dim ker2 B = 2k のとき e2 = [1,1,2,2,...,k,k]、すなわち v2(det C) = k(k+1)・gap = k(k−1) (k=0,1,2 の全データに適合。旧「gap∈{0,2}」予想は k≥3 で破綻するため置き換え) — **しかし q=89 (k=3・1730z fastlane・K3206) で CR3-K 自体が反例: v2(det C)=8 ≠ 12・gap=2 ≠ 6・e2=[1,1,1,1,2,2] ≠ [1,1,2,2,3,3]。SNF(M'_89)=SNF(C_89) nonunit [2,2,2,2,22877620,114388100] (a,5a 型)。旧「gap∈{0,2}」予想の方が k=3 で生存 (8−6=2)**"
kind: proposition
status: computed (表) + proved (SNF 理論枠組み) + falsified-at-k=3 (CR3-K・q=89 で反例・正しい一般式は未解決)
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
  - type: related
    target: K3198
    note: "q=71 行を追加 (dim ker B=0・全不変因子が奇数で e2=[]・gap=0)。SNF(M'_71) = [1^31,95,95,6935,6935] は 2 実装一致・(a,a,ab,ab) 型
  - type: related
    target: K3203
    note: "q=83 行を追加 (1730z・stack4 最小構成抽出)。SNF(M'_83) = [1^40, 2150066, 2150066] (corank-profile 法・corank mod 2/251/4283 = 2/2/2)・SNF(C_83) = [1^39, 2150066, 2150066]・e2 = [1,1]・gap = 0 で CR3-K の k=1 予測的中 (4 番目の k=1 点 q=11,17,41,83)。det C_83 = 2150066² は偶数なので 2150066 = 2·251·4283 は偶数不変因子・奇数部 1075033 = 251·4283"
  - type: related
    target: K3205
    note: "q=73/79 行を追加 (1850z)。SNF(M'_73) = SNF(C_73) = [1^35, 226663, 679989] (679989 = 3·226663・非ペアで比 3 は初例・e2 = []・gap = 0・det M' = +det C)、SNF(M'_79) = SNF(C_79) = [1^38, 16406623, 16406623] (16406623 = 257·63839・γ=δ・e2 = []・gap = 0)。両方 k=0 で CR3-K は 0=0"
  - type: related
    target: K3206
    note: "q=89 行を追加 (1730z fastlane・fast5 抽出・snf_local2 で計算)。SNF(M'_89) = SNF(C_89) nonunit [2,2,2,2,22877620,114388100] (22877620 = 2^2·5·71·16111・114388100 = 5·22877620・(a,5a) 型・det M' = −det C)・e2 = [1,1,1,1,2,2]・v2(det C) = 8・gap = 2・dim ker B = 6 (k=3)。**CR3-K の k=3 予測 (v2=12・gap=6・e2=[1,1,2,2,3,3]) は全て反例**。#偶数不変因子 = 6 = dim ker B (枠組み proved) と gap = Σ(e_i−1) = 2 は SNF 理論どおり。e2 実測系列: [1,1] (k=1) → [1,1,2,2] (k=2) → [1,1,1,1,2,2] (k=3)"
artifacts:
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/scripts/snf_table.py
    role: verifier
    note: "SNF(M'_q) 完全表計算 (M' 構成・SNF・e2・gap・素因数分解、q=3..61)"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/snf2_all.json
    role: data
    note: "全 17 素数の SNF 表 (nonunit_snf・e2_even_factors・gap・detC・factorization)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/snf_Mp_q71.json
    role: data
    note: "SNF(M'_71) = [1^31, 95, 95, 6935, 6935] (1550z・2実装一致・det M' = −658825²)
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/q67_post.json
    role: data
    note: "q=67 (1550z): SNF(C_67) = [1^31, 3262569, 3262569] (corank-profile 法で厳密決定・corank mod 3/271/4013 = 2/2/2)、det C = 3262569²、dim ker B = 0、CR3 True"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/analyze_q67_post.py
    role: verifier
    note: "corank-profile SNF 決定法の実装 (det 素因数指数 ≤2 のとき整除鎖で候補を列挙し corank で一意決定・snf_int 不要の厳密証明)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/q83_post.json
    role: data
    note: "q=83 (1730z): SNF(C_83) = [1^39, 2150066, 2150066]・SNF(M'_83) = [1^40, 2150066, 2150066] (corank-profile 法・corank mod 2/251/4283 = 2/2/2)・e2 = [1,1]・gap = 0・det M' = +det C"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/analyze_q83_post.py
    role: verifier
    note: "corank-profile 法の q=83 適用 (analyze_q67_post.py と同法・ker/原子構造・SZ4 相当データも出力)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/scripts/analyze_q_post.py
    role: verifier
    note: "q パラメータ化版 (1850z・analyze_q83_post.py から派生: q を argv に取る・ker_analysis の ncls ハードコード (q+1・q≡5 mod 6 のみ正当) を D[ncls] に修正・dim 0 の atoms_all 出力ガード追加)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/q73_post.json
    role: data
    note: "q=73: SNF(C_73) = SNF(M'_73) = [1^35, 226663, 679989] (corank-profile 法・corank mod 3 = 1, mod 226663 = 2)・det C = 3·226663²・e2 = []・dim ker B = 0"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/q79_post.json
    role: data
    note: "q=79: SNF(C_79) = SNF(M'_79) = [1^38, 16406623, 16406623] (corank-profile 法・corank mod 257 = 63839 = 2)・det C = −16406623²・e2 = []・dim ker B = 0"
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
2. **完全表 (computed、q=3..61 の全 17 奇素数 + q=67, 71, 83)**:
   snf2_all.json (q≤61)・q67_post.json (1550z)・snf_Mp_q71.json (1550z)・
   q83_post.json (1730z)。
   **q=67 (1550z): SNF(C_67) = [1^31, 3262569, 3262569]**
   (3262569 = 3·271·4013・γ=δ 型)。det C_67 = 3262569² は奇数なので
   e2 = []・gap = 0。**corank-profile 法で厳密決定** (det の素因数
   指数が各素数 ≤2 のとき整除鎖条件で非単元不変因子の候補は
   8 通りに絞られ、corank mod 3/271/4013 = 2/2/2 が一意に
   [(1,1,1),(1,1,1)] を選ぶ・SNF 理論による証明で snf_int の
   高コスト直接計算が不要・analyze_q67_post.py)。
   q=59: SNF(M'_59) = [1^26, 2, 2, 17900, 17900]、
   17900 = 2²·5²·179 = 4·4475。奇数部 4475 = 5²·179 は K3177 の
   γ=δ (奇数部レベル) と一致。
   **q=71 (1550z・K3198): SNF(M'_71) = [1^31, 95, 95, 6935, 6935]**
   (95 = 5·19、6935 = 5·19·73、2 実装一致)。det C_71 が奇数なので
   全不変因子が奇数 (e2 = []・gap = 0)。4 非単元不変因子の
   (a, a, ab, ab) 型は q=59 (a=2, b=2·4475) と同型 (q=71 は
   a=95, b=73) で、γ=δ ペアが 2 レベルで保存。
   **q=83 (1730z・K3203): SNF(M'_83) = [1^40, 2150066, 2150066]・
   SNF(C_83) = [1^39, 2150066, 2150066]** (2150066 = 2·251·4283・
   corank-profile 法で厳密決定・corank mod 2/251/4283 = 2/2/2)。
   det C_83 = 2150066² は完全平方・det M' = +det C。
   e2 = [1,1] (不変因子 2150066 が 2 整除・2 個)・gap = 0。
3. **CR3-K 予想 (falsified at k=3)**: dim ker2 B(E_q) = 2k と書くとき
   e2 = [1,1,2,2,...,k,k]、すなわち
   v2(det C_q) = k(k+1)・gap = k(k−1) と予想した。
   適合データ: k=0 (14 素数、v2=0・q=67, 71, 73, 79 を追加)、
   k=1 (q=11,17,41,**83**・v2=2・**q=83 は 1730z 抽出で的中
   (4 番目の k=1 点)**)、k=2 (q=59、v2=6)。
   **q=89 (k=3・1730z fastlane・K3206) で反例**:
   実測 v2(det C) = **8** ≠ k(k+1) = 12・gap = **2** ≠ k(k−1) = 6・
   e2 = **[1,1,1,1,2,2]** ≠ [1,1,2,2,3,3]。
   #偶数不変因子 = 6 = dim ker B と gap = Σ(e_i−1) = 2 は
   枠組み (proved) どおり (反例は e2 のパターン式のみ)。
   **旧予想「gap ∈ {0,2}」は k=3 で生存** (8−6 = 2) —
   1850z が「k≥3 で破綻するため置き換え」とした判断は
   誤りで、q=89 はむしろ旧予想を支持 (k=1: 0・k=2: 2・k=3: 2)。
   正しい一般式は未解決 (候補: v2 = 2k + 2·[k≥2]・
   e2 = [1^(2k−2), 2, 2]?)。e2 実測系列:
   [1,1] (k=1) → [1,1,2,2] (k=2) → [1,1,1,1,2,2] (k=3)。

## 意義

- K3162 の残課題「q=59 の SNF 直接計算と 2 進 SNF 部分の次元解析」を
  解消した。CR3 の反例は数値の不一致ではなく、SNF の 2 進構造の
  完全な記述に昇格した。
- E3K (K3163) と組み合わせると、影例外素数の ker/detC の 2 進構造に
  予言力がある: q=71 (3|h=36) は v2(det C)=0 が的中 (1550z・K3198)。
- 奇数部の観察 (未説明・記録): 大半の q で最後の 2 不変因子の奇数部は
  等しい (d,d) だが、q=29 [5,25]・q=41 [127,635]・q=53 [22049,154343]
  は比 5,5,7、q=13 は単一非単元 [3]、**q=73 [226663, 679989] は比 3
  (1850z・初例)**。det C が完全平方 (符号除き) になるのは
  q ∈ {3,5,7,11,17,19,23,31,37,43,47,59,67,71,79,**83**} で非平方は
  {13,29,41,53,61,73,**89**} (平方・非平方とも ≡1 mod 4 を含むため
  mod-4 法則ではない。q=89 は det C = 2^8·5^3·71^2·16111^2 で
  5^3 のため非平方・K3206)。

## 根拠

- 枠組み: 初等 SNF 理論 (本文 1 の 3 行証明)。
- 表: snf_table.py (M' を抽出データから構成し整数 SNF を計算)。
  q ≤ 43 では 0400z の snf_core.json (SNF(C_q)・2 実装一致) と
  全件一致で独立検証済み。

## 限界・今後

- ~~CR3-K は k ≤ 2 のみの適合で、k=3 テストは次の影例外素数まで未実施。~~
  **k=3 テストは q=89 で実施され反例** (1730z fastlane・fast5・K3206):
  v2(det C) = 8 ≠ 12・gap = 2 ≠ 6・e2 = [1,1,1,1,2,2]。
  q=71 は k=0 が的中 (1550z・E3K と同じ予測の二重検証完了)。
  q=73/79 は k=0 が的中 (1850z・K3205)。
  **q=83 は k=1 が的中 (1730z・stack4 最小構成・K3203・4 番目の
  k=1 点)**。SNF(M'_89) の計算には任意素数指数の局所 Smith 消去
  (snf_local2・K3206 キット) を開発した (corank-profile 法は指数 ≤ 2
  限定で e2=[1,1,2,2,3,3] の検証に不十分だった)。
  次の k=4 相当テストは q=107 (107 ≡ 11 mod 24・h=54・k∈{1,2,3,6})。
  26-bit pack は q=97 で不可のため pack 拡張が必要。
- 奇数部の (d,d) 対称性の一般則は未確定 (q=13,29,41,53 の例外構造)。
- SNF の奇数部と γ=δ 型 (K3162) の関係: γ,δ は奇数部が等しいとき
  一致するため、本表は γ=δ 予想の SNF レベルでの確定でもある。
