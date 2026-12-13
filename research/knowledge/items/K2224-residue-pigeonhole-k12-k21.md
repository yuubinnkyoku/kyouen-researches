---
id: K2224
title: "放物線零和盤の多倍率鳩の巣（residue pigeonhole・0100z後半セッションの補題）の k=12..21 への適用: 素朴鳩の巣境界近傍の17盤を機械検証でkillし、計数可能域は k=12: n≤114・k=13: n≤147・k=14: n≤186・k=15: n≤232・k=17: n≤345・k=18: n≤415・k=20: n≤577・k=21: n≤672 に確定（2〜3実装交叉確認）。先験的下界は n≥115 で s≥13・n≥148 で s≥14・n≥187 で s≥15・n≥233 で s≥16・n≥346 で s≥18・n≥416 で s≥19・n≥578 で s≥21・n≥673 で s≥22 に前進。k=16（n≤287）と k=19（n≤493）は走査した全法で counting-feasible のまま"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-budget0-moment-0200z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- residue pigeonhole kills at k=12..21 boundary boards (17 boards, machine-verified)
- counting-feasible domains k=12..21 on the parabola board
- a priori s(n) >= 13 for n >= 115, s(n) >= 22 for n >= 673
relations:
- type: refines
  target: K2200
  note: "K2200 §2/§4 の計数可能域（素朴鳩の巣 m−k ≤ C(k,3)）の多倍率精密化の k=12..21 行。0100z後半セッションが k=8..11 に適用（未出版・出版時に k=8: n≤30・k=9: n≤43・k=10: n≤63・k=11: n≤85 と統合予定）。k=11 n=87 (q=4) は当セッションの較正過程で独立再発見したが 0100z の先行成果と同一のため本項は主張しない"
- type: related
  target: K2223
  note: "k=13 n=149・k=17 n=348・k=21 n=675 の kill は K2223 の紙証明（モーメント法）と独立一致。k ≡ 1 (mod 4) の連鎖（n≥148/346/673）は K2223 の紙証明のみでも成立"
artifacts:
- path: research/experiments/parabola-budget0-moment-0200z-20261213/README.md
  role: proof
  note: "residue pigeonhole 補題の証明・kill 17盤の表・頑健盤・先験的下界表・エピステミクス"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/modpigeon.mjs
  role: verifier
  note: "主実装（0100zセッション由来・改変なし）: 剰余分布全数生成+閉形式三つ組計数。較正で 0100z 出版済みの k=9 n=45/46・k=10 n=64 kill を完全再現"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/indep_pigeon.mjs
  role: verifier
  note: "独立JS実装（本セッション作成・閉形式不使用の全展開3点組計数・逆順列挙・異なる剰余算術）: kill 17盤すべて feasible=0・頑健盤すべて >0・実在証人サニティ全 q=2..21 PASS・失敗 0"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/verify_kills_0200z.py
  role: verifier
  note: "独立Python実装（0100zキット verify_modpigeon.py の要素展開+itertools.combinations 総当たり系統）: q≤6 の kill 15盤すべて feasible=0・証人サニティ PASS・失敗 0。高q案件 (12,115,q=14)・(20,578,q=9) は独立JSで担保（Python 総当たりは 10⁹..10¹⁰ 組合せ）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/sweep_k11_k12.log
  role: data
  note: "k=11 n=85..87（q≤13）・k=12 n=113..115（q≤16）掃引ログ（n=115 は q=14 でkill）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/sweep_k13_k14_k15.log
  role: data
  note: "k=13 n=147..149・k=14 n=186..188・k=15 n=232..234（q≤10）掃引ログ"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/sweep_k16_k17_k18_k19.log
  role: data
  note: "k=16 n=285..287（q≤12）・k=17 n=346..348・k=18 n=414..416・k=19 n=491..493（q≤11）掃引ログ"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/sweep_k20_k21.log
  role: data
  note: "k=20 n=577..579・k=21 n=673..675（q≤10）掃引ログ"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/calibration_k9_k10.log
  role: data
  note: "較正: 0100z 出版済み kill（k=9 n=45 q=11・n=46 q=2・k=10 n=64 q=9）と feasible（k=9 n=43,44・k=10 n=62,63）の完全再現"
