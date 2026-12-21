---
id: K1722
title: "4×m q=7 の補正カタログ（クリップ円）と wall-only 定理の 12≤m≤50001 拡張 — Pell 族 8 点円の平行移動で 1 点が盤外に出たクリップ 7 点円が m≥69 からカタログに加わり、K1721 のカタログ合成（カタログ=C_t・m≤73）は 69≤m≤73 で偽・K1706 T1 は m≥69 で偽。補正カタログ（C_t + fam2/fam3 のクリップ・満点）と計数論法 T6''（m ≤ s(1+2I/3)・石あたり族円接続上界 I）により H 不変極大安全配置の wall-only 定理は 12≤m≤50001 の全範囲で成立"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/
status: proved
topics: [geometry, rectangles, verification]
aliases:
- q7 catalog correction clipped circles four-row
- clipped seven-point circles appear from m=69
- wall-only theorem extended to 12<=m<=50001
- K1721 catalog synthesis refuted for 69<=m<=73
relations:
- type: extends
  target: K1706
  note: "wall-only 定理（H 不変極大安全配置は壁のみ）を原証明の健全範囲 12≤m≤68 から 12≤m≤50001 へ拡張。T2〜T5 は K1706 から継承し、T6 を T6''（補正カタログ対応の計数論法）で置き換える"
- type: depends_on
  target: K0317
  note: "8 点円の完全分類（弦長 200 万まで・11 型）。クリップ円の閉包議論: m≤50001 に現れる型は σ≤100000<2000000 で分類範囲内、該当型は fam2(σ=73)・fam3(σ=2773) のみ（fam4 は σ=105301・クリップ最小盤 98049>50001）"
- type: depends_on
  target: K1721
  note: "接線 7 点円の非存在（w_max≤50000 の有限完全探索・接線解 0）。本項は K1721 のカタログ合成の誤り（rowRoots が盤外根を持つ行を棄却し 8 点円しか見えていなかった）を修正する。K1721 の接線探索自体は正当"
- type: refutes
  target: K1721
  note: "K1721 主張2（q7 カタログ=C_t が m≤73 の全範囲で確定）は 69≤m≤73 で偽: fam2 クリップ 7 点円が m=69:4・70:8・71:12・72:16・73:20 個カタログに加わる。主張1（7 点円非存在）も接線円に限って真で、カタログの意味では偽"
- type: related
  target: K1689
  note: "8 点円センサス（m=74..200）と無矛盾。本項の補正は 7 点（クリップ）円の追加のみ"
artifacts:
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/README.md
  role: proof
  note: "補正カタログ・カタログ閉包議論・T6'' 証明・検証スタック・波及監査・範囲と限界"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/scripts/verify_m74_extension.js
  role: verifier
  note: "7 モード（catalog/pairfix/smallsum/sample/wall/family3/incidence）。from-scratch エンジン（K1706 実験の generateCircles を verbatim）との一致、独立系ペア列挙（K1721 rowRoots 修正）との一致、BigInt 族円算術、計数上界の検査"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/catalog.json
  role: data
  note: "V1: m=68..90 のカタログ一致・分類・構造検査 allOk"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/pairfix.jsonl
  role: data
  note: "V1b: 独立系との全点集合一致（23 行すべて pointSetsEqual）"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/smallsum_s3.jsonl
  role: data
  note: "V2: |A|+|B|≤3 全列挙 m=69..90（violations=0・maximalCnt=0）"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/smallsum_s4.jsonl
  role: data
  note: "V2: |A|+|B|≤4 全列挙 m=73,74（各 18.7M/19.7M 組・violations=0・maximalCnt=0）"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/sample_s1.jsonl
  role: data
  note: "V3: ランダム構成 n=20000・m=69..90（violations=0）"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/sample_s2.jsonl
  role: data
  note: "V3: 追加シード（777・20261205）のランダム構成（violations=0）"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/wall.json
  role: data
  note: "V4: mod-4 壁が m=68..90 で安全かつ極大（正の制御）allOk"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/family3.json
  role: data
  note: "V5: fam2/fam3 の共円性・2点/行・P0∩P3=P1∩P2=∅・閉形式計数（m=68..50001 の18点）・fam4/5/6 不活性・範囲別上界 allOk"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/output/incidence.json
  role: data
  note: "V6: 石あたり族円接続が取向あたり ≤4・族あたり ≤8（m=69..90）allOk"
- path: research/experiments/four-row-q7-hmirror-catalog-correction-20261205/MANIFEST-sha256
  role: data
  note: "実験一式の sha256 正本"
---

# q7 カタログの補正（クリップ円）と wall-only 定理の 12≤m≤50001 拡張

