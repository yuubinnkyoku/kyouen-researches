---
id: K2029
title: "e10 census-closedform センサス台帳: e9キットの全入力とe9.log（sha256ピン・パース照合: soft類 24,216・j₂ヒストグラム・soft/hard点 704/632・三分律 39,390/44,254）を再利用し95分岐117,170類を再列挙、命題C（積公式 95/95、レベル予測 1,203/1,203、構造 95/95、マージナル 1,203セル、σバランス 412セル、type閉形式 475/475、j₂ヒストグラム閉形式再現、level-0総数=soft総数=24,216）・補題K′ロック（2単位点 1,336/1,336で v₂(w)=v₂(r)=j₂）・系P₂（j₂≥1 精確 792・j₂=0 プロファイル 544/544すべてblocked=1、補題J hard j₂=0 448例違反0）・系D₂（j₂=t類 6,054・実現点0）・補題V/E（奇単位 1,532例: v_ℓ(w)=v_ℓ(r)=j・blocked=j・cov=2k−j+v_ℓ(w²+1)、3単位 v₃(w)=j−1 1,276）・上界シャープン（hardF″ 39,390→37,932、Δ=1,458類・44分岐、live類 79,196→73,142、pos(89,17) 不変24）を機械検証"
kind: computation
status: computed
topics: [circle-4, branch-structure, flip-dichotomy, quartet, pell-equation, neither]
aliases: [e10 census-closedform ledger, Proposition C verification census, valuation profile point check, DEAD2 j2=t unrealizability check, neither-orbit bound 37932 census]
relations:
- type: verifies
  target: K2028
  note: 命題C（積公式・レベル予測・構造・マージナル・σバランス・type閉形式・ヒストグラム）・補題K′/K″+系P₂・補題V/E・系D₂（j₂=t類6,054の実現点0）・上界シャープン（39,390→37,932・Δ=1,458）を95分岐有限宇宙で機械検証
- type: related
  target: K2023
  note: e9キットの全ピン入力を再利用し、e9.logをさらにピン追加・パース（soft類24,216・j₂ヒストグラム・soft/hard点704/632・三分律39,390/44,254）してS12-S14の前提を照合。S0-S11はe9をverbatim、生成はmake_e10.py（e9スクリプトsha256検証+2つのexact-matchパッチ）
- type: supports
  target: K1998
  note: 系H上界の再精密化を実例で確認: 大域 #neither軌道 ≤ 37,932（39,390から）、最大精密化 pos(301729,60817) 5604→5376・pos(2026009,53353) 3378→3216・pos(247253,18833) 1392→1264、live類 79,196→73,142
artifacts:
- path: research/experiments/e10-census-closedform-20261210/scripts/e10_census_closedform.js
  role: verifier
  note: S0-S11はe9をverbatim（e9.logピン+パース照合を追加）、S12/S13/S14/S15が新規。E10_TOTAL_BAD=0、run1/run2 byte-identical（log sha256 b464a9b9…）
- path: research/experiments/e10-census-closedform-20261210/README.md
  role: derivation-record
- path: research/experiments/e10-census-closedform-20261210/MANIFEST-sha256.txt
  role: manifest
---

# e10 census-closedform センサス台帳（K2029）

## 手法と入力

e9キット（K2023）の全入力をsha256ピンで再利用（e3キット7ファイル・
e4.log・e7.log・e8.log）し、さらに **e9.log もピン追加・パース**
（soft類 24,216、j₂ヒストグラム 0:24216 1:23334 2:15708 3:11800
4:3932 5:368、soft/hard点 704/632、三分律 39,390/44,254）。
不一致は即座bad。S0-S11でe9の状態を同一入力から再導出し、S12-S14で
K2028の命題C・付値プロファイル・系D₂を機械検証。列挙: 117,170類、
bound照合95/95、dichotomy失敗0。点: census 412・brute 124・
walk 2,236 の全2,600点。決定論的、実行約11秒、2回実行
byte-identical。スクリプトはmake_e10.pyがe9スクリプト
（sha256検証済み）に2つのexact-matchパッチ（S0末尾へのe9.log
ピン+パース、S11末尾へのS12-S15追記）を当てて生成・再現可能。

