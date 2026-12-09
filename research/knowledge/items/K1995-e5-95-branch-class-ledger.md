---
id: K1995
title: "E5 95候補分岐の全z類台帳: 117,170類列挙（bound照合95/95、素数冪解数照合19,721件、dichotomy全類0失敗）、scooped 20/95、neither軌道上界の更新（gap=23の4目標 27→6、neg小gap 45→22・75→40、pos(1465,2)/pos(8875105,825266) 81→36）、hard-neither類（pos(121138,35369) 6/6、pos(1465,2) 36/36、pos(8875105,825266) 36/36）、軌道単一類172/172、e4 S6b known列の符号水増し正誤（canonical総和193 vs e4-style 299）"
kind: computation
status: computed
topics: [circle-4, branch-structure, census, flip-dichotomy, quartet, pell-equation, neither]
aliases: [E5 class ledger, neither orbit bound update, hard-neither classes, canonical known erratum, scooped branches]
relations:
- type: extends
  target: K1993
  note: e4のz類上界台帳（S6b）を全クラス列挙に置き換え、known列の符号水増し（zをmod Mで正規化していない）を正誤。bound・PASS分類は不変
- type: verifies
  target: K1994
  note: 補題A/Bのdichotomyを全117,170類で機械検証（0失敗）、被覆深さ ℓ^{2k−j} を412+2,236+124点の836+3,328+216単位検査で確認、軌道類不変性を172軌道×±6ステップで確認（単一類172/172）、系Dをneither点4/4で確認
- type: related
  target: K1979
  note: センサス412点（10×窓）はS3で再検証。小窓掃引|w|≤25000の124点はすべてセンサス内（独立生成による相互検証）
artifacts:
- path: research/experiments/e5-zclass-pattern-20261209/scripts/e5_zclass_pattern.js
  role: verifier
  note: S0ピン→S1分岐表→S2スコープ分類→S3センサス再検証→S4全クラス列挙→S5-S7補題検証→S8目標台帳→S9サマリ。TOTAL_BAD=0、決定論的、2回実行byte-identical
- path: research/experiments/e5-zclass-pattern-20261209/output/run1/e5.log
  role: log
  note: 95分岐サマリ95行、gap=23の4分岐全クラス台帳（27類×4、σ・hard/soft・センサス実現つき）、OPEN gap≤80の13分岐hard/soft分析
- path: research/experiments/e5-zclass-pattern-20261209/README.md
  role: derivation-record
---

# E5 95分岐全z類台帳・パターン決定の機械検証（K1995）

## 概要

第21セッション（高速レーン）の計算結果。K1994の補題A/B・系D/E/Fを
95候補分岐に適用した**有限計算（computed）**。全称命題の正本はK1994。

## 1. 全クラス列挙（S4）

各分岐で |N'| = 2aL·C² を因数分解し、g を |N'| の平方因子として
全列挙、各 g について M = |N'|/g² の素数冪ごとに
z² ≡ Δ' (mod p^k) の解を**列挙**（Tonelli-Shanks + Henselリフト +
2進Henselリフト、e ≥ k では p^{⌈k/2⌉} の倍数）し、CRT結合。

- 列挙総数 **117,170類**、分岐ごとの総数は e4.log S6b の bound と
  **95/95で一致**（e4のzBound = Σ_g ∏ countPP の独立再実装）。
- 素数冪ごとの解数は countPP（e4 S6cで総当たり検証済み）と
  **19,721件すべて一致**。
- **dichotomy（補題A/Bの z ≡ ±3pq (mod ℓ^{2k−2j}) がちょうど一方）を
  全117,170類・全決定単位で機械検証: 0失敗**。

## 2. スコープ分類（S2）とneither軌道上界（系D）

95候補分岐のうち **20分岐がscooped**（全単位が補題A/Bスコープ内:
3 ∤ C かつ (v₂(C) = 0 ∨ pq 奇数)）。残り75分岐は ℓ=3 単位か
pq 偶数の2単位を含み OPEN 類として保守的に計上。

scooped 20分岐の neither軌道上界（= #MIXED類、e4 boundからの更新）:

