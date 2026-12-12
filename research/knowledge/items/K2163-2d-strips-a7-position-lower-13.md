---
id: K2163
title: "a=7 ストリップ: position(7) ≥ 14（(7,12)@21 colfull5 UNSAT 964,973n + (7,13)@21 colfull6 sym UNSAT 2,354,704n の両完走・cap(7,12) ≤ 20・cap(7,13) ≤ 20）+ a=7 行の貪欲下限（b=8..15: 14,14,15,16,16,17,18,18）+ (7,7)@14 証人の剛性（7×12 盤で両立位置2・相互非両立）"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, strip-theorem, complete-enumeration, stabilization-length, explicit-witness, engine, greedy-construction]
aliases: [position 7 lower 14, cap 7x12 upper 20, cap 7x13 upper 20, colfull5 7x12, colfull6 7x13, a7 row greedy]
relations:
- type: extends
  target: K2160
  note: K2160 未解決③「a=7 ストリップ: position(7) ≥ 12（K2159）。列満杯完走の開始点 b の特定」への完全列挙による改善。position(7) ≥ 14（補題S紙下界12から+2）。position 系列 a=1..6 = 3,5,7,9,12,13（position(6)=13 は K2160 erratum）に続き、a=7 は ≥ 14（2026-12-12 1215z amend・(7,13)@21 UNSAT）。
- type: depends_on
  target: K2164
  note: "出版時の証拠 (7,12)@21 colfull4 UNSAT 662,046n は n=84 > 64 で word1 エイリアシング領域にあり不健全だった（2026-12-12 健全性監査で発覚）。本項の (7,12) 証拠は K2164 の健全エンジン colfull5 による再実行（UNSAT 964,973n・完走・timeoutなし）に置き換えられた。"
- type: depends_on
  target: K2185
  note: "(7,13)@21 の証拠 run は colfull6 sym（トリガーフィルタ+第1列反転正準制限）。健全性は K2185 補題A（木保存）・補題B（SAT/UNSAT 保存）の紙証明と noflip 5インスタンスの colfull5 出版値完全一致検証に依拠する。"
- type: uses
  target: K2159
  note: colfull4/colfull5 の補題S和刈り込み（O(1)ビットセット枝刈り）が (7,12)@21 の完走を可能にした。cap(7,12) の紙上界 min(3a,3b,a+2b−3,...) = 21 に対し、完全列挙で 20 に精緻化。
- type: uses
  target: K2162
  note: a=7 行の貪欲下限は K2162 の貪欲エキストラス法の空盤版（greedy_fresh）と (7,7)@14 埋め込み版（greedy_rect）で生成。修正版ハッシュ検証器（K2162 で正規化バグ修正済み）で b=12,13 の証人を独立検証。
- type: related
  target: K2156
  note: (7,7)@14 証人（cap(7,7)=14・三重独立確認）を 7×12 盤に埋め込んだ剛性観察: 両立位置2（7×7盤では0・飽和）で相互非両立。列構造の剛性が b 拡張で壊れない。
artifacts:
- path: research/experiments/2d-strips-a7-position-20261212/README.md
  role: proof
  note: 主張・決定性・剛性観察・TIMEOUT開示（出版時の一次記録・engine記述は当時のまま）
- path: research/experiments/2d-mask-aliasing-audit-20261212/README.md
  role: proof
  note: 健全性監査と (7,12)@21 の colfull5 再実行（964,973n・UNSAT・完走）
- path: research/experiments/2d-mask-aliasing-audit-20261212/scripts/colfull5.js
  role: code
  note: 健全エンジン（ceil(n/32) 語・n≤64 で出版 colfull4 と語割り当て同一・校正5件完全一致）
- path: research/experiments/2d-mask-aliasing-audit-20261212/output/cf5_7x12_21.json
  role: data
  note: (7,12)@21 UNSAT 健全完走記録（964,973n・sumPruned=191,008,670）
- path: research/experiments/2d-a7-position7-13-1215z-20261212/README.md
  role: proof
  note: (7,13)@21 UNSAT 完走の全体記録（colfull6 sym・健全性 chain・分岐構造検証）
- path: research/experiments/2d-a7-position7-13-1215z-20261212/output/v6s_7x13_21.json
  role: data
  note: (7,13)@21 UNSAT 完走記録（colfull6 sym・2,354,704n・timeoutなし）
- path: research/experiments/2d-strips-a7-position-20261212/output/a7row_greedy.txt
  role: data
  note: a=7行 b=8..15 の貪欲証人8件（両述語全検査・b=12,13は修正ハッシュ検証も）+ (7,7)@14埋め込み剛性プローブ
