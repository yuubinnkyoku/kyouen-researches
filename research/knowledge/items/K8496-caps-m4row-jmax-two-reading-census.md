---
id: K8496
title: "「j=0 行最大閾値則」の2読み分離と全 8 キット (k=28..35) センサス: 値読み (argmax t_j) の違反は全キットで連続帯 [lo(k), k−2] (85 行すべて jmax=k−i=サポート頂点、lo(k)=20,19,19,19,20,20,21,21) で「k=31 での出現」は存在しない (K8492 README 所見1 は値読み k=28..30 と exit-N 読み k=31..34 の読み混同アーティファクト)、exit-N 読みでは j=0 は j0-early 行 k=28{24,25}・k=31{26}・k=35{23,30} の 5 行を除き全失敗行で最大出口側 (K8491 の出版主張を正確に確認し k=28..30/35 に拡張)、行内閾値列は単調 (低行で狭義減少・f(55) から出現、高行で狭義増加・k−2 まで、間に 0..3 行の遷移帯) で行 k−1 は t_0==t_1 の厳密等式 (8/8)、束分割⟺count 異常は 8 キット 9 異常で完全同値 (j0-early は 5/9 部分型)"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model]
aliases: [j0 law two readings, jmax band law, threshold monotonicity regime map]
relations:
  - type: extends
    target: K8490
    note: "閾値モデルの行内構造 (t_{i,j}=ncS/ncP) を全 8 出版キットでセンサス"
  - type: extends
    target: K8491
    note: "K8491 の「j=0=行最大閾値」は exit-N 読み (最大出口側) だったことを確定し、k=31 行 26 単独例外・k=32/33/34 全行成立を正確に再確認。k=28..30/35 に拡張"
  - type: extends
    target: K8492
    note: "K8492 README 所見1「則は k=30→31 間で出現」を訂正: K8492 キット自身の計算 (thr[i][0]!=max(thr)) は値読みで、その k=28..30 例外行リストは本センサスの帯と 3/3 完全一致 (出版 EXPECTED リテラル機械照合)。一方 k=31..34 の「全行成立」は exit-N 読み。どちらの読みでも k=31 での出現は存在しない"
  - type: extends
    target: K8495
    note: "K8495 G3 の「j=0 則の再破れ」枠組みを訂正: 値読みの帯は k=28..35 の全キットで消えていない (持久帯)。K8495 の k=35 リテラル (行 21..33・jmax=k−i) はそのまま正しい。K8495 item は本項目で枠組み修正済み"
  - type: verifies
    target: K8494
    note: "束分割⟺count異常の同値を K8494 出版解剖 json の異常 (8 キット 9 件) と機械照合し 9/9 完全一致。j0-early は 5/9 部分型 (k=28 の 2・k=31 の 1・k=35 の 2)、残り 4 件 (k=33 行 15,16,17・k=35 行 14) は j0-late 分割"
artifacts:
  - path: research/experiments/caps-m4row-jmax-census-20270102/scripts/jmax_census_scan.py
    role: solver
    note: "自己完結 fail-closed 検証器 (P0: 8 出版キット module import + blob SHA 固定 + 全構成パラメータ機械読み取り、G1 8 表 0 不一致再現、G2 値読みセンサス + K8492 EXPECTED 機械照合、G3 exit-N センサス + K8491/K8495 照合、G4 単調性体制図 + 行 k−1 等式、G5 束分割⟺異常 vs K8494 json、G6 tamper 6/6 + 外部 3/3、367 チェック、再実行バイト同一)"
  - path: research/experiments/caps-m4row-jmax-census-20270102/output/jmax_census_report.json
    role: data
    note: "記録された実行 (status PASS・367 チェック・全キットの帯/j0-early/体制/分割の完全ダンプ・走査規約 (k+1 点 vs k 点) の機械読み取り記録)"
  - path: research/experiments/caps-m4row-jmax-census-20270102/README.md
    role: certificate
    note: "2読みの定義・F1-F5・走査規約注記・限界"
