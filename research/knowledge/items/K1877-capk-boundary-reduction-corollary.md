---
id: K1877
title: cap−k プロファイル計数の境界簡約と第3閉形式（K1874 の系）— 線形値 T=3b+m−2−k の feasible プロファイル数 N(b,m,k) は一般域外で (b,m) の個別値に依存しない: m ≤ 3b−3k では N = A(k, f)（f = max(0, b+2+k−m)・A(k,f) = #{(p,q) ∈ ℤ²≥0: 3p+q ≤ 2k+1, 2p+q ≥ f}・A(k,f)=0 ⟺ f ≥ 2k+2）・m ≥ b+2+k では N = B(k, e)（e = max(0, m−(3b−3k))・B(k,e) = #{(p,q) ∈ ℤ²≥0: 3p+q ≤ 2k+1, 3p+2q ≤ 4k+2−e}・support e ≤ 4k+2）・域上では A(k,0)=B(k,0)=N(k)=⌊(k+2)(2k+3)/3⌋（K1874 準多項式の第3閉形式・k mod 3 場合分けで厳密）・k=0 の B 側空集合は行数上限 T ≤ 6b をちょうど回復・崩壊検査 2575 セル + 独立 (n0,n1) 座標実装による K1874 独立検証（brute-force 1728 セル・出版データ 413 セル・witness 120 ファイル監査）ALL PASS
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, budget-theorem, row-profile, sum2, necessary-conditions, lattice-point-count, boundary-behavior, warm-start]
aliases: [cap minus k boundary reduction, one-kink collapse, third closed form, A B lattice counts]
relations:
- type: depends_on
  target: K1874
  note: cap−k プロファイル完全パラメトライゼーション・計数公式（本項目はその系）。K1874 は一般域達成条件 b+2+k ≤ m ≤ 3b−3k のみを与え、域外の明示式は本項目が供給する
- type: depends_on
  target: K1755
  note: 行対和予算定理（線形領域の cap 値 3b+m−2 の背景。帰結 3 で k=0 の域外空集合が行数上限 T ≤ 6b を回復することと整合）
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_capk_profile_count.py
  role: code
  note: 独立機械検証器（K1874 の verify_capk_profile_thm.py とは別実装・(n0,n1) 座標系）。Section A: brute-force vs パラメトライゼーション 1728 セル・Section B: 出版データ交差検査 413 セル・Section C: witness/warm 120 ファイル監査・Section D: 境界 census・Section E: 3 閉形式一致 k=0..60・Section F: 境界簡約の崩壊検査 2575 セル
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_capk_profile_count.json
  role: verifier
  note: 検証結果（sections A/B/C/D/E/F・overall PASS・mismatches 全て 0）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/capk_boundary_census.json
  role: data
  note: 完全境界 census: exact N(b,m,k) for b=1..12 × k=0..8 × m=1..3b+6（一般域フラグ付き）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/capk_boundary_AB_tables.json
  role: data
  note: 崩壊後の小表 A(k,·)・B(k,·)（k=0..8）。全 census はこの 2 枚の表から再構成できる
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_rowdensity_check.json
  role: verifier
  note: 出版 witness/warm 計 120 ファイルの監査（safe 75 = witness 74 + greedy warm 1 は行密度不等式・slack 恒等式・Sum2 disjointness 全 OK・warm27 44 は安全集合ではないが行密度不等式は満たす・orbit witness 1 は metadata で skip）
- path: research/log/2026-12-08-dimcirc-round31-capk-boundary-reduction.md
  role: log
  note: 発見経緯（K1874 との並走重複の回避経過・(n0,n1) 座標での独立導出・境界簡約の発見）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における cap−k プロファイル
  空間（K1874）の境界ふるまいの全称系。一般域 [b+2+k, 3b−3k] の外では
  feasible プロファイル数は k と域境界からの片側距離のみで決まり、
  (b,m) 個別の値には依存しない（one-kink 崩壊）。域外の探索設計と
  census の compact 化に使用できる。
---

## 命題（境界簡約・K1874 の系）

K1874 の線形側 T = 3b+m−2−k（k ≥ 0）における feasible プロファイル数
を N(b,m,k) とする。実現可能プロファイルは (p,q) = (n0,n1) ∈ ℤ²≥0 の
格子点と全単射で（K1874 の (d,s) 座標とアフィン同値）、制約は

- (S) 3p+q ≤ 2k+1（Sum2 予算の書き換え）
- (A) 2p+q ≥ b+2+k−m（n3 ≥ 0）
- (B) 3p+2q ≤ 3b−m+2+k（n2 ≥ 0）

