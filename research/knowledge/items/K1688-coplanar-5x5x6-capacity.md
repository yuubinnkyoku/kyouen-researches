---
id: K1688
title: K(5,5,6)=14（(5,5,m) 列は 13,14 と立ち上がり、min=5 でも 3·min 未満が続く）
kind: proposition
status: proved
topics: [coplanar-4, 3d-box, capacity]
aliases: [coplanar 5x5x6 capacity 14, 5x5x6 box coplanar-4 capacity]
relations:
- type: depends_on
  target: K1681
  note: 軸平行スライス≤3 の上界補題を、T=15 の x-スライスパターンが (3,3,3,3,3)
    のみであることの根拠として使用する
- type: related
  target: K1685
  note: (5,5,5)=13 に続き (5,5,6)=14。(5,5,m) 列の立ち上がりは 13,14。
    同一実装 capW2.js・同一検証器 verify_box.py による姉妹実験
- type: related
  target: K1683
  note: (4,4,m) 列 3,6,9,10,11,12,12,… との対比。min=4 は傾き1で 3a に到達したが、
    min=5 の到達点は未確定
artifacts:
- path: research/experiments/coplanar-min5-box-capacity-20261205/README.md
  role: proof-note
  note: K(5,5,6)=14 の証明ノート。T=14 witness、T=15 の19チャンク完全排除、
    (5,6,6)/(5,5,7) の否定的探索の記録
- path: research/experiments/coplanar-min5-box-capacity-20261205/scripts/capW2.js
  role: verifier
  note: x-スライスパターン制約の完全列挙エンジン。T=15 は PAT="3,3,3,3,3" +
    S0LO/S0HI チャンク分割で全970代表元を完走（28,253,706ノード、0 witness）
- path: research/experiments/coplanar-min5-box-capacity-20261205/scripts/verify_box.py
  role: verifier
  note: 任意 (a,b,c) の witness の Python 独立検証（整数精度・JS とコード非共有）と
    全空セル +1 拡張の完全列挙テスト
- path: research/experiments/coplanar-min5-box-capacity-20261205/outputs/t14-556-verify.out.json
  role: data
  note: (5,5,6) T=14 witness の独立検証 PASS（+1 拡張不能）
- path: research/experiments/coplanar-min5-box-capacity-20261205/outputs/t14-566-verify.out.json
  role: data
  note: (5,6,6) T=14 witness×2 の独立検証 PASS（+1 拡張不能）
- path: research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-556-enum-c0.json
  role: data
  note: T=15 排除チャンク c0（代表元 0–100）。c1a〜c9c まで19チャンクで
    0–970 を完全分割、すべて 0 witness で完走
- path: research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-557-negsearch-summary.json
  role: data
  note: (5,5,7) T=15 の否定的探索の記録（ヒューリスティック、証拠ではない）
- path: research/experiments/coplanar-min5-box-capacity-20261205/outputs/t15-566-negsearch-summary.json
  role: data
  note: (5,6,6) T=15 の否定的探索の記録（ヒューリスティック、証拠ではない）
- path: research/log/2026-12-05-coplanar-3d-box-capacity.md
  role: log
  note: 追記4・追記5として本確定の経緯を記録
scope: >-
  共面4点禁止ゲームの3D箱 B(5,5,6) の最大安全石数 K(5,5,6)。
  単一盤面の有限確定値。(5,6,6)・(5,5,7) 等の他の min=5 の箱は対象外。
---

## 命題

K(5,5,6) = 14。すなわち 5×5×6 格子点集合には 3点共線なし・4点共面なしの
14点配置が存在し、15点配置は存在しない。

(5,5,m) 列は m=5 で 13（K1685）、m=6 で 14。埋め込みで m≥7 は 14 ≤ K ≤ 15。

## 証明

**下界 K ≥ 14**: T=14 の安全配置（x-スライスパターン (3,3,3,3,2)、
capW2.js で発見）:
(0,2,0),(0,3,4),(0,4,2),(1,0,5),(1,1,0),(1,3,1),(2,0,3),(2,1,5),(2,3,5),(3,0,2),(3,4,0),(3,4,1),(4,1,4),(4,2,1)
verify_box.py（Python 整数精度・JS とコード非共有）で全 C(14,3)+C(14,4) 組を
検証して PASS、全空セル +1 拡張も不能。

**上界 K ≤ 14**: 上界補題（K1681）より T=15 の x-スライス石数パターンは
(3,3,3,3,3) のみ。スライス0の D2 代表元 970 個を S0LO/S0HI で19チャンクに
分割して完全列挙（合計 28,253,706 ノード、すべて完走）、witness 0。
D2 代表元制限の網羅性は y-flip/z-flip が box 対称であることによる。
チャンクは代表元 0–970 の完全分割（各チャンクの s0done がチャンク幅と一致）。

両側より K = 14。

## 限界

- T=15 排除は単一実装 capW2.js による完全列挙。`coplanar-5x5x5-capacity-20261205`
  と同じ較正12点（陽性7・陰性5）・D2 恒等式チェック（3盤面全パターン）・
  xval 293,304 試行で健全性を強く支持するが、第二実装による相互検証は今後課題
  （長期レーン）。
- (5,6,6) は T=14 witness×2 で 14 ≤ K ≤ 15（T=15 は未解決。
  T=15 ならちょうど1枚の空 y-スライスと1枚の空 z-スライスが必要）。
  (5,5,7) も 14 ≤ K ≤ 15。いずれもランダムリスタート探索は否定的だが
  ヒューリスティックな証拠にすぎない。
- 本項目は単一盤面の有限計算による確定であり、min=5 の一般分類は未完。