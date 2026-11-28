---
id: K1386
title: 小q幾何盤の完全Grundyスペクトラム 6盤 — PG(2,3)/AG(2,3)/AG(2,4)/PG(2,4) s=2,s=3/AG(2,5) s=2 (g(∅) と maxG の系列埋め)
kind: computation
status: computed
topics: [grundy, geometry, finite-geometry, small-q-series]
aliases:
- complete Grundy spectra of PG(2,3) s=2, AG(2,3) s=2, AG(2,4) s=2, PG(2,4) s=2/s=3, AG(2,5) s=2
- small-q geometry board Grundy table filling
relations:
- type: extends
  target: K1368
  note: PG(2,q) s=3 系列の小q側 (q=4) を埋め、g(∅)=1 (q=5,7 と一貫) を確認。
- type: extends
  target: K1361
  note: PG(2,5) s=3 と系列接続 (g(∅)=1 同一)。K1383 レジューム次候補⑤の PG(2,4) 側。
- type: extends
  target: K1338
  note: AG(2,q) s=2 系列の q=3,4,5 側を埋め (q=7 と系列接続)。
- type: related
  target: K1354
  note: AG(2,q) s=2 最大 Grundy 系列 1,1,2,2,3 の q=5 を確定。
- type: depends_on
  target: K1298
  note: パリティ定理の予測 (一様パリティ盤は G∈{0,1}・混在盤は G≥2) が6盤全部で成立。
- type: related
  target: K1336
  note: AG(2,5) s=2 の G=2 は 4-キャップ 3000 個 (6500個中) で機構一致。
- type: related
  target: K1372
  note: PG(2,4) s=3 の terminal 360/11480 と K1370 census の較正。
- type: related
  target: K1382
  note: PG(2,4) s=2 の terminal = 超楕円 168 個 (キャップ側の古典計数と一致)。
artifacts:
- path: research/experiments/smallq-geometry-grundy-spectra-20261128/README.md
  role: document
- path: research/experiments/smallq-geometry-grundy-spectra-20261128/out/js_results.json
  role: data
- path: research/experiments/smallq-geometry-grundy-spectra-20261128/out/py_results.json
  role: data
- path: research/experiments/smallq-geometry-grundy-spectra-20261128/scripts/grundy.js
  role: solver
- path: research/experiments/smallq-geometry-grundy-spectra-20261128/scripts/grundy.c
  role: solver
- path: research/experiments/smallq-geometry-grundy-spectra-20261128/scripts/grundy.py
  role: solver
- path: research/experiments/smallq-geometry-grundy-spectra-20261128/scripts/cross_check.py
  role: verifier
- path: research/experiments/smallq-geometry-grundy-spectra-20261128/scripts/characterize_g2.py
  role: solver
- path: research/experiments/smallq-geometry-grundy-spectra-20261128/out/characterize_g2.txt
  role: data
scope: 6盤 (n≤25点) の全安全局面の完全列挙DP。有限全数。一般qへの外挿なし。
evidence: publish-then-execute (宣言 b58aaa99・HEAD pin 84006a12・宣言前scratch開示・
  事前登録値と fresh 再実行が byte-identical)。3独立実装 (Node フルDP・
  zig cc 0.13.0 C フルDP (toolchain pin d45312e6)・Python 独立盤構築
  (JS盤fileと6/6 byte一致) + n≤21 フルDP + AG(2,5) DFS列挙DP) の全盤全セル一致。
  較正アンカー5件 (K1300/K1370 の 234/54/120+48・K1372 の 360+11480・
  古典 hyperoval 168) 完全一致。K1298 予測6/6 成立。design 検査 fail-closed。
---

# 小q幾何盤の完全Grundyスペクトラム 6盤

## 定義

盤 = PG(2,q) または AG(2,q) の点集合。安全 = 全直線が ≤ s 点。プレイヤーは
交互に石を置き、置いた後に安全であることが合法条件。合法手がない者が負け
(通常プレイ)。Grundy 値 = 子の mex。terminal = 極大 safe 集合。
2^n 全局面の完全DP (n≤25)。

