# 2026-12-18 n11 closed-groups stragglers assembly (1100z long-lane)

## Session context

- 11x11 空盤: **UNKNOWN 不変**。verdicts は不消費 (adoption-pending
  scratch、WIN/LOSS adjudication は chain-owner only)。
- PC 到達不能 (scheduled task): mount / bank / 実測なし。public main の
  データのみから assembly + audit。
- 前回 (1000z, commit e9a139cc) まで: kit-5 (14161/14171/34197
  dup-rows 10行) publish 済み・fetch-back verified。閉じた組 (closed
  groups) の網羅的 assemblability survey が途中であった。

## 今回の成果

### 1. closed-groups 網羅 survey (158行全数)

0830Z closed-groups registry (b05ecb55..., 79 keys x 2 rows = 158行) を
0700z refresh 後の public ledger (3197行) と published kit CSV 5本
(0900z kit-4: 14165/14170, 1000z kit-5: 14161/14171/34197) に対して
全数照合した。結果 (machine-checked, kit audit A5):

- ledger 済み: 132行
- published CSV 済み (次回 refresh で消費): 20行
- **どちらにも未登場 (stragglers): 6行**
  - 14171 r2777, 34197 r3058, 18683 r6675/r6701/r6717/r6723

### 2. stragglers 6行の assembly kit を publish

`research/experiments/n11-closedgroups-stragglers-assembly-1100z-20261218/`

- output/results-gate-14171.csv (r2777), results-gate-34197.csv
  (r3058), results-gate-18683.csv (r6675/r6701/r6717/r6723)
- 全6行が二重の公開証拠と node-exact 一致:
  (1) 0830Z closed-groups 行 (PASS node-exact gate+third),
  (2) 同 key の ledger partner 行 (verdict/nodes/cap/third 全同一)。
  partner: r2777<-r5911(14168), r3058<-r1175(34263),
  r6675<-r1964(16686), r6701<-r6810(19299), r6717<-r6927(20423),
  r6723<-r6869(20417)。census .done でも三重確認 (A1)。
- 全6行 verdict=2 (LOSS at cap 15M), third identical, two_impl=1。
  WIN/LOSS conflict ゼロ。
- **51 PASS / 0 FAIL, exit 0, 3回実行 byte-identical。**

### 3. assembly lane EXHAUSTED の機械的確定

A5 audit が 132+20+6=158 の disjoint partition を pinned inputs のみ
から機械検証。closed-groups 由来の assembly は本 kit で枯渇。残る
未計測 lane 行の key は mount 側 probe-worklist (202992f5...) のみで
public に存在しないため、新たな key 付き公開証拠がない限り assembly
は不可能、を survey-summary.txt に明示。

## Projections (次回 ledger refresh が未消費 CSV 全部を消費後)

- 14171: 2/56 -> 7/56 (4W/3L), win_hit 不変
- 34197: 2/56 -> 4/56 (2W/2L), win_hit 不変
- 18683: 2/58 -> 6/58 (1W/5L), win_hit 不変
- ledger total: 3197 -> 3224 行 (5160:+1, 0900z:+10, 1000z:+10,
  本kit:+6)

## 教訓・備考

- closed-groups-0830z.csv は cleanup でローカル喪失後に本文再現で
  復元。r1751/r7904 の2行の status に "(gate+exact)" という転写混入が
  あったため sha 不一致 (8a0458f6...) -> 正しくは "(gate+third)" に
  修正し published pin b05ecb55... と byte 一致を確認。A0 pin が
  最速の検出器であることを再確認。
- ledger 列 index (decisive_cap=7, decisive_nodes=8) と
  class-health 列 index (win=6, loss=7) の取り違えを初回実行が
  検出 (21 FAIL) -> 修正後 51 PASS。script bug は実行で潰す。

## 次回への引き継ぎ

- **最優先: ledger refresh** (0700z refresh kit の
  public_ledger_refresh.py)。未消費 CSV は 7本: 5160, 14165, 14170,
  14161, 14171, 34197 (kit-5), 14171/34197/18683 (本 kit)。539KB
  ledger CSV の push は readFull chunked + 2-commit split を想定。
- assembly lane は closed-groups 由来で枯渇。次の価値は (a) ledger
  refresh の実行, (b) mount 復帰時の key 付き公開証拠の追加, (c)
  coordinator が選ぶ certificate 候補への計算集中。
- 11x11 空盤は UNKNOWN のまま。本 kit の verdict 値は行単位の df-pn
  結果であり盤面勝敗ではない。
