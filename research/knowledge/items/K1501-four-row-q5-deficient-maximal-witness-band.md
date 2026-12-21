---
id: K1501
title: "4xm q=5 欠損極大witness帯 m=8..19 — M_{4,5} ∈ [20, 140]"
kind: proposition
status: computed
topics: [rectangles, maximal-safe]
aliases: []
relations:
- type: depends_on
  target: K0024
  note: "q点版固定幅の十分長さ定理 T=618 は本族の上界の一つ（curve-packing U=140 の方が鋭い）"
- type: depends_on
  target: K0302
  note: "既確定の真の安定化長 M_{3,4}=24, M_{3,5}=12, M_{3,6}=9, M_{4,6}=16, M_{4,7}=13, M_{4,8}=11 の空白だった M_{4,5} に初めて非自明な下界を与える"
- type: depends_on
  target: K0827
  note: "行欠損極大witness帯の手法（seeded SA + 二系統独立検証）を 7行族から 4行・q=5 へ適用"
artifacts:
- path: research/experiments/fixed-width/reports/q45-witness-band-20261201.md
  role: proof
  note: "主張・盤構造・手法・2系統検証・再現コマンド・範囲と限界"
- path: research/experiments/fixed-width/output/q45_witness_band_20261201.json
  role: data
  note: "32 witness の全表（outer15 m=8..19, inner15 m=9..17, outer14 m=8..16, 12石 m=11 ×2）+ 両検証系統の全記録・all_ok・stdout md5"
- path: research/experiments/fixed-width/scripts/q45_witness_band_20261201.js
  role: verifier
  note: "系統1: 整数係数円方程式による安全性・極大性検証器（witness 表内蔵・32/32 ok）"
- path: research/experiments/fixed-width/scripts/q45_verify_witnesses_20261201.py
  role: verifier
  note: "系統2: 全 C(n,5) 部分集合の Fraction 共線・共円検査による独立検証器（32/32 ok）"
---

# 4xm q=5 欠損極大witness帯 m=8..19 — M_{4,5} ∈ [20, 140]

## 主張

4×m・q=5 盤（満容量 16 石、禁止は同一円/直線上の 5 点）について:

1. **欠損極大安全配置が m=8..19 の全 12 幅で存在する**（15 石・rows (3,4,4,4)・
   欠損行 y=0）。よって **M_{4,5} ≥ 20**。
2. 上界は curve-packing の U_{4,5}=140。**M_{4,5} ∈ [20, 140]**。
   K0302 の既確定 6 値（M_{3,4}=24, M_{3,5}=12, M_{3,6}=9, M_{4,6}=16, M_{4,7}=13,
   M_{4,8}=11）のうち唯一の空白だった M_{4,5} に初めて非自明な帯を与える。
3. 補助 witness: 内側行欠損 (4,3,4,4) 15 石が m=9..17、外側行 14 石 (2,4,4,4) が
   m=8..16、**12 石 (0,4,4,4)/(4,0,4,4) が m=11**。特に 12 石 witness から
   **μ(4,11) ≤ 12**（4×11 盤の極大安全配置の最小サイズの上界）。

## 盤構造（証明に影響する簡約）

水平行は高々 4 石（5 石目で行直線違反）。非水平直線は 4 行と高々 4 点で交わり
5 点共線は不可能。よって安全性・遮断に関与する曲線は**円のみ**であり、
極大性判定は「非充足行の空セルが 4 石円で遮断されるか」に帰着する。

## 検証

2 系統（浮動小数点不使用）で 32 witness すべて PASS:
系統1 JS（整数係数円方程式・三つ組生成）と系統2 Python
（全 C(n,5) 5 点部分集合の Fraction 共線・共円直接検査・全空セル×全 4 点部分集合の極大性）。
手法と出力の直接対照は m=20..34 の SA 掃引（未発見・coverage 16..19 で飽和）を
ヒューリスティックな負記録として区別して記録。

## 範囲と限界

有限機械検証。m≥20 は open（SA の未発見は不在証明ではない。
閾値が 20 前後であるという示唆に留まる）。M の確定には m=20 の不在証明と
上界改善が必要。μ(4,11)=12 は K1641 で確定（Σ≤11 全プロファイル不在・12 石 349 個）。

## 追記 (2026-12-16)

本項目の SA ベースの帯 m=8..19 と「m≥20 は open」の記述は、その後の機械検証で
2 点が置き換えられた:

- witness 帯は **m=5..20** に拡大（K0833・全幅 SAT・2/3 系統検証。m=20 witness は
  m21/m22/m23 レーンの陽性対照として再使用）。
- m=21/22/23 の不在証明（K0857/K1197/K2528）と上界の鮮鋭化 140→138（K1789）により
  現在の現況は **M_{4,5} = 21 または [25, 138]**（M=22,23,24 不可能）。
  「M の確定には m=20 の不在証明が必要」は m=24 以降の不在証明に置き換え。

本項目の価値（12 石 witness・μ(4,11)≤12・盤構造の円のみ簡約）は不変。
