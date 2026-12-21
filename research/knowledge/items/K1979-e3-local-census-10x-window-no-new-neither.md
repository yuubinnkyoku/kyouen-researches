---
id: K1979
title: "E3消極的結果+10×窓完全点センサス: (1) 95候補分岐の全パターン局所合同式（756割当・808リフト・混合600）がすべて可解で、局所合同式障害ではどの候補もneitherから排除できない（K1978 S1/S2/S3により構造的必然、neitherは大域Pell軌道問題）。(2) 10×窓 |w| ≤ 330736960, |r| ≤ 440000000 で95候補の全整数点を完全列挙（総16,992,208反復・5チャンク）: 総412点 = main 180 / flip 180 / both 48 / neither 4 / beyond 4。新規neither点ゼロ（窓内neitherはpos(89,17)の既知4点 (±55,±219) のみ）。beyond-box新点はpos(8753,850)の (±30051618,±152612263) 4点のみ（main 2+flip 2、in-box点 (±7731468,±39263005) と別軌道のmixed）。census較正 mm=rm=0 全95分岐・iter==est 全一致・補題Rと被覆単位割切り性 全点合格"
kind: computation
status: computed
topics: [circle-4, branch-structure, census, flip-dichotomy, quartet, pell-equation]
aliases: [local solvability census negative result, 10x window point census, no new neither points, pos(8753,850) beyond-box points]
relations:
- type: extends
  target: K1977
  note: K1977の1×box全列挙を10×窓へ拡張。窓内neitherはpos(89,17)の4点のみで変わらず、原理可能95分岐の残り94分岐の窓内neitherは0（K1977の109分岐box内0の10倍窓での強化）
- type: verifies
  target: K1978
  note: S3/S1/S2の構造的局所可解性（mod aL・mod odd(bL)・mod C²）が95候補の全混合リフト600/600で成立することを確認。T4'の15不可能分岐を除く95候補の選別が探索の全前提
- type: related
  target: K1947
  note: census較正: 発見main有効in-box点がcensus 336キーと全95分岐で完全一致（forward mm=0）、逆にcensusキーが全て発見点に含まれる（reverse rm=0）。E2の1×box全列挙（220/220/116/4）との差し引きクロスチェックも一致
artifacts:
- path: research/experiments/e3-neither-patterns-20261209/scripts/e3_neither_patterns.js
  role: verifier
  note: searchステージ（10×窓完全点列挙: 二次合同類+増分フィルタ（mod 64,63,65,11,13,17,19,23 の8重プレフィルタ）、点ごとにon-branch・補題R・被覆単位割切り・main/flip/both/neither/beyond分類、census較正・iter==est台帳）。TOTAL_BAD=0、2回実行byte-identical
- path: research/experiments/e3-neither-patterns-20261209/output/run1/search-1.log
  role: log
  note: 5チャンクの完全列挙ログ（点ごとの分類行つき）。chunk計: 8/52/24/44/284点、合計412点
- path: research/experiments/e3-neither-patterns-20261209/README.md
  role: derivation-record
---

# E3 局所可解性センサスと10×窓完全点センサス（K1979）

## 概要

第19セッションの2つの計算結果。いずれも**有限計算（computed）**で、
全称命題ではない。K1978の構造補題が全称側を担う。

## 1. 局所可解性センサス（消極的結果）

95候補分岐（T4'で15不可能分岐を除いた残り）について、パターン分解
（K1978）で得られる全パターンのPell方程式 X² − 4aL·bL·C²·t² = N_β の
局所合同式 x² ≡ N_β (mod m)（m = 4aL·bL·C² の各素因数冪）を全列挙:

- 割当 756（95分岐 × 2^k パターン、k=被覆単位数 2..5）
- リフト 808（v₂(C)=1 の分岐は β と β+odd(C) の2リフト）
- うち混合（≠純粋main/純粋flipパターン）600

