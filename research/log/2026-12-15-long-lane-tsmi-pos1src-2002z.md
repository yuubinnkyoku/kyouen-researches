# 2026-12-15 long lane 2002z: TSMI-POS1SRC (K2425)

## やったこと

- 最新 main を取得: 並走レーンが K2422（TSMI-MASKGEO・
  19:59Z・K2416(a)/K2419(d) 決着）を出版済み。残る
  census 内課題は K2419(a)（pos_1 の OOS 価値の源泉）と
  K2416(d)（closed 残差 per-pair 試行）だった。
- K2419(a)＝K2422(a) に着手: 出版 K2422 kit
  （xc_maskg.py・sha256 88f3384c…）を GitHub から byte
  完全一致で再取得し、part AA（POS1SRC）のみ追加。
- 実行中に並走レーンが K2423（D4D-ODD-SYM・20:02Z）と
  K2424（TSMI-MSKGEO・20:06Z・K2416(d)/K2417(c)(d) 決着）
  を出版。K2424 item を読んで重複なしを確認（本 kit は
  pos_1 単独 OOS 価値の分離で K2424 の cell targeting/
  mask 分離とは非重複）。push 直前スキャンで K2425 へ
  再採番。

## 主結果（K2425 item 参照）

1. pos_1 の単独 OOS 価値は fold 分割依存（−85/−440/
   +200/+76）で、K2419 の「新規 pick は pos_1 に集中」
   は train-argmin 現象と確定。
2. 浮上の過半（54〜57%）は c13 index 順の tie-breaking
   artifact（zero train margin・pos_2 が 63〜73% を
   同点敗北）。zero-margin switch の OOS 寄与はほぼ 0。
3. 頑健に OOS 正な第 6 変種は neg_32 のみ（+19/+135/
   +42/+96・全 K 正・全 switch が strict margin）。
4. switch cell 人口は近距離・高 gcd・広バンド（約
   1,011〜1,119 ペア・closed 83〜87%）で K2422 mask 幾何
   と同一の (d2,wk) 平面構造。

## 検証・出版

- XCPOS1_OK checks=5,283,328 failures=0・3 回
  byte-identical（run log sha256 6cbea6b2…・JSON
  ade7bdca…・stderr 空・~32s/run）。
- kit `research/experiments/n11-tsmi-pos1src-2002z-
  20261215/`（12 ファイル: MANIFEST-sha256・README.md・
  scripts/xc_pos1.py 228,635B・output/xcpos1-log.json
  223,521B + run{1,2,3}.{log,err}）。
- 出版 2 コミット: (1/2) output 7 ファイル・(2/2) kit
  本文 + README + MANIFEST + K2425 item + session log
  2002z + K2419/K2422 item 決着マーカー。
- fetch-back は git blob SHA 照合。

## エピステミック状態

- 全測定は同一 229 合成 census の証明会計。**11×11
  空盤は UNKNOWN（不変）**・verdicts 不消費・check.py/
  build.py 未実行（repo checkout なし・慣例開示）・
  mount 不可（scheduled task 実行）。
- 開発中バグ 1 件（AA name pin で即検出・誤 PASS なし）:
  c13 index 11 を neg_32 と誤記。

## 次回レジューム

1. K2424(b)＝K2425(b): key 細分化掃引（(dm2,d2,wk) に
   第 4 特徴を加えた key の OOS 測定・empty group 増加
   とのトレードオフ・census 内測定可能）。
2. K2425(c): neg_32 の価値の源泉の深掘り。
3. 実 df-pn 局面での再フィットは mount 必須で残置
   （K2416(c)/K2417(b)/K2418(b)/K2422(b)/K2424(a) と
   統合）。
4. 並走活発（push 直前 HEAD 再取得 + K 番号スキャン・
   **K2425 は本セッション使用済み・次は K2426 以降**・
   同窓レース時は後出版が改番・マーカー item は push 時
   点の最新を再取得）・KNOWLEDGE.md read-modify-write
   注意・push_files は 1 ブロック内で最後・fetch-back は
   git blob SHA 照合。
5. 11×11 空盤は UNKNOWN 維持。
