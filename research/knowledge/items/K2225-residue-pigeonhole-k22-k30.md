---
id: K2225
title: "放物線零和盤の多倍率鳩の巣（residue pigeonhole）の k=22..30 への適用: 素朴鳩の巣境界近傍の14盤を機械検証でkillし、計数可能域は k=23: n≤894・k=24: n≤1021・k=25: n≤1160・k=26: n≤1311・k=27: n≤1473・k=28: n≤1650・k=29: n≤1839・k=30: n≤2042 に拡張（2実装交叉確認）。k=22 は n=779,780 とも q≤8 で counting-feasible のまま。先験的下界は n≥895 で s≥24・n≥1022 で s≥25・n≥1161 で s≥26・n≥1312 で s≥27・n≥1474 で s≥28・n≥1651 で s≥29・n≥1840 で s≥30・n≥2043 で s≥31 に前進。budget-0 盤 k=25 n=1162・k=29 n=1841 は K2223 の紙証明と独立一致"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-budget0-moment-0200z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- residue pigeonhole kills at k=22..30 boundary boards (14 boards, machine-verified)
- counting-feasible domains k=22..30 on the parabola board
- a priori s(n) >= 24 for n >= 895 up to s(n) >= 31 for n >= 2043
relations:
- type: extends
  target: K2224
  note: "K2224（k=12..21）の同一補題・同一主実装による k=22..30 への延長。走査法は k=22..24 が q≤8・k=25..30 が q≤6（分布数の上限から）"
- type: related
  target: K2223
  note: "k=25 n=1162・k=29 n=1841 の kill は K2223 の紙証明（budget-0 モーメント法）と独立一致（機械は q=2・紙は非整除性）。k ≡ 1 (mod 4) の連鎖（n≥1161/1840 の行の k=25/29 部分）は K2223 のみでも成立"
- type: refines
  target: K2200
  note: "K2200 §2/§4 の計数可能域（素朴鳩の巣）の多倍率精密化の k=22..30 行。K2200 §4 表への反映は K2224 の k=12..21 行と同様、0100zセッションの K2200 amend との競合回避のため次回統合時に実施"
artifacts:
- path: research/experiments/parabola-budget0-moment-0200z-20261213/README.md
  role: proof
  note: "§3.1（アドエンダム）: k=22..30 の kill 14盤の表・頑健盤・先験的下界表・エピステミクス"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/sweep_k22_k30.log
  role: data
  note: "k=22 n=779,780（q≤8）・k=23 n=895,896・k=24 n=1022,1023（q≤8）・k=25 n=1161,1162・k=26 n=1311,1312・k=27 n=1474,1475・k=28 n=1650,1651・k=29 n=1840,1841・k=30 n=2043,2044（q≤6）掃引ログ（kill 14盤・頑健 4盤）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/verify_kills_k22_30.py
  role: verifier
  note: "独立Python実装（0100zキット verify_modpigeon.py の要素展開+itertools.combinations 総当たり系統）: kill 14盤すべて q≤3 で feasible=0・証人サニティ PASS・失敗 0"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/verify_kills_k22_30.txt
  role: data
  note: "上記の実行ログ（14盤 OK・サニティ 2件 PASS・total failures: 0）"
scope: "放物線零和盤 board(n) = [−n,n] 上のサイズ k の飽和集合に対する多倍率鳩の巣必要条件の k=22..30 の素朴鳩の巣境界近傍への適用（有限完全列挙・無条件）。counting-feasible（k=22 n≤780・k=26 n≤1311・k=28 n≤1650）は存在主張ではない"
evidence: "補題（K2224 と同一・初等証明）: 飽和集合 T は全ての法 q ≥ 2・剰余 r で #{外点 p ≡ r} ≤ #{T の3点組: 和 ≡ −r} を満たす。ある q でこれを満たす剰余分布が1つもなければ k はその盤で不可能。kill 14盤: (23,895,q2)(23,896,q2)・(24,1022,q3)(24,1023,q3)・(25,1161,q2)(25,1162,q2)・(26,1312,q3)・(27,1474,q2)(27,1475,q2)・(28,1651,q3)・(29,1840,q3)(29,1841,q2)・(30,2043,q3)(30,2044,q3)。検証2系統: modpigeon.mjs（較正済み主実装）・Python 総当たり（14盤全件一致・すべて q≤3 のため Python で全件担保可能）。実在証人サニティ（n=32 9点・n=40 10点 W40）は全 q=2..20 PASS"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: computed
  classification: [counting-bounds, maximal-safe]
  coverage: "k=22..30 の素朴鳩の巣境界近傍（各 k の n_max とその1つ下。n_max: k=22:780, 23:896, 24:1023, 25:1162, 26:1312, 27:1475, 28:1651, 29:1841, 30:2044）。走査法 q: k=22..24 は ≤8・k=25..30 は ≤6（q=8 で分布数 ~10⁷..10⁸ になるため）"
  conditions: 標準の飽和・安全定義（K2200 と同一）
  verification: [machine-check, independent-implementation]
  certificate: 剰余分布全数の有限完全列挙（2実装交叉・実在証人サニティ PASS）
  independent_check: "Python verify_modpigeon 系統（全14盤・kill はすべて q≤3）。budget-0 盤 n=1162/1841 は K2223 の紙証明とも独立一致"
  note: "先験的下界の連鎖（n≥895 で s≥24 等）は「k より小さい全サイズが同じ n で不可能」に依る（k≤21 は K2224 とその前提・k=22 は素朴鳩の巣で n≥781 不可能）。全ての n_max 盤（k ≢ 1 mod 4）は budget-1（外点数 = C(k,3)−1）で、多くは q=2,3 で死ぬが k=22 n=780 は頑健。K2200 §4 表への反映は次回統合時"
