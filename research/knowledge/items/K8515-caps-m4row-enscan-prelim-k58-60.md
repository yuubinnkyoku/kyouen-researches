---
id: K8515
title: "k=58..60 の en-scan 閾値表を初計算し、K8508 E2 exit 法則のクロスチェックを k=46..60 の15点に拡大 (15/15 一致・検証域は k≤60 に) — a0(58)=234/a0(59)=239/a0(60)=244 が全表で確定・a0−k 初回パス則は26連続 (176/180/184)、2段階 exit dip は k=56 の唯一例ではなく再発現象 (k=59 行7・8、k=60 行7・8・10 の計6インスタンス)、dip 深度 49 新記録 (k=59)、行 k−5 出口 = N4*−2 の2例目 (k=58・k=52 と同型)、a0 系列は k=170 に拡大し増分 +7 の初出は k=166"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, prelim-measurement, exit-law-crosscheck, two-step-dip, a0-series]
aliases: [en-scan prelim k58-60, N4star crosscheck k46-60, two-step dip recurrence, a0 series k170, first increment-7 at k=166]
relations:
  - type: extends
    target: K8513
    note: "0745z セッション第4成果 (82f9be18) の k=55..57 prelim を k=58..60 に前倒し拡張。n4star クロスチェックは15点に (モードは k=46 からの任意連続run)。a0 特徴付けの表確認は k≤60 に"
  - type: extends
    target: K8511
    note: "a0series (k=49..64) を k=49..170 に拡大: 増分 +6 イベントは k=64,69,73,77,80,82,… で間隔が縮小、増分 +7 の初出は k=166 (a0(166)=847)。うち k=58..60 が表確認済みに"
  - type: verifies
    target: K8508
    note: "E2 exit 法則 (行 k−4 表出口 = N4* 閉形式) を k=46..60 の15レポートで機械検証 (15/15)。出版 canonical センサス (k=9..45) + K8510/K8512/K8513 を k≤60 に拡大"
  - type: extends
    target: K8495
    note: "G6 row-0 切り詰め健全性補題を k=58/59/60 に拡張。G6 は26連続 (k=35..60)"
  - type: related
    target: K8496
    note: "lo ペア則 23+⌊(k−37)/2⌋ は24連続 (k=37..60・33,34,34)、バンド崩壊幅 ⌊(k−36)/2⌋ は23連続 (k=38..60・11,11,12・幅11は k=58、幅12は k=60 で初登場)。いずれも有限観測"
  - type: related
    target: K8516
    note: "同一セッションの cross-order census キットが2段階 dip の構造補題 (全 dip は連続 j-ブロック崩壊・2段階行はすべて j 降順領域) を供給"
artifacts:
  - path: research/experiments/caps-m4row-enscan-prelim-k58-60-20270102/scripts/k58_60_prelim.py
    role: solver
    note: "出版 k55-57 キットスクリプト (82f9be18) を拡張: prelim58/59/60 モード + a0series k=49..170 (増分イベント記録) + n4star 15点。11870+12253+12642+56034+63 チェック、再実行バイト同一"
  - path: research/experiments/caps-m4row-enscan-prelim-k58-60-20270102/output/prelim58_report.json
    role: data
    note: "k=58 実行 (PASS・N=55 階段則が先頭行7の pre-dip で初破綻 (48 vs 53)・行 k−5 出口 N4*−2 は2例目・テール dip は行 k−4/k−3・stalls 59)"
  - path: research/experiments/caps-m4row-enscan-prelim-k58-60-20270102/output/prelim59_report.json
    role: data
    note: "k=59 実行 (PASS・2段階 dip が行7・行8で再発・dip 深度49新記録 (行8・N=65・count 4 vs 53)・テール crash クラスターは行 k−6/k−5/k−3/k−2・lo 34・stalls 61)"
  - path: research/experiments/caps-m4row-enscan-prelim-k58-60-20270102/output/prelim60_report.json
    role: data
    note: "k=60 実行 (PASS・2段階 dip が行7・8・10の3行で発生・dip 深度48・テール crash は行 k−7/k−6 に移動・バンド幅12初登場・lo 34)"
  - path: research/experiments/caps-m4row-enscan-prelim-k58-60-20270102/output/a0series_report.json
    role: data
    note: "a0(k) 特徴付け系列 k=49..170 (56034チェック・PASS): 増分 +6 イベント一覧 (間隔縮小 5,4,4,3,2,…)・増分 +7 初出 k=166"
  - path: research/experiments/caps-m4row-enscan-prelim-k58-60-20270102/output/n4star15_report.json
    role: data
    note: "K8508 E2 クロスチェック k=46..60 (15/15 一致・63チェック・入力は出版4キット+本キットの出力)"
  - path: research/experiments/caps-m4row-enscan-prelim-k58-60-20270102/README.md
    role: certificate
    note: "ゲート構成・行 k−5 出口センサス (13/15・例外は k=52 と k=58 の N4*−2)・限界"