| 分岐 | bound | MIXED | 上界更新 | hard-neither類 |
|---|---|---|---|---|
| pos(554,109) | 27 | 6 | 27→6 | 0 (5,89とも≡1 mod 4, soft) |
| pos(2957,10) | 27 | 6 | 27→6 | 0 (7はhard, 421はsoft) |
| pos(9962,6997) | 27 | 6 | 27→6 | 0 (5,593ともsoft) |
| pos(121138,35369) | 27 | 6 | 27→6 | **6/6 (199,431とも≡3 mod 4)** |
| neg(377,197) | 45 | 22 | 45→22 | 0 |
| neg(949,493) | 45 | 22 | 45→22 | 2 |
| neg(3809,3137) | 45 | 22 | 45→22 | 2 |
| neg(5317,2965) | 45 | 22 | 45→22 | 0 |
| neg(1097,593) | 75 | 40 | 75→40 | 0 |
| pos(1465,2) | 81 | 36 | 81→36 | **36/36 (7,11,19)** |
| pos(46705,24578) | 81 | 36 | 81→36 | 0 |
| pos(8875105,825266) | 81 | 36 | 81→36 | **36/36** |
| neg(1949,1061) | 135 | 88 | 135→88 | 0 |
| neg(2809,1921) | 135 | 88 | 135→88 | 0 |
| neg(36037,18721) | 135 | 88 | 135→88 | 0 |
| pos(53954,5017) | 162 | 36 | 162→36 | 0 |
| （ほか4分岐はe5.log S9参照） | | | | |

scooped かつ #MIXED = 0 の分岐は存在せず（#MIXED > 0、系Dによる
大域neither自由性の閉包なし）、**上界更新20/20**。

## 3. hard-neither類（系F）の帰結

単位がすべて ≡ 3 (mod 4)（または j ≥ 1）の分岐では、MIXED類は
すべてhard-neither類（実現されれば必ずneither）:

- **pos(121138,35369)**（C = 85769 = 199·431）: 6 MIXED類すべて
  hard-neither。**大域neither自由 ⟺ 6類がすべて未実現**。
  類は (g, z) で完全に特定済み（e5.log S8に全座標）。
- **pos(1465,2)**（C = 1463 = 7·11·19）: 36/36。
- **pos(8875105,825266)**: 36/36。
- neg(3809,3137), neg(949,493): 2/22（部分）。

4目標分岐（gap=23組）のうち3つは soft を含み、実現点ごとの
w² ≡ −1 (mod ℓ^k) 脱出条件の判定が残る。pos(121138,35369) は
実現判定のみ残る（長期レーン: ε' は10^490超）。

## 4. 軌道類不変性の機械確認（S6）

ε' が既知の35分岐（周期 ≤ 2000）のセンサス点172軌道を ±6 ステップ
歩行（計2,236点、座標は最大~10^730）。各点で on-branch・類表内照合・
補題A/B被覆検査（3,328単位検査、0失敗）。

- **172/172軌道が単一類**（K1994の不変性命題の機械確認）。
  g も z も軌道上不変であり、実現類 ⟷ 軌道の全単射（K1992補題4との
  併用）が数値的に確認された。

## 5. センサス・小窓掃引による独立検証（S3, S5, S7）

- S3: センサス412点を再検証（on-branch・窓内・補題R・クラス再計算・
  計数一致 main180/flip180/both48/neither4/beyond4）。
- S5: センサス点の類はすべて類表内。被覆深さ ℓ^{2k−j} 割り切りを
  836単位検査（0失敗）。soft-both（σ = +1 かつ単位が反対側も被覆）
  は160件観測（soft脱出の実例）。neither点4/4の類は OPEN
  （pos(89,17) は unscooped: 単位9 = 3²）。系Dと整合。
- S7: |w| ≤ 25000 の全数掃引で124点を独立生成（30分岐）。
  **全124点がセンサス集合内**（K1979の10×窓センサスの独立相互検証）、
  類表内、補題検査216単位（0失敗）。

## 6. e4 S6b known列の正誤

e4のS6bは類の鍵を (g, String(z)) とし、z を mod M で正規化していなかった
（w < 0 の点で z が負の BigInt になる）。このため (w, r) と (−w, −r)
（同じ正規類）が異なる鍵として数えられ、known が約2倍に水増しされていた。
E5では e4-style の鍵計算を正確に再現して **95/95で known 一致**を確認
した上で、正規化した known（canonical）を計上:

- e4-style known 総和 299 → **canonical 総和 193**。
- 4目標分岐の canonical known = 2（e4記録の4）、canonical gap = 25
  （e4記録の23は過小評価）。
- bound 列・PASS/OPEN分類・ε'台帳への影響なし（K1993の結論は不変）。

## 7. エピステミック状態

- 11×11空盤の大域neither自由性はUNKNOWNのまま。本計算は95候補分岐の
  上界精密化・構造補題の機械検証が成果（verdicts不消費）。
- 4目標分岐の大域判定は「6つのMIXED類が実現されるか」に還元。
  その実現判定（ε'巨大、形式類群・主性判定）は長期レーン。
- unscooped 75分岐を閉じるには ℓ=3 単位・pq偶数2単位のパターン決定
  補題が必要（K1994 §6）。
