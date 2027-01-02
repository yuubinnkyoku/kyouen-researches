---
id: K8495
title: "E_N 走査失敗表の閾値モデル検証が k=35 でも 0 不一致で完成 (k=28..35 全 8 表を単一スカラー模型で再現)、t35 の 35 点 row-0 切り詰めは LP > 34·LS の一行整数証明で全 N≥1 において真の 36 点判定と同値と判明 (無害・エラッタム不要)、j=0 行最大閾値則の値読み違反帯は k=35 で行 21..33 (jmax = k−i = サポート頂点、K8496 で全 k=28..35 の持久帯 [lo(k), k−2] と確定: K8492 の「k=30→31 間で出現」観察は値読みと exit-N 読みの読み混同アーティファクト)、非零則 (k+1)−i は真の 36 点形式では行 0 含め全行成立 (見かけの破れは切り詰めのアーティファクト)、3 異常の束分類完了 ((74,23) と (83,30) は j=0 早期 exit 型 = k=31 行 26 型、(57,14) は j=0 late 型、行 23 の dip −9 は出版史上最深)、K8494 の k=35 解剖 (stall 9+3・出口表・gaps・f55=14・開始ギャップ 3) を閾値モデルから第四の独立再現"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model]
aliases: [en-scan threshold model k35, t35 row-0 truncation soundness lemma]
relations:
  - type: extends
    target: K8490
    note: "単一スカラー閾値モデル r(N)=35^(N−1)/34^N・s_j=r(N)ncP−ncS・nbad=#{s_j<0}+(s_0≤0) を k=35 に適用"
  - type: extends
    target: K8491
    note: "k=31..34 の閾値検証を k=35 に拡大し、出版 en_scan 全キット (k=28..35) のモデル再現を完結"
  - type: extends
    target: K8492
    note: "K8492 の「j=0 則は k=30→31 間で出現」観察の読み混同を訂正 (K8496): 値読みの違反帯は k=28..35 全キットで持続し出現は存在しない。k=32..34 の「全行成立」は exit-N 読み (K8491) の結果"
  - type: verifies
    target: K8493
    note: "T35-EXACT の en_scan_base121 表 (N=55..88・417 bad entries) を 0 不一致で再現。さらに G6 で 35 点 row-0 切り詰めの健全性を機械証明し、K8493 の有限観測に理論的裏付け"
  - type: extends
    target: K8494
    note: "k=35 解剖 (identical stalls 9・deviant 3・出口表・gaps・f55=14・開始ギャップ 3・異常 3 件) を閾値モデルから独立再現 (第四の再現)。row 0 不在の健全性も G6 で補強"
artifacts:
  - path: research/experiments/caps-m4row-enscan-threshold-k35-20270102/scripts/threshold_k35_scan.py
    role: solver
    note: "自己完結 fail-closed 検証器 (P0 blob SHA 固定 + 全パラメータ機械読み取り、G1 表再現・G2 ncP 法則・G3 j=0 センサス・G4 異常束・G5 K8494 解剖クロスチェック・G6 切り詰め健全性補題・G7 tamper 7/7 + 外部 3/3、1401 チェック、再実行バイト同一)"
  - path: research/experiments/caps-m4row-enscan-threshold-k35-20270102/output/threshold_k35_report.json
    role: data
    note: "記録された実行 (status PASS・1401 チェック・モデル表の完全ダンプ・行ごとの jmax・束分割・切り詰め解析)"
  - path: research/experiments/caps-m4row-enscan-threshold-k35-20270102/README.md
    role: certificate
    note: "モデル定義・機械読み取りパラメータ・G6 補題の証明・構造発見・限界"
---

## 命題

k=35 出版 en_scan 表 (T35-EXACT / K8493) に対する以下の主張はすべて
厳密 (Fraction) 計算で機械検証済み (キット `caps-m4row-enscan-threshold-k35-20270102`、
1401 チェック、status PASS、再実行バイト同一、tamper 7/7 内部 + 3/3 外部検出)。

