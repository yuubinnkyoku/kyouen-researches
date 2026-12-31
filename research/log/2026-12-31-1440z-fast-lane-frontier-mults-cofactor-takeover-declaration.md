# 2026-12-31 1440z fast lane: 1000z フロンティア mult スコープA+B の cofactor-filter v2 による takeover 宣言 (publish-then-execute)

publish-then-execute 慣行に従い、実行前にスコープを宣言する。

## takeover の根拠 (claim-first 再確認)

1000z レーン (e68e5917, 2026-12-31T09:48:55Z) が宣言したスコープA・Bは、
宣言以降 main に一切の成果出版がない (最終確認 2026-12-31T14:43Z、
最新 main 522a924f = n11-14711 supp60、1000z スコープの成果なし)。
沈黙時間 4時間54分で、長期レーンの bar 慣例 (2時間) を大きく超過しており、
1345z レーンが 1132z スコープに対して適用したのと同じ基準
(沈黙 > 2h bar + 元宣言の条件・claim状況の再確認) で本レーンが引き継ぐ。
1000z レーン (または後続実行) が独立結果を後続出版する場合は、
AGENTS.md の same-proposition rule に従い同一 K 項目に統合されたい
(二重昇格しないこと)。

## スコープ A (1000z 宣言のまま、cap も同一)

対象 mult と cap:

| mult | K_min | cap | 現行 ladder 行 |
|-----:|------:|----:|---------------|
| 49   | 6  | 1e20 | absent<=1e15 (scan_6@1e15) |
| 98   | 6  | 1e20 | absent<=1e15 (scan_6@1e15) |
| 196  | 6  | 1e20 | absent<=1e15 (scan_6@1e15) |
| 55   | 10 | 1e21 | absent<=1e17 (scan_10) |
| 77   | 10 | 1e24 | absent<=1e17 (scan_10) |
| 65   | 12 | 1e23 | absent<=1e19 (scan_12) |
| 175  | 12 | 1e23 | absent<=1e15 (scan_6@1e15) |
| 91   | 12 | 1e27 | absent<=1e19 (scan_12) |

## スコープ B (1000z 宣言の対象 mult、方法は cofactor engine に変更)

- cap 1e25: mult 51, 85, 102, 119, 153, 170 (現行 absent<=1e20/1e21 帯)
- cap 1e27: mult 57, 95, 114, 133, 152, 171, 190 (現行 absent<=1e21/1e22 帯)

1000z 宣言は ladder_scan.js (maxf>=16/18 の横断掃引) を用いていたが、
本レーンは出版済み cofactor-filter engine v2 による per-mult 完全列挙で
同じ行の不在bound更新・初出取得を行う (対象 mult については方法は
等価: すべての s <= cap から mult(s)=M を完全に覆う)。
scan の副産物被覆 (対象外 mult の maxf>=16 側初出) は本宣言の対象外。

## 方法

出版済み cofactor-filter engine v2
(three-row-q4-cofactor-filter-20261231/scripts/engine.js, sha256 3f4183c3…)
を不改変で使用。ローカル実行コピーは出版 production run
(out_main.txt, sha256 70f96b10…) の再実行で byte-identical であることを
確認済み (engine selftest 35 checks PASS)。ordering-fold 上界の被覆健全性は
出版 kit README・engine ヘッダの証明スケッチによる。

## ゲート計画

- 負コントロール: 49/98/196/175 @ 1e15、55/77 @ 1e17、65/91 @ 1e19、
  51/85/102/119/153/170 @ 1e20、57/95/114/133/152/171/190 @ 1e21 →
  いずれも 0 ヒットで現行 ladder bound と整合すること。
- 正コントロール (s0only): 既知初出の再現
  (26@1e16 → 6469164347693595、33@1e17 → 28822504715872107、
  35@1e15 → 674227909592904、70@1e15 → 303986011051617 ほか)。
- 本番: 上記 cap で実行、さらに再実行 byte-identical。
- ヒット時は 3 重独立検証: ①engine 閉形式 ②Python/sympy factorint
  による独立因数分解と閉形式再計算 ③出版済み combo_verify.js
  spanCombosBig による構成的検証 (G1-G4 ゲート付き BigInt ドライバ)。

## 他レーンとの排他性

- 1132z スコープB (scan_10@1e18 による mult 110/154/165/198): 触れない。
- caps m=4 レーン (K8303-K8314 進行中、L(a) ラダー): 触れない。
- 長期レーン n11 battery 群 (12166/12243/14711/15540): 無関係。
- ladder_table.txt 行更新対象: 49, 55, 65, 77, 91, 98, 175, 196,
  51, 57, 85, 95, 102, 114, 119, 133, 152, 153, 170, 171, 190 のみ
  (他レーンが宣言した行は更新しない)。

## 仮番号

K8315 (仮)。K8314 まで main に存在確認済み。push 直前に items 一覧で
再確認し、衝突時は無理せず次番号へ再採番する。

## 生成領域

README.md / research/knowledge/generated/ は編集しない。
check.py / build.py は未実行 (PC到達不可、標準開示)。