## 主表 (有限全数)

| 盤 | s | totalSafe | g(∅) | maxG | G ヒストグラム | terminals (サイズ:個数) |
|---|---|---|---|---|---|---|
| PG(2,3) | 2 | 560 | 0 | 1 | G0:313, G1:247 | 4:234 |
| AG(2,3) | 2 | 172 | 0 | 1 | G0:91, G1:81 | 4:54 |
| AG(2,4) | 2 | 1,793 | 0 | 1 | G0:1009, G1:784 | 4:120, 6:48 |
| PG(2,4) | 2 | 5,048 | 0 | 1 | G0:2899, G1:2149 | 6:168 |
| PG(2,4) | 3 | 180,058 | **1** | 1 | G0:89799, G1:90259 | 7:360, 9:11480 |
| AG(2,5) | 2 | 16,426 | 0 | **2** | G0:5401, G1:8025, **G2:3000** | 5:600, 6:1000 |

サイズ別 G 分布の全表はキット out/js_results.json (3実装全セル一致)。

## 系列への接続 (観察・外挿なし)

- **PG(2,q) s=3 の空盤**: g(∅)=1 が q=4 (本項)・q=5 (K1361)・q=7 (K1368)
  で成立。q=4 では G 分布がサイズごとに純粋交互 (偶サイズ G0・奇サイズ G1)。
- **AG(2,q) s=2 の空盤**: g(∅)=0 が q=3,4,5 (本項)・q=7 (K1338 k=0 行)・
  q=9 (K1354 k=0 行) で成立。
- **AG(2,q) s=2 の最大 Grundy**: q=3,4 → 1・q=5 → 2 (本項)・q=7 → 2 (K1338)・
  q=9 → 3 (K1354)。G=2 は q=5 では 4-キャップ 6500 個中 3000 個
  (K1336 の「子に G0/G1 混在」機構と整合)。
- **PG(2,4) s=2**: terminal は超楕円 168 個のみ (古典的 PG(2,4) hyperoval
  計数と一致・5-キャップ 1008 個はすべて非極大 G=1)。

## K1298 パリティ定理の適合

極大サイズ一様偶 (PG(2,3) 4 / AG(2,3) 4 / AG(2,4) 4,6 / PG(2,4) s=2 6)・
一様奇 (PG(2,4) s=3 7,9) の5盤は G∈{0,1}。混在盤 AG(2,5) s=2 (5,6) は
maxG=2。予測どおり (宣言で事前登録)。

## AG(2,5) s=2 の G=2 特徴付け (addendum・2026-11-28)

宣言 `225c2396` (publish-then-execute・事前登録値と fresh 実行完全一致)。
全 6,500 個の 4-キャップ C について (characterize_g2.py・全数):

- **AG(2,5) の全 4-キャップは 6-キャップへ拡大可能** (max5only=neither=0)。
- **三分類: both (極大5-キャップ拡大 ∧ 6-キャップ拡大) = 3,000・
  6only = 3,500。**
- **G(C)=2 ⟺ both** (DP ground truth と 6,500/6,500 一致・不一致 0)。
  both は「子に G=0 (極大5-キャップ) と G=1 (非極大5-キャップ) が混在」
  そのもの (K1336 機構の全数確認)。
- 6only の 4-キャップは子がすべて非極大 (G=1) なので **G=0**。
- 6-キャップは全て極大・非極大 5-キャップは全て 6-キャップへ拡大可能
  (サイズ別表 size5 {G0:600, G1:6000} と整合)。

## 限界

- 6盤の有限全数のみ。PG(2,5) s=4 (31点) や PG(2,5) s=2 などは本項の対象外
  (2^31 スケール・長期レーン)。
- 標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全closure class は全時点 UNKNOWN・verdict 不消費 (bookkeeping のみ)。