1. **表再現 (G1)**: K8490 閾値モデルが出版 en_scan_base121 失敗表
   (N=55..88、417 bad entries) を 0 不一致で再現。初回全パスは
   NEXP=88=a0(35)−35。これで k=28..35 全 8 出版表が単一モデルで再現完結。
2. **ncP 法則 (G2)**: 非負性 (35×35)、プレフィックス・サポート則
   (ncP[i][j]≠0 ⟺ j≤k−i)、非零則 count(i)=(k+1)−i が全行で成立。
   行 0 は真の 36 点形式で読む必要がある (36 非零)。出版 35 点形式で
   見えた行 0 の法則破れ (35≠36) は切り詰めのアーティファクト。
3. **j=0 行最大閾値則の値読み違反帯 (G3、K8496 で枠組み修正)**:
   k=35 では行 21..33 の 13 行で jmax≠0、かつ jmax はすべて
   j = k−i (行のサポートの頂点)。行 0..20 と行 34 は jmax=0 を維持。
   当初「再破れ」と記述したが、これは値読み (argmax t_j) と exit-N 読み
   (最大出口側) の読み混同に基づく枠組みで、K8496 の全 8 キット
   センサスにより値読みの違反帯 [lo(k), k−2] は k=28..35 全キットで
   持続することが確定した (k=32..34 の「全行成立」は exit-N 読みの
   結果)。k=35 のリテラルは不変。有限観測 (k=28..35 のみ)。
4. **異常 3 件の束分類 (G4)**: 3 つの dip はすべてその行の最終失敗 N
   での束分割。(57,14): early j∈{16..21} (6 個) / late j∈{0..15}
   (16 個)、j=0 は late。(74,23): early {0..7} (8) / late {8..12} (5)、
   j=0 は early = k=31 行 26 型。(83,30): early {0,1,2} / late {3,4,5}、
   j=0 は early。dip 深さは −6 / −9 / −4 で、行 23 の −9 は出版史上
   最深 (従来記録は k=28 の −4、K8492)。
5. **K8494 解剖の第四の独立再現 (G5)**: 閾値モデルから
   identical stalls [55,58,60,62,64,66,68,71,77] (9)、
   deviant [56,73,82] (3)、21 行の出口表、gap センサス、f(55)=14
   (バンド開始則 48−k=13 の破れ)、開始ギャップ 3 をすべて再計算し
   出版 K8494 出力 json (機械読み取り) と全フィールド一致。
6. **row-0 切り詰め健全性補題 (G6、k=35 オブジェクトに対する証明)**:
   出版 t35 en_scan は全行を 35 点 (a=121..155) で評価するが
   deg(P_0)=35 なので行 0 の真の証明書は 36 係数を持つ。落ちた
   第 36 係数 top36(N)=35^N·LP−35·34^N·LS (LP=lead P_0、LS=lead S_0) は
   **LP > 34·LS** (一行整数比較、LP 313 bit・LS 306 bit) ゆえ
   35·34^N·LS < 35·34^(N−1)·LP ≤ 35^N·LP により **全 N≥1 で正**。
   最初の 35 係数は共有される (divided difference の性質、機械検証) ので
   35 点判定と 36 点判定は全 N≥1 で同値。有限スキャンも一致
   (top36>0 on N=55..91、36 点行 0 nbad が N=55..88 全てで 35 点と一致し 0)。
   よって出版表の行 0 不在は真であり、T35-EXACT 定理・N=88 最小性・
   K8494 の k=35 行 0 関連解剖はすべて健全。エラッタム不要。
   行 i≥1 は famP[i][35]=0 (deg≤34) なので 35 点形式が真そのもの。

## 限界

- k=35 (と既出版の k=28..34) の有限計算。j=0 再破れ・束構造・最深 dip
  は観測であり全称主張ではない (G6 補題のみ k=35 オブジェクトへの証明)。
- check.py/build.py は PC 到達不能のため未実行 (出版時点)。生成領域の
  再生成は統合時に延期。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