---

## 命題

k = 58, 59, 60 に対する以下の主張はすべて厳密 (Fraction / 整数)
計算で機械検証済み (キット `caps-m4row-enscan-prelim-k58-60-20270102`、
計 92862 チェック、全モード status PASS、再実行バイト同一)。
k=58..60 の en_scan 表は何らかの形での出版自体が本項目が初めてである。

1. **a0 特徴付け値の全表確認**: a0(58)=234・a0(59)=239・a0(60)=244
   (K8511 a0series の特徴付け値) が全表で確定 — 単一初回パス
   NEXP = a0−k = 176/180/184、永続窓清浄。**a0−k 初回パス則は
   k=35..60 の26連続**。THRESH-FLIP 特徴付けの表確認は k≤60 に拡大。
2. **2独立経路の表計算**: K8490 閾値モデルが k=58/59/60 で直接厳密
   走査と 0 不一致 (符号恒等式スポット検証込み)。
3. **K8508 E2 exit 法則の k=46..60 クロスチェック (15/15)**: 行 k−4
   の表出口が base-free 閉形式 N4*(k) と k=46..60 の全15点で一致
   (…, 168, 173, 177, 181)。入力15レポート (出版4キット + 本キット)
   はすべて main と byte-verify 済み。
4. **2段階 exit dip は再発現象**: k=56 行9 (K8513) は唯一例ではない —
   **k=59 行7・行8、k=60 行7・行8・行10** でも exit−2 pre-dip の後
   exit−1 深dip が発生 (計6インスタンス)。「全異常は exit−1」観察は
   k=46..55・58 で成立し k=56・59・60 で破れる、と更新される。
   構造は K8516: 全 dip は連続 j-ブロック崩壊で、2段階インスタンスは
   すべて j 降順 (先頭) 領域にあり「小ブロック (2..15) → 大ブロック
   (30..46)」の形状で発生。
5. **dip 深度 49 新記録** (k=59 行8・N=65・count 4 vs 階段値 53)、
   ついで 48 (k=60 行10)。従来記録は 45 (k=56)。
6. **行 k−5 出口 = N4*−2 の2例目 (k=58)**: 171 vs N4*=173。k=52 と
   同型。k=46..60 の15表の機械センサスで N4*−1 は13/15 (例外 k=52・
   k=58、ともに N4*−2)。k=59/60 は N4*−1 に復帰。
7. **先頭行と N=55 階段則**: f(55) は3 k とも 7 のまま (6 への低下は
   k≤60 では未発生)。ただし **k=58 では N=55 の階段則自体が先頭行7
   の pre-dip (count 48 vs 53) で初めて破れる** (窓開始時点で dip 途中)。
8. **テール crash の位置ドリフト**: k=58 は行 k−4/k−3、k=59 は行
   k−6/k−5/k−3/k−2、k=60 は行 k−7/k−6 に exit−1 dip。行 k−1 の
   crash は k=58..60 では不発生。
9. **系列法則の継続 (有限観測)**: lo = 33/34/34 (ペア則は24連続)、
   バンド崩壊幅 11/11/12 (23連続・幅11は k=58、幅12は k=60 初登場)、
   G6 は26連続、NEXP−N2* ギャップ 2/1/1 (k=46..60 系列 …, 2, 2, 1, 1)、
   identical stalls 59/61/60。
10. **a0 系列の k=170 への拡大 (特徴付け・純整数計算)**: 増分 +6
    イベントは k = 64, 69, 73, 77, 80, 82, 85, … で間隔が 5, 4, 4, 3,
    2, … と縮小し、**増分 +7 の初出は k=166** (a0(166)=847)。
    a0(61..64) = 249/254/259/265 は K8511 の読み (+6 初出 k=64) を確認。

## 限界 (過大主張なし)

- k=58..60 の全結果は有限厳密計算 (2経路・0 不一致・fail-closed)。
  系列読み取り (lo ペア則・崩壊幅則・初回パス則・stall 数・ギャップ
  系列・2段階 dip の発生位置) は観察であり全称主張ではない。
- a0(61)..a0(170) は THRESH-FLIP 特徴付けの値 (表確認は k≤60)。
  NEXP 予想 a0−k は未証明 (26連続) の初回パス則に基づく予想。
- 2段階 dip の再発は観察の拡大であり、発生位置の閉形式は主張しない
  (構造補題は K8516 参照)。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行 (K8515 は仮番号・統合時に再採番されうる)。
