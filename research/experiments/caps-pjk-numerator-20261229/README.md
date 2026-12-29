# caps-pjk-numerator-20261229 — P_jk 分子の積形式閉形式キット (fast lane)

**定理P (一般 jk ≥ 3、num/cross 両族、K8076 の拡張)。** n = jk−2、
half = ⌈n/2⌉、fl = ⌊n/2⌋、O_n(t) = ∏_{i=1}^{fl}(2t−2i−1)、
B_num(t) = (1−2jk)t + (jk+2)、B_cross(t) = (3−2jk)t + (jk+2) とおくと、
両族の簡約分子 (repo 規約・モニック) は**厳密に積形式**

```
P_jk(t) = 2^half · B_jk(t) · O_n(t)
          + FF(t−half−1, fl) · (t²+t−2n−2)
```

(第2項がモニック deg fl+2 = ⌊jk/2⌋+1 なのでスカラーの曖昧さなし)。

**証明**: K8076 (P4)/(P5) より P_jk = num_total/FF(t−1,half)、
num_total = B·FF(2t−2,n) + (t−1)FF(t−2,n−1)(t²+t−2n−2)。項別に割る:
FF(2t−2,n)/FF(t−1,half) = 2^half·O_n (K8076 P1)、
(t−1)FF(t−2,n−1)/FF(t−1,half) = FF(t−2,n−1)/[(t−2)...(t−half)]
= (t−half−1)...(t−n) = FF(t−half−1, fl)。全 jk ≥ 3 で厳密。

## 系 (すべて全 jk ≥ 3 で証明済み)

- **系1**: P^cross_jk(t) − P^num_{jk−2}(t) = 2^(half+1)·t·O_n(t)
  (B_cross − B_num = 2t、第2項は共有)。
- **系2**: Δ_jk(3,t) − num_{jk−2}(t) = A·2t/(t−1) + 6
  (A = C(2t−2,t−2)。Δ = A·P^cross/Q + 3−jk、num = A·P^num/Q − (5+j)、
  分母共有は K8076 系C1、(3−jk)+(5+j) = 6)。
- **系3**: S((t−2,t−2,t)) = 2Φ(3) − 2t·C(2t−2,t−2)/(t−1) − 6
  (Δ − num = 2Φ(3) − S(2,2) から)。**B(2,2) チャンピオンの raw S の
  閉形式**。

## 計算事実 (本キット、全称主張はしない)

- **(R1) 閾値 = 根の切り上げ**: num 族の根 r_n は ⌈r_n⌉ = t*_j
  (j=1..13)、cross 族の根 r_c は ⌈r_c⌉ = tc(jk) (jk=4..15)。
  出版閾値での厳密符号変化 (P(t0−1) < 0 < P(t0)) と高精度 ceil で確認。
- **(R2) 根オフセット**: r_n − r_c = 2^{jk−1} + ε_jk、
  0 < ε_jk < 1 (jk=4..15)、ε は単調減少 (0.2794 → 0.0435)。
  すべての計算済み行で frac(r_c) + ε < 1 が成立し、これが
  **t*_{jk−2} − tc(jk) = 2^{jk−1} (cross 行 jk=4..15) の機構そのもの**:
  ⌈r_n⌉ − ⌈r_c⌉ = 2^{jk−1} ⟺ frac(r_c) + ε ≤ 1。
  全 jk 版は未解決 (ε → 0 は幾何的だが frac(r_c) の分布は未制御)。

## ゲート (fail-closed、ALL GATES PASS)

- **T1**: 積形式 vs 導出、jk=3..32・両族 (exact)
- **T2**: 系1、jk=3..32 (exact)
- **T3**: 系2 vs engine、jk=3..16 グリッド + 大点 (51226, 110624,
  221222)、87 点 (exact)
- **T4**: 系3 vs engine、t=3..60 (exact)
- **T5**: (R1) 出版閾値での厳密符号変化 + 高精度 ceil、75 検査
- **T6**: (R2) ε ∈ (0,1)・単調性・出版オフセット回帰、24 検査
- **T7**: 積形式が出版 NUM_P[11..13]・CROSS_P[13..15] 表を再現
- **T8**: 系2 の代数的内容 (P^cross−P^num)/Q = 2t/(t−1)、jk=3..16

## スコープ / 主張しないこと

- 主張: 定理P・系1-3 (全 jk ≥ 3、両族)。(R1)(R2) は計算事実として
  明示範囲 (j ≤ 13 / jk ≤ 15) でのみ記録。
- **主張しない**: cross(jk) = q*_{jk−2} − 2^{jk−1} の全 jk 証明
  (機構は (R2) で特定済みだが frac(r_c) の制御が未解決)、
  ε_jk の漸近公式、q*_14 以降、w ≥ 4、d=1/d=0、11×11
  (verdicts 不消費)。
- 系3の S(2,2) 閉形式は K8069 の BT=M 解析とは独立した恒等式
  (K8069 はラダー側 D(a) = 2Φ(3)−S(a,1) の解析)。

## ファイル

- `scripts/verify_pjk_numerator.py` — 検証器 (全ゲート、JSON 書き出し)
- `output/pjk_numerator_verification.json` — ゲート報告 (all_pass: true、
  ε 表を含む)
- `MANIFEST.sha256` — チェックサム

## 再現

```
python scripts/verify_pjk_numerator.py   # sympy 必要、~1分、ALL GATES PASS
```

キット: `caps-pjk-numerator-20261229` (fast lane, K8078)。engine 規約は
他 caps キットと同一 (raw_S / B / Φ)。
