---
id: K1878
title: branch 値 cap−k プロファイル計数の境界簡約（K1874 の系・K1877 の branch 側対応）— T=2b+2m−3−k の feasible プロファイル数 M(b,m,k) は b ≥ 2k のとき m ≤ ⌊(2b+3−k)/2⌋ では M = Bp(k,m) := #{(n3,s) ∈ ℤ²≥0: n3+s ≤ k, 3n3+s ≤ 2m−3}（b に非依存）・m ≥ ⌈(3k+3)/2⌉ では M = Ap(k,m−b) := #{(n3,s) ∈ ℤ²≥0: n3+s ≤ k, 3n3+2s ≥ 2(m−b)−3+k}（k と m−b のみに依存）・一般域上では両者 = 三角数 (k+1)(k+2)/2・パラメトライゼーション独立検証 2754 セル・簡約検査 1667・域 224 セル全 PASS
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, budget-theorem, row-profile, sum2, necessary-conditions, lattice-point-count, boundary-behavior, branch-value]
aliases: [branch cap minus k boundary reduction, branch profile count collapse, Bp Ap lattice counts]
relations:
- type: depends_on
  target: K1874
  note: cap−k プロファイル完全パラメトライゼーション（本項目はその branch 側 part A の系）。K1874 は一般域達成条件 ⌈(3k+3)/2⌉ ≤ m ≤ ⌊(2b+3−k)/2⌋（非空 ⟺ b ≥ 2k）のみを与え、域外の明示式は本項目が供給する
- type: depends_on
  target: K1877
  note: 線形側 T=3b+m−2−k の境界簡約系。本項目はその branch 側対応で、両者で cap−k プロファイル計数の境界ふるまいは両領域とも完全に決定される
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_capk_profile_count.py
  role: code
  note: 独立機械検証器 Section G（branch 側）。branch_brute による (i)-(iv) 直接列挙 vs K1874 三角形パラメトライゼーションの集合一致 2754 セル・簡約 Bp/Ap 照合 1667 検査・域 224 セル・域一致性 k=0..30（Section A-F は K1877 参照）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_capk_profile_count.json
  role: verifier
  note: 検証結果（sections A..G・overall PASS・G_branch_boundary_reduction: param_cells=2754・reduction_checks=1667・domain_checks=224・mismatches=0）
- path: research/log/2026-12-08-dimcirc-round31-capk-boundary-reduction.md
  role: log
  note: 発見経緯（section 7: K1877 出版後の同一セッション続行で branch 側を解析・n1/n2 制約の片側自明化の発見）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における branch 値
  T=2b+2m−3−k（m < b+2 領域の予算値）の cap−k プロファイル空間
  （K1874 part A）の境界ふるまいの全称系。一般域の下側半平面では
  計数が b に依存せず、上側半平面では k と m−b のみに依存する。
  m < b+2 の小セル（full-branch cap・0 プロファイル領域）の探索設計
  に使用できる。
---

## 命題（branch 側境界簡約・K1874 part A の系）

K1874 part A の branch 値 T = 2b+2m−3−k（k ≥ 0）における feasible
プロファイル数を M(b,m,k) とする。候補は三角形格子点
{(n3,s) ∈ ℤ²≥0: n3+s ≤ k} で、プロファイルは
(n3, 2m−3−s−3n3, 2b−2m+3−k+3n3+2s, k−n3−s)、feasible ⟺ n1 ≥ 0 かつ
n2 ≥ 0 [K1874]。b ≥ 2k（一般域非空）のとき:

1. **下側簡約（b 非依存）**: m ≤ ⌊(2b+3−k)/2⌋ なら
   **M(b,m,k) = Bp(k, m)**・
   **Bp(k,m) := #{(n3,s) ∈ ℤ²≥0: n3+s ≤ k, 3n3+s ≤ 2m−3}**。
   計数は (k,m) のみで決まり **b に依存しない**。
2. **上側簡約（m−b 依存）**: m ≥ ⌈(3k+3)/2⌉ なら
   **M(b,m,k) = Ap(k, m−b)**・
   **Ap(k,d) := #{(n3,s) ∈ ℤ²≥0: n3+s ≤ k, 3n3+2s ≥ 2d−3+k}**。
   計数は (k, m−b) のみで決まる。
3. **域上**: 一般域 ⌈(3k+3)/2⌉ ≤ m ≤ ⌊(2b+3−k)/2⌋ では両者が成り
   立ち **Bp = Ap = (k+1)(k+2)/2**（三角数・K1874 part A の計数）。
