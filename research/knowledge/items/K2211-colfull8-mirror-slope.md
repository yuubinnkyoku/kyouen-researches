---
id: K2211
title: "colfull8 mirror-slope pruning: K2170 ミラー積共線補題による [2,1,1] 円のトリガー除去（F-mask + slope collision）——発火位置が colfull6 と同一のため tree-preserving、検証バッテリー14/14 完全一致（差分6面×2モード + (7,12)@21 sym 482,487n + (7,13)@21 sym 2,354,704n・全フィールド一致）・トリガー走査 3.72x 減・同一コンテナ速度 1.45〜2.39x"
kind: computation
status: computed
topics: [circle-4, collinear-4, 2d-grid, engine, column-full, pruning, mirror-product, pair-sum, complete-enumeration]
aliases: [colfull8, mirror-slope pruning, F-mask, slope collision, 211 trigger removal, tree-preserving pruning]
relations:
- type: uses
  target: K2170
  note: "K2170（2+1+1 ミラー積共線補題・全称）をそのまま実装に落とした。[2,1,1] 型4点組は同列2点を含むためグリッド上共線になり得ず、禁止 ⟺ 共円 ⟺ 変換後共線が厳密。変換値 u(c,z;s)=z(s−z)−c² と既約傾き分数を起動時に事前計算。"
- type: extends
  target: K2185
  note: "colfull6（トリガーフィルタ+第1列flip）の後継。colfull8 は [2,1,1] をトリガーから除去し F-mask（Case A）と slope collision（Case B）で同じ位置の同じ枝を刈る。探索木が同一のため noflip/sym の nodes・sumPruned・symPruned・witness は colfull6 と厳密一致（14/14）。"
- type: related
  target: K2195
  note: "K2195 が未解決（次回候補）として残した「対称性以外の軸: K2170 ミラー積共線補題の枝刈り実装」の実現。対称性軸の収益は ≤2% だったのに対し、本項はトリガー走査 3.72x 減・速度 1.45〜2.39x（同一コンテナ）。"
artifacts:
- path: research/experiments/2d-colfull8-mirror-slope-1555z-20261212/README.md
  role: proof
  note: 設計・健全性議論・検証バッテリー14/14・速度測定の全体記録
- path: research/experiments/2d-colfull8-mirror-slope-1555z-20261212/scripts/colfull8.js
  role: code
  note: colfull8 エンジン（F-mask + slope collision・tree-preserving）
- path: research/experiments/2d-colfull8-mirror-slope-1555z-20261212/output/battery.txt
  role: data
  note: 差分12run + (7,12)@21 + (7,13)@21 の比較表（全行 MATCH=True）
- path: research/experiments/2d-colfull8-mirror-slope-1555z-20261212/output/v8s_7x13_21.json
  role: data
  note: (7,13)@21 sym UNSAT 2,354,704n・sumPruned=602,807,064・symPruned=140（colfull6 出版値と全フィールド一致・速度比較の基準run）
scope: >-
  曲線4点ゲーム（q=4）2D格子の列満杯完全探索エンジンの枝刈り。
  tree-preserving（木一致）は14 run の機械的観測＋発火位置同一性の紙議論。
  速度比は実行条件依存の観測値（全称主張しない）。verdict 値は colfull6
  出版 run と同一（新規 verdict なし）。11×11 空盤には影響しない。
---

## 主結果

### 1. 設計（K2170 の列満杯実装）

colfull6 のトリガーマスクは (7,13) で [2,1,1] 円 17,317/25,798 kept quad
（走査項の過半）を占める。colfull8 はこれを除去し:

