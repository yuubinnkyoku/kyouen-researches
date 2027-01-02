---
id: K8512
title: "k=52..54 の en-scan 閾値表を初計算し、K8508 E2 exit 法則 (行 k−4 表出口 = N4* 閉形式) を k=46..54 の9点でクロスチェック (9/9 一致・検証域は k≤54 に拡大) — a0(52)=204/a0(53)=209/a0(54)=214 が全表で確定・a0−k 初回パス則は20連続 (152/156/160)、k=52 は tail-crash クラスター (行 k−4 の dip 6→2 at N4*−1 で E3 dip センサス {24,28}→{24,28,52} に拡大・行 k−3 の dip 5→1 at N3−1 でセンサス {10,17,28}→{10,17,28,52} と新深度 count 1・k=46..54 で初の二重出口 N=150・行 k−5 出口は N4*−2 にシフト)、k=53/54 は清浄・dip 深度 40 と stalls 50 は新記録"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, prelim-measurement, exit-law-crosscheck, dip-census, double-exit]
aliases: [en-scan prelim k52-54, N4star crosscheck k46-54, k52 tail-crash cluster, first double exit, dip census extension]
relations:
  - type: extends
    target: K8511
    note: "0745z セッション第2成果 (19d9664a) が出版した a0(52..54) 特徴付け値を全表で確認 (単一初回パス NEXP=a0−k・永続窓清浄)。特徴付けの表確認は k≤54 に拡大"
  - type: extends
    target: K8510
    note: "同セッション第1成果 (891f124a) の k=46..48 表と本キットの k=49..54 表が n4star クロスチェックの入力 (9レポートすべて main と byte-verify 済み)"
  - type: verifies
    target: K8508
    note: "E2 exit 法則 (行 k−4 表出口 = N4* 閉形式・base-free) を k=46..54 の9点で機械検証 (9/9)。出版 canonical センサス (k=9..45・37/37) と K8510 グリッド (k=46..48) を k≤54 に拡大。k=52 では行 k−4 の count-6 範囲は N≤147 で終わり N=148=N4*−1 に既知の E3 単一最終ステップ dip (count 2) が出現・表出口は 149=N4* ちょうど — E2 の「N<N4* でちょうど失敗」は dip 込みで成立。E3 count-6 dip センサス {24,28} (k=9..45) は k=52 で {24,28,52} に拡大 (k=52 は出版検証域外なので矛盾ではなく新インスタンス)"
  - type: related
    target: K8505
    note: "行 k−3 の dip センサス {10,17,28} (count 2,3,3) が k=52 で {10,17,28,52} に拡大・k=52 の dip は count 1 (新深度) で N=N3−1=149 の単一最終ステップ。定理文言 (K8505/K8506) は変更なし"
  - type: extends
    target: K8495
    note: "G6 row-0 切り詰め健全性補題を k=52/53/54 に拡張 (LP > 51·LS・523/515 bit, 52·LS・535/528, 53·LS・548/541)。G6 は20連続 (k=35..54)"
  - type: related
    target: K8496
    note: "lo ペア則 23+⌊(k−37)/2⌋ は18連続 (k=37..54・30,31,31)、バンド崩壊幅 ⌊(k−36)/2⌋ は17連続 (k=38..54・8,8,9・幅8は k=52・幅9は k=54 で初登場)。いずれも有限観測"
artifacts:
  - path: research/experiments/caps-m4row-enscan-prelim-k52-54-20270102/scripts/k49_54_prelim.py
    role: solver
    note: "出版 k49-51 キットスクリプト (19d9664a) を拡張: prelim52/53/54 モード + n4star クロスチェックモード (K8508 閉形式の転写 + 9レポート等価ゲート)。9698+10045+10398+39 チェック、再実行バイト同一"
  - path: research/experiments/caps-m4row-enscan-prelim-k52-54-20270102/output/prelim52_report.json
    role: data
    note: "k=52 実行 (PASS・tail-crash クラスター: 行 k−4 dip 6→2 at N4*−1・行 k−3 dip 5→1 at N3−1・二重出口 N=150・行 k−5 出口 N4*−2)"
  - path: research/experiments/caps-m4row-enscan-prelim-k52-54-20270102/output/prelim53_report.json
    role: data
    note: "k=53 実行 (PASS・清浄・stalls 42・lo 31・幅8)"
  - path: research/experiments/caps-m4row-enscan-prelim-k52-54-20270102/output/prelim54_report.json
    role: data
    note: "k=54 実行 (PASS・清浄・stalls 50 新記録・dip 深度 40 新記録・幅9)"
  - path: research/experiments/caps-m4row-enscan-prelim-k52-54-20270102/output/n4star_report.json
    role: data
    note: "K8508 E2 クロスチェック k=46..54 (9/9 一致・39チェック)"
  - path: research/experiments/caps-m4row-enscan-prelim-k52-54-20270102/README.md
    role: certificate
    note: "ゲート構成・k=52 クラスターの解釈 (E3 dip 現象との同一視・定理文言への非影響)・二重出口の k=46..54 での唯一性・限界"
---

