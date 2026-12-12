---
id: K2187
title: "0930Z マスキング監査の第三者交叉検証: 独立実装 colfull5 が (6,11)@18=218,022n・(6,12)@18=964,973n（sumPruned まで）を完全再現し、(6,13)@18 は SAT 781,873n・witness 逐語一致で position(6)=13 erratum を別実装で確定。colfull4 旧版のエイリアス過剰刈り 205,863n も再現。K2165 制限定理の探索木同一性・双対の制限写像も機械実証"
kind: verification
status: verified
topics: [verification, engine, circle-4, collinear-4, 2d-grid, capacity, complete-enumeration, erratum, stabilization-length]
aliases: [third-party xcheck aliasing audit, colfull5 independent reconstruction, position 6 erratum confirmed, 6x13 SAT third party]
relations:
- type: verifies
  target: K2164
  note: "0930Z 監査（2d-mask-aliasing-audit-20261212）の核心値を別実装で再現: 校正 (3,6)@9=85n・(5,11)@15=218,022n、(6,11)@18 218,022n・(6,12)@18 964,973n（いずれも sumPruned まで完全一致）、(6,13)@18 SAT 781,873n・witness [0,3,9,23,24,25,26,28,31,46,47,49,56,58,62,66,72,77] が出版 witness と逐語一致。"
- type: verifies
  target: K2160
  note: "position(6)=13 erratum の (6,13)@18 SAT が独立実装で確認され、erratum が単一実装に依存しないことが確定。"
- type: related
  target: K2165
  note: "探索木同一性（(6,11)@18 ≡ (5,11)@15・218,022n・sumPruned 32,685,925・checks は別値）と双対の制限写像（(6,14)@18 witness の最初 a 列制限が a=1..6 で全て valid・各列3点・(5,12)@15 witness も a=1..5 で valid）を機械実証。"
- type: related
  target: K2185
  note: "1210z/1215z セッションの colfull6 エンジン（トリガーフィルタ+第1列フリップ正準制限・紙証明 K2185）に対し、本 item の colfull5 は対称性刈りなしの別実装。(7,13)@21 は colfull6 sym が UNSAT 完走（2,354,704n）済みで、本セッションの colfull5 フルツリー実行はその独立検証。"
artifacts:
- path: research/experiments/2d-position7-lane-1200z-20261212/README.md
  role: proof
  note: 交叉検証・校正・制限写像・拡張陰性の全体記録
- path: research/experiments/2d-position7-lane-1200z-20261212/output/cf5_6x13_18.json
  role: data
  note: (6,13)@18 SAT 781,873n・witness 検証済み——erratum の第三者確認
- path: research/experiments/2d-position7-lane-1200z-20261212/output/cf5_6x11_18.json
  role: data
  note: (6,11)@18 UNSAT 218,022n（監査出版値と完全一致）
- path: research/experiments/2d-position7-lane-1200z-20261212/output/cf5_6x12_18.json
  role: data
  note: (6,12)@18 UNSAT 964,973n・sumPruned 191,008,670（完全一致）
- path: research/experiments/2d-position7-lane-1200z-20261212/output/lemma_restrict.json
  role: data
  note: K2165 双対の制限写像の明示的 witness 検証
scope: >-
  曲線4点ゲーム（q=4）2D格子の列満杯（T=3a）完全列挙エンジンの健全性。
  n > 64 の word1 エイリアシング（K2164）の影響を受けた出版値のうち
  (6,11)/(6,12)/(6,13)@18 の3件と、校正2件。第三者（別セッション・
  別実装）による再現。(7,12)@21 は K2165 探索木同一性により
  (6,12)@18 と同値のため本検証では直接走っていない。
---

## 検証の設計

本セッション（1200z・第三者）は出版済み colfull4.js（2語版・n ≤ 64 健全）と
colprof5.js（v5 多語版）のソースから **colfull5.js を独立に再構築**した
（0930Z 監査版 colfull5.js とはアルゴリズム同一・コード非同一・diff確認）。
探索ロジック（列満杯3点トリップル列挙・補題S和刈り+lookahead）は
colfull4 と同一、trigger マスクを ceil(n/32) 語に一般化。

## 結果（全て出版値と完全一致）

| 実行 | 本実装 | 0930Z 監査出版値 | 判定 |
|---|---|---|---|
| (3,6)@9（校正） | UNSAT 85n | 85n | 一致 |
| (5,11)@15（校正） | UNSAT 218,022n | 218,022n | 一致 |
| (6,11)@18 | UNSAT 218,022n・sumPruned 32,685,925 | 同左 | **完全一致** |
| (6,12)@18 | UNSAT 964,973n・sumPruned 191,008,670 | 同左 | **完全一致** |
| (6,13)@18 | **SAT 781,873n・witness 逐語一致** | SAT 781,873n | **完全一致** |
| colfull4 (6,11)@18（旧版の再現） | UNSAT 205,863n | 205,863n | エイリアス挙動も再現 |

- **position(6)=13 erratum（K2160）は単一実装に依存しない**: (6,13)@18 の
  SAT witness [0,3,9,23,24,25,26,28,31,46,47,49,56,58,62,66,72,77] が
  独立実装から逐語再現され、両 ablib 述語で検証済み。
- 探索木同一性（K2165 系）の (6,11)@18 ≡ (5,11)@15 も別実装で再現
  （nodes・sumPruned 同一・checks は不活性トリガー分のみ差）。
- colfull4 旧版の過剰刈り量（218,022 → 205,863・12,159 node・~5.6%）も
  第三者再現。出版 UNSAT 5件の最終判定（4件真・1件偽）を支持。

## 付帯する機械実証（K2165 の補強）

1. **双対の制限写像**: 出版 (6,14)@18 witness の最初 a 列制限は
   a=1..6 で全て valid・各列ちょうど3点（a=6 で C(18,4)=3060 組・
   両述語違反0）→ cap(a,14)=3a（a ≤ 6）。(5,12)@15 witness も
   a=1..5 で全て valid → cap(a,12)=3a（a ≤ 5）。K2177 既知値と整合。
2. **(7,14)@21 への拡張の陰性（1 witness について）**: 出版 (6,14)@18
   witness（611,716n 版）に7列目3点を追加する 364 トリップルは
   全て不両立。他の witness（0930Z 監査の 87,397n 版を含む）は未試行。

## エピステミック状態

- 交叉検証6件は全て完全一致（決定的・2回読み取りなしの単発実行だが
  エンジンは決定的）。
- **(7,13)@21 は 1215z 並走セッションが colfull6 sym で UNSAT 完走**
  （2,354,704n・position(7) ≥ 14・cap(7,13) ≤ 20・K2163 amend・K2185）。
  本セッションの colfull5 フルツリー実行（対称性刈りなし・別実装）は
  その**独立検証**として本 item 出版時点で走行中・証拠不使用。
  (7,14)@21（position(7)=14 か ≥15 かの決定点）・extras a=41..60 も
  走行中・証拠不使用。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）・パソコン到達不可（scheduled task 実行）。
