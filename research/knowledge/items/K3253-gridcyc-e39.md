---
id: K3253-gridcyc-e39
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, grid, automorphism-group, cycle-structure, gcd, line-graph, maximal-clique, classification, closed-form, exhaustive-enumeration
aliases: [GRID-CYC lemma full mn-cycle criterion, grid-form cycle decomposition lcm gcd, GRID-CLASS corollary cyclic iff gcd 1, full cycle count (m-1)!(n-1)!, E3xE9 min words 36 column pairs, E3xE9 pair graph L(K9), E3xE9 maximal cliques column stars, E3xE9 Aut is S3xS9, row permutation column-independence algebra, E3xE9 not cyclic, no 27-cycle, gcd>1 conjecture fourth data point]
relations:
  - type: resolves-open
    target: K3254
    note: "K3254 open「残りの gcd>1 積ケースの cyclic 判定」の E_3×E_9 を解決（非 cyclic・Aut = S_3×S_9 に完全同定）。さらに判定を機械化する一般補題 GRID-CYC を確立: grid 形点置換 (σ,τ) が full mn-cycle ⟺ σ が m-cycle・τ が n-cycle・gcd(m,n)=1（軌道長 lcm の初等的計算で全称証明）。系 GRID-CLASS: Aut = S_m×S_n（自然作用）なら cyclic ⟺ gcd(m,n)=1 で、K3222/K3225 の CRT 対角シフト（gcd=1 ⟹ cyclic）と双対的に積の cyclic 同値を完全特徴づけ。E_3×E_9 は最小語 36 個 = 列ペア語のみ（n=9 奇で行補ペア語不在・E_3×E_6 との決定的差異）から L(K_9)・サイズ 8 maximal clique（列 star）で列置換 τ を復元し、行置換の列非依存性を零語の像からの代数論法で証明して Aut = S_3×S_9。gcd(3,9)=3 で GRID-CLASS より非 cyclic（grid 形全 2177280 組の完全サイクル型解析でも full 27-cycle 0）。"
  - type: extends
    target: K3225
    note: "K3225 の gcd=1 ⟹ cyclic（CRT 対角シフト）の逆方向を GRID-CLASS として確定: Aut = S_m×S_n なら gcd>1 ⟹ 非 cyclic。これにより gcd=1 冪等なケースの cyclic 分類が閉じた。検証器は (2,3),(2,5),(3,4),(3,5),(4,5) の gcd=1 ケースで full N-cycle 個数 = (m−1)!(n−1)! を確認（CRT シフト型の数え上げ）。"
  - type: related
    target: K3254
    note: "E_3×E_6 の Aut = S_3×S_6（K3254 完全列挙）に GRID-CLASS を適用すると gcd(3,6)=3 ⟹ 非 cyclic が機械的に従い、K3254 の列挙結果（18-cycle 0）と整合（回帰アンカーとして検証器に含む）。E_4×E_4（Aut = AGL(4,2)）は GRID-CLASS の適用外で、Aut が S_m×S_n を超えるケースが残る反例候補（E_4×E_6・E_6×E_6 が次課題）。"
  - type: related
    target: K3223
    note: "E_3×E_3 の Aut = (S_3×S_3)⋊C_2（転置つき・位数 72）は GRID-CLASS の仮定（Aut = S_m×S_n）を満たさない適用外例。E_3×E_9 は 3≠9 で行列入れ替えが存在せず、最小語構造から Aut = S_3×S_9 が従う点が E_3×E_3 との違い。"
  - type: related
    target: K3222
    note: "GRID-CYC の ⟸ 方向（σ m-cycle・τ n-cycle・gcd=1 ⟹ full mn-cycle）は CRT 対角シフトの一般化そのもの。検証器は gcd=1 ケースの full-cycle 数え上げで K3222/K3225 機構と照合。"
  - type: related
    target: K3276
    note: "本項目の GRID-CLASS が K3276 THM-GCD-NONCYC のアセンブリの核（Aut = S_m×S_n のケースを閉じる）。残る反例候補（Aut が S_m×S_n を超えるケース）は K3255（正方）と K3273（min=4 leak 族）に完全特徴づけされ、いずれも非 cyclic。"
  - type: related
    target: K3277
    note: "GRID-CLASS の一般則（Aut = S_m×S_n ⟹ cyclic ⟺ gcd=1）は thread B の K3234 (T)（grid 記法・0245z 先行）と同一対象上で一致（K3277 照合）。GRID-CYC の軌道長公式は K3234 Lemma 7 の軌道数公式と同型。"
artifacts:
  - research/experiments/gridcyc-e39-0945z-20261225/README.md
  - research/experiments/gridcyc-e39-0945z-20261225/scripts/gridcyc_e39_verify.py
  - research/experiments/gridcyc-e39-0945z-20261225/outputs/gridcyc_e39_verify.json
  - research/experiments/gridcyc-e39-0945z-20261225/outputs/gridcyc_e39_verify.log