scope: >-
  曲線4点ゲーム（q=4）の2D格子ストリップ a=7 の容量と安定化位置。
  position(7) ≥ 14 と cap(7,12) ≤ 20・cap(7,13) ≤ 20 は完全列挙
  （(7,12)@21 colfull5・(7,13)@21 colfull6 sym の両 UNSAT 完走・
  下方遺伝）。貪欲下限は構成的証人。(7,12)@20 の colprof4 TIMEOUT は
  証拠不使用（開示のみ）。
---

## 主結果

### 1. position(7) ≥ 14（完全列挙・健全エンジン2世代）

- **(7,12)@21 UNSAT 完走**（colfull5・補題S和刈り+多語健全bitOf）:
  **964,973 nodes・729,620 ms・timeout なし**（2026-12-12 健全性監査
  キット output/cf5_7x12_21.json）→ cap(7,12) ≤ 20。
- **(7,13)@21 UNSAT 完走**（colfull6 sym・2026-12-12 1215z amend）:
  **2,354,704 nodes・485,924 ms・timeout なし**（kit
  `2d-a7-position7-13-1215z-20261212`・symPruned=140 は
  286 = 140+140+6 の分岐分解と一致）→ cap(7,13) ≤ 20。
- 下方遺伝で各 UNSAT@21 は T ≥ 21 をすべて排除。単調性で
  b ≤ 13 のすべてで cap(7,b) ≤ 20 → **position(7) ≥ 14**。
- 補題S紙下界は ⌈(3·7+3)/2⌉ = 12。完全列挙による改善は +2。
- position 系列: a=1..6 = 3,5,7,9,12,13（K2160・position(6)=13 は
  erratum）、a=7 ≥ 14。

### 2. a=7 行の貪欲下限（b=8..15）

| b | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| cap(7,b) | 14（確定） | 14（確定・K2180） | 16（確定・K2180 amend） | ≥16 | ≥17 | **∈[18,20]**（K2180） | **∈[18,20]**（本amend） | ∈[18,21] | ∈[18,21] |

- 空盤貪欲（300順序・決定的LCG）: b=8..15 で 14,14,15,16,16,17,18,18。
  全証人両 ablib 述語 C(T,4) 全組検査違反 0。b=12,13 は修正版
  独立ハッシュ検証でも違反 0。
- cap(7,12)・cap(7,13) の下限 18 と上界 20 のギャップは次回候補。

### 3. (7,7)@14 証人の剛性

7×12 盤への埋め込み（新35セル）で両立位置はわずか2で、2位置は
相互非両立（貪欲 T=15）。7×7 での飽和（compat=0・K2162 の飽和表）が
b 拡張でもほぼ維持され、列構造の剛性を示す。

## Amend（2026-12-12 09:3xZ・健全性監査 K2164）

出版時の本項証拠は colfull4（662,046n・2回実行一致）だったが、
**n=84 > 64 で bitOf の word1 ラップアラウンド・エイリアシングにより
不健全だったことが K2164 で発覚**（具体誤発火5件を実証・v4 は ~31% の
枝を誤刈り）。2回実行一致は決定性のみを示し健全性を示さない。
主張は健全エンジン colfull5 による完走（964,973n・UNSAT）で回復済み。
なお (6,12)@18 UNSAT（colfull5）が確定すれば K2165 の制限定理
により (7,12)@21 UNSAT は紙でも従属し二重証明になる。

## Amend（2026-12-12 1215z・(7,13)@21 UNSAT・position(7) ≥ 14）

- colfull6 sym（K2185）で **(7,13)@21 UNSAT 完走 2,354,704n**・
  485,924 ms・timeout なし・単回実行。
- cap(7,13) ≤ 20・**position(7) ≥ 14** に更新。貪欲表 b=13 は
  ∈[17,21] → ∈[18,20]（下限は K2180 の SAT@18 証人で 18）。
- (7,13)@21 は paper ルートなし（(6,13)@18 が SAT のため K2165
  制限定理不適用・slack=2 で K2166 パリティも不適用）——
  完全列挙が必要だった最後の未確定 b=13 エントリ。
- position(7) の確定には (7,14)@21 の SAT が必要（実行中）。

## エピステミック状態

- position(7) ≥ 14・cap(7,12) ≤ 20・cap(7,13) ≤ 20: 完全列挙
  （健全エンジン完走・厳密）。両 run とも単回実行開示。
- 貪欲下限: 構成的証人。全称主張ではない。
- (7,12)@20 TIMEOUT: 証拠不使用。
- (7,14)@21: 走行中。結果は本項に追記。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補）

1. (7,14)@21 列満杯完走（SAT なら position(7) = 14・UNSAT なら
   position(7) ≥ 15）。colfull6 sym で (7,13) の約2〜4倍の木と予想。
2. (7,12)@19/@20・(7,13)@19/@20 の完走（cap(7,12)・cap(7,13) の
   ∈[18,20] 確定）。
3. a=7 行 b=10..11 の UNSAT 完走による精確化（(7,10)@17 は
   cap(7,10)=16 を確定できる）。
