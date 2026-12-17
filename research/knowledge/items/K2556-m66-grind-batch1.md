---
id: K2556
title: "m=66 on 66 盤閉包グラインド バッチ1完了: 列挙 <1e6 の全79,055割当（ゼロ割当504件含む）を閉包検査、閉集合5,884,592すべて非円循環・cyclic=0。キャンペーン89,797割当の88.0%。残10,742割当（列挙≥1e6・約146.09T）は未処理"
kind: computation
status: computed
topics:
- curve-size-census
- counting-bound
- geometry
- circle-lattice-points
- minimum-maximal-size
aliases:
- m=66-on-66 closure grind batch 1 (enumeration < 1e6 stratum) complete with cyclic 0
- 79055 of 89797 assignments closed (88.0%), closed sets 5,884,592 all non-cyclic
- run66on66 mode: census66on66-identical idx order, XR2 precheck cross-checked row-by-row against the published census (89,797 rows, 0 mismatches)
- DFS leaves 647,151,550 (~19% of raw enumeration after x/y pruning)
- remaining strata: 9,733 cases in [1e6,1e9), 994 in [1e9,1e12), 15 at >=1e12 (max 47,048,724,555,332, ~110T of the 146T)
relations:
- type: extends
  target: K2555
  note: K2555 kit のエンジン（n66_closure.js）に run66on66 モードを追加実装し、K2555 kit 公刊の census66on66 compact 表（89,797行）を --census 交叉検査に使用。idx 順は census66on66 と完全一致（casesFor 順）。エンジン更新は純追加で、run67on66 再実行は公刊産出と byte-identical・controls 7/7・mut66 3/3 の回帰全PASS
- type: related
  target: K2550
  note: 0045z 長期レーンの m=67-on-67 グラインドと対をなす 66盤側グラインドの第1バッチ。K2550 は 67盤 m=67（maxCircle(67) ≤ 66 候補）、本項は 66盤 m=66（maxCircle(66) ≤ 65 候補）。いずれも割当単位の閉包・円循環検査で潰す方式
artifacts:
- path: research/experiments/circle-66-m66-grind-0200z-20261217/scripts/n66_closure.js
  role: verifier
  note: engine v2 = K2555 engine + run66on66（--from/--to/--maxleaves/--census/--out・resume対応・census行単位交叉検査・cyclic検出時は反例を出力）。継承モード全維持
- path: research/experiments/circle-66-m66-grind-0200z-20261217/output/r66on66-batch1-compact.jsonl.part-0
  role: data
  note: バッチ1 compact 表の前半（part-0..4 の5分割で公刊。各行 {"i":idx,"c":closed,"l":leaves}・79,055行・cyclic は全行 0）。cat part-0 … part-4 で結合
- path: research/experiments/circle-66-m66-grind-0200z-20261217/output/r66on66-batch1-summary.json
  role: data
  note: 集計: 79,055割当・closed 5,884,592・cyclic 0・leaves 647,151,550・byK k4 12,945/793,112・k3 23,997/1,822,032・k2 42,113/3,269,448
- path: research/experiments/circle-66-m66-grind-0200z-20261217/README.md
  role: documentation
  note: 残ワークロード表（[1e6,1e9) 9,733件・[1e9,1e12) 994件・≥1e12 15件・最大47T）・再現コマンド・決定性記録（3ページ再実行 byte-identical）・エピステミック状態（閉包主張なし・11×11 UNKNOWN不変）
scope: 標準66×66整数格子盤・m=66キャンペーン（K2555 groundwork66on66 と同一の窓・ドメイン416・t構造）。有限計算の完了範囲は列挙 <1e6 の割当のみ。残10,742割当は未処理であり、そこで円循環集合が見つかれば m=66 閉包は即座に反証される
evidence: complete_enumeration_closure_dfs_with_row_by_row_census_crosscheck_and_page_level_byte_identical_determinism_for_the_small_enumeration_stratum_of_the_m66_on_66_campaign
---

# m=66 on 66 閉包グラインド バッチ1（列挙 <1e6 層完了）

## 命題の位置づけ

K2555 は maxCircle(66) ≤ 66 を確定した。次の目標は maxCircle(66) ≤ 65（66盤上の
m=66 の不可能性）であり、そのためには m=66 キャンペーン全 89,797 割当の
閉包検査（閉集合すべて非円循環）が必要。本項はその第1バッチ。

## 実行内容

- モード run66on66: census66on66 と同一のケース反復（k=4/3/2・窓
  BUD_k(66) − P(66)・tStructures・casesFor）で idx が公刊センサス表と
  行単位対応。各割当で XR2 により列挙数を再計算し公刊値と照合
  （全 89,797 行・不一致 0）、--maxleaves 999999 で列挙 <1e6 の割当のみ
  補完側閉包 DFS（和枝刈り・x/y 範囲枝刈り・角度ソート外接円検査）を実行。
- 3 プロセス実行（285秒 resume ウィンドウ×2 を含む）で全バッチ完走。

## 結果

- **79,055 割当完了**（ゼロ割当 504 件を含む・キャンペーンの 88.0%）
- 閉集合 **5,884,592**、**すべて非円循環（cyclic = 0）**
- DFS leaves 647,151,550（x/y 枝刈りにより生列挙 3,466,301,224 の約19%）
- by-k: k4 12,945 割当/793,112 閉・k3 23,997/1,822,032・k2 42,113/3,269,448
- idx 集合は公刊センサスの {e < 1e6} と厳密一致（残り {e ≥ 1e6} との
  partition を確認: overlap 0・union 89,797）

## 検証

- センサス行単位照合: 不一致 0（再計算 XR2 vs 公刊 census66on66-compact）
- 決定性: 3 ページ（idx 10241–10999・30000–30799・80000–80799・計2,359レコード）
  の独立再実行がバッチ記録と byte-identical。正準記録に時刻情報なし
- エンジン回帰: run67on66 再実行が K2555 公刊産出と byte-identical・
  controls 7/7・mut66 3/3（v2 は純追加）
- 整合性: 79,055 レコード・重複 idx 0・レコード総和 = エンジン summary

## 残ワークロード（公刊センサスに基づく実測）

| 層 | 割当数 | 列挙和 |
|---|---|---|
| e < 1e6（本バッチ） | 79,055 | 3,466,301,224 |
| [1e6, 1e9) | 9,733 | 約 621.4 G |
| [1e9, 1e12) | 994 | 約 35.6 T |
| ≥ 1e12 | 15 | 約 109.9 T（最大 idx 41677 の 47,048,724,555,332） |

次バッチは [1e6,1e9) 層（--maxleaves 999999999 で到達可能）、
15 の巨大割当は forcePrefix スライス（0030z whale 方式）が必要。

## 限界

- **閉包主張なし**: 残 10,742 割当が未処理のため maxCircle(66) ≤ 65 は
  未確定（open）。残割当で円循環集合が見つかれば即反証。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
