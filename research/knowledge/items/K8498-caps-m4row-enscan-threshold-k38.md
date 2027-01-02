---
id: K8498
title: "閾値モデル検証を k=38 に前倒し拡張 (k=38 の en_scan 表は何らかの形での出版自体が初めて・初回パス 99 = a0(38)−38 を2経路で確認・a0(39)=142 も再導入)、row-0 切り詰め健全性補題 (K8495 G6 パターン) を k=38 物体に機械証明して将来の T38 キットが消費可能と事前確定 (LP > 37·LS・349/342 bit)、49−k バンド開始則は3連続で崩壊し f(55) = 50−k に移行 (行11は全窓で清浄・崩壊は頑健)、lo(38) = 23 で +1/k トレンド停滞と [k−14,k−2] バンド法則の正規baseでの限界的崩壊 (行23は near-tie・gap 2.2e-4)、プログラム初の体系的 base 感受性調査 (verdict/exit 台地 base 90..200・lo 行は全 k=35..38 で base ドリフトする t₀-vs-頂点クロスオーバー行・tie 恒等式は 14/14 base で不変・K8497 の k=36 頑健性主張の精密化)"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, base-sensitivity]
aliases: [en-scan threshold model k38, t38 row-0 truncation soundness, base sensitivity study, lo-row crossover]
relations:
  - type: extends
    target: K8490
    note: "単一スカラー閾値モデル r(N)=k^(N−1)/(k−1)^N を k=38 に適用 (N=55..99・688 bad entries・直接走査と 0 不一致)"
  - type: extends
    target: K8491
    note: "k=31..34 の閾値検証の前倒し拡張の系譜。初回パス = a0(k)−k は k=38 でも成立 (99 = 137−38)"
  - type: extends
    target: K8495
    note: "G6 row-0 切り詰め健全性補題を k=38 物体に拡張 (LP > 37·LS・349/342 bit)。G6 パターンは 4 連続 (k=35..38)"
  - type: extends
    target: K8496
    note: "両読み取りセンサスの k=38 拡張: lo(38)=23 (系列停滞)、j0-early 行 +{26},{29} (7→9)、遷移帯 [21,24] 幅4は2度目、split⟺anomaly 全単射 4/4 (2/2から倍増)、tie 恒等式 11/11"
  - type: extends
    target: K8497
    note: "キット出版前の前倒し検証パターンをもう1つ先の k へ。また base 感受性調査により K8497 A5 の k=36 base 頑健性主張 (bases 100/126/128) を精密化: k=36 の反転は bases 80/90 と 200 に存在 (矛盾ではなく限定)"
artifacts:
  - path: research/experiments/caps-m4row-enscan-threshold-k38-20270102/scripts/threshold_k38_scan.py
    role: solver
    note: "自己完結 fail-closed 検証器 (P0 blob SHA 固定出版 t35 import・P1 a0(38)/a0(39) 再導入・A1..A6 k=38・B1 両読み取り・D1..D4 base 感受性 (14-base 表スイープ・12-base lo スイープ・near-tie ギャップ・tie 不変性)・G8 tamper 10/10、15297 チェック、再実行バイト同一)"
  - path: research/experiments/caps-m4row-enscan-threshold-k38-20270102/output/threshold_k38_report.json
    role: data
    note: "記録された実行 (status PASS・15297 チェック・k=38 モデル表の完全ダンプ・センサス・解剖・base スイープ・near-tie ギャップ・G6 データ)"
  - path: research/experiments/caps-m4row-enscan-threshold-k38-20270102/README.md
    role: certificate
    note: "モデル定義・構成パラメータ・G6 補題の証明・base 感受性の解説・系列更新・限界"
---

## 命題

k=38 に対する以下の主張はすべて厳密 (Fraction / 整数) 計算で機械検証済み
(キット `caps-m4row-enscan-threshold-k38-20270102`、15297 チェック、
status PASS、再実行バイト同一、tamper 10/10 内部 + 外部 script tamper
exit 1)。T38-EXACT キットは未出版であり (T36/T37 すら未出版)、本項目は
出版前の前倒し検証である (k=38 の en_scan 表は何らかの形での出版自体が
本項目が初めて)。

1. **表計算・2独立経路 (A2)**: K8490 閾値モデルが k=38 (N=55..99・
   688 bad entries・初回パス 99 = a0(38)−38) で直接厳密走査と 0 不一致。
   a0(38)=137・a0(39)=142 はキット内で THRESH-FLIP 条件から再導入
   (最小性スキャンつき)。a0−k 初回パス則は継続 (92, 95, 99)。
2. **ncP 法則 (A3)**: 非負・プレフィックスサポート j≤k−i・非零則
   (k+1)−i が全行成立 (行 0 は真の 39 点形式)。