このとき:

1. **下側簡約**: m ≤ 3b−3k なら **N(b,m,k) = A(k, f)**・
   f = max(0, b+2+k−m)。ここで
   **A(k,f) := #{(p,q) ∈ ℤ²≥0: 3p+q ≤ 2k+1, 2p+q ≥ f}**。
   (B) は (S) から自動的に従うため消え、(A) の寄与は f のみ。
2. **上側簡約**: m ≥ b+2+k なら **N(b,m,k) = B(k, e)**・
   e = max(0, m−(3b−3k))。ここで
   **B(k,e) := #{(p,q) ∈ ℤ²≥0: 3p+q ≤ 2k+1, 3p+2q ≤ 4k+2−e}**。
   (A) の右辺は ≤ 0 となり自明、(B) の右辺は e のみ。
3. **域上**: 一般域 b+2+k ≤ m ≤ 3b−3k では両者が成り立ち
   **A(k,0) = B(k,0) = N(k) = ⌊(k+2)(2k+3)/3⌋**。
4. **サポート**: A(k,f) = 0 ⟺ f ≥ 2k+2（m ≤ b−k で線形値 T の
   プロファイル空間が空）。B(k,e) ≥ 1 ⟺ e ≤ 4k+2
   （m ≥ 3b+k+3 で空）。A は f について・B は e について単調非増加。
5. **二重拘束域**: m > 3b−3k かつ m < b+2+k（一般域が空、
   2b < 3k+1 のときにのみ出現）では (A)(B) が同時に効き、
   N(b,m,k) は (b,m,k) の合同な値に依存する（簡約外・census 参照）。

**第3閉形式**: N(k) = ⌊(k+2)(2k+3)/3⌋。k = 3t では
(3t+2)(6t+3)/3 = (3t+2)(2t+1)・k = 3t+1 では (3t+3)(6t+5)/3 =
(t+1)(6t+5)（割り切り）・k = 3t+2 では (3t+4)(6t+7)/3 の床 =
6t²+15t+9 = 3(t+1)(2t+3) であり、K1874 の準多項式
2+k(k+5)/2+3q(q−1)/2+(r+1)q（q=⌊k/3⌋, r=k mod 3）と一致する。

## 証明

**(p,q) 座標での制約の書き換え**: K1874 の (d,s) 座標との関係は
d = n3−(m−b−2)・s = U−σ（U = 2m−3・σ = 3n3+n2）。n0 = k+1−d−s
[K1874] を (p,q) で直接計算すると n3 = m−b−2−k+q+2p・
n2 = 3b−m+2+k−2q−3p・slack s = 2k+1−3n0−n1 であり、(i)–(iv) は
(S)(A)(B) と非負性と同値（Section A の 1728 セル brute-force で
集合レベルで機械確認済み）。

**1**: (B) は 3p+2q = (3p+q)+q ≤ 2(3p+q) ≤ 4k+2（q ≤ 3p+q は
p ≥ 0 から）と 3b−m+2+k ≥ 4k+2 ⟺ m ≤ 3b−3k より (S) から従う。
残る (A) の右辺は f = b+2+k−m のみで、f ≤ 0（域上）なら自明。∎

**2**: m ≥ b+2+k なら (A) の右辺 ≤ 0 で自明。(B) の右辺は
3b−m+2+k = 4k+2−e（e = m−(3b−3k)）。∎

**3**: f = e = 0 で (A)(B) とも自明、(S) のみが残り N(k)。
A(k,0) = B(k,0) = #{(p,q) ≥ 0: 3p+q ≤ 2k+1} = N(k)。∎

**4**: A 側: 3p+q ≤ 2k+1 の下での 2p+q の最大は (p,q) = (0, 2k+1)
で 2k+1（p を 1 増やすと q が 3 減り 2p+q は net −1）。よって
2p+q ≥ f の解なし ⟺ f ≥ 2k+2。f = b+2+k−m ≥ 2k+2 ⟺ m ≤ b−k。
B 側: (p,q) = (0,0) は (S) を満たし 3p+2q = 0 ≤ 4k+2−e ⟺ e ≤ 4k+2。
e = m−(3b−3k) ≥ 4k+3 ⟺ m ≥ 3b+k+3。単調性は制約の強化から明らか。∎

**5**: 両簡約の前提がともに不成立の場合であり、(A)(B) の右辺は
それぞれ b+2+k−m > 0・3b−m+2+k < 4k+2 で独立に効く。∎

**第3閉形式**: 上記の場合分けは純計算（k mod 3 の 3 場合）。∎

