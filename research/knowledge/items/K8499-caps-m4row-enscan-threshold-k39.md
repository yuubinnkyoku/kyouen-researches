---
id: K8499
title: "閾値モデル検証を k=39 に前倒し拡張 (k=39 の en_scan 表は何らかの形での出版自体が初めて・初回パス 103 = a0(39)−39 を2経路で確認・a0(40)=146 も再導入)、row-0 切り詰め健全性補題 (K8495 G6 パターン) を k=39 物体に機械証明して将来の T39 キットが消費可能と事前確定 (LP > 38·LS・361/354 bit・5 連続)、f(55) = 12 が3連続でシフト定数は 51−k に再増加 (行11は正規 base で清浄だが崩壊は base 相対: base ≤ 100 では行11が N=55 で失敗し f(55)=11=50−k に反転)、先頭行の新周辺モード「late collapse」(行12は 29 を N=57 まで維持し N=58 で 4 に崩壊・dip 深度 −25 はプログラム新記録・entry-marginal (k=37) と exit-collapse (k=39) の2モードが目録化)、identical stalls 18 (新記録・初の2連続窓開始ストール N=55/56)、lo(39) = 24 で +1/k トレンド再開と [k−14,k−2] バンド法則の正規baseでの2連続限界的崩壊 (行24 near-tie・gap 4.3e-4)、base 感受性の k=39 拡張 (verdict/exit 台地は base 110..150 と k=38 より狭い・高 base 160/200 は先頭2 dip を喪失・lo 行は全 k=35..39 で base ドリフト・tie 恒等式は 15/15 base で不変)"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, base-sensitivity]
aliases: [en-scan threshold model k39, t39 row-0 truncation soundness, head-row late collapse, base sensitivity k39]
relations:
  - type: extends
    target: K8490
    note: "単一スカラー閾値モデル r(N)=k^(N−1)/(k−1)^N を k=39 に適用 (N=55..103・792 bad entries・直接走査と 0 不一致)"
  - type: extends
    target: K8491
    note: "k=31..38 の閾値検証の前倒し拡張の系譜。初回パス = a0(k)−k は k=39 でも成立 (103 = 142−39)"
  - type: extends
    target: K8495
    note: "G6 row-0 切り詰め健全性補題を k=39 物体に拡張 (LP > 38·LS・361/354 bit)。G6 パターンは 5 連続 (k=35..39)"
  - type: extends
    target: K8496
    note: "両読み取りセンサスの k=39 拡張: lo(39)=24 (+1/k 再開)、j0-early は空 (split {12,13,17} は全 dip 型・subtype 0/3)、遷移帯 [22,24] 幅3、split⟺anomaly 全単射 3/3、tie 恒等式 12/12"
  - type: extends
    target: K8497
    note: "キット出版前の前倒し検証パターンをもう1つ先の k へ (k=36/37 → 38 → 39)"
  - type: extends
    target: K8498
    note: "base 感受性調査の k=39 拡張。k=38 では頑健だった f(55) 崩壊が k=39 では base 相対になる (行11は base ≤ 100 で N=55 が失敗・pinned counts 15/12/9/7/4)。verdict/exit 台地は 110..150 と狭まる。lo 行 base ドリフトは k=35..39 全 k で確認"
artifacts:
  - path: research/experiments/caps-m4row-enscan-threshold-k39-20270102/scripts/threshold_k39_scan.py
    role: solver
    note: "自己完結 fail-closed 検証器 (P0 blob SHA 固定出版 t35 import・P1 a0(39)/a0(40) 再導入・A1..A6 k=39・B1 両読み取り・D1..D4 base 感受性 (15-base 表スイープ・12-base×5k lo スイープ・near-tie ギャップ・tie 不変性)・G8 tamper 10/10、18881 チェック、再実行バイト同一)"
  - path: research/experiments/caps-m4row-enscan-threshold-k39-20270102/output/threshold_k39_report.json
    role: data
    note: "記録された実行 (status PASS・18881 チェック・k=39 モデル表の完全ダンプ・センサス・解剖・base スイープ・near-tie ギャップ・G6 データ)"
  - path: research/experiments/caps-m4row-enscan-threshold-k39-20270102/README.md
    role: certificate
    note: "モデル定義・構成パラメータ・G6 補題の証明・base 感受性の解説・系列更新・限界"
---

## 命題

k=39 に対する以下の主張はすべて厳密 (Fraction / 整数) 計算で機械検証済み
(キット `caps-m4row-enscan-threshold-k39-20270102`、18881 チェック、
status PASS、再実行バイト同一、tamper 10/10 内部 + 外部 script tamper
exit 1)。T39-EXACT キットは未出版であり (T36/T37/T38 すら未出版)、本項目は
出版前の前倒し検証である (k=39 の en_scan 表は何らかの形での出版自体が
本項目が初めて)。

1. **表計算・2独立経路 (A2)**: K8490 閾値モデルが k=39 (N=55..103・
   792 bad entries・初回パス 103 = a0(39)−39) で直接厳密走査と 0 不一致。
   a0(39)=142・a0(40)=146 はキット内で THRESH-FLIP 条件から再導入
   (最小性スキャンつき)。a0−k 初回パス則は継続 (92, 95, 99, 103)。
2. **ncP 法則 (A3)**: 非負・プレフィックスサポート j≤k−i・非零則
   (k+1)−i が全行成立 (行 0 は真の 40 点形式)。
