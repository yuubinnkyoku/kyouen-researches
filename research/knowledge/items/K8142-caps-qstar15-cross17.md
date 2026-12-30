---
id: K8142
title: CAPS q*_15 決定 + cross(17) 拡張 — rung (17,1) > Φ(3) ⟺ q ≥ 1081396 (閾値行15エントリ目)・Δ_17 二分法 (cross(17) = 1015860 = q*_15 − 2^16・オフセットパターン jk=5..17 で成立)・K8089 root級予測の engine 同定 (ε_17 = 0.037193)・w=3 below-Φ(3) 勝者マップ block 15 (q ≤ 1081395 で完全決定)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8062
  note: 定理W* (rung (j+2,1) と Φ(3) の閾値パイプライン) の j=15 適用。num_15 = A·P_15/Q_17 − 20・Sturm 単一根・N 根なし正・マグニチュード (7+j)Q・engine bigint の同一構成
- type: extends
  target: K8077
  note: caps-qstar13-cross15 キットと同じゲート構成 (定理A+B+勝者マップ系) を jk=17 に複製。閾値行・cross 行の表をそれぞれ 15/17 エントリに拡大
- type: extends
  target: K8088
  note: caps-qstar14-cross16 の直接後継。NUM_P_14/CROSS_P_16 出版表・j=12,13,14 閾値の回帰ゲートを含む。chain 検証レイヤー (C(2t−2,t−2) からの厳密整数漸化式 + math.comb 直接照合) を追加
- type: extends
  target: K8076
  note: 定理Q の jk=17 適用 (Q_17 = 2^8(t−1)∏_{i=1}^{7}(2t−2i−1)、LC 2^15、[17,∞) で根なし正 = 構造的事実)
- type: extends
  target: K8080
  note: 定理P 積形式の jk=17 適用 (両族で導出と恒等一致、G1/G5)。系1 (P_17 − P_15 = 2^9·t·O_15) を G10 で確認
- type: related
  target: K8089
  note: cross-offset の root 級予測 (t*_15 = 1081395・cross(17) = 1015860) を Sturm + engine bigint で同定 (予測と完全一致)。ε_17 = 0.037193… は ε 単調減少 (0.2794 → 0.0435, jk=4..15) の延長データ点、frac(r_c)+ε_17 < 1 を区間演算で確認 (オフセット機構の jk=17 インスタンス)
- type: related
  target: K8069
  note: 勝者マップ block 15 の組立に BT = M + a_min ケースマップを使用 (K8077 block 13 / K8088 block 14 と同一の定理組立)
artifacts:
- path: research/experiments/caps-qstar15-cross17-20261230/README.md
  role: proof
  note: 定理A・定理B・系 (block 15 勝者マップ) の完全記述・パイプライン・スコープ明記
- path: research/experiments/caps-qstar15-cross17-20261230/scripts/verify_qstar15_cross17.py
  role: verifier
  note: G1-G10 fail-closed 機械検証 (num/Δ 恒等式 vs engine 29+14 点・Sturm 両族・マグニチュード exact・engine 閾値 bigint j=12..15・chain 96+3 点照合・cross 行 jk=4..17・ε_17 区間)
- path: research/experiments/caps-qstar15-cross17-20261230/output/qstar15_cross17_verification.json
  role: evidence
  note: 全ゲート詳細 (all_pass: true)
- path: research/experiments/caps-qstar15-cross17-20261230/MANIFEST.sha256
  role: manifest
scope: "w=3。rung (17,1) = プロファイル (t−17, t−1, t) の閾値定理 (q ≥ 1081396 で Φ(3) 超過・それ未満で Φ(3) 未満、全整数 t ≥ 17 で二分法 num_15 ≤ −1 / ≥ 2)、Δ_17 二分法 (≤ −2 / ≥ 2、tc(17) = 1015859)、block 15 勝者マップ。q*_16 以降の閾値、cross(jk) = q*_{jk−2} − 2^{jk−1} の全 jk 証明、ε_jk の漸近公式、w ≥ 4、d=1/d=0、11×11、ゲーム勝敗、CAPS verdict は主張しない。"
evidence: "Sturm (厳密・単一根 ∈ (1081394,1081395) / (1015858,1015859)) + N 根なし正 (A/Q 単調増) + マグニチュード C(2162788,1081393) ≥ 22·Q_17(1081395) exact (651061 桁 bigint) + engine 閾値直接 bigint 確認 (t=1081394 下・t=1081395 上) + 恒等式 vs engine (num 14 点・Δ 29 点・決定点含む、Fraction 厳密) + chain 漸化式の math.comb 直接照合 (小域 96 点 + 大域 t=1081395 で 650k 桁 3 個)。検証器 G1-G10 ALL GATES PASS (~1分、キャッシュあり)。検証器: caps-qstar15-cross17-20261230"
---

# K8142: q*_15 + cross(17) 決定 (w=3 勝者マップ block 15・K8089 予測の engine 同定)

## 定理A (j=15・全称・w=3)

