---
id: K2177
title: "2D 小行の完結: cap(3,5)=7（UNSAT@8 131n 完走）・cap(3,6)=8（UNSAT@9 85n 完走・出版 colfull5 と同一木）・cap(4,7)=10（UNSAT@11 3,389n 完走）の完全確定 + 行 a=1..6 の全 b 完結表 + 行法則 cap(a,b)=min(b+a−1,3a) の a≤3 での全称成立（最初の破綻は (4,5)）"
kind: computation
status: computed
topics: [circle-4, collinear-4, 2d-grid, capacity, strip-theorem, complete-enumeration, explicit-witness, stabilization-length, row-law]
aliases: [cap 3x5 7, cap 3x6 8, cap 4x7 10, small rows complete, min b+a-1 3a law, rows a=1..6 complete]
relations:
- type: extends
  target: K2160
  note: "K2160 の精確値表（a=4..6 行中心）に小盤面ギャップ3面を加え、行 a=1..6 がすべての b ≥ 1 で確定。position 系列 3,5,7,9,12,13 は不変（position(3)=7 は (3,6)=8 < 9 と (3,7)=9 で再確認）。"
- type: extends
  target: K2153
  note: "K2153 の26精確値（(3,4)=6・(3,3)=5 を含む）とストリップ定理 cap(1,b)=min(b,3)・cap(2,b)=6 (b≥5)・cap(3,b)=9 (b≥7) の上に、(3,5),(3,6),(4,7) の3面を埋めて完結表を構成。"
- type: depends_on
  target: K2164
  note: "健全エンジン colprof5（v5 多語マスク・全 n 健全）を使用。較正3件が出版 node 数と完全一致（(7,7)@15 686,004n・(7,7)@14 28,074n・(5,11)@15 218,022n）。"
- type: related
  target: K2159
  note: "補題S上界 B(3,5)=8・B(3,6)=9・B(4,7)=11 に対し実測 7,8,10——(3,5) と (4,7) は1落ち、(3,6) は position(3)=7 由来の cap(3,6) ≤ 8 と一致。行法則 min(b+a−1,3a) は補題Sの a+2b−3 型上界とは独立な素朴則の正確な成立範囲の特定。"
- type: related
  target: K2188
  note: "a=3 行の上界（b=3,4,5 は本項の完全列挙・b=6 は K2166 パリティに依存）が K2188 で全 b 紙証明化され、行法則 a≤3 の全称化の根拠が「有限列挙+ストリップ定理」から「全紙」に昇格。"
- type: related
  target: K2214
  note: "1915z 長期レーンの完全baseline再監査（K2214・2026-12-12）が本項の完結表（精確値+ストリップ定理）を baseline に組み込み、全出版証人族59族の窓制限を w<7 の全面で再評価した結果、改善0（行値がすべての窓を支配）——完結表の w<7 完全性の独立機械裏付け。"
artifacts:
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/README.md
  role: proof
  note: 主張・完結表・較正・決定性・再現手順の全体記録
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/output/cp5_3x5_8.json
  role: data
  note: (3,5)@8 UNSAT 131n 完走（2回実行一致）——cap(3,5)=7 の上限
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/output/cp5_3x6_9.json
  role: data
  note: (3,6)@9 UNSAT 85n 完走（2回一致・出版 colfull5 85n と同一 node 数）——cap(3,6)=8 の上限
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/output/cp5_4x7_11.json
  role: data
  note: (4,7)@11 UNSAT 3,389n 完走（2回一致）——cap(4,7)=10 の上限
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/scripts/det_verify.py
  role: code
  note: 独立 Python 4×4 行列式検証器（全新規 witness の違反 0）
- path: research/experiments/2d-window-restriction-complete-baseline-1915z-20261212/report_only.json
  role: verification
  note: 1915z 完全baseline再監査の w<7 再評価（改善0・本項完結表の機械裏付け）
scope: >-
  曲線4点ゲーム（q=4）2D格子 a×b 盤の容量 cap(a,b)。新規3面
  (3,5),(3,6),(4,7) は完全列挙（SAT witness + UNSAT 完走・2回実行
  node 数一致）。行 a=1..6 の完結表は精確値・全称ストリップ定理
  （紙）・転置対称性の合成。行法則 min(b+a−1,3a)（a≤3）は
  有限精確値列とストリップ定理の合成で全称（∀b ≥ 1）。11×11 空盤
  の勝敗には影響しない。
---

## 主結果

### 1. 新規精確値3面（完全列挙）

