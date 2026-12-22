---
id: K2972
title: "F2 → F2048 底変換: F2048-Frobenius = g¹¹ (位数に 11 は現れないので cycle type は g と同じ、11-サイクルなし → #F2048 直線 = c1)。W(E6) 51840 元の群計算で g¹¹ のクラスを直接同定し、36 類は **F128 と同じ 18 の F2048-Frobenius 類**に分かれる (g¹¹ のクラス = g⁷ のクラス)。#X(F2048)=4194305+2048·t11 (4190209〜4204545, t11∈{−2..5})、直線ヒストは F128 と同一 {0:14,1:11,2:2,3:5,5:2,9:1,15:1}; 27 直線の軌道なし。18 ≤ N_F2048 ≤ 36 (上界は自明)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "F_2048 base change: 18 F2048-Frobenius classes, the same partition as F128"
- "F2048 Frobenius = g^11; class computed by W(E6) group enumeration (not in power map)"
- "F2048-rational lines equal F2-rational lines (no 11-cycles); 18 <= N_F2048 <= 36"
relations:
- type: extends
  target: K2950
  note: "36 の F2-同型類の F2048 底変換: F2048-Frobenius 類 18, 点 (公式), 直線 = c1"
- type: related
  target: K2964
  note: "F128 の 18 類と同じ分割 (同じ 18 ラベル, 同じメンバー); g¹¹ のクラス = g⁷ のクラス (現れる 18 類で)。F2048 と F128 は互いに部分体でない (7∤11, 11∤7) が分割は一致"
- type: related
  target: K2970
  note: "F1024 は 9 類 (9≤N≤24); F2048 は 18 類 (18≤N≤36)。F1024 ⊂ F2048 でない (10∤11)"
- type: depends_on
  target: K2948
  note: "F2048-Frobenius = g^11; 11 は class_power_map の範囲外 (1..6) なので W(E6) 群計算で直接同定"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f2048_base_change_geometry.py
  role: solver
  note: "W(E6) 51840 元を (order, cycle_type, trace) で 25 類にラベル → p^11=p^8·p^2·p を全元で合成しクラス同定 (整合性全数確認); #X=4194305+2048t11; 直線=c1; bounds 18..36; F128 分割との一致も確認"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f2048_base_change_geometry.json
  role: data
  note: "rows 36 (class_f2, class_f2048, t11, n_points_f2048, n_lines_f2048), f2048_frobenius_classes (18), class_f2_to_class_f2048, t11_of_class, hists, bounds 18..36, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F2048BASE/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f2048_geometry.json
  role: verifier
  note: "subagent verifyf2048 の独立検証: AGREE (W(E6) 全 51840 元・partition・F128 分割一致・bounds)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f2048_geometry.py
  role: verifier
  note: "subagent の独立検証スクリプト (W(E6) g^11 全数, 直接固定直線, F128 分割比較)"
---

## 設定

F2048 = F_{2^11}。11 は素数なので F2,F4,…,F1024 のうち部分体は **F2 のみ**。
W(E6) の元の位数は 1..6,8,9,10,12 で **11 は現れない** → g¹¹ の 27 直線上の
cycle type は g と同じで、11-サイクルは無い →
`#F2048 有理直線 = c1` (= F2 有理直線数) ちょうど。

F2048-Frobenius = **g¹¹**。g¹¹ のクラスは class_power_map (1..6 乗まで) に無いので、
**W(E6) 51840 元の群計算**で直接同定: 元を (order, cycle type, trace) で 25 類にラベルし、
各元で p¹¹ = p⁸·p²·p を合成してクラスを読む (全 51840 元で整合性を確認)。
`#X(F2048) = 2048²+1+2048·t11 = 4194305 + 2048·t11` (t11 = trace(g¹¹))。

## 結果

- **F2048-Frobenius 類: 18 類** — サイズ C6:1, C7:3, C8:2, C11:1, C12:1, C13:4,
  C14:2, C15:2, C16:1, C17:1, C18:2, C19:1, C20:6, C21:1, C22:2, C23:2,
  C24:2, C25:2。
  **F128 の 18 類と同じ分割** (同じラベル・同じメンバー; g¹¹ のクラス = g⁷ のクラス)。
  F128 と F2048 は互いに部分体でない (7∤11, 11∤7) のに分割が一致する。
  (検証で g⁷≡g¹¹≡g が全 25 類で同クラスと判明 — だから両者は同じ分割になる。)
- **#X(F2048)**: 4190209(1), 4192257(3), 4194305(8), 4196353(11), 4198401(9),
  4200449(2), 4202497(1), 4204545(1)。t11 ∈ {−2,−1,0,1,2,3,4,5} (= t7 の値)。
- **#F2048 直線** = c1: {0:14, 1:11, 2:2, 3:5, 5:2, 9:1, 15:1} (F128 の直線ヒストと同一)。
  **27 直線の軌道なし**。
- → **18 ≤ N_F2048 ≤ 36** (下界 = F2048-Frobenius 類 18; 上界 36 は base change が
  合流のみで分裂しないことから任意の拡大体で成り立つ。部分体 closure が無いため
  上界をこれより締められない)。

## 検証

- ゲート `F2048BASE/*` 2 個、テスト `F2048BaseChangeTests` 2 個。
- W(E6) 全 51840 元で p¹¹ のクラス整合性、位数保存、11-サイクルなし、
  F128 分割との一致、ヒストグラム・bounds を assert。
- 独立検証 (subagent verifyf2048; verify_f2048_geometry.json): **AGREE** (discrepancy なし)。
  W(E6) 全 51840 元で g^11 のクラス・trace・cycle type を直接検証:
  **g⁷ ≡ g¹¹ ≡ g が全 25 類で同クラス** (map7, map11 とも恒等), t11=t7=t1。
  F2048 分割が F128 分割と完全一致 (18 類, 同じメンバー)、
  点・直線ヒスト、27 直線なし、bounds 18..36 も再現。

## 限界

- F2048-同型類の数は **18〜36** の幅のみ (上界 36 は任意の拡大体で成り立つ一般論;
  profile 等は未計算)。
- 点カウントは**公式のみ** (PG(3,2048) ~ 8.6×10⁹ 点で直接評価は未実施)。
- F2048 の Aut、F4096 以降、twist/descent は未計算。
- 対象は 36 F2 軌道の F2048 底変換のみ。
