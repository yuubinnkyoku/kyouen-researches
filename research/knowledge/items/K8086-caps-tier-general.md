---
id: K8086
title: 定理TIER-general — 全 m ≥ 3 で Φ(m+1) 直下ティア (d ≥ m) が B(3,1^{m−1}) に全称決定 (唯一の例外 (4,3,3) = TIER4の角落ち)。一般dラダー閉形式 LAD、比較恒等式 I1-I4、符号補題 R3m/T_m/SL_m/MG_m、角落ちの一般説明 (R3m の m=3 失敗点)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8078
  note: TIER4 (m=3) を全 m ≥ 3 へ一般化。角落ち (4,3) が R3m の m=3 失敗点 (2m−3)(m−1) = 6 < 10 に正確に一致することで説明される
- type: extends
  target: K8079
  note: 組立に MON/DGEN/RU-d/SUB-d を使用。LAD は一般d版ラダー閉形式
- type: related
  target: K8052
  note: 各dクラスの最大 = チャンピオン Φ(d) (階層3で使用)
- type: related
  target: K8061
  note: below-Φ(3)ティアがd=2内で決まったのと対照的に、Φ(k) 直下 (k ≥ 4) はすべて d = k−1 サブチャンピオン (3,1^{k−2}) が担う
- type: related
  target: K8069
  note: no-tie 有限検証で min 正 D = 1 (着地が窓直近) の構造が一般 m でも不変であることを確認。d=2 NT帰納修復探索への入力
artifacts:
- path: research/experiments/caps-tier-general-20261229/README.md
  role: proof
  note: LAD 閉形式 + 恒等式 I1-I4 (Pascal導出) + 符号補題 R3m/T_m/SL_m/MG_m (コーナー証明) + 定理TIER-general 組立証明全文 + 系 (TIER4との統一) + no-tie有限検証と D=1 構造の一般化
- path: research/experiments/caps-tier-general-20261229/scripts/verify_tier_general.py
  role: verifier
  note: 12ゲート fail-closed ALL PASS (L1-L12)
- path: research/experiments/caps-tier-general-20261229/output/tier_general_verification.json
  role: data
  note: 全ゲート詳細
- path: research/experiments/caps-tier-general-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸。TIER-general・LAD・I1-I4・符号補題は全 m ≥ 4, w ≥ m, t ≥ 3 の全称定理 (手証明 + 全リンクengine対照)。m=3 は K8078 TIER4。no-tie vs Φ(m+1) は有限検査 (m=3..7)。below-Φ(m+1) ティアの d ≤ m−1 側 (クロス除数問題)、d=2 NT帰納の修復、w < m、q ≤ 3、11×11、ゲーム勝敗には主張しない。CAPS verdict は消費しない。"
evidence: "手証明 (README完全記述) + 機械検証 12ゲート ALL PASS: L1 LAD閉形式 vs engine 4,224 rung点 + チャンピオン d=2..9、L2-L5 恒等式 I1-I4 m=3..9 (539+539+539+462点、c_m = 2m²+3m+2)、L6 R3m 1,863点 min 15 コーナー (2m−3)(m−1) 厳密、L7 T_m 1,863点 + 証明恒等式 3(t−2)(t+1) 機械確認、L8 SL_m 1,863点 min 92 コーナー 4m²+6m+4、L9 MG_m 1,863点 min 122 コーナー 2m³+m²−5m−2、L10 スパイン Φ(m)−Φ(m+1) ≥ 28 + 非増加、L11 TIER全列挙 m=3..5 72レース違反0 + TIER4落ち (4,3) 回帰、L12 no-tie 3,120 rung タイ0 (min正D=1)。"
---

q ≥ 4 (t = q−1)、m ≥ 3、w ≥ m、N = t(w−1)。2135zセッション第3成果。
K8078 TIER4 (m=3) の一般化: **Φ(m+1) 直下のティア (d ≥ m クラス) を
すべての m ≥ 3 で決定する**。

**一般dラダー閉形式 LAD (全称)**: rung (a, 1^{d−1})、a ∈ [0, t−1]、

  S_d(a) = 2C(N−d+1,t) + aC(N−d+1,t−1) + 2(d−1)C(m,t) + (d−1)(t−1)C(m,t−1)
           − 2d(w−d) + a + (d−1)(t−1),  m = N−t+a−d+2