---

# K2225: 多倍率鳩の巣の k=22..30 適用

## 1. 結果（機械検証・2実装交叉）

K2224 と同一の補題（residue pigeonhole・初等証明）を k=22..30 の素朴鳩の
巣境界盤に適用した。kill 14盤・領域表は frontmatter のとおり。

**kill 14盤**:

| k | kill された盤 (n: 証人 q) | 計数可能域 |
|---|---|---|
| 23 | 895 (q=2), 896 (q=2) | **n ≤ 894** |
| 24 | 1022 (q=3), 1023 (q=3) | **n ≤ 1021** |
| 25 | 1161 (q=2), 1162 (q=2) | **n ≤ 1160** |
| 26 | 1312 (q=3) | **n ≤ 1311** |
| 27 | 1474 (q=2), 1475 (q=2) | **n ≤ 1473** |
| 28 | 1651 (q=3) | **n ≤ 1650** |
| 29 | 1840 (q=3), 1841 (q=2) | **n ≤ 1839** |
| 30 | 2043 (q=3), 2044 (q=3) | **n ≤ 2042** |

k=25 n=1162・k=29 n=1841 は budget-0 盤（k ≡ 1 mod 4）でもあり、
K2223 の紙証明（モーメント法・非整除性）と機械掃引の独立一致。

**頑健（counting-feasible・存在主張ではない）**: k=22 n=779,780
（q≤8・最少可行分布 1。n=780 は budget-1 境界盤）・k=26 n=1311（q≤6・
最少可行分布 1）・k=28 n=1650（q≤6・同 1）。

## 2. 先験的下界

n ≥ 895/1022/1161/1312/1474/1651/1840/2043 で
s(n) ≥ 24/25/26/27/28/29/30/31。連鎖の内訳: k ≤ 21 は K2224 とその前提
（n ≥ 673 で s ≥ 22）・k=22 は素朴鳩の巣で n ≥ 781 不可能・
k=23..30 は本項の kill。各連鎖で kill n は前段の閾値以上
（895 ≥ 781 ≥ 673・1022 ≥ 895・…・2043 ≥ 1840）のため
「k より小さい全サイズが同じ n で不可能」が成立する。

## 3. 構造の観察（有限・未定式化）

k=22..30 の n_max 盤は k ≢ 1 (mod 4) ではすべて budget-1
（外点数 = C(k,3)−1）。その大半（k=23,24,26,27,28,30）は q=2 または q=3
で死ぬが、k=22 n=780 は q≤8 で頑健。k=12 n=115 (q=14 でkill)・
k=16 n=287・k=19 n=493（頑健）と合わせると、budget-1 盤の頑健性には
k 依存の構造がありそうだが、現時点では有限の観察にとどまる
（budget-1 モーメント法の開発が次の一手・セッションログ参照）。

## 4. 今後

- k=22 n=779,780 の q≥9 延長（分布数 ~2×10⁷..2×10⁸・枝刈り付き列挙が
  必要）。
- K2200 §4 表への k=12..30 行の反映は 0100zセッションの K2200 amend との
  競合回避のため次回統合時（k=8..11[0100z] との併合）。
- budget-1 盤のモーメント法（sum(u) = S·k(k−3)/2 の強制・§3 の構造説明の
  候補）。
