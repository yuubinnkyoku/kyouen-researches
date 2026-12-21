---
id: K2574
title: "m=65-on-65 正準grind tier 1（e≤1e8）完走: 69,329軌道代表すべてで閉包が非円循環（cyclic 0・ΣclosedMultSum 139,130,599・割当548,543/565,278=97.04%・割当レベル閉鎖総数1,076,445,824）。0830zセッションがサンドボックスリセットで喪失した旧実績を数値完全一致で再現し、公刊エンジンのみから決定的に再生可能な出版証拠に変換。回帰ゲート（selftest 7/7・validate66on65 1009/1009）・census/plan公刊値再現・スポット18ケース（直接対正準一致込み）全PASS"
kind: computation
status: computed
topics:
- symmetry-reduction
- curve-size-census
- counting-bound
- verification
aliases:
- canonical grind tier 1 of m=65-on-65: all 69,329 orbit reps with XR2 count e<=1e8 ground to completion (budgetStop false, ABORT 0), every closure non-cyclic
- coverage 548,543 of 565,278 assignments (97.04%) via D4 orbit reps; closed/cyclic D4-invariance machine-verified in K2565 (run66on65, 163 orbits)
- exact reproduction of the 0830z lost local record (69,329 orbits, closedMultSum 139,130,599, cyclic 0): the record was only in a session log after sandbox reset #4; now regenerable from published artifacts (census 170s, plan 19s, grind ~27min, deterministic)
- spot battery canon-spot65: 18 stratified cases (e decades 0..1e8 incl. tier max rep 101743 e=9.674e7), replay match 18/18, direct runCasePruned agreement 18/18 (closed == closedMultSum, cyclic agree)
- tier structure of plan65: tier1 e<=1e8 69,329 orbits repE 1.0414e11 (done); tier2 (1e8,1e9] 1,212 orbits repE 4.308e11; tier3 e>1e9 1,030 orbits repE 2.109e15 (whales, canon-slice65 targets)
relations:
- type: extends
  target: K2571
  note: K2571のcanon-run65道具群をm=65-on-65実ワークロードに初適用しtier 1を完走。K2571の「grind本体は未着手」を更新
- type: related
  target: K2564
  note: tier 1はK2564ワークロード表（565,278割当）の97.04%の決着。census sha256が公刊フルセンサス値と一致
- type: related
  target: K2565
  note: D4軌道圧縮（565,278→71,571軌道）の実grind適用。plan統計（sizeHist・totalE・sumRepE）が公刊値と一致
artifacts:
- path: research/experiments/circle-65-canon-grind-tier1-0915z-20261217/README.md
  role: documentation
  note: 生成手順（全過程公刊物から再生可能）・主結果・検証4項・開示（run65-out.jsonl 12.5MB kit外REGENERABLE参照・0830z README byte数erratum候補）
- path: research/experiments/circle-65-canon-grind-tier1-0915z-20261217/output/run65-tier1-summary.json
  role: data
  note: completeFullRuns 69,329・totalClosedMultSum 139,130,599・totalCyclic 0・totalLeaves 12,671,757,980
- path: research/experiments/circle-65-canon-grind-tier1-0915z-20261217/output/tier1-coverage.json
  role: data
  note: 割当カバレッジ548,543/565,278・割当レベル閉鎖総数1,076,445,824・byK/byOrbitSize・tier2/3構成
- path: research/experiments/circle-65-canon-grind-tier1-0915z-20261217/output/spot65.json
  role: data
  note: スポット18ケース（リプレイ一致・直接対正準一致・allPass true）
- path: research/experiments/circle-65-canon-grind-tier1-0915z-20261217/scripts/spot_section.js
  role: implementation
  note: canon-spot65モード（canon65x.js = canon65.js + dispatch 1行 + 本セクション・本体不改変）
- path: research/experiments/circle-65-canon-grind-tier1-0915z-20261217/REGENERABLE-sha256
  role: data
  note: run65-out.jsonl sha256 a58db821…（12,533,042 bytes・69,329行）ほかcensus/plan/canon65xのkit外参照
scope: 標準65×65整数格子盤のm=65-on-65 direction-pinned閉包ワークロードのうちXR2計数e≤1e8の割当（97.04%）。tier 2（1,212軌道）・tier 3（1,030軌道・whale）は未着手。maxCircle(65)<=64 は open、11×11空盤は UNKNOWN 不変
evidence: deterministic_regeneration_from_published_artifacts_with_regression_gates_census_plan_published_value_match_and_18_case_spot_battery_with_direct_vs_canonical_agreement
---

# m=65-on-65 正準grind tier 1（e≤1e8）完走

## 主結果

K2571の正準列挙grind道具群（canon-plan65/canon-run65）をm=65-on-65実ワークロードに
適用し、plan65.jsonl（71,571軌道・e昇順）のうち e≤1e8 の全69,329軌道代表を完走した
（225秒予算×7窓・resume・計約27分・budgetStop false・ABORT 0）。

- **全69,329軌道で cyclic 0**（閉包集合に円循環なし）
- ΣclosedMultSum = 139,130,599・Σ正準葉 = 12,671,757,980
- D4軌道圧縮により割当548,543/565,278（**97.04%**）の決着
  （closed/cyclicのD4不変性はK2565がrun66on65全163軌道で機械検証）
- 割当レベル閉鎖総数 = 1,076,445,824（Σ size×closedMultSum）
- byK: k4 11,935軌道/22,089,583・k3 21,241/44,707,398・k2 36,153/72,333,618
- byOrbitSize: size8 67,828・size4 1,461・size2 35・size1 5（|H|=8の純extras=[]軌道は14個中5個がtier 1）

0830zセッションがサンドボックスリセット（プロジェクト史上4回目）で喪失した
旧実績（69,329軌道・closedMultSum 139,130,599・cyclic 0）と**数値完全一致**で、
セッションログのみに存在した未出版主張を、公刊エンジンから決定的に再生可能な
出版証拠（kit + sha256参照）に変換した。

## 検証

1. 回帰ゲート: canon-selftest 7/7・canon-validate66on65 1009/1009
   （sumClosedMultSum 10,994,600・sumCanonLeaves 237,835,848）。
2. census sha256 8df102ba… がK2564公刊フルセンサス値と一致（565,278行byte-identical）・
   plan統計がK2565公刊値と一致（sizeHist {1:14,2:52,4:1720,8:69785}・
   totalE 4,218,855,878,118,032・sumRepE 2,109,423,046,364,023）。
3. canon-spot65: e階層ストローク18ケースで (a) grind記録とのリプレイ完全一致
   (b) runCasePruned直接実行との一致（closed==closedMultSum・cyclic一致）18/18。
   tier最大 e=9.674e7（rep 101743・k3）でも multSum 125,954 == 直接closed 125,954。
4. resume整合: 69,329完了レコードすべて complete=true・prefix=''・cyclic=0。

## 残作業

tier 2（(1e8,1e9]・1,212軌道・repE 4.308e11・9,293割当）とtier 3（e>1e9・1,030軌道・
repE 2.109e15・7,442割当・whale群）は未着手。whaleはcanon-slice65
（DP計数駆動適応スライス）の対象（0830z設計: rep 96599・k3・|H|=4・e=1.343e12など）。
**11×11空盤は UNKNOWN 不変**。maxCircle(65)≤64 は open。