3. **row-0 切り詰め健全性 (A6・K8495 G6 パターン、k=38 物体への証明)**:
   deg(P_0)=38 のため将来キットの 38 点 row-0 走査は第 39 係数
   top39(N)=38^N·LP−38·37^N·LS を落とすが、**LP > 37·LS** (一行整数
   比較、349/342 bit) ゆえ全 N≥1 で top39 > 0、38 点と 39 点の row-0
   判定は全 N≥1 で同値。**T38 キットはこの結果を消費できる**
   (エラッタム不要と事前確定)。G6 パターンは 4 連続。
4. **jmax センサスとバンド法則の限界的崩壊 (A4)**: 違反行は 23..36、
   jmax=k−i、lo(38)=23。**lo 系列 (+1/k) は停滞** (lo(37)=lo(38)=23)、
   **[k−14, k−2] バンド法則は正規 base で初違反** (バンド [23,36] ≠
   [24,36])。ただしこの崩壊は限界的: 行23は near-tie (gap(t_15,t_0) ≈
   2.17e-4、正確な Fraction はレポートに記録) で、base ≤ 105 では
   jmax=0 に反転し法則は継続する (D2)。f(55) の崩壊 (下記) と異なり
   base 相対である。
5. **解剖 (A5)**: identical stalls 14 (うち N=55 は**プログラム初の
   窓開始ストール** (N=55 と 56 の完全階段が一致)、(97,98) 縮退ペア
   {37:3}・exit 99 は偶数 k ペア型・偶奇交互 7 連続)・deviant 4
   (**プログラム記録更新**、従来最大 3)・**f(55)=12 で 49−k 則は3連続
   で崩壊し 50−k に移行** (行11は r(55) 超過閾値 0 個・全窓清浄のため
   崩壊は頑健)・開始ギャップ 2 (系列 3,2,1,**2** で単調減少も崩壊)・
   N=55 の失敗集合は行 12..37 の完全階段 40−i (**k=37 の周辺先頭行は
   再現せず**、行12は完全階段で復帰・r(55) 超過閾値 27 個)・dip
   (62,14):−11, (67,16):−15, (85,26):−9, (89,29):−2 はすべて N=exit−1・
   **dip 行が初めてバンド先頭を離れる** (先頭行12は清浄、dip は dec 域
   行14,16 と inc 域行26,29)・他に count 異常なし。
6. **両読み取りセンサス (B1)**: j0-early 行 {26,29} (出版 7 行 → 計 9
   行)・遷移帯 [21,24] **幅4は2度目** (k=36 が初)・inc は 25..36 で
   k−2 終端・tie 恒等式 t_{37,0}==t_{37,1} は 11/11・split {14,16,26,29}
   ⟺ anomaly 全単射 4/4 (**2/2 から倍増**)、うち j0-early 型 2/4。
7. **base 感受性 (D1..D4・プログラム初の体系的調査)**:
   - k=38 の verdict/exit 台地: base 90..200 (11 base) で失敗行集合と
     exit 表が完全一致。count 差分は 4 つの dip 点のみに限定され、
     dip count は base に対して単調にドリフト (全 base でピン留め)。
     base 60/70/80 (窓が安定領域の下に届く) は早期 N の verdict を
     シフトする (差分集合をピン留めして検出)。
   - **lo 行は全 k=35..38 で base ドリフトする near-tie**: 反転点は
     k=35: base 121 で 22→21、k=36: base 100 で 23→22 かつ base 200
     で 22→21、k=37: base 90 で 24→23 かつ base 137 で 23→22、k=38:
     base 110 で 24→23。**出版済み lo(k) 系列は正規 base 相対の対象**。
     K8497 の k=36 頑健性主張 (bases 100/126/128) は矛盾なく精密化
    される (反転は bases 80/90/200)。
   - 機構: lo(k) は t₀ vs サポート頂点のクロスオーバー行で、
     gap(t_jmax,t₀) は k=35..38 の正規 base で全て < 1e-3 (4.7e-6,
     2.8e-4, 5.0e-4, 2.2e-4・正確な Fraction はレポートに記録)。
   - tie 恒等式 t_{37,0}==t_{37,1} は 14/14 base で不変。

## 限界

- k=38 の有限計算 (k=35..38 の lo 行スイープも全て有限)。バンド開始
  移行・lo 停滞・verdict 台地・near-tie 機構・系列更新は観測であり
  全称主張ではない。G6 パターン補題は k=38 物体への証明のみ。
  閾値モデル自体は K8490 (全称証明済み)。
- verdict/exit 台地 (base 90..200) と台地外挙動 (base 60/70/80) は
  この k での経験的な窓選択観測であり、verdict の base 不変性に関する
  定理は主張しない。
- T38-EXACT キットが普遍証明の所有者であり、d_38 に関する全称主張は
  本項目に含まない。
- check.py/build.py は PC 到達不能のため未実行 (出版時点)。
  生成領域の再生成は統合時に延期。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
