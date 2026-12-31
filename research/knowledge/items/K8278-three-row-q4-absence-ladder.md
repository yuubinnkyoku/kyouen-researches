---
id: K8278
title: "3xM q=4 comp2: forced mult ≤200 の不在ラダー確定（145 forced = 12 prevFound + 133 ladder、ladder 側 17 個の exact 初出特定・116 個の認証済み不在下界、S=1 側は Pell k≤60 で全域 1.21e46）"
kind: experiment-and-verification
status: verified
date: 2026-12-31
lanes: [fast-lane]
topics: [three-row-q4, comp2, mult-distribution, forced-mults, absence-lower-bounds, pell-equation, hensel-lifting, constructive-verification]
aliases: [absence ladder, forced mult lower bounds, ladder table]
relations:
  - {type: extends, target: K8270, note: "search6 の forced mult 枠組みを F≥6 全域に一般化"}
  - {type: extends, target: K8274, note: "Pell S=1 帰結を k≤60 全表化してラダーの S=1 側に適用"}
  - {type: corrects, target: K8277, note: "mult=40 の初出上界 1.46e12 は census_9e7 の 64,888,833 に取って代わる（K8279）"}
  - {type: depends_on, target: K8269, note: "census_9e7 が mult≤200 の既知初出の基底"}
artifacts:
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/README.md, role: kit-readme-results}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/scripts/ladder_scan.js, role: ladder-engine}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/scripts/resolve_unres.js, role: rho-cap-resolver}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/output/ladder_table.txt, role: final-lower-bound-table}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/output/first_occurrences_verified.txt, role: 17-first-occurrence-verification}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/output/pell60_recheck.txt, role: s1-side-pell60-absence}
---

# K8278: forced mult ≤200 の不在ラダー（0510z fast lane、commit 96580bad で publish-then-execute 宣言済み）

## 主張

**(1) 17 個の新・確定初出**（いずれも構造検証 combos=D・hits=mult・
selfConj=0・正準方程式 BigInt 全解検証 PASS、S=1 側は Pell k≤60 で非実現、
対象 maxf クラスの全列挙で下側不在）:

- mult=19 @ 675756249406372289588355（scan_18 @1e24）
- mult=26 @ 6469164347693595、52 @ 21496703039334933、
  78 @ 7401110599267820207、104 @ 19286853566748337、
  39 @ 433993246998005721、156 @ 440984713844762853（scan_12 @1e19）
- mult=66 @ 3173014320459480、176 @ 1272252230030565、
  132 @ 10961118915588459、33 @ 28822504715872107（scan_10 @1e17）
- mult=68 @ 147705746640513612735、34 @ 582212131494489414480、
  136 @ 3063932917153499707011（scan_16 @1e23）
- mult=76 @ 83650311005284859926131、38 @ 338242222556746889804139
  （scan_18 @1e24）
- mult=92 @ 2735803594940643962810888919（scan_22 @1e28）

**(2) 不在ラダー**: forced mult ≤200 は 145 個（12 prevFound + 133 ladder）。
ladder 側は上記 17 個が exact 初出、残る 116 個に認証済み下界:
- F=10 系（55,77,99,110,154,165,198）≤1e17、F=12 系（65,91,117,130,143,169,182,195）≤1e19、
  F=16 系（51,85,102,119,153,170）≤1e23、F=18 系（57,95,114,133,152,171,190）≤1e24、
  F=22 系（23,46,69,115,138,161,184）≤1e28、F=28/30/36/40/42 系 ≤1e28
  （候補 0: split 素数 p ≤ (Smax²+8)^(1/F) が存在しないため走査床そのもの）。
- F=6 系 11 個（35,49,70,98,105,126,140,147,175,189,196）は 1e13 のまま
  （search6 から不変、1e14 whale は future work）。
- F≥46 奇 K 系は自明下界 s ≥ 17^(K_min^odd)/2（例: m=47 → 1.997e28、
  m=199 → 1.212e46）。
- **S=1 側**: Pell 家族 k≤60 の mult 全表（独立再計算、published
  pell46_report と MATCH-60/60、s_60 = 1.212e46）は mult
  {0,1,4,13,22,40,121,364,1093,9841} のみを実現し、ラダー mult は全て非実現。
  よって全ラダー mult の S=1 側は ≤1.212e46 で不在。

**(3) 走査の完全性**: scan_F@Smax は maxf≥F の全 span を列挙
（各 split 素数 p ≤ (Smax²+8)^(1/F) に対する Hensel p^F 進行）。
棄却は v2・inert 奇数指数・D>401（mult>200 対象外）のみで、全て構造的。
rho cap 2e7 超過は 1 件のみ（scan_16、開示の上 resolve_unres.js で
mult=34 span と解決、初出ではなく hits に追記）。
ゲート G1（search11 dump 104 span 完全再現）・G2（既知初出と無矛盾）・
G3（maxf=6 span の混入なし）・G4（S=1 span は Pell メンバー）全走査 PASS。
selftest 0 mismatch。

## 限界・開示

- 不在下界は有限完全列挙による認証済みだが、mult の非存在の全称証明ではない。
- F=6 系は 1e13 で止まっており、ラダー内で最弱のクラス。
- F≥46 の自明下界は走査ではなく指数構造のみに基づく。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
