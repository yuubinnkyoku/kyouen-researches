# 2026-12-31 0510z fast lane: 不在ラダー確定・17 新初出・mult=40 コリジェンダム（成果報告）

宣言: commit 96580bad（05:07Z、publish-then-execute）
実験: research/experiments/three-row-q4-absence-ladder-20261231/
項目: K8278（不在ラダー）、K8279（mult=40 コリジェンダム）

## 実行内容

宣言通り 3 点を完了した。(c) の search6@1e14 whale は時間切れのため
future work とする。

### (a) mult=40 コリジェンダム（K8279）

K8269 census_9e7 の「40 @ 64888833」が mult=40 の exact 初出であり、
K8277 の「40 ≤ 1.46e12」は正しいが既知事実より弱い上界であることを確認。
s = 64,888,833、s²+8 = 17⁴·41·113·857·12697、D=80、S=0、mult=40 を
閉形式と構造検証（combos=80・hits=40・selfConj=0・正準方程式全解 PASS）で
独立再確認。K8277 の {4,1,1,1,1} ウォーク・ブロッカーは不要。

### (b) 不在ラダーの一般化（K8278）

ladder_scan.js（新規、BigInt 単体エンジン）で forced mult ≤200 の
145 個（12 prevFound + 133 ladder）を全て分類:

- **17 個の新・確定初出**: mult=19, 26, 33, 34, 38, 39, 52, 66, 68, 76, 78,
  92, 104, 132, 136, 156, 176（各 scan の全列挙 + 構造検証 PASS + S=1 側
  Pell 非実現で exact）。
- **116 個の認証済み不在下界**: F=10 系 ≤1e17、F=12 系 ≤1e19、F=16 系 ≤1e23、
  F=18 系 ≤1e24、F=22 系 ≤1e28、F=28/30/36/40/42 系 ≤1e28（候補 0）、
  F≥46 奇 K 系は自明下界 17^(K/2)（最大 m=199 で 1.212e46）。
  F=6 系 11 個のみ 1e13 のまま。
- **S=1 側**: Pell 家族 k≤60 を独立再計算（published pell46_report と
  MATCH-60/60、s_60 = 1.212e46）。実現 mult は {0,1,4,13,22,40,121,364,1093,9841}
  のみで、ラダー mult は全て非実現 → S=1 側も全域 ≤1.21e46 で不在。

走査の完全性: maxf≥F の全 span を Hensel p^F 進行で列挙、棄却は
v2/inert/D>401 のみ（構造的）。rho cap 超過 1 件（scan_16）は開示の上
resolve_unres.js で解決（mult=34 span、初出なし、hits に追記）。
ゲート G1（search11 dump 104 span 完全再現）〜G4 全走査 PASS、
selftest 0 mismatch。

### (c) search6@1e14 whale（未実施）

F=6 系 11 mults（35,49,70,98,105,126,140,147,175,189,196）の 1e13→1e14
延長は ~8.3M 候補の whale が必要で本セッションの時間外。
ladder_table.txt では 1e13 のまま記録済み。次回の fast lane 候補。

## エピステミック状態

- 17 初出は exact（有限完全列挙 + 構造検証 + S=1 Pell 被覆）。
- 不在下界は認証済み有限完全列挙（非存在の全称証明ではない）。
- mult=40 コリジェンダムは記録修正のみ。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。check.py/build.py は
  PC 到達不可のため未実行（scheduled task 環境）。

## 11×11 長期レーンへの接続

ラダー自体は 3xM q=4 comp2 の mult 構造論で 11×11 には直接効かないが、
ladder_scan.js の Hensel 進行列挙と isqrtBig 二分探索版（17^46 以上で
線形補正がハングするバグの修正）は今後の大きな数の走査で再利用可能。