scope: "放物線零和盤 board(n) = [−n,n] 上のサイズ k の飽和集合に対する多倍率鳩の巣必要条件の k=12..21 の素朴鳩の巣境界近傍への適用（有限完全列挙・無条件）。counting-feasible（k=12 n≤114・k=16 n≤287・k=19 n≤493）は存在主張ではない"
evidence: "補題（0100z後半・初等証明）: 飽和集合 T は全ての法 q ≥ 2・剰余 r で #{外点 p ≡ r} ≤ #{T の3点組: 和 ≡ −r} を満たす。ある q でこれを満たす剰余分布が1つもなければ k はその盤で不可能。kill 17盤: (12,115,q14)・(13,148,q2)(13,149,q2)・(14,187,q6)(14,188,q3)・(15,233,q2)(15,234,q2)・(17,346,q2)(17,347,q2)(17,348,q2)・(18,416,q3)・(20,578,q9)(20,579,q3)・(21,673,q2)(21,674,q2)(21,675,q2)。検証3系統: modpigeon.mjs（較正済み主実装）・indep_pigeon.mjs（独立JS・17盤全件一致）・Python 総当たり（q≤6 の15盤一致）。実在証人サニティ（n=32 9点・n=40 10点 W40）は全実装で全 q PASS"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: computed
  classification: [counting-bounds, maximal-safe]
  coverage: "k=12..21 の素朴鳩の巣境界近傍（各 k の n_max とその2..4下位盤）。走査法 q: k=12 は ≤16・k=16 は ≤12・k=19 は ≤11・その他は ≤10..13"
  conditions: 標準の飽和・安全定義（K2200 と同一）
  verification: [machine-check, independent-implementation]
  certificate: 剰余分布全数の有限完全列挙（3実装交叉・実在証人サニティ PASS）
  independent_check: "indep_pigeon.mjs（全17盤）+ Python verify_modpigeon 系統（q≤6 の15盤）。budget-0 盤 n=149/348/675 は K2223 の紙証明とも独立一致"
  note: "先験的下界の連鎖（n≥115 で s≥13 等）は「k より小さい全サイズが同じ n で不可能」に依る（k≤11 は 0100z 未出版成果 + 素朴鳩の巣・k=16 は n≥288 で素朴不可能・k=19 は n≥494 で素朴不可能）。K2200 §4 表への k=12..21 行の反映は 0100zセッションの K2200 amend との競合回避のため次回統合時に実施"
---

# K2224: 多倍率鳩の巣の k=12..21 適用

## 1. 補題（0100z後半セッション・初等証明）

サイズ k の飽和集合 T ⊆ board(n) は、全ての法 q ≥ 2 と剰余 r に対して

  #{p ∈ board∖T : p ≡ r (mod q)} ≤ #{τ ∈ C(T,3) : sum(τ) ≡ −r (mod q)}

を満たす。各外点 p は sum(τ) = −p（厳密等号）なる3点組を必要とし、
相異なる外点は相異なる3点組を必要とするため。ある q でこれを満たす
剰余分布（Σc_r = k・c_r ≤ B_r）が1つもなければ、その (k, n) に飽和集合は
存在しない（無条件・外点割付けの有限完全列挙）。q = 1 が素朴鳩の巣
m − k ≤ C(k,3)（K2200 §2）の回収。

## 2. k=12..21 の結果（機械検証・2〜3実装交叉）

kill 17盤・領域表は frontmatter のとおり。頑健盤（counting-feasible・
存在主張ではない）: k=12 n=113,114（q≤16）・k=16 n=285..287（q≤12）・
k=19 n=491..493（q≤11）。k=11 は 0100zセッションが n=86 (q=17)・n=87 (q=4)
を先行kill[未出版]のため本項の主張範囲外（較正の過程で n=87 q=4 を
独立再発見したが同一結果）。

## 3. 先験的下界

n ≥ 115/148/187/233/346/416/578/673 で s(n) ≥ 13/14/15/16/18/19/21/22。
連鎖の内訳: k ≤ 11 は 0100z未出版成果（k=8: n≥31・k=9: n≥44・k=10: n≥64・
k=11: n≥86）+ 素朴鳩の巣（k=7: n≥21 等）、k=16 は素朴で n ≥ 288、
k=19 は素朴で n ≥ 494。k ≡ 1 (mod 4) の行（13, 17, 21）は K2223 の
紙証明だけでも成立する。

## 4. 今後

- K2200 §4 表への反映は 0100zセッションの K2200 amend との競合回避のため
  次回統合時（k=8..11 と k=12..21 の併合）。
- k=16 n=287・k=19 n=493 の高q延長は分布数 ~10⁷..10⁸ で現行実装では重い
  （枝刈り付き列挙が次の一手）。
