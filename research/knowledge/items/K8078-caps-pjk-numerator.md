---
id: K8078
title: CAPS P_jk 分子の積形式閉形式定理 (全 jk ≥ 3、両族) — P_jk = 2^⌈n/2⌉B·O_n + FF(t−⌈n/2⌉−1,⌊n/2⌋)(t²+t−2n−2)、系として P^cross−P^num = 2^⌈n/2⌉+1·t·O_n・Δ−num = A·2t/(t−1)+6・S(2,2) 閉形式、cross オフセット 2^{jk−1} の機構特定 (frac(r_c)+ε ≤ 1、計算事実)
kind: proposition
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8076
  note: 定理Q の証明 (P4)(P5) で得た P_jk = num_total/FF(t−1,⌈n/2⌉) を項別割算して積形式閉形式に明示化。分子側の構造完全決定
- type: depends_on
  target: K8076
  note: 系1-2 は定理Q の系C1 (分母共有) と P1 (FF 分解) を前提
- type: related
  target: K8077
  note: (R1)(R2) は jk=15 までの出版閾値 (t*_13 = 237606, tc(15) = 221222 含む) で検証。T7 で K8077 の宣言 P 表を回帰
- type: related
  target: K8075
  note: (R2) のオフセット機構は K8073-K8077 で観察された cross(jk) = q*_{jk−2} − 2^{jk−1} (jk=4..15) の説明。全 jk 証明は未解決
- type: related
  target: K8069
  note: 系3 (S(2,2) 閉形式) は K8069 の BT=M 解析 (ラダー側 D(a)) とは独立な (2,2) プロファイル側の恒等式。below-Φ(3) ティアの両チャンピオン (B(2,2) とラダー) の S が両方閉形式で書けることになった
artifacts:
- path: research/experiments/caps-pjk-numerator-20261229/README.md
  role: proof
  note: 定理P・系1-3・(R1)(R2) の証明骨格と機構説明、ゲート一覧、スコープ明記 (cross 全 jk 証明・ε 漸近公式・q*_14+・w≥4・d=1/d=0・11×11 は主張しない)
- path: research/experiments/caps-pjk-numerator-20261229/scripts/verify_pjk_numerator.py
  role: verifier
  note: T1-T8 fail-closed 機械検証 (積形式 jk=3..32 両族・P差恒等式・Δ−num vs engine 87 点・S(2,2) 閉形式 58 点・ceiling-of-root 75 検査・ε 表・出版表回帰・代数的内容)
- path: research/experiments/caps-pjk-numerator-20261229/output/pjk_numerator_verification.json
  role: evidence
  note: ゲート報告 (all_pass: true、root_offset_eps 表を含む)
- path: research/experiments/caps-pjk-numerator-20261229/MANIFEST.sha256
  role: manifest
scope:
  claimed: 全 jk ≥ 3・両族。(定理P) 積形式 P_jk = 2^⌈n/2⌉·B_jk·O_n + FF(t−⌈n/2⌉−1,⌊n/2⌋)(t²+t−2n−2) (モニック、スカラー曖昧さなし)。(系1) P^cross_jk − P^num_{jk−2} = 2^⌈n/2⌉+1·t·O_n。(系2) Δ_jk − num_{jk−2} = A·2t/(t−1) + 6。(系3) S((t−2,t−2,t)) = 2Φ(3) − 2t·C(2t−2,t−2)/(t−1) − 6。証明は K8076 (P1)(P4)(P5) からの項別割算。(R1) ⌈r_n⌉ = t*_j (j=1..13)・⌈r_c⌉ = tc(jk) (jk=4..15) は計算事実。(R2) r_n − r_c = 2^{jk−1} + ε_jk、ε ∈ (0,1) 単調減少 (jk=4..15) は計算事実
  not_claimed: cross(jk) = q*_{jk−2} − 2^{jk−1} の全 jk 証明 (機構特定にとどまる)、ε_jk の漸近公式、q*_14 以降の閾値、w ≥ 4、d=1/d=0 ティア、11×11 (verdicts 不消費)
