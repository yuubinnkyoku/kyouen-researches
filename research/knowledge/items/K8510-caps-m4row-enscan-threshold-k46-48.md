---
id: K8510
title: "閾値モデル検証を k=46..48 に拡張し、row k−1..k−4 閉形式定理キット群 (K8500/K8501/K8503/K8505/K8506/K8507/K8508) の最初の k>45 ライブテストを実施 — 3予想ログ (2c8b43ab 行 k−2・41349e2b 行 k−3・d4416ab4 行 k−4) の全予想 (12出口・count 3/4/5/6 の全失敗範囲成立・全セグメント・a0(47)=180/a0(48)=184 初計算) が完全検証・グリッド検証域は k≤48 に拡大、a0−k 初回パス則は13連続 (129/133/136)、f(55)=9 で先頭行は4連続の10から9に低下 (C=55(45,46),56(47),57(48))、dip 深度 −35 (k=47 行9: 40→5) はプログラム新記録、identical stalls 33 (k=46 新記録・k=48 並び)、deviant 9 と dip 9個 (k=48) は新記録、lo ペア則 (28,28) とバンド崩壊幅 ⌊(k−36)/2⌋ 則 (5,5,6) は k=38..48 の11連続、行 k−5 出口 = N4*−1 が3インスタンス、k=46 台地は 155..200 に再中心化、出口恒常性補題 (ncP≥0 + r 単調 ⇒ 初回パスは真のパス) を初明示化、a0(49)=189/a0(50)=194/a0(51)=199 初計算"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, prediction-verification, base-sensitivity, exit-permanence]
aliases: [en-scan threshold model k46-48, closed-form live test k46-48, head row drop to 9, exit permanence lemma, band dissolution law]
relations:
  - type: extends
    target: K8499
    note: "閾値モデル前倒し検証の系譜 (k=39 → … → k=45 prelim (df7ac23e) → k=46..48)。出版 K8499 出力との機械間 val39 検証 (5896 チェック・k=39 表 792 bad entries 完全一致) を本キットの P0 層に先置き"
  - type: verifies
    target: K8500
    note: "行 k−1 解剖 (count 3・N ≤ NEXP−1 で失敗・exit NEXP) を k=46..48 で表レベル検証。k=48 では純粋 {k−1:3} セグメント長が初めて 1 に縮退"
  - type: verifies
    target: K8501
    note: "行 k−2 閉形式 (K8503 count-4 ドメイン込み) の出口 127/131/135・count 4 全失敗範囲成立を検証 (予想ログ 2c8b43ab)"
  - type: verifies
    target: K8505
    note: "行 k−3 閉形式 (K8506 count-5 ドメイン込み) の出口 126/130/134・count 5 を検証 (予想ログ 41349e2b)"
  - type: verifies
    target: K8507
    note: "行 k−4 stage-1 チェーンの k=46..48 拡張 (予想ログ d4416ab4)"
  - type: verifies
    target: K8508
    note: "行 k−4 exit 法則の k=46..48 検証: 出口 125/129/133 = N4*・count-6 全失敗範囲成立 (B4(k) 4次未解決の watch risk は k=46..48 で具現化せず・予想どおり)。N4* 閉形式は表の出口を独立に再現 (第3経路)"
  - type: extends
    target: K8495
    note: "G6 row-0 切り詰め健全性補題を k=46/47/48 物体に拡張 (LP > 45·LS・446/439 bit, 46·LS・459/452, 47·LS・472/465)。G6 パターンは 14 連続 (k=35..48)"
  - type: related
    target: K8496
    note: "lo ペア則 23+⌊(k−37)/2⌋ が k=37..48 の12連続で成立・バンド崩壊幅 ⌊(k−36)/2⌋ が k=38..48 の11連続 (バンド溶解は正確に 2k につき +1 行)。いずれも有限観測"
artifacts:
  - path: research/experiments/caps-m4row-enscan-threshold-k46-48-20270102/scripts/k46_48_scan.py
    role: solver
    note: "自己完結 fail-closed 検証器 (P0 blob SHA 固定出版 t35 import・val39 出版 K8499/T35 出力との機械間検証モード・k46/k47/k48 モード (a0 再導入・構成ゲート・2経路表・予想ゲート・解剖・jmax センサス・G6)・bases46 モード (21-base スイープ・lo ドリフト)、5896+8075+8402+8729+4491 チェック、再実行バイト同一)"
  - path: research/experiments/caps-m4row-enscan-threshold-k46-48-20270102/output/k46_report.json
    role: data
    note: "記録された実行 (status PASS・k=46 モデル表の完全ダンプ・予想セグメント・解剖・センサス)"
  - path: research/experiments/caps-m4row-enscan-threshold-k46-48-20270102/output/k47_report.json
    role: data
    note: "k=47 実行 (status PASS・dip 深度 −35 新記録を含む)"
  - path: research/experiments/caps-m4row-enscan-threshold-k46-48-20270102/output/k48_report.json
    role: data
    note: "k=48 実行 (status PASS・terminal run 1・dip 9個・deviant 9)"
  - path: research/experiments/caps-m4row-enscan-threshold-k46-48-20270102/output/val39_report.json
    role: data
    note: "パイプラインの出版成果物に対する機械間検証 (K8499 k=39 表・T35 en_scan 完全一致)"
  - path: research/experiments/caps-m4row-enscan-threshold-k46-48-20270102/output/bases46_report.json
    role: data
    note: "k=46 base スイープ (exit 台地 155..200・count 全一致は 173/175 のみ・lo ドリフト 30@80→27@160..200)"
  - path: research/experiments/caps-m4row-enscan-threshold-k46-48-20270102/output/gaps_exact_report.json
    role: data
    note: "lo 行・バンド頭行 near-tie ギャップの正確分数 (k=46..48)"
  - path: research/experiments/caps-m4row-enscan-threshold-k46-48-20270102/README.md
    role: certificate
    note: "ゲート構成・予想検証の全容・出口恒常性補題 (ncP≥0 + r(k,N) 単調増加 ⇒ nbad 非増加 ⇒ 初回パスは真のパス) の証明スケッチ・限界"
