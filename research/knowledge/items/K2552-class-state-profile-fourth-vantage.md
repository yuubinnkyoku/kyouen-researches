---
id: K2552
title: "K2545 と K2551 の第 4 実装による独立検証 — クラス状態プロファイル計数エンジンが n=68 の 94 サブケース閉計数（総計 41,604,752）と n=67 m=68 直接閉包（48 閉・円循環 0）と m=67 ワークロード 12,570 割当を完全再現"
kind: verification
status: verified
topics:
- curve-size-census
- counting-bound
- geometry
- universal-theorem
- circle-lattice-points
- minimum-maximal-size
aliases:
- fourth vantage on the n=68 direction window closure counts and the n=67 m=68 direct closure
- class-state profile counting engine with suffix-min budget pruning and combinatorial product accumulation at leaves
- per-class state table DFS with ways-multiplicity compression of duplicate permutations
- dual-mode engine: counting (product at leaves) and materialization with integer circumcircle cyclic check
- vacuous t-structure disclosure (u2+u2+u2+u2+u3 unrealizable on a 4-element unit class)
relations:
- type: verifies
  target: K2545
  note: 0034z 長期レーンが出版 3 実装とコード共有なしに構築した第 4 実装（クラス状態プロファイル計数）で K2545 の 94 サブケース閉計数を再計算し 94/94 クラスで完全一致（k4 1,341,896・k3 6,823,692・k2 33,439,164・総計 41,604,752・~242 秒）。プロファイル方式は列挙木を (n, Σwx, Σwy) 状態遷移に圧縮し同一状態への重複経路を組合せ積で一括計上するため出版実装の列挙木（29,690,122,434 訪問）と訪問構造が根本的に異なる。鯨 k2 t1 は計数 10,259,793,305 訪問 129.8 秒で 22,579,526 を再現
- type: verifies
  target: K2551
  note: n=67 m=68 直接閉包を同一の定数系（マージン 4,872,677,226,952・k4 窓負・k3/k2 窓 0.372e12/0.958e12・NP=88・csize=20・Lmax=6,789,226,562,738）で本エンジンから独立に導出し、閉集合 6/42 の計数・materialize・円循環検査が K2551 run68（518/23,142 割当の XR2+互補 DFS）と完全一致・cyclic=0。m=67 ワークロードの有効割当 1,948/3,643/6,979 = 12,570 も K2551 PART B workload67.jsonl と完全一致。非空 t 構造 76/115/167 の差分 1 件は vacuous u2+u2+u2+u2+u3（4 要素ユニットクラスに 5 本の異なる方向は割当不可）で、subcaseContextsSafe が未実現として分離・開示
- type: verifies
  target: K2542
  note: REG69 として n=69 全 22 ラベル（23 サブケース）の出版閉計数と完全一致、REG70 として n=70 出版計数（4/28/184/0）を再現
- type: related
  target: K2548
  note: K2548 は前方・互補の 2 経路による交叉検証。本項は状態圧縮計数という第 4 の構造で同じ 94 値を再現し K2545 検査の vantage を 4 に拡大
artifacts:
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/scripts/closure_core.js
  role: verifier
  note: 出版 2150z エンジンから抽出した共有コア（PLO12 接頭和・budgetNum/bfloor・buildCtx の Lmax 強制・buildCtxCap・割当列挙・subcaseContextsSafe の vacuous 分離）
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/scripts/profile67.js
  role: verifier
  note: クラス状態プロファイルエンジン本体。W 側恒等式（閉 ⟺ Σ_free w = target = −(tv + Σ_pinned w)）・クラス別 (n, Σwx, Σwy) 状態テーブル・effBound = bound − Σ_pinned flo・接尾辞最小和の予算剪定（完全）・計数モード（葉で prod 加算）と materialize モード（部分集合再構築 + 整数外接円円循環検査）の双モード
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/scripts/driver67.js
  role: verifier
  note: REG70 4/4・REG69 23/23・REG68 94/94・CONTROL 2/2・RUNM68 18/18 の検証ドライバ
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/scripts/k2545_targets.json
  role: data
  note: REG68 の検証ターゲット（K2545 出版 results.jsonl から抽出した 94 サブケース閉計数）
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/output/reg68-reproduction.txt
  role: data
  note: REG68 完走出力（94/94 PASS・総閉 41,604,752・~242 秒・3 回 byte-identical）
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/output/n67-m68-closure.json
  role: data
  note: K2551 相当の m=68 窓閉包を本エンジンで再計算した結論 JSON（3|t1: 6 閉・2|t1: 42 閉・totalClosed 48・totalCyclic 0）
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/output/probe67.txt
  role: data
  note: n=67/n=66 の定数・窓幅・サブケース構造・vacuous 分離のプローブ（m=67 12,570 割当が workload67.jsonl と一致）
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/output/determinism-3x.md
  role: data
  note: 5 モード 3 回実行の stdout byte-identical 確認
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/output/mutation-tests.md
  role: data
  note: 5 変異（budget 定数・閉条件・接尾辞剪定・ways 倍化・円循環判定）の検出力確認。MUT-C（接尾辞 +1）は REG68 でも未検出 — n ≤ 68 では有効完了経路の前置がすべて境界で余裕 ≥ 1 を持つことの同定
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/output/scale-measurements.json
  role: data
  note: m=67 k4 t1 計数のスケール実測（120 秒 9.5B 訪問・閉 20.2M 未完・~79M nodes/s・2 回同規模）と per-axis oracle 剪定 3.9% の測定。0045z m=67 グラインドへの実測提供
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/output/whale-materialization.txt
  role: data
  note: n=68 k2 t1 鯨の materialize モード測定（284 秒で閉 10,948,110・円循環 0・~1013 visited/closed・完走予測 ~590 秒。完走は未達で部分円循環検査のベンチデータ）
