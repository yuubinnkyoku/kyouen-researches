---
id: K8513
title: "k=55..57 の en-scan 閾値表を初計算し、K8508 E2 exit 法則のクロスチェックを k=46..57 の12点に拡大 (12/12 一致・検証域は k≤57 に) — a0(55)=219/a0(56)=224/a0(57)=229 が全表で確定・a0−k 初回パス則は23連続 (164/168/172)、先頭行は k=57 で初めて7に低下 (行7が N=55 自体で dip 18 vs 52・出口56)、k=56 では初の2段階 exit dip (行9が exit−2 で pre-dip 44→exit−1 で深度45の新記録 dip 4・「全異常は exit−1」の観察は k=56 で破れを記録)、テール行は3 k とも清浄で行 k−5 出口 = N4*−1 は3連続復帰 (k=46..57 で12点中10点)"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, prelim-measurement, exit-law-crosscheck, head-row, two-step-dip]
aliases: [en-scan prelim k55-57, N4star crosscheck k46-57, head row drop to 7, first two-step exit dip, pre-dip at exit-2]
relations:
  - type: extends
    target: K8512
    note: "0745z セッション第3成果 (8d656ec6) の n4star クロスチェックを12点に拡大 (モードは k=46 からの任意連続runに一般化)。a0(55..57) 特徴付け値を全表で確認 (特徴付けの表確認は k≤57 に拡大)"
  - type: extends
    target: K8511
    note: "a0series (k=49..64) のうち k=55..57 が表確認済みに。残る k=58..64 は特徴付けのみ"
  - type: verifies
    target: K8508
    note: "E2 exit 法則 (行 k−4 表出口 = N4* 閉形式) を k=46..57 の12レポートで機械検証 (12/12)。出版 canonical センサス (k=9..45) + K8510 (k=46..48) + K8512 (k=46..54) を k≤57 に拡大"
  - type: extends
    target: K8495
    note: "G6 row-0 切り詰め健全性補題を k=55/56/57 に拡張 (LP > 54·LS・561/554 bit, 55·LS・574/567, 56·LS・588/580)。G6 は23連続 (k=35..57)"
  - type: related
    target: K8496
    note: "lo ペア則 23+⌊(k−37)/2⌋ は21連続 (k=37..57・32,32,33)、バンド崩壊幅 ⌊(k−36)/2⌋ は20連続 (k=38..57・9,10,10・幅10は k=56 で初登場)。いずれも有限観測"
artifacts:
  - path: research/experiments/caps-m4row-enscan-prelim-k55-57-20270102/scripts/k49_57_prelim.py
    role: solver
    note: "出版 k52-54 キットスクリプト (8d656ec6) を拡張: prelim55/56/57 モード + n4star モードの任意連続run対応化。10757+11122+11493+51 チェック、再実行バイト同一"
  - path: research/experiments/caps-m4row-enscan-prelim-k55-57-20270102/output/prelim55_report.json
    role: data
    note: "k=55 実行 (PASS・清浄・stalls 52・lo 32・幅9)"
  - path: research/experiments/caps-m4row-enscan-prelim-k55-57-20270102/output/prelim56_report.json
    role: data
    note: "k=56 実行 (PASS・初の2段階 exit dip (行9: exit−2 で pre-dip 44・exit−1 で深度45新記録の dip 4)・stalls 57・幅10初登場)"
  - path: research/experiments/caps-m4row-enscan-prelim-k55-57-20270102/output/prelim57_report.json
    role: data
    note: "k=57 実行 (PASS・先頭行7に初低下 (行7 dip at N=55・出口56)・lo 33・stalls 57)"
  - path: research/experiments/caps-m4row-enscan-prelim-k55-57-20270102/output/n4star12_report.json
    role: data
    note: "K8508 E2 クロスチェック k=46..57 (12/12 一致・51チェック・入力は出版3キット+本キットの出力)"
  - path: research/experiments/caps-m4row-enscan-prelim-k55-57-20270102/README.md
    role: certificate
    note: "ゲート構成・2段階 dip の解釈 (観察の破れであって定理文言への影響なし)・限界"