## 主結果（K2028の機械検証）

- **命題C 類レベル（S12）**: 積公式 #classes=∏_p S_p が95/95分岐で
  成立（S₂=4t+1・S_ℓ=2k+1・S₃=6k+4・core幾何級数）。レベルごと
  の根数予測 1,203/1,203（countPP独立実装と一致）、構造検査
  95/95（1,203チェック: pq奇・aL奇・D≡1 (mod 8)・D≡9P²
  (mod ℓ^{2k})・e₃=2・V_p整合）。マージナル 1,203セル（決定
  レベル平坦性）、σバランス 412セル（n(j,+1)=n(j,−1)=r/2·others）、
  type閉形式 475/475（DEAD/MIXED/PURE±1/PURE0・計量式）。
  j₂ヒストグラムが閉形式から再現、**level-0総数 = soft総数 =
  24,216**（分岐ごと 4·∏_{p≠2}S_p の同一性）。
- **系D₂ 類レベル**: j₂=t の類は95分岐で6,054類（閉形式
  r₂(t)·∏_{p≠2}S_p = 1·∏ で直接計算）、うち実現点を持つものは
  0（census/brute/walk 全点で j₂=t 類の点数0、違反0）。
- **補題K′ 点レベル（S13）**: 2単位分岐の全点のうち決定・neutral
  全レベル合計 1,336点、すべて v₂(w)=v₂(r)=j₂ ちょうど（違反0）。
  内訳: soft (j₂=t−1) 704点（e9.logと一致）、hard 632点
  （同）、j₂=0 544点。
- **系P₂ 点レベル**: j₂≥1 の精確プロファイル (cov, blocked) =
  (2t−j₂, j₂+1) が792点でちょうど成立（違反0）。j₂=0 は
  (2t+1, 1) が544/544点（blockedヒストグラム 1:544）。補題J
  hard j₂=0（t≥2）448例すべて blocked ≤ t−1（違反0）。
- **補題V/E 点レベル**: 奇単位 ℓ≠3 決定实例 1,532、すべて
  v_ℓ(w)=v_ℓ(r)=j（補題V）・blocked=j ちょうど・
  cov=2k−j+v_ℓ(w²+1)（補題E）（各1,532、違反0）。3単位は
  v₃(w)=j−1 が1,276例（K1996 A′再確認、違反0）。
- **上界シャープン（S14）**: hardF″内の j₂=t MIXED cap-hard類は
  Δ=1,458（44分岐）。大域 #neither軌道 ≤ **37,932**（39,390から）。
  分岐別最大: pos(301729,60817) 5604→5376、pos(2026009,53353)
  3378→3216、pos(247253,18833) 1392→1264、pos(2062141,205)・
  pos(471745,99793) 2242→2144。pos(89,17) はΔ=0で24のまま
  （2単位neutral時にσ混合できる奇単位が3²しかない）。
  実現可能類（bound−DEAD）も 79,196 → **73,142**
  （j₂=t類 6,054を除去）。

## エピステミック状態

- 本項目は有限計算（computed）。全称主張はK2028（proved）が正本。
- S₃=6k+4 の k≥2 要件は計算でも担保（95分岐の3単位は全てk≥2、
  k=1 は不在）。e₃=2 は95分岐で全て確認（スコープ条件）。
- 上界 37,932 は #neither軌道 の上界であり大域neither自由の証明では
  ない。実現判定は長期レーン。
- 11×11空盤はUNKNOWN（消費しない）。verdicts不消費。
  check.py/build.py 未実行（repo checkoutなし・パソコン到達不可・
  scheduled task実行）。