4. **二重拘束域**: b < 2k（一般域が空）では
   m < ⌈(3k+3)/2⌉ かつ m > ⌊(2b+3−k)/2⌋ となるセルで両制約が同時に
   効き簡約外（線形側 K1877 の二重拘束域と同様）。

注意（線形側 K1877 との非対称性）: 線形側の簡約関数 A(k,f)・B(k,e) が
域境界からの「距離」f・e で書けたのに対し、branch 側では Bp は m その
もの・Ap は m−b で書かれる。これは branch 予算値 2b+2m−3−k が b と m
の両方を対称に含むことの反映で、簡約の強さは同程度（パラメータ 2 個）。

## 証明

K1874 part A のパラメトライゼーションで n1 = 2b−2m+3−k+3n3+2s・
n2 = 2m−3−s−3n3。

**1**: n1 ≥ 2b−2m+3−k（3n3+2s ≥ 0）なので、m ≤ (2b+3−k)/2 のとき
n1 制約は全候補で自明。⌊(2b+3−k)/2⌋ ≤ (2b+3−k)/2 により m ≤ 上端
でも自明。残る n2 制約 3n3+s ≤ 2m−3 は (k,m) のみを含む。∎

**2**: 三角形上で 3n3+s ≤ 3(n3+s) ≤ 3k（s ≥ 0 を使用）なので、
m ≥ (3k+3)/2 のとき 3k ≤ 2m−3 により n2 制約は自動的に成立。
⌈(3k+3)/2⌉ ≥ (3k+3)/2 により m ≥ 下端でも成立。残る n1 制約
3n3+2s ≥ 2m−2b−3+k = 2(m−b)−3+k は (k, m−b) のみを含む。∎

**3**: 域上では 1 と 2 が両方適用でき、n1・n2 とも制約なしの三角形
全体 = (k+1)(k+2)/2 [K1874]。Bp(k,m) = 三角形（2m−3 ≥ 3k で n2 制約
が三角形から自動）・Ap(k,m−b) = 三角形（2(m−b)−3+k ≤ 0 で n1 制約が
自明）とも同じ値。∎

**4**: 両簡約の前提（m ≤ 上端・m ≥ 下端）がともに不成立の場合。∎

## 独立機械検証 (verify_capk_profile_count.py Section G・PASS)

- **(a) パラメトライゼーション独立検証**: branch_brute（(i)–(iv) の
  (n3,n2) 直接列挙 + 導出 (n1,n0)）vs K1874 三角形パラメトライゼーション
  （(n3,s) → プロファイル）が b=1..12 × k=0..8 × m=1..3b+6 の
  **2754 セルでプロファイル集合レベルで完全一致**（K1874 の
  verify_capk_profile_thm.py とは独立の実装）。
- **(b) 簡約**: m ≤ 上端の全セルで M = Bp(k,m)・m ≥ 下端の全セルで
  M = Ap(k,m−b) と独立実装の格子点計数が一致（**1667 検査・0 不一致**）。
  特に下側では b を変えても同じ (k,m) は同値であることが全グリッドで
  機械確認される。
- **(c) 域**: 一般域 224 セルすべてで M = (k+1)(k+2)/2。
- **(d) 域一致性**: Bp = Ap = 三角数を k=0..30 の域内 probe 点で確認。

## 帰結

1. **branch 側 census の崩壊**: M(b,m,k) の全表は (k,m) 表（Bp）と
   (k,d) 表（Ap）の 2 枚から再構成できる。下側半平面では b が何で
   あっても計数は同じ。
2. **小セル探索設計**: m < b+2 のセル（r26 full-branch cap・
   (2,8,8)/(2,9,8)/(2,9,9) の 0 プロファイル領域 [round27]）では、
   プロファイル空間の大きさが (k,m) だけで決まる。0 プロファイル
   （Bp(k,m) = 0・Ap(k,d) = 0）の条件もこの 2 枚の表から読める。
3. **両側の完成**: K1877（線形側）と本項目で、cap−k プロファイル計数
   の境界ふるまいは branch・線形の両領域で完全に決定された
   （二重拘束域を除く）。

## エピステミック整理

本命題は必要条件プロファイル空間の代数的系であり、witness の存在に
は言及しない。証明は K1874（proved）を前提とする純代数導出。
11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
