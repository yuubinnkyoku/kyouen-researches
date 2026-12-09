---
id: K1997
title: "E6 95分岐全scooped台帳: 補題A'適用で scooped 95/95、117,170類の再分類（DEAD 37,974・MIXED 44,254・boundLive 79,196）、neither軌道上界の大更新（neg(17305348,12046613) 18144→4788、pos(301729,60817) 14688→6180、pos(577,145) 6732→1728、pos(89,17) 208→36）、e5完全再現95/95（typeE5再現、e5-MIXED分解 kept 28,960 / lostToDead 13,872 / newFromThree 15,294）、e5-scooped 20分岐は型完全一致、MIXED=0の分岐は0個（新規の構造的閉包なし）"
kind: computation
status: computed
topics: [circle-4, branch-structure, census, flip-dichotomy, quartet, pell-equation, neither]
aliases: [E6 scooped ledger, DEAD class census, neither orbit bound update 95 branches, e5 replication cross-check, boundLive]
relations:
- type: verifies
  target: K1996
  note: 補題A'の全数値的側面を機械検証。S2前提（v₃(aL)≥2・k≥2で=2・pq偶数2単位不在）95/95、S3/S6/S7で補題A'点検査2,300件（3|r・付値和=2k・k=1の(1,1)）0失敗、S4 dichotomy 0失敗、実点の被覆深さ2k−j・ブロック側jちょうどを検査
- type: extends
  target: K1995
  note: e5台帳（scooped 20/95）を95/95に拡大。e5の分類をtypeE5として完全再現（95/95）し、e5-MIXED類のDEAD化（lostToDead）とe5-OPEN類のMIXED化（newFromThree）に分解。e5-scooped 20分岐はe6型と完全一致（DEAD 0）