| 盤 | cap | SAT 側 | UNSAT 側（完走） |
|---|---|---|---|
| (3,5) | **7** | 4n・witness [[0,0],[0,1],[0,2],[1,2],[1,3],[1,4],[2,1]] | 131n（2回一致） |
| (3,6) | **8** | 3n・witness [[0,0],[0,1],[0,2],[1,0],[1,4],[1,5],[2,1],[2,5]] | 85n（2回一致・出版 colfull5 と同一 node 数） |
| (4,7) | **10** | 47n・witness [[0,0],[0,1],[0,2],[1,1],[1,3],[1,5],[2,4],[2,5],[2,6],[3,6]] | 3,389n（2回一致） |

全 witness は両 ablib 述語 C(T,4) 全組検査違反 0 + 独立 Python
4×4 行列式 det[[x²+y²,x,y,1]] 検証違反 0（盤内・重複なしも確認）。

### 2. 行 a=1..6 の完結表（転置で対称）

```
b:      1  2  3  4  5  6  7  8  9 10 11 12 13 14 ...
a=1:    1  2  3  3  3  3  3  3  3  3  3  3  3  3
a=2:    2  3  4  5  6  6  6  6  6  6  6  6  6  6
a=3:    3  4  5  6  7  8  9  9  9  9  9  9  9  9
a=4:    3  5  6  7  9  9 10 11 12 12 12 12 12 12
a=5:    3  6  7  9  9 10 11 12 13 14 14 15 15 15
a=6:    3  6  8  9 10 11 13 13 14 15 16 17 18 18
```

各マスの根拠: 精確値（完全列挙・K2153/K2156/K2160/本項）または
全称ストリップ定理 cap(a,b)=3a ∀b ≥ position(a)（position 系列
3,5,7,9,12,13）または転置。

### 3. 行法則（新規の定型化・全称）

**a ∈ {1,2,3} に対し cap(a,b) = min(b+a−1, 3a) がすべての b ≥ 1 で
成立する。**

- a=1: cap(1,b)=min(b,3)（ストリップ定理・出版）。
- a=2: cap(2,b)=min(b+1,6)（b=1..4 精確値・b≥5 ストリップ定理）。
- a=3: cap(3,b)=min(b+2,9)（b=1..6 精確値〔b=5,6 が本項〕・b≥7
  ストリップ定理）。

**この素朴法則の最初の破綻は (4,5)**: min(4+5−1,12)=8 < 9=cap(4,5)。
v3 キット（K2156 前身）が反証した一般則 cap(a,b)=min(a+b−1,3a) の
正確な成立範囲が min(a,b) ≤ 3 と確定した（(4,5)=9 上側・(6,7)=13 上側
・(5,11)=14 下側の3反例はいずれも min(a,b) ≥ 4 の盤面）。

## 第三者機械裏付け（1915z 長期レーン追記・2026-12-12）

完全baseline再監査（K2214・キット
`research/experiments/2d-window-restriction-complete-baseline-1915z-20261212/`）
が本項の完結表（有限精確値 b=1..14 + ストリップ定理
(a,position(a),3a) の6源）を baseline に組み込み、全出版証人族
59族（base 6・chain 10..28・extras 15..40・fw1520）の
w<7 全面（w=1..6, b=w..64）で窓最大値と比較した結果、**改善0**
——行1..6 の出版値がすべての証人族の窓を厳密に支配した
（`report_only.json`）。行値を組み込む前の同一スキャンでは61面の
偽改善（例: (3,7) 6→7〔実測9〕・(4,5) 6→7〔実測9〕・(5,7) 9→10
〔実測11〕）が出ていた。w<7 に対する本項の完結表の完全性の
独立機械確認である（w≥7 の面は本項の範囲外）。

## エピステミック状態

- 新規3面: 完全列挙（SAT+UNSAT挟み撃ち・2回実行一致）。全称主張ではない。
- 完結表: 精確値と全称定理の合成（各マスの根拠は上記）。
- 行法則 a≤3: 有限部分は精確値、b ≥ position(a) はストリップ定理
  （全称・紙）。「∀b ≥ 1」は合成で全称。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。check.py/build.py
  未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補）

1. a=7 行の精確化: 本セッション（高速レーン 1050z）で cap(7,8)=14
   を確定済み・cap(7,9) ≥ 16（法則上側破綻）を発見済み。残る
   UNSAT 完走と合わせて別キット（2d-a7-row-precision-20261212）
   で報告予定。
2. 行法則の破綻パターンの構造説明: (4,5)=9 の +1 超過は 2+1+1 円
   （K2170 ミラー積）かペア和では捕捉されない幾何構造に由来するか。
3. a=4 行の b=4..9 での非素朴挙動（7,9,9,10,11,12）の理論化。
