# 2026-12-30 (6,6) 自己盤スキャン（6x23/6x24）追加宣言 — multitarget surgery 宣言の範囲拡張 (publish-then-execute)

親宣言: `research/log/2026-12-30-six-row-q6-m26-multitarget-surgery-declaration.md`
(宣言コミット `0b2252a0`・宣言時 HEAD `99568197`)。本追加宣言時 HEAD:
`1808c37b` (2026-12-30T20:26:23Z 時点の main)。

## 主題（親宣言スコープへの追加3構成）

- 親宣言の4種の出版 witness のうち3種 — **6x23 anchor**(`six-row-q6-m24-class-split-20261121`
  extended_verify_input anchor_w6x23_w23pub)・**6x24 class{1}**(K1215)・**6x24 class{2}**(K1215) —
  の完全 two-edit 近傍（S' = seed − R + A・1 ≤ |R| ≤ 2・0 ≤ |A| ≤ |R|・最終サイズ ≤ 29・
  A は空セル・ターゲット固定なし）を**それぞれの自盤**（6x23・6x24・6x24）で完全列挙する。
- m=25 seed（K1217 class{2}）の自盤 6x25 は親宣言の m25-b25 構成として既にスコープ内。
  候補数閉形式 assert も親宣言と同一（6x23: 2,437,566・6x24: 2,711,790）。
- 器具・較正・対照は親宣言の kit（`six-row-q6-m26-multitarget-surgery-20261230`・コミット
  `68cfc321`）のまま流用（`surgery_multi.py`・in-engine formula assert・selftest）。

## 正直な開示（予備結果）

- 本追加宣言の出版前に、予備走査（各2走・決定性 byte 同一）を本 sandbox で実行済みで、
  **witness を発見**: 6x23 anchor 自盤 **6件**・6x24 class{1} 自盤 **4件**・6x24 class{2} 自盤
  **1件**（合計 11件・すべて 29石・行欠損 rows [5,4,5,5,5,5] または [5,5,4,5,5,5]）。
  11件すべて from-scratch 検証済み（safe: 最大曲線石数 5・maximal: 全空セル遮断・
  29石・行欠損）。予備出力は公式 run と突き合わせて開示する。
- **影響なし**: 6x23・6x24 は既に witness が存在する盤面なので **M_{6,6} ∈ [26,495] は不変・
  前線は 6x26 のまま**。新11件は「出版 witness の完全 two-edit 近傍に存在する新 witness」
  として witness census（合同類）に追加される。親 kit README の
  「m25-b25 isolation 観測」（自盤でも 2-edit isolated）は **m=25 seed 特有**と判明:
  他3種の自盤近傍には witness が存在し、前線（6x25→6x26）に近いほど自盤近傍の
  witness 密度が希薄化する構造観察（6/4/1/0）。
- 合同性: 11件は互いに pairwise 非合同（D4+平行移動の正準形）。出版 witness 正本
  （K0815 `w66_23.json` 8件・同 `extended.json` 4件・上記3 seed・m=25 seed）のいずれとも
  非合同を機械確認済み。K0815 第6弾の第9合同類（6x23・rows 4,5,5,5,5,5・石リスト未出版）は
  欠損行軌道 {0,5} vs 本11件の {1,4}/{2,3} で合同排除。K0808–K0811 の歴史 witness
  （m=8..21・石リスト未取得）との機械照合は未実施として開示する。
- 公式記録 run（3構成 × 2走・from-scratch 検証・合同照合スクリプトの公式実行）は
  **本宣言の出版後に実施**し、親 kit へ追記する。

## 非干渉

- verdict 不消費。11x11 空盤・二石 root・第三手・S2・closure class は全時点 UNKNOWN。
- SAT レーン（6x26 class splits・minpos-REST・multidef）には一切触れない（solver-free）。
  caps fast lane・n11 長期レーン・Phase5x 幾何レーンと非干渉。