- **F-mask（Case A）**: 列 c1 のペア (y,y')（s=y+y'）と単点 (c2,za) が
  両方配置された時点で、各列 c3（≠c1,c2）に「変換点が共線になる高さ
  z」のビットマスク（放物線 z(s−z)=T の根・高々2個）を事前計算表から
  OR 累積。候補点は1回の AND で棄却。
- **slope collision（Case B）**: 候補が自分の列のペアを完成させる時点で、
  既配置各単点の変換傾き (u2−u1)/(c2−c1)（既約分数・事前計算）を
  調べ、異なる列の2単点が同傾きなら棄却。
- 両判定とも禁止4点組の最後の点が置かれた瞬間に発火 = colfull6 トリガーの
  発火位置と同一 → **探索木は noflip/sym 両モードで colfull6 と完全一致**。
  F は点配置ごとにスナップショット保存・復元し DFS パスの純関数。

### 2. 検証バッテリー 14/14（kit `2d-colfull8-mirror-slope-1555z-20261212`）

- 差分6面×2モード（(3,6)/(3,7)/(3,9)/(3,11)@9・(5,10)/(5,11)@15）:
  nodes・sumPruned・symPruned・status・witness 全フィールド一致。
  SAT 3面は witness 一致 + 両 ablib 述語 verified=true。
  (3,6)@9 は [1,1,1,1] quad が 0 個 → ミラー系単独で colfull6 と同一木。
- a=7 スケール: (7,12)@21 sym 482,487n・(7,13)@21 sym 2,354,704n
  （sumPruned・symPruned も含め colfull6 出版値と完全一致）。

### 3. 速度（観測）

- 同一コンテナ比較: (5,10)@15 sym 1.45x・noflip 1.64x・(5,11)@15 sym
  2.39x・noflip 1.69x（colprof5 ジョブと CPU 分割の条件で両エンジン並走）。
- クロスマシン参考値: (7,12)@21 55,600ms → 24,810ms・(7,13)@21
  485,924ms → 291,212ms（本 run は CPU 分割条件のため見かけ上小さめ）。
- トリガー走査回数 checks: (7,13) で 48,886,795,245 → 13,147,567,051
  （3.72x 減）。[2,1,1] はトリガー項の 67.1%（走査換算ではより大きい）。

## エピステミック状態

- tree-preserving: 14 run の機械的観測（木が違えば nodes が変わる検出力）
  ＋設計上の発火位置同一性の紙議論。全称機械証明ではない。
- K2170 は全称・紙証明済み（機械検査 300,923 例 0 不一致は較正）。
- 速度比は条件依存の観測値。[1,1,1,1] 円・線はトリガーに残る
  （K2170 は4異列に適用不可）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。check.py/build.py
  未実行（repo checkout なし・慣例開示）。パソコン到達不可
  （scheduled task 実行）。

## 未解決（次回候補）

1. slope map の Int32Array スタンプ化（Map ハッシュ除去）と F-OR の
   c3>x 範囲限定の更なる最適化（あと1.2〜1.5x 見込み）。
2. [1,1,1,1] 円の類似削減: 4異列円には対ペア構造がないため K2170 不適用。
   列制限2次式の根ペア何らかの不変量があるか理論的検討。
3. colfull8 による (8,14)@24 列満杯 run（position(8) 下界）——本項の
   速度改善を実際の未確定エントリに投入。

## 再掃番注記（2026-12-12 1705z・高速レーン）

本項目は K2208 として出版された（commit b13a8ba1・2026-12-12T16:51Z）が、
同番号が main 先着の `K2208-q6-window-1e6-supply.md`（commit ecc8f342・
16:44Z・three-row q6 window・高速レーン）に使用済みだったため、AGENTS.md
のK番号規則（main 先着は変更しない・後着を再掃番）に従い **K2211 に
再掃番**した（旧ファイル `K2208-colfull8-mirror-slope.md` は削除・
K2170/K2195 の参照と 1555z log を更新）。内容は id とこの注記以外は
無変更。キット `2d-colfull8-mirror-slope-1555z-20261212` はK番号を本文に
含まないため無影響（grep 確認済み）。コミットメッセージ内の旧表記は
歴史的一次資料としてそのまま。
