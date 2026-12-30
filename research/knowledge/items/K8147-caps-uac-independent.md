---
id: K8147
title: K8145 UAC・閾値行 j=17..20・cross(19..22) の独立検証 — 別証明レーン (per-jk 階乗比シンボリック 78 本 + engine 錨止め jk=2..60・6,018 点 [jk=23..60 は初錨止め] + 線形帳簿分解 + 初等 magnitude 段 [max-of-row bound C(2m,m) ≥ 4^m/(2m+1)・exact bigint]) で G1b 恒等式と二分法の全段を再構成・全 8 出版表回帰
kind: verification
status: verified
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: verifies
  target: K8145
  note: G1b 全 jk 恒等式 (num = A·P/Q − (jk+3)・Δ = A·P/Q − (jk−3)) を別レーンで独立確認 (出版レーンはシンボリック (t,jk) gamma 代数、本レーンは per-jk 階乗比シンボリック 78 本 + 数値錨止め 6,018 点 + 帳簿分解)。閾値 j=17..20・cross(19..22) の二分法 (Sturm 隔離・exact 符号・N 単調性・magnitude) を区間 log2 算術とも engine bigint とも独立の初等 magnitude 段で再構成。j=13..16・jk=17,18 は回帰
- type: related
  target: K8146
  note: 積形式全称定理の前提となる engine 商 R の恒等性は本検証の V1/V2 が jk=2..60 帯で強化 (出版キットの engine 標本は jk=19..22 の 160 点、本レーンは jk=23..60 を含む 6,018 点)
- type: related
  target: K8076
  note: 定理Q の閉形式 Q_{jk} が両族で jk=2..60 に一致することを回帰 (V6・LC = 2^(⌈n/2⌉+⌊n/2⌋))
- type: related
  target: K8144
  note: NUM_P_16/CROSS_P_18/Q_18 出版表を回帰 (V3)。K8144 が予備的に一般化した加法定数の全称性は K8145 G1b で証明済みであり、本項目はその検証 (新規主張なし)
artifacts:
- path: research/experiments/caps-uac-independent-20261230/README.md
  role: proof
  note: 独立検証の構成 (V1-V8)・初等 magnitude 段の証明 (max-of-row bound)・スコープ明記
- path: research/experiments/caps-uac-independent-20261230/scripts/verify_uac_independent.py
  role: verifier
  note: V1-V8 fail-closed 機械検証 (per-jk シンボリック恒等 78 本・数値 6,018 点・帳簿 (t,jk) 全記号・補題BR 11,056 チェック・Q 閉形式 59 jk・jk=19..22 表 408 点・閾値再検証 16 チェック)
- path: research/experiments/caps-uac-independent-20261230/output/uac_independent_verification.json
  role: evidence
  note: 全ゲート詳細 (all_pass: true・jk=19..22 導出表を含む)
- path: research/experiments/caps-uac-independent-20261230/MANIFEST.sha256
  role: manifest
scope: "w=3。検証として主張: K8145 G1b 恒等式の独立確認 (別証明レーン)・engine 錨止め jk=2..60 (jk=23..60 は初錨止め)・閾値 j=17..20・cross(19..22) 二分法の独立再構成 (j=13..16・jk=17,18 回帰込み)・出版表・オフセット行 jk=5..22・閾値行 j=1..20 の整数整合。新規閾値、cross(jk) オフセットの全 jk 証明、ε_jk の再検証、勝者マップ組立の再検証、w ≥ 4、d=1/d=0、11×11、ゲーム勝敗、CAPS verdict は主張しない (K8145 の主張を変更しない)。"
evidence: "V1-V8 fail-closed ALL PASS (~77秒): V1 per-jk end-to-end シンボリック恒等 78 本 (階乗比形式・全 t)・V2 数値 engine 恒等 6,018 点 (math.comb・Fraction 厳密・sympy 非依存)・V3 出版表回帰 (K8088/K8142/K8144)・V4 帳簿恒等式 (t,jk) 全記号・V5 補題BR (= L1-L6) 11,056 チェック・V6 Q 閉形式 jk=2..60・V7 jk=19..22 表 408 点・V8 閾値独立再検証 16 チェック (Sturm・exact 符号・N 根なし正・初等 magnitude 4^{t−1} ≥ 3t(jk+5)Q(t) exact bigint・オフセット行・閾値行)。検証器: caps-uac-independent-20261230"
---

# K8147: K8145 UAC・閾値行の独立検証

## 検証対象と方法の対比

| 段 | 出版レーン (K8145) | 本レーン |
|---|---|---|
| 恒等式 | シンボリック (t,jk) gamma 代数 | per-jk 階乗比シンボリック 78 本 (jk=2..40・全 t) + 数値 6,018 点 (jk=2..60) + 帳簿分解 (t,jk 全記号) |
| engine 結合 | 整数標本 160 点 (jk=19..22) | 6,018 点 (jk=2..60・**jk=23..60 は初錨止め**) |
| magnitude | 区間 log2 算術 | max-of-row bound C(2m,m) ≥ 4^m/(2m+1) → A ≥ 4^{t−1}/(3t)・exact bigint 比較 |
| Sturm/N | 同構成 (独立実行) | 同構成 (独立実行・j=13..20/jk=17..22) |

## 帳簿分解 (加法定数の構造的理由)

補題BR (出版レーンの L1-L6 と同一 6 事実) 代入後、A を持たない項の和は
num: −4 + (t−jk) + (t−1) − 2(t−1) = −(jk+3)、
Δ: −4 + (t−jk) + (t−1) + 4 − 2(t−2) = −(jk−3)
((t, jk) 多項式として恒等・V4)。h 補正 (−2×2) + 行和付加 +
Φ(3)/(2,2) 線形部分の和で、jk 依存は一次・係数 ±1。

## 結果

- G1b 恒等式: 別レーンで完全確認 (78 シンボリック + 6,018 数値点)。
- 閾値 j=17..20・cross(19..22): Sturm 隔離・符号・N 単調性・初等
  magnitude の全段を独立に再構成し、出版値と完全一致。
- 出版表 (K8088/K8142/K8144)・オフセット行 jk=5..22・閾値行 j=1..20:
  回帰完全一致。
- 実装知見: sympy の cancel は binomial(2t−jk, t) を FF 比に対して
  正規化しない。階乗比明示展開が必要 (検証器にコメント記載)。

主張しないこと: 新規閾値・cross(jk) オフセットの全 jk 証明・ε_jk の
再検証・勝者マップ組立の再検証・w ≥ 4・d=1/d=0・11×11 (verdicts
不消費)・ゲーム勝敗。本項目は K8145 の検証であり主張を変更しない。

[検証](../../experiments/caps-uac-independent-20261230/README.md)