---

## 命題

k = 55, 56, 57 に対する以下の主張はすべて厳密 (Fraction / 整数)
計算で機械検証済み (キット `caps-m4row-enscan-prelim-k55-57-20270102`、
計 33423 チェック、全モード status PASS、再実行バイト同一)。
T55/T56/T57-EXACT キットは未出版であり、k=55..57 の en_scan 表は
何らかの形での出版自体が本項目が初めてである。

1. **a0 特徴付け値の全表確認**: a0(55)=219・a0(56)=224・a0(57)=229
   (K8511 a0series の特徴付け値) が全表で確定 — 単一初回パス
   NEXP = a0−k = 164/168/172、永続窓清浄。**a0−k 初回パス則は
   k=35..57 の23連続**。THRESH-FLIP 特徴付けの表確認は k≤57 に拡大。
2. **2独立経路の表計算**: K8490 閾値モデルが k=55/56/57 で直接厳密
   走査と 0 不一致 (符号恒等式スポット検証込み)。
3. **K8508 E2 exit 法則の k=46..57 クロスチェック (12/12)**: 行 k−4
   の表出口が base-free 閉形式 N4*(k) と k=46..57 の全12点で一致
   (…, 156, 160, 164, 168)。n4star モードは k=46 からの任意連続
   run に一般化し、入力12レポート (出版3キット + 本キット) は
   すべて main と byte-verify 済み。
4. **先頭行の構造転換 (k=57)**: f(55) は k=46..49 で9・k=50..56 で8
   だったのが **k=57 で初めて7に低下**。行7は N=55 自体で
   dip (count 18 vs 階段値 52・深度 34) し N=56 で出口 (startgap 1)。
   k=50 の 9→8 転換 (行8・count 5 vs 44) と同型のイベント。
5. **初の2段階 exit dip (k=56・行9)**: 「全 count 異常は N=exit−1」
   の観察 (k=46..55 で機械検証) は **k=56 で破れる** — 行9は
   N=67=exit−2 で pre-dip (count 44 vs 階段値 49) を示した後、
   N=68=exit−1 で **dip 深度 45 (新記録・従来40)** の深い dip
   (count 4) に入り N=69 で出口。k=55..57 の他の異常はすべて
   exit−1 のまま。これは観察の破れの記録であり、既存の定理文言
   (K8508 E3 の dip は単一最終ステップと特定の k についての記述)
   には影響しない。
6. **テール行は3 k とも清浄**: 行 k−1..k−5 に exit−1 crash なし・
   階段値のまま出口・行 k−5 出口 = N4*−1 は3連続 (159/163/167)。
   k=50..52 の crash クラスターは k=46..57 で唯一のままである。
7. **系列法則の継続 (有限観測)**: lo = 32/32/33 (ペア則
   23+⌊(k−37)/2⌋ は k=37..57 の**21連続**)、バンド崩壊幅 9/10/10
   (⌊(k−36)/2⌋ は k=38..57 の**20連続**・幅10は k=56 初登場)、
   G6 は**23連続** (bits 561/554, 574/567, 588/580)、
   NEXP−N2* ギャップは3 k とも 2、identical stalls 52 → **57**
   (k=56・k=57 で並び・新記録)。

## 限界 (過大主張なし)

- k=55..57 の全結果は有限厳密計算 (2経路・0 不一致・fail-closed)。
  系列読み取り (lo ペア則・崩壊幅則・初回パス則・stall 数・ギャップ
  系列) は観察であり全称主張ではない。
- 「全異常は exit−1」は k=46..55 の観察であって定理ではなく、
  k=56 での pre-dip (exit−2) により破れたことが本項目で記録された。
  既存の定理文言は変更しない。
- a0(58)..a0(64) は THRESH-FLIP 特徴付けの値 (表確認は k≤57)。
  NEXP 予想 a0−k は未証明 (23連続) の初回パス則に基づく予想。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行 (K8513 は仮番号・統合時に再採番されうる)。
