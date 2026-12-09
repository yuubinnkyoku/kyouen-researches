---
id: K1999
title: "E7 全95分岐hard-neitherセンサス: hard-neither類 16,646/44,254 MIXED、all-hard（完全還元）分岐21個（うち15個が新規の非PASS完全還元目標、3個はe4-PASS分岐の構造的説明）、pos(89,17)で両側界 2 ≤ #neither軌道 ≤ 36（初の正の下界、窓内実確認neither軌道2本）、系F直接検査4点0失敗、命題G同値性95/95（条件外偶然all-hard 0件）"
kind: computation
status: computed
topics: [circle-4, branch-structure, census, flip-dichotomy, quartet, pell-equation, neither]
aliases: [E7 hard-neither census, all-hard branches, window-confirmed neither orbits, Proposition G equivalence]
relations:
- type: verifies
  target: K1998
  note: 命題Gを95分岐で機械検証（条件を満たす21分岐すべてall-hard・違反0・条件外偶然0件の同値性）。系H下界の実例（pos(89,17)実現hard-neither 2類=窓内確認neither軌道2本）。系F直接検査（hard-neither類のセンサス点4点すべてneither）
- type: extends
  target: K1997
  note: e6台帳（MIXED・DEAD・boundLive）にhard/soft内訳を全95分岐で追加。e5/e6のS8 hard/soft表（gap≤80の13分岐）と照合一致
- type: related
  target: K1993
  note: e4-PASS 9分岐のうち3つ（pos(1018,101)/pos(21865,3074)/neg(33973,17876)）がall-hard: 大域neither自由（threshold証明済み）と「全MIXED類未実現」が整合
artifacts:
- path: research/experiments/e7-hardneither-census-20261209/scripts/e7_hardneither_census.js
  role: verifier
  note: e6スクリプト（sha256ピン47d5d373…）にS10（hard-neitherセンサス+系F直接検査+S8照合）とS10b（命題G検査）を追加した相対生成。TOTAL_BAD=0、決定論的、2回実行byte-identical
- path: research/experiments/e7-hardneither-census-20261209/output/run1/e7.log
  role: log
  note: S10全95分岐表（gap/pass/bound/DEAD/MIXED/hard-neither/soft/realizedMixed/realizedHardNeither）+ S10b命題G検査
- path: research/experiments/e7-hardneither-census-20261209/README.md
  role: derivation-record
---

# E7 全95分岐hard-neitherセンサス（K1999）

## 概要

第22セッション（高速レーン）の第2成果。K1997のe6台帳（全95分岐scooped、
MIXED 44,254類）に対し、hard/soft内訳（K1994系E・K1996系E'）を
**全95分岐**で計算した有限計算（computed）。全称命題の正本はK1998
（命題G・系H）。

## 1. センサス総計（S10）

- **hard-neither類 16,646 / MIXED 44,254**（37.6%、soft 27,608）。
- センサス窓内実現MIXED類 50、うち実現hard-neither類 **2**
  （すべて pos(89,17)、= 窓内確認neither軌道2本）。
- **系F直接検査**: hard-neither類に属するセンサス点4点（pos(89,17)の
  neither点4点）はすべて cls=neither。0失敗（K1994系Fの機械確認）。
- S8のgap≤80表（13分岐）のhard-neither計数とS10再計算は13/13一致。

## 2. all-hard分岐（完全還元）21個

MIXED > 0 かつ hard-neither = MIXED の分岐は21個。いずれも命題Gの条件
（C奇数・全素因数 ≡ 3 mod 4）を満たす（S10b、21/21・違反0・条件外偶然0）:

- **既知3**（K1995でgap≤80表から報告済み）: pos(121138,35369) 6/6、
  pos(1465,2) 36/36、pos(8875105,825266) 36/36。
- **e4-PASS 3**（大域neither自由はthresholdで証明済み・構造的整合）:
  pos(1018,101) 6/6（gap=23）、pos(21865,3074) 36/36、neg(33973,17876) 114/114。
- **新規の非PASS完全還元目標 15**（大域neither自由 ⟺ 全MIXED類未実現）:
  neg(100,89) 36類、neg(1109,772) 114、neg(13108,9113) 36、neg(181,116) 36、
  neg(1972,1097) 114、neg(2333,1636) 108、neg(244,197) 216、neg(260,181) 36、
  neg(286117,199172) 114、neg(2992580,1533781) 474、neg(449,388) 36、
  neg(500,337) 36、neg(661,500) 36、neg(932,661) 36、pos(53954,5017) 36。

新規15分岐の多くは C = 27·（≡3 mod 4 の素数）型（neg(100,89) C=189=3³·7、
neg(181,116) C=297=3³·11、neg(449,388)/neg(500,337) C=837=3³·31、
neg(661,500) C=1161=3³·43、neg(932,661) C=1593=3³·59 など bound=198・
MIXED=36 の同型族）で、3単位 k=3 と ℓ≡3 mod 4 単位のみからなる。

## 3. pos(89,17) の両側界（系Hの実例）

pos(89,17)（C=72=2³·3²、3単位 k=2、2単位 t=3）:

- MIXED 36類のうちhard-neither 24類（2単位は j₂ ≤ t−2 = 1 でhard、
  j₂ = 2 でsoft、j₂ = 3 でneutral）、soft 12類。
- センサスのneither点4点（(±55,±219)）の類は2つのhard-neither類で
  ともに窓内実現 ⟹ **2 ≤ #neither軌道 ≤ 36**（系H）。
  高速レーン初の正の下界つき両側界。

## 4. 命題Gの同値性（S10b、有限観察）

- 条件（C奇数・全素因数≡3 mod 4）を満たす分岐: 21個、すべてall-hard
  （違反0）。
- 条件外でall-hardの分岐: **0個**。95候補においては all-hard ⟺ 命題G条件
  が成立する（逆方向は有限観察であり一般命題としては主張しない、K1998注意）。

## 5. その他の注目行（S10抜粋）

- neg(2137,1220)（e4-PASS）: MIXED 18類すべてsoft（hard 0）。
  構造ルートでは閉じない（K1997と整合）。
- pos(2026009,53353): hard 2,730/3,586、pos(301729,60817): hard 4,692/6,180、
  pos(577,145): hard 1,296/1,728、pos(5473,1): hard 1,572/1,956
  （3単位を含む大bound分岐でもhard-neitherが多数を占める例）。
- hard-neither = 0 の分岐: ≡ 1 (mod 4) 素因数支配の分岐
  （pos(554,109) 5·89、pos(2957,10) 7·421、pos(9962,6997) 5·593、
  neg(17305348,12046613) など）と e4-PASS の一部。

## 6. エピステミック状態

- 本項は有限計算（computed）。hard/soft判定・all-hard基準の全称命題は
  K1998（命題G・系H、紙証明）。
- all-hard 21分岐の「大域neither自由 ⟺ 全MIXED類未実現」は還元であって
  大域neither自由の証明ではない（実現判定は長期レーン）。
- 11×11空盤はUNKNOWNのまま。verdicts不消費。WIN/LOSS裁定はchain ownerのみ。
