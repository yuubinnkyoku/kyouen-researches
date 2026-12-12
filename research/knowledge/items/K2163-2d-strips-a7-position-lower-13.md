---
id: K2163
title: "a=7 ストリップ: position(7) ≥ 13（(7,12)@21 列満杯 UNSAT 完走 662,046n・2回実行で nodes/sumPruned/checks 完全一致）+ cap(7,12) ≤ 20 + a=7 行の貪欲下限（b=8..15: 14,14,15,16,16,17,18,18）+ (7,7)@14 証人の剛性（7×12 盤で両立位置2・相互非両立）"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, strip-theorem, complete-enumeration, stabilization-length, explicit-witness, engine, greedy-construction]
aliases: [position 7 lower 13, cap 7x12 upper 20, colfull4 7x12, a7 row greedy]
relations:
- type: extends
  target: K2160
  note: K2160 未解決③「a=7 ストリップ: position(7) ≥ 12（K2159）。列満杯完走の開始点 b の特定」への最初の完全列挙による改善。position(7) ≥ 13（補題S紙下界12から+1）。position 系列 a=1..6 は 3,5,7,9,12,14（K2160）に続き、a=7 は ≥13。(7,13)@21 の列満杯完走が走行中で、SAT なら position(7)=13 が確定する。
- type: uses
  target: K2159
  note: colfull4 の補題S和刈り込み（O(1)ビットセット枝刈り）が (7,12)@21 の完走を可能にした。cap(7,12) の紙上界 min(3a,3b,a+2b−3,...) = 21 に対し、完全列挙で 20 に精緻化。
- type: uses
  target: K2162
  note: a=7 行の貪欲下限は K2162 の貪欲エキストラス法の空盤版（greedy_fresh）と (7,7)@14 埋め込み版（greedy_rect）で生成。修正版ハッシュ検証器（K2162 で正規化バグ修正済み）で b=12,13 の証人を独立検証。
- type: related
  target: K2156
  note: (7,7)@14 証人（cap(7,7)=14・三重独立確認）を 7×12 盤に埋め込んだ剛性観察: 両立位置2（7×7盤では0・飽和）で相互非両立。列構造の剛性が b 拡張で壊れない。
artifacts:
- path: research/experiments/2d-strips-a7-position-20261212/README.md
  role: proof
  note: 主張・決定性・剛性観察・TIMEOUT開示
- path: research/experiments/2d-strips-a7-position-20261212/scripts/colfull4.js
  role: code
  note: 列満杯完全探索（出版a6キットと同byte・(7,12)@21 UNSAT 2回実行）
- path: research/experiments/2d-strips-a7-position-20261212/scripts/greedy_fresh.js
  role: code
  note: 空盤ランダム貪欲（a=7行 b=8..15 の下限証人）
- path: research/experiments/2d-strips-a7-position-20261212/output/cf4_7x12_21.json
  role: data
  note: (7,12)@21 UNSAT 完走記録（662,046n・cf4_7x12_21_rerun.json が再実行・完全一致）
- path: research/experiments/2d-strips-a7-position-20261212/output/a7row_greedy.txt
  role: data
  note: a=7行 b=8..15 の貪欲証人8件（両述語全検査・b=12,13は修正ハッシュ検証も）+ (7,7)@14埋め込み剛性プローブ
scope: >-
  曲線4点ゲーム（q=4）の2D格子ストリップ a=7 の容量と安定化位置。
  position(7) ≥ 13 と cap(7,12) ≤ 20 は完全列挙（UNSAT@21 完走・
  2回実行で node 数完全一致・下方遺伝）。貪欲下限は構成的証人。
  (7,12)@20 の colprof4 TIMEOUT は証拠不使用（開示のみ）。
  (7,13)@21 列満杯完走は継続中（結果は追記・SAT なら position(7)=13）。
---

## 主結果

### 1. position(7) ≥ 13（完全列挙・2回実行一致）

- **(7,12)@21 UNSAT 完走**（colfull4・補題S和刈り+健全bitOf）:
  1回目 662,046 nodes・224s。2回目（決定性確認）も
  **nodes=662,046・sumPruned=128,095,986・checks=16,791,448,957
  が完全一致**（timeout なし）。
- 下方遺伝で UNSAT@21 は T≥21 をすべて排除 → **cap(7,12) ≤ 20**。
  単調性で b ≤ 12 のすべてで cap(7,b) ≤ 20 → **position(7) ≥ 13**。
- 補題S紙下界は ⌈(3·7+3)/2⌉ = 12。完全列挙による初の改善。
- colfull4 は出版 a6 キットと同一 byte のエンジンで、K2160 で
  (4,9)@12 SAT 1,266n・(5,11)@15 UNSAT 218,022n・(5,12)@15 SAT 3,501n
  に較正済み。(7,12)@21 は a=7 への初適用。

### 2. a=7 行の貪欲下限（b=8..15）

| b | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| cap(7,b) | 14（確定） | ≥14 | ≥14 | ≥15 | ≥16 | **∈[16,20]** | ∈[17,21] | ∈[18,21] | ∈[18,21] |

- 空盤貪欲（300順序・決定的LCG）: b=8..15 で 14,14,15,16,16,17,18,18。
  全証人両 ablib 述語 C(T,4) 全組検査違反 0。b=12,13 は修正版
  独立ハッシュ検証でも違反 0。
- cap(7,12) の下限 16 と上界 20（今回UNSAT）のギャップは次回候補
  （(7,12)@20 の colprof4 は 240s TIMEOUT・証拠不使用）。

### 3. (7,7)@14 証人の剛性

7×12 盤への埋め込み（新35セル）で両立位置はわずか2で、2位置は
相互非両立（貪欲 T=15）。7×7 での飽和（compat=0・K2162 の飽和表）が
b 拡張でもほぼ維持され、列構造の剛性を示す。

## エピステミック状態

- position(7) ≥ 13・cap(7,12) ≤ 20: 完全列挙（2回実行一致・厳密）。
- 貪欲下限: 構成的証人。全称主張ではない。
- (7,12)@20 TIMEOUT: 証拠不使用。
- (7,13)@21: 走行中。結果は本項または実験READMEに追記。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補）

1. (7,13)@21 列満杯完走（SAT なら position(7)=13・cap(7,13)=21=3a）。
2. (7,12)@20 の完走（cap(7,12) ∈ [16,20] の確定）。
3. a=7 行 b=8..11 の UNSAT 完走による精確化。
