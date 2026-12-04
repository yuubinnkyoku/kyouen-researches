---
id: K1628
title: CFG f=70..82 ハーネス級確定: 8モード検証×2宇宙 全0違反・w129 死計数 13/13 一致・2p-family・3-冪・f=4-family の witness レベル collapse・f=70 は初の 25|k 型 B 型
kind: proposition
date: 2026-12-04
experiment: research/experiments/w130-cfg-70-82-harness-20261204/
relations:
  extends: [K1626, K1627]
  depends_on: [K1587]
---

## 手法

w128 の手順（CFG 導出規則 → 公表エンジンへのエントリ追加 →
8 モード検証×2宇宙）を f=70..82 に適用。w130.js = 公表 w128.js
（blob 79ebcd0f1e881494bb5b5352d6a94460d57ddf34）+ CFG 13 件のみ
（ロジック不改変・既存エントリ無変更）。2f+1 型衝突は窓 k≥f+1 が
k≤61 宇宙外のとき省略（w128 f=63/65/69 慣行）。

## 結果

- 26 ラン（13 f × k≤57/61）すべて: D_f 述語・refined/naive 形式・
  blocking rules・witness battery・構造・単調性・構成 = 0 違反、
  dead4 回帰 4,714 一致。
- 死計数は w129 の diff-level 値と 13/13 両宇宙で完全一致。
  f=70..82 がハーネス級に昇格（「観測」→ 機械確認）。
- **witness レベル collapse**（同一ハーネスでの d27/d34/d36/d45/d55
  参照実行により比較）:
  - D₃₄=D₇₄=D₈₂: killer sources s2:1418 b3:1313・slack 全て 0・
    collision 5:565・transfer AAA:1419 DAD:6002 完全一致
    （b83:0 は宇宙外不発火）。
  - D₂₇=D₈₁: s3:975・collision 7:444/19:160・transfer 分布同一
    （81 の拡張 partner 列で同一）。
  - D₆₈=D₇₆: s2:1253 b3:1057 b5:466・collision 0・transfer 同一
    （slack 17 vs 19 はともに 0・conflicts 137 vs ∅ はともに不発火）。
- **f=70 新構造**: slack {5,7} 深さ 2 が B 型 killer を初めて
  25|k 型として生成（k=25:6・k=50:10）。f=16/32/64/80 型の
  純ブロック型（f=80: blocks {3,5,11,17,41}、B 型ゼロ）との対比で
  「slack なし ⟹ B 型なし」を再確認。
- f=72: C(17) 134 発火（non-flag 103）・b73:0。
  f=36 の collision 73:0 は窓内（k≥37）だが不発火で、
  f+1 型衝突の最初の「窓内不発火」実例。
- PF 素数 71/73/79 はハーネス級でも dead=0（K1619 則の再確認）。

## エピステミック状態

- すべて有限完全列挙による機械確認（ハーネス級）。
- k≥81 宇宙では f=82 の b83・f=74 の 2f+1=149 の扱いに注意
  （w129 遅延分裂予測の検証時に省略慣行を見直す必要）。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点
  UNKNOWN・verdict 不消費・WIN 行の裁定は chain owner 待ち。