---

## 命題

k=46, 47, 48 に対する以下の主張はすべて厳密 (Fraction / 整数) 計算で
機械検証済み (キット `caps-m4row-enscan-threshold-k46-48-20270102`、
計 35593 チェック、全モード status PASS、再実行バイト同一)。
T46/T47/T48-EXACT キットは未出版であり、k=46..48 の en_scan 表は
何らかの形での出版自体が本項目が初めてである。

1. **パイプライン検証 (val39)**: 本キットのヘルパー群と出版 T35
   エンジンが、出版済みの2つの機械成果物 — K8499 キットの k=39 表
   (base 140・792 bad entries) と T35-EXACT キットの en_scan (base 121) —
   を N・行・count の全点で正確に再現 (0 不一致)。新 k の計算はこの
   検証の後でのみ実行。
2. **表計算・2独立経路**: K8490 閾値モデルが k=46/47/48 (N=55..NEXP+6・
   1712/1873/2036 bad entries・初回パス 129/133/136 = a0(k)−k) で
   直接厳密走査と 0 不一致。**a0(47)=180・a0(48)=184 は初計算**。
   a0−k 初回パス則は k=36..48 の **13連続**。永続性: 初回パス以降
   N=NEXP..NEXP+6 で全行清浄。
3. **閉形式ライブテスト (本項目の主眼)**: 予想ログ 3本 (2c8b43ab・
   41349e2b・d4416ab4) の全内容が fail-closed ゲートで完全検証 —
   行 k−4 は count ちょうど6 で N ≤ N4*−1 に失敗し出口 125/129/133、
   行 k−3 は count 5 で出口 126/130/134、行 k−2 は count 4 で出口
   127/131/135、行 k−1 は count 3 で N ≤ NEXP−1 に失敗し出口
   NEXP、全セグメント ([N4*−1] の4行組 {k−1:3,k−2:4,k−3:5,k−4:6}
   から [NEXP] の空表まで) が正確に成立。K8508 の N4* 閉形式は
   出口を第3経路として独立再現。**K8500..K8508 のグリッド検証域は
   k≤45 から k≤48 に拡大** (普遍定理の有限検証拡張・定理文言は
   変更なし)。
4. **出口恒常性補題 (初明示化)**: 固定 base で ncP ≥ 0 (機械検証済み)
   のとき nbad(i,N) は N について非増加 — r(k,N)=k^(N−1)/(k−1)^N は
   N で真に単調増加し、各閾値指示子は r で単調、直接表の Newton
   係数は模型の s 値の k·(k−1)^N 倍 (正確恒等式・スポット検証)。
   よって初回パスは模型/直接読み取りで**真のパス** (どの行も
   N ≥ NEXP で再失敗しない)。a0−k 則が有限走査から
   「下で失敗・上で清浄」の全称 (base 相対) を導く。
5. **解剖・センサス (新測定)**: f(55)=9 (先頭行は10の4連続から9に
   低下・C=55,55,56,57)、dip 深度 −35 (k=47 (57,9): 40→5) 新記録、
   identical stalls 33 (k=46 新記録・k=48 並び)、deviant 9・dip 9個
   (k=48) 新記録、全 dip は N=exit−1 (機械検証・その他の count
   異常は3 k ともゼロ)、lo=27/28/28 (ペア則 23+⌊(k−37)/2⌋ は12連続)、
   バンド崩壊幅 5/5/6 (⌊(k−36)/2⌋ は11連続・溶解は 2k につき
   正確に+1行)、バンド頭行 gap 1.438e-3/1.474e-3/1.509e-3 (減速しな
   がら成長)、terminal 3-run 2/2/1 (k=48 は初の長1・K8500 純粋
   セグメント長2の縮退)、窓開始ストールラン 55-57 は k=48 (5回目)、
   行 k−5 出口 = N4*−1 が 124/128/132 の3インスタンス (行 k−5 閉
   形式の候補アンカー)、G6 は 12-14連続、k=46 台地は 155..200
   (k=45 の 130..190 から a0−2=173 へ再中心化・低縁は 130→155 に
   上昇)。
6. **watch 値の初計算**: a0(49)=189・a0(50)=194・a0(51)=199
   (初回パス 140/144/148)、N4*(49)=137 (K8508 閉形式)。

## 限界 (過大主張なし)

- k=46..48 の全結果は有限厳密計算 (2経路・0 不一致・fail-closed)。
  系列読み取り (lo ペア則・崩壊幅則・C 系列・head モード目録) は
  観察であり全称主張ではない。
- 出口恒常性補題は base 相対 (ncP ≥ 0 は各 canonical base で機械
  検証)。a ≥ a0 の base 独立な全称文は T キット・閉形式定理の所管。
- K8500..K8508 の定理文言は変更しない (本項目はグリッド検証の
  拡張と予想の検証のみ)。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行 (K8510 は仮番号・統合時に再採番されうる)。