- type: related
  target: K1993
  note: e4のz類上界（Σ_g Z(|N'|/g²)）は全95分岐で #MIXED に精密化。j=0類のDEAD化で boundLive = bound − #DEAD が実現可能類の上界になる（e4の9つのthreshold PASS分岐を除き構造的閉包は0と確定）
- type: related
  target: K1979
  note: センサス412点・軌道歩行2,236点・全数掃引124点はすべて類表内で再検証（計数 main180/flip180/both48/neither4/beyond4 一致）
artifacts:
- path: research/experiments/e6-zclass-three-unit-20261209/scripts/e6_zclass_three_unit.js
  role: verifier
  note: S0ピン→S1分岐表→S2スコープ分類（95/95 scooped）→S3センサス→S4全クラス再分類→S5-S7補題検証→S8目標台帳→S9サマリ（e5完全再現クロスチェック）。TOTAL_BAD=0、決定論的、2回実行byte-identical
- path: research/experiments/e6-zclass-three-unit-20261209/output/run1/e6.log
  role: log
  note: 95分岐サマリ95行（k3/bound/DEAD/boundLive/MIXED/e5分解/structFree）、gap=23の4分岐全クラス台帳、gap≤80分岐のhard/soft分析
- path: research/experiments/e6-zclass-three-unit-20261209/README.md
  role: derivation-record
---

# E6 95分岐全scooped台帳・補題A'の機械検証（K1997）

## 概要

第22セッション（高速レーン）の計算結果。K1996の補題A'（ℓ=3単位）と
pq偶数2単位のvacuous性を95候補分岐に適用した**有限計算（computed）**。
全称命題の正本はK1996。e5キット（K1995）の完全上位互換で、e5の全結果を
typeE5として再現した上で3単位の決定を加える。

## 1. スコープ分類（S2）: scooped 95/95

- 95候補分岐の全単位が補題A/A'/Bのスコープ内（**scooped 95/95、unscooped 0**）。
- 前提検査: 3 | C かつ k ≥ 2 の分岐で v₃(aL) = 2 ちょうど、
  3 | C の全分岐で v₃(aL) ≥ 2（0失敗）。
- pq偶数かつ 2 | C の分岐は0個（gcd(C,pq)=1、K1996 §2の機械確認）。

## 2. 全クラス再分類（S4）: DEAD台帳

117,170類（e4/e5と同一の列挙、bound照合95/95、countPP照合19,721件）を
補題A'込みで再分類:

- **DEAD 37,974類**: 3 | C の分岐で v₃(g) = 0 のz類（3 ∤ g は実現不能、
  K1996補題A'(ii)）。**boundLive = 117,170 − 37,974 = 79,196**。
- **MIXED 44,254類**: 系D'により #neither軌道 ≤ #MIXED が全95分岐で成立。
- **dichotomy 0失敗**: 全クラス・全決定単位で z ≡ ±3pq (mod 3^{2k−2j})
  （ℓ=3単位は z ≡ ±3pq (mod 3^{2k−2j})）がちょうど一方成立
  （K1996 (vi)の機械確認）。

## 3. e5完全再現クロスチェック（S9）

e5の分類をtypeE5（ℓ=3単位のsigを'U'、scoopedは!has3 で再現）として計算し:

- **typeE5計数・bound・canonicalKnownがe5.log S9と95/95で完全一致**
  （e5の結果がe6の部分集合であることの機械保証）。
- e5-MIXED 42,832類の分解: **kept 28,960（e6でもMIXED）+ lostToDead 13,872
  （DEAD化: 3 ∤ g の類）**、95/95分岐で kept+lost = e5MIXED。
- **newFromThree 15,294**: e5でOPEN（3単位のsig未決定）だった類のうち
  補題A'でMIXEDと確定したもの。
- e6 MIXED 44,254 = kept 28,960 + newFromThree 15,294 ✓。
- **e5-scooped 20分岐はe6型と完全一致（DEAD 0、型の変更なし）20/20**
  （e5の確定結果がすべて保存されることの保証）。

## 4. neither軌道上界の更新（系D'、75分岐の新規scooped）

上界 = #MIXED（e4のz類boundからの更新）。主要分岐:

| 分岐 | k₃ | bound | DEAD | boundLive | MIXED | e4 bound → |
|---|---|---|---|---|---|---|
| neg(17305348,12046613) | 2 | 18144 | 6804 | 11340 | **4788** | 18144→4788 |
| pos(301729,60817) | 2 | 14688 | 5508 | 9180 | **6180** | 14688→6180 |
| pos(2026009,53353) | 2 | 7344 | 2754 | 4590 | **3586** | 7344→3586 |
| pos(577,145) | 3 | 6732 | 1836 | 4896 | **1728** | 6732→1728 |
| pos(5473,1) | 2 | 6048 | 2268 | 3780 | **1956** | 6048→1956 |
| pos(471745,99793) | 4 | 4284 | 918 | 3366 | **2434** | 4284→2434 |
| neg(1338397,1020548) | 2 | 3888 | 1458 | 2430 | **1770** | 3888→1770 |
| pos(89,17) | 2 | 208 | 78 | 130 | **36** | 208→36 |
| neg(2137,1220) | 2 | 144 | 54 | 90 | **18** | 144→18 |

（全95分岐の台帳はe6.log S9参照。k₃ = v₃(C)。）

特記事項:

- **pos(89,17)**: e5で unscooped（単位9 = 3²）だったため OPEN 扱い。
  補題A'でMIXED 36類に確定（DEAD 78類、newFromThree 36）。
  センサスのneither点4点はすべてMIXED類に帰着（系D'確認 4/4）。
- **neg(2137,1220)**: e4のthreshold PASS 9分岐のひとつだが、構造ルート
  （MIXED=0）では閉じないことが確定（MIXED 18 > 0）。e4のthreshold定理
  （√ε'窓）と本項の構造上界は独立なルート。
- **MIXED = 0 の分岐は0個**: 95分岐すべて #MIXED > 0 で、系D'による
  大域neither自由性の閉包は今回も無し（e4 threshold PASS 9分岐を除く）。

## 5. hard-neither類（gap≤80分岐、S8）

e5で OPEN gap≤80 とされた13分岐のhard/soft分析をscooped化した上で更新:

- pos(121138,35369): **6/6 hard**（199,431 とも ≡ 3 mod 4）
- pos(1465,2): **36/36 hard**、pos(8875105,825266): **36/36 hard**
- neg(3809,3137), neg(949,493): 2/22 hard
- ほかは soft（5, 593, 421, 89 など ≡ 1 mod 4 の単位を含む）
- 3単位を含む分岐では、3単位は非neutralで常にhard（K1996系E'）だが
  他単位のsoft性が効く分岐は soft のまま。

## 6. センサス・軌道・全数掃引の検証（S3, S5, S6, S7）

- S3: センサス412点を再検証（計数一致）。**補題A'点検査324件**
  （3 | r、v₃(s⁺)+v₃(s⁻) = 2k、k=1 で (1,1)）0失敗。
- S5: neither点4/4がMIXED類（系D'）。補題A/B被覆検査1,552単位、
  soft-both 160件（e5と同一、scooped 20分岐は不変であることの確認）。
- S6: 35分岐172軌道を±6ステップ歩行（2,236点、補題A/B検査7,384単位、
  補題A'点検査1,872件）。**172/172軌道が単一類**（不変性命題の再確認）。
- S7: |w| ≤ 25000 の全数掃引124点（30分岐）、全点センサス内・類表内。
  補題A'点検査104件。

## 7. エピステミック状態

- 11×11空盤の大域neither自由性はUNKNOWNのまま（verdicts不消費、
  WIN/LOSS裁定はchain ownerのみ）。
- 95分岐すべてで #neither軌道 ≤ #MIXED が成立するが、MIXED類の実現判定
  （= neither軌道の存在判定、形式類群・主性判定）は長期レーン。
- 構造ルートの残る伸びしろ: MIXED類の実現可能性の一般則（例:
  hard-neither類の未実現性の十分条件）が次の未解決事項。