open_questions: "[2026-12-25 1825z 更新: E_4×E_6 は K3273 COR-NO4N で・E_6×E_6 は K3255 SQ-NOCYC で非 cyclic 確定。] [2026-12-25 1825z task 4 更新: Aut ≠ S_m×S_n のケースは正方（K3255）と 4 ∈ {m,n}（K3273 leak 族・(3,4)/(5,4) を含む）に完全特徴づけされ、全称予想は K3276 THM-GCD-NONCYC で全称証明済み。] [task 5 erratum 修正: 元記述「min(m,n) = 4」は (3,4)（min=3・|Aut| = 2304 ≠ 144 = |S_3×S_4|）に対して誤り。正しくは m = n ∨ 4 ∈ {m,n}（K3277 R3/R5 で機械確認）。] [同更新: 転置つき (S_m×S_m)⋊C_2 の full-cycle 特徴づけは K3255 TRANS-CYC で完了（full m²-cycle は m=2 のみ）。"
date: 2026-12-25
session: 2026-12-25 0945z fastlane（0930z セッションの続き・第2キット）
---

# GRID-CYC 補題と E_3×E_9 の非 cyclic 判定（K3254残openのE_3×E_9を解決）

## 主張（proved・全称）

1. **GRID-CYC（補題・全称）**: m×n グリッド上の grid 形点置換
   π(i,j) = (σ(i), τ(j))（σ ∈ S_m・τ ∈ S_n）が full mn-cycle を
   持つ ⟺ σ が m-cycle かつ τ が n-cycle かつ gcd(m,n) = 1。
   証明: π^k(i,j) = (σ^k(i), τ^k(j)) の軌道長は lcm(a_i, b_j)
   （a_i, b_j は σ, τ のサイクル長）で、サイクル総数は
   Σ_{i,j} gcd(a_i, b_j)。1 サイクル ⟺ σ・τ がそれぞれ
   single cycle で lcm(m,n) = mn ⟺ gcd = 1。∎
   full cycle の個数は gcd = 1 のとき (m−1)!·(n−1)!。
2. **GRID-CLASS（系・全称）**: Aut(E_m×E_n) = S_m×S_n（自然
   grid 作用）なら **E_m×E_n が cyclic 同値 ⟺ gcd(m,n) = 1**。
   ⟸ は CRT 対角シフト、⟹ は GRID-CYC の対偶。
3. **E39-AUT（全称・構造的証明）**: Aut(E_3×E_9) = S_3×S_9
   （位数 2177280）。最小語（dmin = 6）は列ペア語 36 個のみ
   （a = 0, b = e_j⊕e_{j'}・n = 9 が奇数のため行補ペア語
   b = 1_9 ∉ E_9 が存在しない）。最小語の交差グラフは L(K_9)
   （14 正則・252 辺）で、サイズ 8 の maximal clique 9 個が
   列 star に一致し交差構造が K_9 を復元（|star_j ∩ star_j'| = 1）。
   Aut はこの構造を保存して列置換 τ ∈ S_9 を誘導し、
   π(i,j) = (σ_j(i), τ(j)) に構造化される。零語の像が零語である
   ことから d_j = 0 が従い、a∘σ_j⁻¹ の j 非依存性と E_3 への
   成分置換作用の faithful 性から σ_j = σ（列非依存）。
   よって Aut = S_3×S_9（grid 形のみ）。
4. **E39-NOCYC（全称）**: gcd(3,9) = 3 > 1 で GRID-CLASS より
   **E_3×E_9 は非 cyclic**（27-cycle なし）。

## 検証（computed・決定的）

単一ファイル検証器（stdlibのみ・約10秒・byte-identical 再実行2回・
`meta.elapsed_sec` 以外）:

- **GRID-CYC**: 2 ≤ m,n ≤ 6 の全 25 ペア・全 (σ,τ) 組
  760384 個で「full cycle ⟺ criterion」と
  「full cycle 数 = (m−1)!(n−1)![gcd=1] / 0[gcd>1]」を完全照合。
- **E_3×E_9**: 最小語 36 = 列ペア語のみ ✓・L(K_9) 形状
  （交差 0/3・14 正則・252 辺）✓・サイズ 8 maximal clique
  9 個 = 列 star・交差構造 K_9 ✓・grid 形無作為 200 組の語保存
  200/200 ✓・grid 形全 2177280 組の完全サイクル型解析で
  full 27-cycle 0 ✓（GRID-CYC criterion との一致も 500 組
  サンプリングで照合）。
- **回帰**: E_3×E_6 grid 形 full 18-cycle 0（K3254 列挙結果と
  整合）✓・gcd=1 の (2,3),(2,5),(3,4),(3,5),(4,5) で
  full N-cycle 個数 = (m−1)!(n−1)! ✓（CRT シフト型）。

## 積の cyclic 分類の現状（更新後）

- **gcd = 1**: cyclic（GRID-CLASS の ⟸）。
- **gcd > 1**: cyclic は E_2×E_n のみ（Aut ≠ S_2×S_n・適用外）。
  非 cyclic: E_3×E_3（Aut = (S_3×S_3)⋊C_2）・E_4×E_4
  （Aut = AGL(4,2)）・E_3×E_6（Aut = S_3×S_6）・
  E_3×E_9（Aut = S_3×S_9・本項目）。
- **m,n ≥ 3 かつ gcd > 1 ⟹ 非 cyclic 予想**: 4 データ点で整合。
  Aut = S_m×S_n のケースは GRID-CLASS で機械化完了。
  残る反例候補は Aut が S_m×S_n を超えるケース
  （E_4×E_4 型・E_4×E_6・E_6×E_6 が次課題）。

## エピステミック状態

GRID-CYC・GRID-CLASS・E39-AUT・E39-NOCYC は全称証明
（E39-AUT の (a)(b)(c)(f) は数値確認・(d)(e) は紙上の構造的
証明）。grid 形全組サイクル型解析は exhaustive・決定的。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts 不消費。
