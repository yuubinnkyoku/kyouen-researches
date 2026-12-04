# 2026-12-04 高速レーン w129: f=70..82 集合レベル予測（K1627）

## 実行内容

- 前回 w128（K1626・コミット eb162450）の直接継続。
  w127diff.js（公表 blob 544e6307…）を取得・バイト一致検証のうえ、
  FLIST = {4,26,27,34,36,45,55,68,70,71,72,73,74,75,76,77,78,79,80,81,82}・
  不変 6 ペア＋対照 4 ペアだけを変更した w129diff.js を作成
  （計算ロジック不改変）。
- k=4..57（6,917 行）と k=4..61（7,421 行）の両宇宙で実行し、
  出力を outputs/ に保存。

## 結果（要点）

- 不変ペア 6 件すべて両宇宙で集合恒等:
  D₃₄=D₇₄=D₈₂（2p-family・遅延分裂は k≥81 宇宙で予測）・
  D₂₇=D₈₁（3-冪）・D₄=D₆₈=D₇₆（f=4-family 3-way collapse・
  w128 の dead₆₈ を f=4 プロファイルへ帰属確定）。
- PF 素数 71/73/79 全生存（2f+1 合成）。dead₇₂=6,641 が k≤57
  新記録（k≤61 では 7,117 で 1 だけ更新）。
- 対照: only-78=499/517・only-45=378・only-72=60・
  only-55=536/only-77=162。較正値は全て公表値と一致。

## 反映

- experiments/w129-f70-f82-set-level-predictions-k61-20261204/
  （README.md・w129diff.js・outputs 2 件）
- knowledge/items/K1627-f70-f82-set-level-predictions.md
- K1626 が最新アイテムのため K1627 は番号衝突なし（push 直前に
  最新 main を再取得して確認済み）。

## 備考

- diff-level（witness battery なし）のため K1627 では「観測」区別。
  集合恒等は CFG 非依存（w127）なのでその限りではない。
- generated/README の再生成（uv）はこの環境で実行不可のため
  ローカル実行まで据え置き（w128 と同じ扱い）。
- 次回候補: w130 CFG f=70..82 拡張（w128 手法の適用・
  dead 計数が w129 の diff-level 値と一致するかの検証）。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点
  UNKNOWN・verdict 不消費・WIN 行の裁定は chain owner 待ち。
