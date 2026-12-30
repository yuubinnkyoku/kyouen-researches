# 2026-12-30 (6,6) 新11 witness の 6x25/6x26 two-edit レイヤー — 追加宣言2 (publish-then-execute)

親宣言: `0b2252a0`（出版4種×6x25/6x26）。追加宣言1: `c7e48a84`（3種の自盤スキャン・
11件の新 witness 発見・公式記録は commit `4ae84fd3`）。本追加宣言2時点の main HEAD:
`4ae84fd3`。

## 主題（22構成）

- 追加宣言1で発見・出版した **11件の新 witness**（6x23 由来6件・6x24 class{1} 由来4件・
  6x24 class{2} 由来1件・全29石行欠損・`witnesses-selfboard/`) を種とする完全 two-edit 近傍
  （S' = seed − R + A・1 ≤ |R| ≤ 2・0 ≤ |A| ≤ |R|・最終サイズ ≤ 29・A は空セル・
  ターゲット固定なし）の **6x25・6x26 両盤での完全列挙**（11種×2盤=22構成）。
- 器具・較正・対照は親 kit のまま（`surgery_multi.py`・in-engine 閉形式 assert・selftest）。
  候補数閉形式: 6x25: 3,000,630・6x26: 3,304,086（各構成）。

## 正直な開示（予備結果）

- 本宣言の出版前に予備走査（22構成・各1走）を本 sandbox で実行済みで、**全構成完全負**:
  **safe 0・witness 0**（候補数は全構成で閉形式と一致。計 69,351,876 最終状態）。
  移植 U census は追加宣言1と同型（追加列ごと1個・欠損行。class{1} 系は行1・class{2} 系は行2）。
- **影響**: 6x26 witness 不発のため **M_{6,6} ∈ [26,495] 不変・前線 6x26 のまま**。
  出版8走査（親宣言）と合わせ、**既知 (6,6) witness 全15種（出版4＋新11）の完全 two-edit
  近傍は 6x25/6x26 両盤で witness-free**（計30走査・94,570,740 最終状態・局所的負・不在主張でない）。
  特筆: 新11種の 6x26 移植近傍は safe すら 0（safe-maximal でなく safe 配置そのものが不在）。
- 公式記録 run（22構成×2走・決定性照合）は本宣言の出版後に実施し、親 kit へ追記する。

## 非干渉

- verdict 不消費。11x11 空盤・二石 root・第三手・S2・closure class は全時点 UNKNOWN。
- SAT レーン（6x26 class splits・minpos-REST・multidef）には触れない（solver-free）。
  caps fast lane・n11 長期レーン・Phase5x 幾何レーンと非干渉。