rung (17,1) = プロファイル (t−17, t−1, t) が Φ(3) を超えるのは
q ≥ **q*_15 = 1081396** (t*_15 = 1081395) のとき、かつそのときに限る。
閾値行 (j=1..15):
10/28/73/179/421/967/2186/4878/10770/23574/51227/110625/237607/507949/**1081396**。

num_15 = S(17,1) − 2Φ(3) = C(2t−2,t−2)·P_15(t)/Q_17(t) − 20、
P_15 モニック deg 9 (積形式 K8080 と導出が恒等的に一致)、
Q_17 = 2^8(t−1)∏_{i=1}^{7}(2t−2i−1) (K8076 定理Q)。
Sturm: P_15 の [17, ∞) における実根は (1081394, 1081395) 内の
単一根。N_15 = 2t(2t−1)Q − (t−1)(t+1)Q(t+1) は [1081395, ∞) で
根なし正 (⟹ A(t)/Q(t) は t ≥ 1081395 で厳密増加)。
マグニチュード C(2t0−2,t0−2) ≥ 22·Q_17(t0) at t0 = 1081395 (exact)。
よって全整数 t ∈ [17, 1081395) で num_15 ≤ −1 (B(17,1) ≤ Φ(3)−1)、
全整数 t ≥ 1081395 で num_15 ≥ 2 (B(17,1) ≥ Φ(3)+1)。
engine bigint 直接確認: t=1081394 で B(17,1) ≤ Φ(3)、
t=1081395 で B(17,1) > Φ(3) (C(2162788, 1081393) 651061 桁)。

## 定理B (jk=17・全称・w=3)

**Δ_17(3,t) := S(17,1) − S(2,2) ≤ −2 (t ∈ [17, 1015859))、
Δ_17 ≥ 2 (t ≥ 1015859)**。tc(17) = **1015859**、cross(17) = **1015860**。

Δ_17 = C(2t−2,t−2)·P_17/Q_17 − 14、P_17 モニック deg 9 (cross 族・
積形式一致)。Sturm 単一根 ∈ (1015858, 1015859)、N_17 根なし正 on
[1015859, ∞)、マグニチュード A(1015859)/Q_17(1015859) ≥ 16 (exact)。
cross 表 (jk=4..17):
20/57/147/357/839/1930/4366/9746/21526/47131/102433/221223/475181/**1015860**。

**cross(17) = q*_15 − 2^16**: オフセットパターン
cross(jk) = q*_{jk−2} − 2^{jk−1} は jk=5..17 で成立 (全 jk は未証明・
K8089 定理R が jk ≥ 61 の明示的漸近解析に被約済み)。
**ε_17 = r_n − r_c − 2^16 = 0.037193…** (2^−30 有理二分法) —
K8089 の ε 単調減少 (jk=4..15 で 0.2794 → 0.0435) の延長。
frac(r_c) + ε_17 < 1 を区間演算で確認
(⌈r_n⌉−⌈r_c⌉ = 2^16 の機構そのもの、K8080/K8089)。

**K8089 root 級予測の engine 同定**: K8089 が予測した t*_15 = 1081395・
cross(17) = 1015860 は Sturm (厳密) と engine bigint (直接) の両方で
完全一致 (caps-cross-offset の次回キット課題「q*_15 + cross(17) の
engine 同定」を完了)。

## 系 (w=3 below-Φ(3) 勝者マップ・block 15)

ブロック 15 (q ∈ [q*_{14}, q*_{15}) = [507949, 1081396)、ラダー側 B(17,1)):

```
B(2,2) が M     : q ∈ [507949, 1015860)
ラダー B(17,1)  : q ∈ [1015860, 1081396)
```

K8069 (BT = M) + a_min ケースマップ + 定理A + 定理B の定理組立
(K8077 block 13 / K8088 block 14 と同一)。
**w=3 の below-Φ(3) 勝者マップは q ≤ 1081395 で完全決定**。

## 本キットの方法的新要素

- **chain 検証レイヤー**: engine bigint を A = C(2t−2,t−2) からの
  厳密整数漸化式 (C(2t−2,t−1) = A·t/(t−1)、C(2t−1,t−1) = A(2t−1)/(t−1)、
  C(2t−m,t−1) = m−2 段の (n−k)/n 縮退、C(2t−m,t) = C(2t−m,t−1)(t−m+1)/t)
  で導出。各決定点で巨大二項係数は 1 個で済む (10 個のキャッシュ、
  ~82秒)。小域 t ∈ [m+2,40] × m ∈ {14..17} で math.comb 全桁一致、
  決定的スケール t=1081395 で 3 個を math.comb 直接 (650k 桁) と照合。
- **K8080 積形式の jk=17 適用をゲートに組み込み** (両族・導出と
  恒等一致、系1 P_17 − P_15 = 2^9·t·O_15)。

主張しないこと: q*_16 以降、cross(jk) オフセットの全 jk 証明、
ε_jk 漸近公式、w ≥ 4、d=1/d=0、11×11 (verdicts 不消費)、ゲーム勝敗。

[証明・検証](../../experiments/caps-qstar15-cross17-20261230/README.md)
