---
id: K2023
title: "e9 soft-forcing センサス台帳: e8キットの全入力とe8.logをsha256ピンで再利用し95分岐117,170類を再列挙、補題K（j=t−1類 24,216類すべてz奇数・v₂(M)=3・2単位決定soft、実現点704点すべて v₂(w)=v₂(r)=t−1 かつ v₂(s±)≥t、違反0）・補題J 2単位hard点検査（632点すべてblocked側 v₂<t、違反0）・系L/M三分律（hard-neither 39,390 / main強制 2,432 / flip強制 2,432 = 44,254 MIXED 完全、点クロス表 hard→neither 56・softMain→main 164・softFlip→flip 164・他セル0・違反0、e8.log S8行95/95・計数・クロス表と機械照合）・系N（cap-open PURE 692+692類・窓内実現9+9類・292点すべてちょうどboth、違反0）・系M帰結（大域 #neither軌道 ≤ 39,390、55分岐で上界精密化、pos(89,17) 2 ≤ #neither軌道 ≤ 24（36→24）、hardF″=0分岐0個）を機械検証"
kind: computation
status: computed
topics: [circle-4, branch-structure, flip-dichotomy, quartet, pell-equation, neither]
aliases: [e9 soft-forcing census, Lemma K verification census, soft MIXED trichotomy census, neither-orbit bound tightening, cap-open PURE exactly-both check]
relations:
- type: verifies
  target: K2022
  note: 補題K（類24,216+点704・違反0）・系L/M（三分律完全・点クロス表違反0）・系N（292点both・違反0）・系M帰結（上界精密化・hardF″=0分岐0個）を95分岐有限宇宙で機械検証
- type: related
  target: K2013
  note: e8センサスの全計数を同一ピン入力から完全再現し、e8.logのS8行95/95・計数（hardFpp 39,390/44,254）・精密クロス表（MIXED 164/164/0/56・cap-open both 146+146）・cap-open類計数（692/692・実現9+9）・直接検査行（56点違反0）と機械照合
- type: supports
  target: K1998
  note: 系H上界の精密化を実例で確認: pos(89,17) 2 ≤ #neither軌道 ≤ 24（36→24）、大域 44,254→39,390、55分岐で上界が狭まる
artifacts:
- path: research/experiments/e9-soft-forcing-20261209/scripts/e9_soft_forcing.js
  role: verifier
  note: S0-S10はe8をverbatim（e8.logピン+パース照合を追加）、S8c/S9b/S9c/S10bが新規。TOTAL_BAD=0、run1/run2 byte-identical（log sha256 4c7c6722…）
- path: research/experiments/e9-soft-forcing-20261209/README.md
  role: derivation-record
- path: research/experiments/e9-soft-forcing-20261209/MANIFEST-sha256.txt
  role: manifest
---

# e9 soft-forcing センサス台帳（K2023）

## 手法と入力

e8キット（K2013）の全入力をsha256ピンで再利用（e3キット7ファイル・
e4.log・e7.log）し、さらに **e8.log もピン追加・パース**（S8行95分岐の
hardFpp/realizedHardFpp、計数合計、all-hard F″ 40、精密クロス表6行、
cap-open類計数 692/692・実現9+9、直接検査行 56点違反0）。不一致は
即座bad。S0-S10でe8の状態を同一入力から再導出し、S8c/S9b/S9c/S10bで
K2022の補題K・系L/M/Nを機械検証。列挙: 117,170類、bound照合95/95、
dichotomy失敗0。点: census 412・brute 124・walk 2,236（172軌道）の
全2,600点。決定論的、実行約9秒、2回実行byte-identical。

## 主結果（K2022の機械検証）

- **補題K 類レベル**: 2単位分岐の類のうち j=v₂(g)=t−1 は 24,216類、
  すべて z奇数・v₂(M)=3・2単位決定（σ∈{±1}）・soft（違反0）。
  j₂ヒストグラム: 0:24216 1:23334 2:15708 3:11800 4:3932 5:368。
- **補題K 点レベル**: census+brute+walk 全点のうち j=t−1 類に属する
  704点、すべて v₂(w)=v₂(r)=t−1 ちょうど かつ v₂(s⁺),v₂(s⁻) ≥ t
  （違反0）。soft 2単位は両側を常に割り切る。
- **補題J 2単位hard点検査**（新規、j ≤ t−2 のhard場合）: hard決定
  2単位を持つ類の実現点632点、すべて blocked側 v₂ < t（違反0）。
- **系L/M 三分律**: hard-neither 39,390 / main強制 2,432 / flip強制
  2,432 = 44,254 MIXED（完全・排他、e8.log計数と一致）。soft側の
  構造検証（soft側の決定単位=2単位 j=t−1 ただ1個・逆側は全奇cap-hard）
  違反0。点クロス表: hard→neither 56、softMain（σ=+1側soft）→main 164、
  softFlip（σ=−1側soft）→flip 164、他セルすべて0、違反0
  （e8.logのMIXED行 164/164/0/56 と完全一致）。
- **系N**: cap-open PURE類 692 PURE+1 + 692 PURE-1（窓内実現 9+9類）、
  実現点292点すべて **ちょうどboth**（違反0; e8の flip|both/main|both
  観測から定理保証セルへ昇格）。
- **系M 帰結**: 大域 #neither軌道 ≤ 39,390（44,254=全MIXED から精密化）。
  分岐ごとの上界 #neither軌道 ≤ hardFpp は95分岐中 **55分岐**で狭まる
  （最大: pos(301729,60817) 6180→5604、pos(5473,1) 1956→1716、
  pos(577,145) 1728→1296）。**pos(89,17): 2 ≤ #neither軌道 ≤ 24**
  （soft 12類 = main強制6 + flip強制6、neither不可; 従来の上界36から
  精密化）。hardF″=0分岐（scooped前提下で大域neither自由が無条件に
  なる）は95分岐中 **0個**（最小 hardF″ = 6）。

## エピステミック状態

- 本項目は有限計算（computed）。全称主張はK2022（proved）が正本。
- 上界は類の個数による #neither軌道 の上界であり、大域neither自由の
  証明ではない。実現判定は長期レーン。
- 11×11空盤はUNKNOWN（消費しない）。verdicts不消費。
  check.py/build.py 未実行（repo checkoutなし・パソコン到達不可）。
