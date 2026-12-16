# 2026-12-16 0200z 高速レーン: 行上界 P(w) の正方盤 M(n) への転送定理（K2482）

## 実行概要

- 0100z 実行の sn-square M(n) センサス拡張（n=26..33・commits d814ed57/398a5569）の直後、
  K2478 が残した「n > 33 は M(n) が確定しない限り同じ主張はできない」課題に着目。
- 固定幅レーンの行上界 P(w)（results/fixed-width/pw_circle_point_max.csv・
  w=2..83 全幅 proved-exact）を正方盤に適用すると maxCircle(n) ≤ P(n) が
  定義から自明（転送補題）であることに気づき、P(n) < n の範囲で M(n)=n が
  センサス不要で全称確定できることを発見。
- 重複確認: search_code「maxCircle P(w) 正方」「M(n) 行上界 転送」等で空。
  K0776/K0778/K0813/K0789 は固定幅レーンの M_{w,q} 用で正方盤 M(n) への言及なし。
  K2478 も接続を知らず「n > 33 は確定しない限り主張不能」と書いていた。

## 主結果（K2482 として昇格・全称定理）

1. **転送補題**: maxCircle(n) ≤ P(n)（n×n は w=n, m=n の盤なので定義から自明）。
2. **定理 1**: P(n) < n が 17 ≤ n ≤ 83 の全 n で成立 → **M(n)=n（17 ≤ n ≤ 83・全称）**。
   n=34..83 はセンサス不要の新規確定。
3. **定理 2（K0776）**: 偶数 n ≥ 16 で P(n) ≤ 2⌈n/2⌉ = n → **M(n)=n（全偶数・n ≥ 84 含む）**。
4. **定理 3**: 奇数 n ≥ 85 で **M(n) ≤ n+1**（M ∈ {n, n+1} は open・n=15 が M=16=n+1 の唯一確定例）。
5. **小幅全称値**: M(4)=M(5)=M(6)=8・M(8)=M(9)=M(10)=12・M(12..16)=16（P 上界=witness 下界）。
6. **系（s_n 全称下界）**: s_n ≥ 9 (n ≥ 53)・s_n ≥ 10 (n ≥ 82) が新規。
   既存の ≥7 (n ≥ 17)・≥8 (n ≥ 32) の n ≥ 34 側が全称化。閾値は鋭い（n=16/31/52/81 で不成立）。
   奇数 n ≥ 85 は M ≤ n+1 のみで k=8 排除 n ≥ 55。偶数 n の全称下界 ~ (6n)^{1/3}
   （K1920 crude (3n)^{1/3} から 2^{1/3} 改善）。
7. **交叉整合**: maxCircle(26..33)=24=P(26..33) は転送補題の等号達成・witness 650 円は
   K0784 の S*={0,1,3,4,7,10,15,18,21,22,24,25} と同一。固定幅レーンと sn-square
   センサスの独立到達が相互検証となる。

## 検証キット

research/experiments/square-mn-row-transfer-0200z-20261216/:
- scripts/pw_transfer_check.js（10チェック・全PASS・3回 stdout byte-identical）
- output/: log.json・run{1,2,3}.{log,err}・census-summary.json（K2478 ext26-33 キット
  log.json から抽出・blob a8c29f92…）・csv_snapshot.txt（repo CSV の同一内容・82行）
- チェック: CHK-CSV-MATCH（ハードコード P 表 ≡ CSV・全行 proved-exact）・
  CHK-P-TABLE・CHK-P-WITNESSES（10/50/130/650/2210 円の整数点数 8/12/16/24/32）・
  CHK-CENSUS-CONSISTENT・CHK-M-UNIVERSAL-17-83・CHK-M-EVEN-GE84・CHK-M-ODD-GE85・
  CHK-M-SMALL・CHK-SN-EXCL（鋭さ・下行閉包）・CHK-LB-ASYM（report only）

## K 番号の経緯

- K2480/K2481 は並走実行（w3q-defect-spectrum・commit 1c503b51・01:33:33Z）が
  欠陥 spectrum 命題で使用済みだったため、**K2482** を使用（直前の main 再取得で
  確認・push 前に再確認）。

## K2478 への追記

- relations に extended_by K2482 を追加。
- k=8 排除「n > 33 は判定不能」に 0200z 追記（n ≥ 53・n ≥ 82 に拡張）。
- 位置づけ・限界の3項（n > 33 の限界・LB' の弱さ・maxCircle n ≥ 34）に
  K2482 による解消を付記。末尾に追記セクション。

## 意味づけ

- sn-square センサスレーンの n=34..39 拡張は不要になった（定理で全称確定済み）。
  センサスの価値は M(n)=n の交叉検証と n ≤ 16 の円優位域・n=3,7,11 の確定値のみ。
- 高速レーンの s_n 下界改善は今後 P(w) 表の延伸（w ≥ 84・固定幅レーン）に
  直接つながる: P(84) 確定で奇数 n ≥ 85 の一部が M(n)=n に落ちる可能性。
- 次回候補: ①P(w) の w=84+ witness 探索の固定幅レーンとの接続、②奇数 n ≥ 85 の
  M(n) ∈ {n, n+1} 決定（11050 円系の n=85 前後での評価）、③s_12/s_13 レーン
  （K1206/K1223）への LB'=6 供給の活用、④r 人対戦・d 次元版への転送補題の一般化。

## 規約

- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。branch/PR なし・main 直接反映。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