チャンピオン検証 S_d(t−1) = dΦ(d) ✓ (d=2..9)。

**比較恒等式 I1-I4 (全称、Pascal導出)**: D_{m+1}(a) := mΦ(m+1) − S_m(a)、

  (I1) D_{m+1}(t−2) = (2m+1) − C(N−m,t−1) − (t−2)C(N−m,t−2)
  (I2) D_{m+1}(t−3) = 2(m−1)C(N−m−1,t−1) + ((m−2)t−(m−4))C(N−m−1,t−2)
                       − (t−3)C(N−m−1,t−3) + (2m+2)
  (I3) S_m(t−3) − mΦ(m+2) = 2C(N−m−1,t−1) + (2t−4)C(N−m−1,t−2)
                             + (t−3)C(N−m−1,t−3) − (4m+2)
  (I4) (m+1)S_m(t−3) − m·S_{m+1}(t−2)
       = (m+2)C(N−m−1,t−1) + (m+2)(t−2)C(N−m−1,t−2)
         + (m+1)(t−3)C(N−m−1,t−3) − (2m²+3m+2)

m=3,4 は K8078 の R31/T₂/D11/D12 と厳密一致 (c_3 = 29, c_4 = 46)。

**符号補題 (全称、m ≥ 4)**: R3m: C(N−m,t−1)+(t−2)C(N−m,t−2) ≥ 3m+1
(コーナー (2m−3)(m−1) ⟺ m ≥ 4、**m=3 で失敗 = 角落ち (4,3) の説明**)、
T_m: ((m−2)t−(m−4))C(N−m−1,t−2) ≥ (t−3)C(N−m−1,t−3)
(u = m−2 ≥ 2 で 4(t−1)²−4 ≥ (t−3)(t−2) ⟺ 3(t−2)(t+1) ≥ 0)、
SL_m (w ≥ m+2): S_m(t−3) − mΦ(m+2) ≥ m (コーナー 4m²+6m+4)、
MG_m (w ≥ m+1): (m+1)S_m(t−3) − m·S_{m+1}(t−2) ≥ m(m+1)
(コーナー 2m³+m²−5m−2)。

**定理TIER-general (全称、m ≥ 4, w ≥ m, t ≥ 3)**:

  max{B(c) : d(c) ≥ m, B(c) < Φ(m+1)} = B(3, 1^{m−1})

*組立*: d=m: 最上rung (2,1^{m−1}) は超過 (I1+R3m)、残りは SUB-m で
B ≤ B(3,1^{m−1}) ≤ Φ(m+1)−1 (I2+T_m)。d=m+1: 非チャンピオン ≤
B(2,1^m) ≤ B(3,1^{m−1})−1 (RU-(m+1)+MG_m)。d ≥ m+2: B ≤ Φ(d) ≤
Φ(m+2) ≤ B(3,1^{m−1})−1 (K8052+スパイン+SL_m)。∎ (t=3 では DGEN等号で
B(2,2,1^{m−2}) が floor 同点。)

**系 (TIER4との統一、全称)**: すべての m ≥ 3 で below-Φ(m+1) ティア
(d ≥ m) = B(3,1^{m−1})、唯一の例外 (q,w,m) = (4,3,3) では
B(2,1,1) = Φ(4)−1 > B(3,1,1) = Φ(4)−7。角落ちは R3m の m=3 失敗点
(2m−3)(m−1) = 6 < 10 に正確に一致。**Φ(k) 直下 (k ≥ 4) はすべて
d = k−1 サブチャンピオン (3,1^{k−2}) が担う**。

**no-tie vs Φ(m+1) (有限・ラベル付き)**: m=3..7×w=m..m+5×t=3..15、
3,120 rung で D_{m+1}(a) ∈ {0,−1,…,−(m−1)} は 0 件、min 正 D = 1。
d=3 の「着地が窓直近 (D=1)」構造は一般 m でも不変 (K8078 §6 の否定的
発見の一般化、K8069 NT帰納修復探索への入力)。

主張しないこと: no-tie の全称性 (有限)、below-Φ(m+1) ティアの d ≤ m−1 側
(クロス除数問題)、d=2 NT帰納の修復 (K8069 conjectured のまま)、w < m、
11×11、ゲーム勝敗。

[証明・検証](../../experiments/caps-tier-general-20261229/README.md)