---

## 命題 (有限観測、k=28..35 全 8 出版キット上の機械検証)

t_{i,j} = ncS[i][j]/ncP[i][j] (サポート ncP>0 上、厳密 Fraction)、
exitN(t) = max{N ∈ 走査窓 : r(N) < t} として、以下はすべてキット
`caps-m4row-jmax-census-20270102` で機械検証済み (367 チェック、
status PASS、再実行バイト同一、tamper 内部 6/6 + 外部 3/3)。

1. **値読み帯則 (F1)**: 値読み (argmax_j t_{i,j}) の違反行は全キットで
   連続帯 [lo(k), k−2] をなし、違反 85 行すべてで jmax = k−i
   (行のサポートの頂点)。lo(k) = 20, 19, 19, 19, 20, 20, 21, 21
   (k=28..35)。帯外の失敗行 (低行と行 k−1) は jmax=0。
   **「k=31 での出現」は存在しない**: K8492 の k=28..30 例外行リストは
   この帯そのもの (出版 K8492 キットの EXPECTED リテラルと 3/3 機械照合)
   であり、帯は k=31..35 でも持続する。K8492 README 所見1 は
   値読み (k=28..30) と exit-N 読み (k=31..34) の読み混同による
   アーティファクト。
2. **exit-N センサス (F2)**: j=0 が行の最大出口側にない (j0-early) のは
   k=28 {24,25}、k=31 {26}、k=35 {23,30} の 5 行のみ
   (k=29/30/32/33/34 は 0 行)。**K8491 の出版主張 (k=31 は行 26 単独
   例外・k=32/33/34 全行成立) を正確に確認**し、k=28..30/35 に拡張。
   k=35 の j0-early は出版 K8495 output json の j0_in="early"
   ((74,23),(83,30)) と一致。
3. **単調性体制図 (F3、F1 の機構)**: 行内閾値列は遷移帯を除き狭義単調。
   低行側は狭義減少で、この体制が出現する k≥31 では帯頭 f(55) から
   始まる。高行側は狭義増加で k−2 まで。間の非単調遷移帯は
   k=28: 0 行、k=29: 1、k=30: 2、k=31..35: 3 行。行 k−1 は
   **t_{k−1,0} == t_{k−1,1} の厳密等式** (8/8 キット)。
   ゆえに値読みの argmax は常に端点 (減少側で j=0、増加側で j=k−i) に
   あり、F1 の jmax=k−i パターンが機構的に説明される。
4. **束分割⟺count 異常 (F4)**: 失敗行が分割 exit 束を持つことと
   出版 count 異常行であることは 8 キット 9 異常で完全同値
   (K8494 出版解剖 json と機械照合)。j0-early は 5/9 部分型で、
   残り 4 件 (k=33 行 15,16,17・k=35 行 14) は j0-late 分割。
5. **走査規約の記録**: 出版 en_scan は k=28..34 では k+1 点評価
   (真の形式)、**k=35 のみ k 点** (行 0 切り詰め、K8495 G6 補題で無害
   と証明済み)。本キットは各キットの出版規約を機械読み取りして使用。

## K8495 の枠組み修正

K8495 の G3 所見「j=0 則の再破れ」は値読みで k=32..34 が成立していた
という前提を含意するが、その「成立」は exit-N 読みの結果であり値読み
では帯が持続していた。K8495 item の該当記述は本項目に合わせて修正済み
(k=35 のリテラル自体は不変)。

## 限界

- k=28..35 の 8 出版キット上の有限計算。F1/F3 は経験則であり全 k への
  全称主張ではない (lo(k) の一般式は未提案)。
- K8491/K8492 item 本文は未編集 (本項目の relations が訂正を記録。
  将来の統合時に反映可)。
- check.py/build.py は PC 到達不能のため未実行。11×11 空盤は UNKNOWN
  のまま。verdicts 不消費。