3. **row-0 切り詰め健全性 (A6・K8495 G6 パターン、k=39 物体への証明)**:
   deg(P_0)=39 のため将来キットの 39 点 row-0 走査は第 40 係数
   top40(N)=39^N·LP−39·38^N·LS を落とすが、**LP > 38·LS** (一行整数
   比較、361/354 bit) ゆえ全 N≥1 で top40 > 0、39 点と 40 点の row-0
   判定は全 N≥1 で同値。**T39 キットはこの結果を消費できる**
   (エラッタム不要と事前確定)。G6 パターンは 5 連続。
4. **jmax センサスとバンド法則の2連続限界的崩壊 (A4)**: 違反行は
   24..37、jmax=k−i、lo(39)=24。**lo 系列 (+1/k) は再開**
   (lo(38)=23 停滞の後)、**[k−14, k−2] バンド法則は正規 base で
   2連続違反** (バンド [24,37] ≠ [25,37])。ただしこの崩壊は限界的:
   行24は near-tie (gap(t_15,t_0) ≈ 4.3e-4、正確な Fraction は
   レポートに記録) で、base ≤ 90 では jmax=0 に反転し法則は継続する
   (D2)。行23はクロスオーバー行 (jmax=0・top1-top2 gap 5.2e-5)。
5. **解剖 (A5)**: identical stalls 18 (**プログラム新記録**、系列
   0,2,4,4,7,5,10,9,12,14,14,18)、うち N=55,56 は**初の2連続窓開始
   ストール** (N=55/56/57 の失敗集合が完全一致)・deviant 3
   [57,60,70]・**f(55)=12 が3連続**でシフト定数は 49−k → 50−k →
   51−k と毎 k 増加 (行11は正規 base で r(55) 超過閾値 0 個・全窓
   清浄だが、D1 により base ≤ 100 では行11が N=55 で失敗し
   f(55)=11=50−k に反転: **k=38 では頑健だった崩壊が k=39 では base
   相対**)・開始ギャップ 4 (系列 3,2,1,2,**4**)・N=102 単独型
   {38:3}・exit 103 は奇数 k 単独型・偶奇交互 8 連続・N=55 の失敗集合
   は行 12..38 の完全階段 41−i (27行)・**先頭行12の新周辺モード
   「late collapse」**: 行12は完全階段 29 (=41−12・r(55) 超過閾値
   28 個) として N=57 まで入場を維持し、N=58 で 4 に崩壊 (exit 59)。
   dip 深度 −25 は**プログラム新記録** (従来 −24@k=37 行12)。
   entry-marginal (k=37) と exit-collapse (k=39) の**2つの周辺先頭行
   モードが目録化**された (ともに奇数 k・行12)・dip (58,12):−25,
   (61,13):−23, (71,17):−3 はすべて N=exit−1・他に count 異常なし。
6. **両読み取りセンサス (B1)**: j0-early は**空** (split {12,13,17} は
   全 dip 型・subtype 0/3)・遷移帯 [22,24] 幅3・inc は 25..37 で
   k−2 終端・tie 恒等式 t_{38,0}==t_{38,1} は 12/12・split ⟺ anomaly
   全単射 3/3 (すべて dip 型)。
7. **base 感受性 (D1..D4・K8498 調査の k=39 拡張)**:
   - k=39 の verdict/exit 台地: **base 110..150 (6 base)** で失敗行
     集合と exit 表が完全一致。**k=38 の台地 (90..200) より狭い**。
     count 差分は台地上で 3 つの dip 点のみに限定され、dip count は
     base に対して単調にドリフト (全 base でピン留め)。
   - **低 base (≤ 100) は行11を N=55 で成長させる** (pinned counts
     15/12/9/7/4 @base 60/70/80/90/100・base 60 では N=56 も失敗):
     f(55) 崩壊の base 相対性 (上記)。
   - **高 base (160/200) は先頭2 dip を喪失** (verdict は N=58/61 で
     シフト・行12/13 は早期 exit): dip (58,12)/(61,13) は base 相対、
     (71,17) は全 base で頑健 (21/20 個にドリフトのみ)。
   - **lo 行は全 k=35..39 で base ドリフトする near-tie**: 反転点は
     k=39: base 100 で 25→24 かつ base 150 で 24→23 (k=35..38 の
     反転点は K8498 D2 と同一)。**出版済み lo(k) 系列は正規 base 相対
     の対象**。
   - 機構: lo(k) は t₀ vs サポート頂点のクロスオーバー行で、
     gap(t_jmax,t₀) は k=35..39 の正規 base で全て < 1e-3 (正確な
     Fraction はレポートに記録)。
   - tie 恒等式 t_{38,0}==t_{38,1} は 15/15 base で不変。

## 限界

- k=39 の有限計算 (k=35..39 の lo 行スイープも全て有限)。シフト定数
  増加・lo 再開・台地狭窄化・near-tie 機構・系列更新は観測であり
  全称主張ではない。G6 パターン補題は k=39 物体への証明のみ。
  閾値モデル自体は K8490 (全称証明済み)。
- verdict/exit 台地 (base 110..150) と台地外挙動 (低 base の行11成長・
  高 base の先頭 dip 喪失) はこの k での経験的な窓選択観測であり、
  verdict の base 不変性に関する定理は主張しない。
- T39-EXACT キットが普遍証明の所有者であり、d_39 に関する全称主張は
  本項目に含まない。
- check.py/build.py は PC 到達不能のため未実行 (出版時点)。
  生成領域の再生成は統合時に延期。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