- path: research/experiments/circle-67-profile-vantage-0034z-20261217/README.md
  role: documentation
  note: 第 4 vantage の構造説明・恒等式・K2551 との対応表・検証結果一式・限界
scope: 標準 n×n 整数格子盤の方向窓閉包（n=70/69/68 回帰・n=68 が K2545 検査対象・n=67 m=68 が K2551 検査対象）。本項は K2545/K2551/K2542 の検査であり新規命題の主張なし
evidence: fourth_structurally_distinct_counting_engine_reproduces_the_published_94_subcase_counts_the_n67_m68_closure_and_the_m67_workload_census_exactly
---

# K2545・K2551 の第 4 実装による独立検証（クラス状態プロファイル計数）

## 定義

出版実装（K2545 前方 DFS・K2548 互補側全ケース列挙・K2548 前方第 3 実装・
K2551 n67_closure.js）に対し、0034z 長期レーンがコード共有なしに構築した
クラス状態プロファイル計数エンジン。W 側恒等式

- 閉条件 ⟺ Σ_free w = target = −(tv + Σ_pinned w)
- effBound = bound − Σ_pinned flo・need = M − |pinned|

のもとで、クラスごとに (個数 n, Σwx, Σwy) をキーとする状態テーブルを事前構築し、
DFS はクラス列上の状態遷移のみを辿る。同一状態に至る重複順列はテーブルの
ways 乗数で一括計上され、葉で組合せ積 prod を加算する。剪定は接尾辞最小和の
予算超過のみ（完全）。materialize モードでは状態を実際の部分集合に展開し、
整数外接円の円循環検査を実行する。

## 検証内容と結果

1. **K2545（REG68）**: n=68 方向窓閉包の 94 サブケース閉計数が出版値と
   94/94 クラスで完全一致（k4 1,341,896・k3 6,823,692・k2 33,439,164・
   総計 41,604,752）。~242 秒・3 回実行 byte-identical。
2. **K2551（RUNM68）**: n=67 m=68 直接閉包の定数系・閉集合数（6/42）・
   円循環 0 が本エンジンから独立に完全一致。materialize + 整数外接円検査で
   全 48 閉集合を再検査し cyclic=0・degenerate=0。
3. **m=67 ワークロード交叉**: 有効割当 1,948/3,643/6,979 = 12,570 が
   K2551 PART B（workload67.jsonl）と完全一致。非空 t 構造 76/115/167 も
   一致。総サブケース 77/116/168 との差分 1 件は vacuous
   u2+u2+u2+u2+u3（4 要素ユニットクラスに 5 本の異なる方向は割当不可）で、
   subcaseContextsSafe が未実現として分離・開示する。
4. **鯨の再現**: 最重 k2 t1（出版 21,633,731,990 列挙・22,579,526 閉）が
   計数モードで 10,259,793,305 訪問・129.8 秒（~79M nodes/s）で 22,579,526 を
   再現。materialize モードは 284 秒時点で閉 10,948,110・円循環 0
   （~1013 visited/closed・完走予測 ~590 秒・完走は未達）。
5. **回帰**: REG70 4/4（n=70 出版計数）・REG69 23/23（n=69 全 22 ラベル）。
6. **対照**: CONTROL 2/2（C1: s=3 8 点円・C2: s=5 8 点円が多項割当機構を
   通って検出・頂点一致）。materialize モード円循環検査の陽性対照。
7. **決定性**: 5 モード 3 回実行で stdout byte-identical。
8. **変異**: budget 定数 +408（M68CONST 検出）・閉条件の sy 除去（REG70/69
   検出）・ways 倍化（REG70/69 検出）・円循環判定の常 false 化（CONTROL 検出）・
   接尾辞最小和 +1（**REG68 でも未検出** — n ≤ 68 では有効完了経路の前置が
   すべて接尾辞最小和境界で余裕 ≥ 1 を持つ。この変異クラスは現行回帰で
   原理的に検出不可能であり、検出力の限界として開示する）。

## 方法論的な副産物

- 0030z レーンのログは「XR3（クラス状態プロファイル閉包計数）は
  sum-completion 枝刈りが甘く今回も断念」と記録している。本エンジンは
  (a) 接尾辞最小和の予算剪定、(b) 葉での組合せ積加算、の 2 点で n=68 規模の
  計数を完走させた。クラス状態プロファイル計数は n=68 規模で実用成立する。
- m=67 k4 t1（最軽サブケース）の計数は 120 秒で 9.5B 訪問・閉 20.2M 仍未完
  （~79M nodes/s・2 回同規模）。per-axis 到達可能 oracle（クラスレベル）の
  剪定効果は 3.9% で実用性なし。m=67 の閉計数グラインド（0045z レーン）への
  実測データ提供。

## 限界

- 恒等式・補題系（V・P・CORNER・CHOP・円循環構造補題）は出版済み方法論を
  そのまま使用するため、方法論自体の誤りは本検査の射程外。
- 計数モードは閉計数のみを検査し、円循環 0 の検査は materialize モードによる。
  本エンジンの materialize は n=67 m=68 窓で完全（48 閉）・n=68 鯨では部分
  （10,948,110 閉・円循環 0・完走未達）。94 サブケース全体の materialize は
  行っていない（円循環 0 は出版 K2545/K2548/K2551 の検査に依存）。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
