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
- path: research/experiments/2d-colfull8-mirror-slope-1555z-thirdparty-xcheck-1730z-20261212/README.md
  role: verification
  note: 第三者検証（1730z・1400z長期レーン）: battery 13/13（2コンテナ）・出版出力12面一致・K2170 独立数学検証 3,041,460 quad 0 不一致・(7,13) 事前計算 212,940 エントリ直接照合・(7,13)@21 sym 全再実行 27 フィールド一致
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

## 第三者検証（2026-12-12 1730z・1400z長期レーン）

kit `2d-colfull8-mirror-slope-1555z-thirdparty-xcheck-1730z-20261212`
（**XCHECK_C8_OK・全軸 PASS・0 BAD**）:

- **X1 輸送**: 親キット22ファイルの sha256 が MANIFEST と全一致
  （~17:12Z コンテナリセットを挟む2コンテナで確認）。
- **X2 battery 再実行**: 出版 battery.sh をそのまま再実行し
  **BATTERY_OK 13/13**（2コンテナとも）。当方 colfull8 出力12面は
  出版 d_*.json と ms 以外全フィールド完全一致。
- **X3 コードレビュー（colfull6 vs colfull8 全差分）**: 発火位置同一性
  （Case A/B とも最終点配置時に発火 = colfull6 トリガー位置）・F の
  スナップショット/復元の三つ組単位完全性・Case A/B の網羅
  （addSingleF=pair→single / activatePairs=single→pair 両順）・
  同列 slope スキップ=[2,2]→補題S。**seed モードは非バグと実証**
  （三つ組シャッフルは内部昇順 i<j<k を保存 → pairIdx 常に定義・
  seed=777 で fRej=303,952/pRej=43,705 が seed=0 出版値と完全一致）。
- **X4 K2170 独立数学検証（第3実装・エンジンコード非共有）**: 生の
  4×4行列式（x²+y²,x,y,1・第4行3×3小行列式展開・整数厳密）による共円
  判定と README 変換式の共線判定の同値性を (3,6)/(5,10)/(7,13) の
  **全 [2,1,1] 四点組 3,041,460 個**で検査 → **不一致 0**。
- **X4b 事前計算の直接照合**: colfull8.js に1行（precompute 直後の
  stash・precompute コード不改変）を挿入した probe で抽出した (7,13) の
  **forbid 212,940 エントリ・既約 slope 212,940 分数**が独立計算
  （Python Fraction）と全一致（bad_mask=0・bad_slope=0）。
- **X5 (7,13)@21 sym 本番再実行**（フルCPU・137,025ms）: 出版
  v8s_7x13_21.json と **ms 以外全27フィールド完全一致**（nodes
  2,354,704・checks 13,147,567,051・fRej 48,402,375・pRej 5,409,145・
  slopeChecks 158,478,085・forbidOrs 1,001,821,548 等）。
- **所見（非阻害）**: slope 衝突キー slopeN*64+slopeD の単射性は
  slopeD ≤ a−1 ≤ 63 すなわち **a ≤ 64** で保証。出版使用範囲（a ≤ 7）は
  無影響。将来 a > 64 の盤面で使う場合はキー幅拡張が必要
  （b ≤ 31 は README 既述）。

tree-preserving は同一コンテナ battery 13/13（2コンテナ）＋出版出力
12面一致＋(7,13) 全再実行＋コードレビューの4重確認となった。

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