## 命題

k = 52, 53, 54 に対する以下の主張はすべて厳密 (Fraction / 整数)
計算で機械検証済み (キット `caps-m4row-enscan-prelim-k52-54-20270102`、
計 30180 チェック、全モード status PASS、再実行バイト同一)。
T52/T53/T54-EXACT キットは未出版であり、k=52..54 の en_scan 表は
何らかの形での出版自体が本項目が初めてである。

1. **a0 特徴付け値の全表確認**: a0(52)=204・a0(53)=209・a0(54)=214
   (K8511 a0series の特徴付け値) が全表で確定 — 単一初回パス
   NEXP = a0−k = 152/156/160、N=NEXP..NEXP+6 の永続窓は全行清浄。
   **a0−k 初回パス則は k=35..54 の20連続**。THRESH-FLIP 特徴付けの
   表確認は k≤54 に拡大。
2. **2独立経路の表計算**: K8490 閾値モデルが k=52/53/54 で直接厳密
   走査と 0 不一致 (符号恒等式スポット検証込み)。
3. **K8508 E2 exit 法則の k=46..54 クロスチェック (9/9)**: 行 k−4
   の表出口が base-free 閉形式 N4*(k) = min{N: k^(N+k−4)(3k³+k²+k+1)
   ≥ 3(k−4)(k−1)^(N+k−1)} と k=46..54 の全9点で一致
   (125,129,133,137,141,145,149,152,156)。出版 canonical センサス
   (k=9..45・37/37) と K8510 グリッド (k=46..48) を **k≤54 に拡大**。
   入力9レポート (k46-48 キット 891f124a・k49-51 キット 19d9664a・
   本キット) はすべて main と byte-verify 済み。
4. **k=52 tail-crash クラスター (構造ニュース)**:
   (a) 行 k−4 の count-6 失敗範囲は N≤147 で終わり、N=148=N4*−1 に
   **既知の K8508 E3 単一最終ステップ dip (count 2)** が出現、表出口は
   149=N4* ちょうど — E2「N<N4* でちょうど失敗」は dip 込みで成立。
   E3 の count-6 dip センサス {24,28} (k=9..45) は **{24,28,52} に拡大**
   (k=52 は出版検証域外・矛盾ではなく新インスタンス)。
   (b) 行 k−3 も N=149=N3−1 に単一最終ステップ dip **5→1** を示す
   (K8505/K8506 の行 k−3 dip センサス {10,17,28} は
   **{10,17,28,52} に拡大**・count 1 は新深度)。
   (c) **k=46..54 の表で初の二重出口**: 行 k−3 と行 k−2 がともに
   N=150 で表を去る (行 k−3 は 149 の dip 経由・行 k−2 は count 4
   のまま 149 で終了)。k=46..51, 53, 54 の出口はすべて単一
   (機械検証)。
   (d) 行 k−5 の出口は **N4*−2 = 147** (N4*=149) — 「行 k−5 出口 =
   N4*−1」の6連続 (k=46..51) は k=52 で破れ、k=53/54 で復帰
   (151, 155)。断続的な関係 (k=46..54 で9点中7点) として記録し
   閉形式は主張しない。
5. **k=53/54 は清浄**: テール行 (k−1..k−5) に dip なし・すべて
   階段値のまま出口・行 k−5 出口 = N4*−1。k=50..52 の crash 期間は
   持続しない。
6. **系列法則の継続 (有限観測)**: lo = 30/31/31 (ペア則
   23+⌊(k−37)/2⌋ は k=37..54 の**18連続**)、バンド崩壊幅 8/8/9
   (⌊(k−36)/2⌋ は k=38..54 の**17連続**・幅8は k=52・幅9は k=54 で
   初登場)、G6 は**20連続** (bits 523/515, 535/528, 548/541)、
   f(55)=8 は3 k で不変 (7 への低下なし・k=50..54 で5連続)、
   NEXP−N2* ギャップは3 k とも 2 (k=46..54 で 2,2,1,1,1,1,2,2,2)、
   identical stalls 43 (k=52) → **50 (k=54) 新記録**、
   dip 深度 **40 新記録** (k=54 (71,10): 46→6)。

## 限界 (過大主張なし)

- k=52..54 の全結果は有限厳密計算 (2経路・0 不一致・fail-closed)。
  系列読み取り (lo ペア則・崩壊幅則・初回パス則・stall 数・ギャップ
  系列) は観察であり全称主張ではない。
- k=52 の2つの dip は出版 dip センサス (K8508 E3 は k=9..45・
  K8505/K8506 は同範囲) の検証域外の新インスタンスであり、
  既存の定理文言には影響しない (文言は変更しない)。
- 行 k−5 出口の N4*−1 関係は断続的 (k=46..54 で9点中7点・k=52 は
  N4*−2)。閉形式の主張は行わない。
- a0(55)..a0(64) は THRESH-FLIP 特徴付けの値 (表確認は k≤54)。
  NEXP 予想 a0−k は未証明 (20連続) の初回パス則に基づく予想。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行 (K8512 は仮番号・統合時に再採番されうる)。
