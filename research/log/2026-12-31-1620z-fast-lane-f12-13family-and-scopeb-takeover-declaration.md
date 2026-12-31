# 2026-12-31 1620z fast lane: F=12 帯 13-family 未宣言 6 mult (117/130/143/169/182/195) + 1132z スコープB (110/154/165/198) takeover の cofactor-filter 宣言 (publish-then-execute)

publish-then-execute 慣行に従い、実行前にスコープを宣言する。

## スコープ P (未宣言の F=12 帤 13-family 6 mult)

ladder_table.txt の F=12 帯は absent 8 mult (65, 91, 117, 130, 143, 169, 182, 195) と
found 6 mult (26, 39, 52, 78, 104, 156)。このうち 65/91 は 1000z レーンが宣言し
1440z レーンが実行済み (FO(65)=17053537514644568138013, FO(91)=34623309731414550746819031)。
残る 6 mult はすべて 13 の倍数 (13·9, 13·10, 13·11, 13², 13·14, 13·15) で、
1000z/1132z/1135z/1440z のいずれの宣言にも含まれていない
(main の log 検索で該当宣言なしを確認、最終確認 2026-12-31T16:20Z)。

| mult | K_min | 現行 ladder 行 | 今回の cap |
|-----:|------:|---------------|-----------:|
| 117 | 12 | absent<=1e19 (scan_12) | 1e23 |
| 130 | 12 | absent<=1e19 (scan_12) | 1e25 |
| 143 | 12 | absent<=1e19 (scan_12) | 1e25 |
| 169 | 12 | absent<=1e19 (scan_12) | 1e25 |
| 182 | 12 | absent<=1e19 (scan_12) | 1e25 |
| 195 | 12 | absent<=1e19 (scan_12) | 1e25 |

cap 根拠: 出版 engine v2 不改変の prefix 選択の実行可能性 (plan mode)。
117 は 1e24 で INFEASIBLE ({12,2,2,1} の walkEst が WALK_HARD 4e6 を超過)、
他の 5 mult は 1e25 まで feasible (最大 costMs ~36s・maxB 1.25e8 < B_HARD 2e8)。

## スコープ Q (1132z スコープB の takeover)

1132z レーン (9ae056cb, 11:27:45Z) のスコープB (scan_10@1e18 による mult 110/154/165/198
の不在 1e17→1e18) は、宣言以降 4 時間 45 分以上沈黙 (最終確認 16:20Z、
最新 main = n11-12166 TAKEOVER7、スコープB の成果なし)。
1345z レーンが同一宣言のスコープA に適用した基準 (沈黙 > 2h bar + claim 再確認) で
本レーンが引き継ぐ。方法は scan_10 でなく cofactor engine v2 による per-mult 完全列挙
(対象 mult については等価被覆: すべての s <= cap から mult(s)=M を完全に覆う)、
cap は 1e20 (1132z の 1e18 を大きく上回る)。
110/154/165 は余裕があれば 1e21 に延伸 (198 は 1e21 で {10,2,2,1,1} walkEst 2.7e6・
推定 ~11 分のため 1e20 で止める)。

| mult | K_min | 現行 ladder 行 | 今回の cap |
|-----:|------:|---------------|-----------:|
| 110 | 10 | absent<=1e17 (scan_10) | 1e20 (延伸 1e21) |
| 154 | 10 | absent<=1e17 (scan_10) | 1e20 (延伸 1e21) |
| 165 | 10 | absent<=1e17 (scan_10) | 1e20 (延伸 1e21) |
| 198 | 10 | absent<=1e17 (scan_10) | 1e20 |

1132z (または後続実行) が scan_10@1e18 を後続出版する場合は same-proposition rule により
同一 K 項目に統合されたい (二重昇格しないこと)。

## 方法

出版済み cofactor-filter engine v2
(three-row-q4-cofactor-filter-20261231/scripts/engine.js, sha256 3f4183c32b551711e03dba1f3b6639669bc215e156df000aaae25a738ab218cc)
を不改変で使用。ローカル実行コピーは sha256 完全一致を確認済み、selftest 35 checks PASS。
ordering-fold 上界の被覆健全性は出版 kit README・engine ヘッダの証明スケッチによる。

S=1 側: 出版 pell60 表 (s_60 = 1.212e46) の mult 集 {0,1,4,13,22,40,121,364,1093,9841} に
対象 10 mult はいずれも不含のため、S=1 側は全域で不在
(engine は S=1 パターンも歩くため二重被覆)。

## ゲート計画

- 負コントロール: P 系 6 mult @ 1e19 → 0 ヒット (scan_12 ladder 整合)。
  Q 系 4 mult @ 1e17 → 0 ヒット (scan_10 ladder 整合)。
- 正コントロール (s0only): F=12 found 6 mult (26/39/52/78/104/156) @ 1e19 で既知 FO を
  6/6 再現、F=10 found 3 mult (66/132/176) @ 1e18 で 3/3 再現。
- 本番: 上記 cap で実行、byte-identical 再実行。
- ヒット時は 3 重独立検証: ①engine 閉形式 ②Python/sympy factorint による独立因数分解と
  閉形式再計算 ③出版済み combo_verify.js spanCombosBig による構成的検証
  (G1-G4 ゲート付き BigInt ドライバ、s > 2^53 は BigInt s を直接渡す)。

## 他レーンとの排他性

- 1440z frontier-cofactor レーン (21 mult: 49,55,65,77,91,98,175,196,51,57,85,95,102,114,119,133,152,153,170,171,190):
  触れない (65/91 の行も更新しない)。
- caps m=4 レーン (K8303-K8320 進行中): 触れない。
- 長期レーン n11 battery 群: 無関係。
- ladder_table.txt 行更新対象: 117, 130, 143, 169, 182, 195, 110, 154, 165, 198 のみ
  (他レーンが宣言した行には触れない)。

## 仮番号

K8321 (スコープP)、K8322 (スコープQ)。K8320 まで main に存在確認済み (15:21:38Z)。
push 直前に items 一覧で再確認し、衝突時は無理せず次番号へ再採番する。

## 生成領域

README.md / research/knowledge/generated/ は編集しない。
check.py / build.py は未実行 (PC到達不可、標準開示)。