## 独立機械検証 (verify_capk_profile_count.py・overall PASS)

K1874 の verify_capk_profile_thm.py とは**独立の実装・座標系**
（(n0,n1) vs (d,s)）による第二セッション検証:

- **Section A（パラメトライゼーション独立検証）**: brute-force
  （b ≤ 8 は四重ループ・b = 9..12 は (n3,n2) 二重ループ+導出
  (n1,n0)）vs (S)(A)(B) の直接列挙が b=1..12 × m=b+2..3b+4 ×
  k=0..8 の **1728 セルで完全一致**。
- **Section B（出版データ交差検証・K1874 検証器にない検査）**:
  profile_scan27 (9 セル)・profile_scan27_inter (4)・
  profile_scan_b8b9 (10)・profile_scan_r28 (6)・
  verify_cap_profile_thm (192)・verify_capm1_profile_thm (192) の
  計 **413 セル**で、出版されたプロファイル集合が定理の feasible
  集合と完全一致。全出版プロファイルが 3n0+n1 ≤ 2k+1 を満たす。
- **Section C（witness/warm 監査・catalog-free Fraction 幾何・
  総 3,407,611 quad 検査）**: 120 ファイル中 safe 75
  （witness 74 + greedy warm 1）は行サイズ ≤ 3 (K1759)・Sum2
  disjoint (K1848)・使用量恒等式・slack 恒等式・行密度不等式
  3n0+n1 ≤ 2k+1 をすべて満たす。warm27 44 ファイルは**安全集合では
  ない**（禁止 quad を含む — SA warm start は Sum2-perfect でも
  quad-safe でないことは既知の運用事実）ため (C) の検証対象外と
  して分離記録したが、全 44 が行密度不等式と slack 恒等式を満たす
  ことを観察として記録する（定理の拡張ではなく観察）。
  orbit 1 ファイルは witness 配列なしの metadata record（skip）。
- **Section D（完全境界 census）**: exact N(b,m,k) を
  b=1..12 × k=0..8 × m=1..3b+6 で全記録（capk_boundary_census.json）。
- **Section E（閉形式）**: 床式 = 和式 = 準多項式が k=0..60 で一致。
  k=4 の一般域全 (b,m) で N=22（域内 (b,m) 非依存の直接確認）。
- **Section F（境界簡約の崩壊検査）**: census 全グリッド
  b=1..12 × k=0..8 × m=1..3b+6 について、m ≤ 3b−3k のセルは
  A(k,f) と・m ≥ b+2+k のセルは B(k,e) と独立実装で照合し
  **2575 検査・0 不一致**。A(k,0)=B(k,0)=N(k) を k=0..60 で確認。
  サポート事実（A(k,f)=0 ⟺ f ≥ 2k+2・B(k,e) ≥ 1 ⟺ e ≤ 4k+2）を
  k=0..10 の全 f/e で確認（418 検査）。二重拘束域のセルは簡約の
  前提不成立のため検査から除外（census に生の値を記録）。

## 帰結

1. **census の崩壊**: N(b,m,k) の全表（b=1..12 × k=0..8 ×
   m=1..3b+6・数千セル）は (k,f)・(k,e) の 2 枚の小表
   （capk_boundary_AB_tables.json・各々高々 4k+3 列）から
   再構成できる。域外のプロファイル空間の大きさは「k と域境界
   からの距離」だけに決まる。
2. **探索設計（深い deficit ターゲット）**: m が一般域の下端
   b+2+k より小さいセルでは、候補プロファイル数は距離 f について
   単調に減り m ≤ b−k で空になる。プロファイル被覆戦略の設計が
   距離だけで済む。
3. **k=0 の整合性**: B(0,e) のサポート e ≤ 2、すなわち m ≥ 3b+3
   で線形 cap 値 3b+m−2 のプロファイル空間が空になることは、
   行数上限 T ≤ 3·(2b) = 6b（3b+m−2 ≤ 6b ⟺ m ≤ 3b+2）を
   プロファイル理論の側からちょうど回復する。
4. **第3閉形式**: N(k) = ⌊(k+2)(2k+3)/3⌋ は K1874 の準多項式の
   1 行表記として引用に便利。

## エピステミック整理

本命題は必要条件プロファイル空間の代数的系であり、witness の存在に
は言及しない。証明は K1874（proved）を前提とする純代数導出。
Section C の「warm state も不等式を満たす」は安全集合外の観察で
あり定理の一部ではない。11×11 空盤・19 roots は全時点 UNKNOWN・
verdict 不消費。check.py/build.py 未実行（sandbox に repo checkout
なし・慣例開示）。