**結果: 全808リフトが局所可解**。一つも素因数冪で障害が出ない。
K1978 S1/S2/S3により、mod aL・mod odd(bL)・mod C² は構造的に常に可解で、
センサスの残りの素因数冪でも障害なし。**局所合同式で neither を
排除できる候補分岐は存在しない**。neither の有無の判定は大域問題
（Pell軌道の整数点の存在）に残る。

## 2. 10×窓完全点センサス

窓 |w| ≤ 330,736,960, |r| ≤ 440,000,000（E2のboxの各辺10倍）で
95候補分岐の分岐方程式の全整数点を完全列挙
（二次合同類 + 増分フィルタ、総16,992,208反復、5チャンク:

| チャンク | 分岐数 | 反復 | 点数 | main | flip | both | neither | beyond |
|---|---|---|---|---|---|---|---|---|
| 1 (pos(37,1)) | 1 | 5,349,940 | 8 | 2 | 2 | 4 | 0 | 0 |
| 2 | 13 | 3,798,026 | 52 | 22 | 22 | 8 | 0 | 0 |
| 3 | 6 | 1,598,170 | 24 | 12 | 12 | 0 | 0 | 0 |
| 4 | 10 | 3,965,870 | 44 | 18 | 18 | 8 | 0 | 0 |
| 5 | 65 | 2,280,202 | 284 | 126 | 126 | 28 | 4 | 4 |
| **計** | **95** | **16,992,208** | **412** | **180** | **180** | **48** | **4** | **4** |

### 主な観察

- **新規neither点ゼロ**。窓内neitherは pos(89,17) の既知4点 (±55,±219)
  （K1977）のみ。原理可能な残り94分岐の10×窓内neitherは0。
- **main = flip = 180**: 全点集合の r→−r 対称性（分岐方程式が r² で
  main/flipを入れ替える）と整合。
- **beyond-box新点**: pos(8753,850) の (±30051618,±152612263) の4点
  （main 2 + flip 2）のみ。1×box内点 (±7731468,±39263005)（census 2キー、
  main+flip mixed）とは別の軌道。beyond点が1×boxの外・10×窓の内に現した
  初めての分岐。
- **census較正**: forward（発見main有効in-box点 ∖ census）mm=0、
  reverse（census ∖ 発見点）rm=0、全95分岐で合格。
  iter==est（floorDiv台帳）全分岐で一致。
- **クロスチェック**: in-box 408点から15不可能分岐のcensus点152点
  （main 42 + flip 42 + both 68）を差し引くと E2 の 1×box 全列挙
  （main-only 220 / flip-only 220 / both 116 / neither 4）と完全一致。
- **quartet/family構造**: pos(89,17) のboth点 (±225492,±897804) は
  neg(46804,28013) のboth点 (±1321767,±897804) と r 値を共有、
  pos(21865,3074) のboth点 (±225492,±995923) と w 値を共有
  （10×窓で初めて現れた遠距離の点の族構造）。

## エピステミック状態

- センサス2件とも有限計算（computed）。窓外（|w| > 330736960 ∨
  |r| > 440000000）のneither軌道の有無は open。
- 「局所可解性で排除できない」は95候補×全パターンの有限完全列挙に
  よる消極的結果（全称主張ではないが、パターン分解の漏れ無性
  （K1978）により候補パターンは列挙済み）。
- 11×11 空盤は UNKNOWN（本項目は消費しない）。
- check.py/build.py 未実行（repo checkoutなし・パソコン到達不可・慣例開示）。

## 次の課題

- neither の大域判定への転化: パターンごとの Pell方程式
  X² − 4aL·bL·C²·t² = N_β の解存在（局所可解でも大域不溶はあり得る）。
  pos(89,17) は大域可解の実例。小さいCの候補（pos(37,1) C=36、
  neg(25,13)…はT4'で不可能に昇格、neg(29,17)も不可能）から
  C=36・72近傍の候補で Pell軌道の直接構成。
- pos(8753,850) の第2軌道（beyond点）の意味: 1×box外のmixed軌道の
  一般則（どの分岐がbox外に点を持つか）。
- beyond-box探索の拡張（100×窓等、反復は窓比でなく√比で増える）。
