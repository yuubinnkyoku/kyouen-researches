# 円窓種類数逆転帯の集計（K0232 Layer 2 完結）

Date: 2026-12-07

## 経緯

K0232（円窓B457・scope-unclear）の 2026-10-17 bounded advance は次ステップとして
「round4 fixed-side データの集計で最小 Layer 2 反例を確認する」を挙げていたが、
当日はローカル研究時点の候補（m=6, n=5）どまりで、出版データによる独立確認が残っていた。
本セッションは published/summary.md の確認でこの残務を識別し、出版データへの独立再集計で完了した。

## 手順

1. 出版 `research/experiments/original-claims/output/round4_circle_windows.json`
   （commit 9a574ca8 でpin、61,412 bytes）を get_file_contents で取得し
   ローカル保存（write_file で byte-exact、61,412/61,412）。
2. in-sandbox JS で第一の独立集計: 156件の `fixed_side_checks` を点集合から再計算し
   0不一致を確認、(m, n) 全ペアの種類数比較と逆転ペアの列挙。
3. `kinds_reversal_aggregation.py`（第二の独立実装・出版用検証器）を作成し、
   同じ入力で再実行: 結果完全一致。fail-closed（出版チェックとの不一致で rc=1）。
4. 出版round4_circle_windows.py の `spectrum_fixed_side` が第三の実装に相当
   （出版データ自体がこの実装で生成済み）。

## 結果

- **最小反例 (m, n) = (4, 2)**（候補だった (6, 5) より小さい）: kinds_2 が q=3 で 3、q=1 で 4。
- 逆転帯: m=4 は n ∈ [2, 5]（onset n=6）、m=6 は n ∈ {3} ∪ [5, 12]（onset n=13）。
- 0除外規約でも同一。156件再検証 0不一致。

## 判断

- 反証されるのは無制限全称読みのみ。Layer 1（十分大きい窓）と矛盾しない。
- K0232 の status は scope-unclear のまま（Layer 3 の統計的量化は未指定のまま）。
  K0232 本文に bounded advance の追記を反映し、本集計は K1825（kind: computation,
  status: computed）として分離した。relation は K1825 → extends → K0232 のみ
  （逆リンクは生成器に任せる）。
- K番号 K1825 は push 直前に list_commits で再確認（直近は K1824 が W(3,q) レーンで使用済み）。

## 失敗・教訓

- heredoc 経由のスクリプト書き込みで `"\n"` のエスケープが二重化し、出版スクリプト初版が
  出力 JSON にリテラル `\n` を追記するバグを生んだ（JSON パースで即検出・修正）。
  **スクリプト・データの書き込みは write_file（byte-exact）を正道とする**。
