# 2026-12-31 0633z fast-lane 宣言: search6@1e14 whale 実行 + パターン列挙による独立検証 (publish-then-execute)

前レーン: research/log/2026-12-31-0510z-fast-lane-absence-ladder-declaration.md (commit 96580bad)
および whale prep commit 2b4cdd34 (search6_1e14_chunk.js 検証済み出版 + 実行レシピ、
実行は次回ランへ引き継ぎ)。本レーンがその実行者を取得する。

## スコープ

- **(a) 引き継ぎレシピの実行 (素朴トラック)**: search6_1e14_chunk.js で
  16 分割 chunk 2..15 を順次実行 (各 1 回 295s 以内)。chunk 0+1 (s ≤ 1.25e13) は
  0510z ラン実行済み (1,041,254 candidates, 215,900 rows, F=6 系 mult の新規なし)。
  本レーンの chunk 2/16 実測: 520,632 candidates, 107,688 rows, 123s, F=6 系 0 行。
  マージ後 G1 (s ≤ 1e13 行が出版済み 1e13 出力と byte-exact) / G2 (初出一致) /
  G3 (新規 forced-mult 初出は combo_verify) を課す。
- **(b) パターン列挙による独立検証 (新手法)**: F=6 系 11 mults
  (35,49,70,98,105,126,140,147,175,189,196) の 1e13→1e14 不在拡張を、
  素朴な全候補因数分解 (8.33M candidates) と独立な経路で確認する:
  p=17 進行 (候補の本体) を mult ごとの S=0 パターン
  (v_17 ∈ {6..9} を max 指数 {6..9} のパターンに割当て、残り指数を列挙素数
  ≥41 と free 素数に分解) ごとに列挙し、進行 s² ≡ -8 (mod A) を漸進的 CRT で歩き、
  ヒット候補を engine の factorS で検証する。p ≠ 17 進行 (split p ≤ 1e4 の p^6) は
  既存 engine で直接、ギャップ素数 (1e4, 46415] は gap6_check.js で処理。
  検証: (i) 既知 span の単体テスト (mult=14 の 17^6 構造 span で A 再構成)、
  (ii) 1e11 スケールで素朴スキャン (17 進行) とパターン法の全 span 集合一致、
  (iii) 1e13 でパターン法が出版済みの「不在」を再現。
- **(c) gap6_check.js @ 1e14 + gap6_crosscheck.js @ 1e14**: ギャップ素数
  (1e4, 46415] (K8280 erratum の正しい pbound) の (c, p) 正方形列挙と
  Hensel root 経路の相互検証。
- 出版: (a)(b) を 2 つの独立列挙として記録 (K8280 の先例形式)。
  マージ行ファイル (~1.9M rows, >100MB) は repo に入れず分析のみ出版。

## 重複回避

- 11×11 battery lane / 長期レーンの成果とは独立 (three-row-q4 系の search6 延長)。
- F=6 @ 1e14 は 0510z 宣言の stretch (c) と同一物で、0510z ランは実行を
  本レーンへ引き継ぎ済み (commit 2b4cdd34)。並走 fast-lane は本宣言を参照して
  重複回避すること。
- K 番号は仮番号運用 (出版時に空き再確認)。

## エピステミック状態 (不変)

11×11 空盤 UNKNOWN。verdicts 不消費・全行 adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権。check.py/build.py 未実行 (PC 到達不可・
scheduled task)。生成領域は不編集 (items/experiments/log のみ追記)。