## 主張

1. **補正カタログ（有限確定・12≤m≤50001）**:4×m・q=7 の H セクター
   評価に必要な違反カタログ（≥7 点円）は
   C_t（m−3）+ fam2 クリップ 4·min(5,m−68)（m≥69）+ fam2 満点
   2(m−73)（m≥74）+ fam3 クリップ 4·min(191,m−2582)（m≥2583）+
   fam3 満点 2(m−2773)（m≥2774）。ここで fam2 は弦
   (35,51,63,73)・left=(19,11,5,0)・満点幅 74、fam3 は弦
   (1331,1935,2391,2773)・left=(721,419,191,0)・満点幅 2774。
   クリップ円とは 8 点円の平行移動で 1 点が盤外に出た翻訳に残る
   盤上 7 点円（sparse 行は极端行・H 不変でない）。
2. **wall-only 定理（12≤m≤50001）**:q=7・4×m・H 不変セクター
   （行キャップ 6）で、H 不変極大安全配置は壁
   （|A|=|B|=6・Σ=24）に限る。12≤m≤68 は K1706 原証明、
   69≤m≤50001 は本項の T6'' による。

## 証明の構成（T6''）

- T2〜T5（K1706 継承・C_t 構造）は不変。族円の補題:各族円は
  行あたり ≤2 点・P0∩P3=P1∩P2=∅（V5・BigInt 算術検証）より、
  列追加の族円上増分は ≤1、c=6 の族円が空点の列をブロック
  （満点 ≤2 列・クリップ 1 列）。
- 計数:外周側（|A|<6）で m−|A| ≤ #type(1,2)+2·#6st ≤
  |B|+2sI/3（s=|A|+|B|）。内周側も同様。よってサブウォール
  s≤11 では m ≤ s(1+2I/3) ≤ 11(1+2I(m)/3)。
- I(m)（石あたり族円接続上界・存在種別ごと取向あたり ≤2）:
  [69,73]: 4 / [74,2582]: 8 / [2583,2773]: 12 / [2774,50001]: 16。
  対応する上界 40.33<69・69.67<74・99<2583・128.33<2774 が
  すべての範囲で m の下界を下回り矛盾。
- カタログ閉包:クリップ円のスパン (σ+d2)/2 ≤ m−1 と
  K0317 の分類（σ≤100000 → fam2/fam3 のみ）と K1721 の接線
  非存在（w≤50000）で 12≤m≤50001 の完全性。

## K1721・K1706 への修正

- K1721 主張2（カタログ=C_t・m≤73）は 69≤m≤73 で偽。
  機構:catalog_pair_enum.js の rowRoots() が盤外根を持つ行を
  棄却。K0317 は「8 点中 7 点の最小盤 4×69」を既に記録していた。
- K1721 主張1 は接線円（sparse 行の第 2 交点が盤外でない
  w_y=0 ケース）に限って真。クリップ円は sparse 行の第 2 交点が
  盤外にあるケースで、接線探索の対象外。
- K1706 T1 は m≥69 で偽（原証明の健全範囲 12≤m≤68）。本項が
  補正カタログで 69≤m≤50001 を別経路で証明し、定理全体として
  12≤m≤50001 が成立する。

## 検証

7 モード全 PASS（実験 README の検証スタック参照）。要点:
from-scratch エンジン（K1706 実験の generateCircles を verbatim）
と m=68..90 で全一致、K1721 の rowRoots を修正した独立系ペア列挙と
全点集合一致、|A|+|B|≤4 までの全列挙（m=73,74・計 38.4M 組）で
T6'' の不等式違反 0・サブウォール極大 0、mod-4 壁の正の制御、
BigInt による族円算術、石あたり接続の実測。検証器の鏡像ペア計数
検査の実装バグ（pairId 一意振りによる偽陽性・OOM）は本セッションで
発見・修正済み（数学的内容への影響なし・V5 の独立算術検証が担保）。

## 範囲と限界

- m≤50001 は K0317（弦長 200 万）と K1721（w≤50000）の有限範囲に
  依存。全 m への拡張は残課題。
  → 接線成分は K1723 が全称証明により除去（4×m の 7 点円は全 m で
  クリップ円のみ）。残る有限依存は K0317 の 8 点円分類（弦長 200 万）
  のみ。
- H セクター内の主張。K1182/K1177 の掃引帯（13..85）のカタログ生成
  （sat2.js）がクリップ円を含むかは次回監査（def-UNSAT はカタログ
  拡大に対して論理上単調でないため要監査）。K1196 はカタログ非依存
  の幾何計数のため無影響。K1703（m≤16）・K1689（8 点のみ）は無影響。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN。verdict 不消費。
