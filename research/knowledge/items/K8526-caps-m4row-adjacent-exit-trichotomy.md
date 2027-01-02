---
id: K8526
title: "caps m4 隣接exit三値センサス (j=3..6, k=9..60・基底非依存閉形式): 隣接行のexit対 (N_j*, N_{j−1}*) は one-step (N_j* = N_{j−1}*−1) が圧倒的多数で、例外は凍結テーブルどおり — j=3: equal {52, 58}・gap {9,14,18,23}、j=4: equal {}・gap {10,17}、j=5: equal {}・gap {9,10,11,13,16,24,28,33,52,58}、j=6: equal {}・gap {9,10,11,12,14,15,25,31,35,44,51}。枠上の隣接exit等式は N_3*=N_2* (k=52,58) のみで、これは K8508 の [N5*,N4*) セグメントの新規同型 row k−4 dip と同じ k (dip = 階段の空セグメントの隣接行からの見え方)。row k−j の dip k は (j+1) 側の gap 集合の内側に乗るか一歩手前で終わる (k=59, j=6: N_6*=N_5*−1 で exit が row k−5 dip ステップ上にちょうど乗る — K8520 の構造注記を三値枠に配置)。j=5 の gap は 52,58 を含み、これらの k では row k−4 dip が gap をもう1段深める"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, staircase, census]
aliases: [adjacent-exit trichotomy, exit census one-step law, empty segment equalities]
relations:
  - type: related
    target: K8508
    note: "[N5*,N4*) セグメントの row k−4 dip (k=52,58) が隣接exit等式 N_3*=N_2* と同一起点 (空セグメント)"
  - type: related
    target: K8520
    note: "row k−5 dip k {31,35,44,51} が j=6 gap 集合の内側、k=59 が exit-on-dip-step (N_6*=N_5*−1)。exit 閉形式と不等号規約 (N2/N3/N4 は >=、N5/N6 は >) をそのまま使用"
  - type: related
    target: K8518
    note: "row k−5 dip の出版記録が j=6 gap 集合に収まる"
  - type: related
    target: K8524
    note: "one-step 法則の背景にある階段構造の一般恒等式"
artifacts:
  - path: research/experiments/caps-m4row-gendelta-fullrev-exitcensus-20270102/scripts/gendelta_fullrev_exitcensus.py
    role: verifier
    note: "G3 ゲート: 出版済み閉形式 (CJX/DJX) と不等号規約で N_j* を再計算し、凍結テーブルとの厳密一致を要求 (j=3..6, k=9..60)。k=59 の exit-on-dip-step も検査。55304 チェック PASS・再実行バイト同一・外部tamper検出"
  - path: research/experiments/caps-m4row-gendelta-fullrev-exitcensus-20270102/output/gendelta_fullrev_exitcensus_report.json
    role: data
    note: "記録された実行 (g3_exit_census: law・census)"
  - path: research/experiments/caps-m4row-gendelta-fullrev-exitcensus-20270102/README.md
    role: certificate
    note: "三値センサス表、dip との関係、主張分解、not claimed"
---

## 主張の分解

**成分1 (三値センサス・閉形式比較・computed).**
出版済みの基底非依存 exit 閉形式 (j=2..6、不等号規約は出版どおり
N2/N3/N4 は >=、N5/N6 は >) から N_j* を再計算し、隣接対
(N_j*, N_{j−1}*) を三値分類した完全センサス (j=3..6, k=9..60):

| j | one-step | equal | gap |
|---|---|---|---|
| 3 | 46 | {52, 58} | {9, 14, 18, 23} |
| 4 | 50 | {} | {10, 17} |
| 5 | 42 | {} | {9, 10, 11, 13, 16, 24, 28, 33, 52, 58} |
| 6 | 41 | {} | {9, 10, 11, 12, 14, 15, 25, 31, 35, 44, 51} |

**成分2 (equal の構造的同定).**
枠上で隣接exitが等しくなるのは j=3 の k=52,58 のみ
(N_3* = N_2*)。これらは K8508 の [N5*,N4*) セグメントで新規
同型 row k−4 dip が観測されたのと同じ k であり、dip とは
階段の空セグメント (N_{j+1}* = N_j*) の隣接行からの見え方
であることを示す。

**成分3 (gap と dip の包含関係).**
row k−j の dip k (出版記録: j=5 側 {31,35,44,51}、j=4 側
{24,28,52,58} 等) は (j+1) 側の gap 集合の内側に位置するか、
一歩手前で終わる。k=59 (j=6) は N_6* = N_5*−1 で、exit が
row k−5 の dip ステップ (N = N_5*−1) 上にちょうど乗る
(K8520 の構造注記を三値枠に配置)。

## 限界 (過大主張なし)

- k=9..60・j=3..6 の閉形式比較による完全センサス (computed)。
  k>60、j≥7、gap/equal の一般法則化 (どの k が gap になるかの
  予測) は主張しない。
- 閉形式自体は出版済み機械検証 (k≤60) に依存。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。