evidence: T1-T8 ALL GATES PASS (積形式 vs 導出 jk=3..32 両族・系1 jk=3..32・系2 vs engine 87 点 (大点 51226/110624/221222 含む)・系3 vs engine 58 点・(R1) 厳密符号変化と高精度 ceil 75 検査・(R2) ε ∈ (0,1)・単調減少・出版オフセット回帰・出版 P 表回帰・(P^cross−P^num)/Q = 2t/(t−1) の代数確認 jk=3..16)。検証器: caps-pjk-numerator-20261229
---

# K8078: P_jk 分子の積形式閉形式定理 (全 jk ≥ 3、両族)

## 定理P

n = jk−2、half = ⌈n/2⌉、fl = ⌊n/2⌋、O_n(t) = ∏_{i=1}^{fl}(2t−2i−1)、
B_num(t) = (1−2jk)t + (jk+2)、B_cross(t) = (3−2jk)t + (jk+2) とおくと

```
P_jk(t) = 2^half · B_jk(t) · O_n(t)
          + FF(t−half−1, fl) · (t²+t−2n−2)
```

が両族の簡約分子として厳密に成立 (第2項モニック deg ⌊jk/2⌋+1)。
K8076 (P4)(P5) の P_jk = num_total/FF(t−1,half) を項別割算するだけ:
FF(2t−2,n)/FF(t−1,half) = 2^half·O_n (K8076 P1)、
(t−1)FF(t−2,n−1)/FF(t−1,half) = FF(t−half−1, fl)。

## 系 (全 jk ≥ 3)

- **系1**: P^cross_jk − P^num_{jk−2} = 2^(half+1)·t·O_n(t)
  (B_cross − B_num = 2t)。両族の分子の差が t·O_n の定数倍。
- **系2**: Δ_jk(3,t) − num_{jk−2}(t) = A·2t/(t−1) + 6
  (A = C(2t−2,t−2))。engine 87 点で直接検証。
- **系3**: S((t−2,t−2,t)) = 2Φ(3) − 2t·A/(t−1) − 6。
  B(2,2) チャンピオンの raw S の閉形式 (Δ − num = 2Φ(3) − S(2,2))。

## cross オフセット 2^{jk−1} の機構 (計算事実、全称主張なし)

- **(R1)** num 族の根 r_n: ⌈r_n⌉ = t*_j (j=1..13)、cross 族の根
  r_c: ⌈r_c⌉ = tc(jk) (jk=4..15)。閾値 = 根の切り上げ。
- **(R2)** r_n − r_c = 2^{jk−1} + ε_jk、0 < ε_jk < 1 (jk=4..15)、
  単調減少: 0.2794 (jk=4) → 0.1152 → … → 0.0476 → 0.0435 (jk=15)。
- ⌈r_n⌉ − ⌈r_c⌉ = 2^{jk−1} ⟺ frac(r_c) + ε_jk ≤ 1。
  計算済み全行 (jk=4..15) で成立、cross 行
  t*_{jk−2} − tc(jk) = 2^{jk−1} はこの機構で発生。
  ε → 0 は速い (見た目幾何的) が frac(r_c) の分布が未制御のため
  全 jk 証明には至らず、未解決問題として明示化。

## 検証 (T1-T8、fail-closed、ALL GATES PASS)

- T1: 積形式 vs 導出、jk=3..32・両族 (exact)
- T2: 系1、jk=3..32 (exact)
- T3: 系2 vs engine (グリッド jk=3..16 + 大点 51226/110624/221222)
- T4: 系3 vs engine (t=3..60)
- T5: (R1) 出版閾値での厳密符号変化 + 高精度 ceil
- T6: (R2) ε ∈ (0,1)・単調減少・出版オフセット回帰
- T7: 積形式が出版 NUM_P[11..13]・CROSS_P[13..15] 表を再現
- T8: (P^cross−P^num)/Q = 2t/(t−1) の代数確認、jk=3..16
