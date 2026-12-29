---
id: K8090
title: CAPS d=1クラスの全称位置づけ — 定理D1-gap (Φ(1)−Φ(2) = 2C(N−1,t−1)+(t−1)C(N−1,t−2)−2 ≥ 28 等号(4,3)のみ・SPINE d=1完結)・グローバルTOP-2がd=1クラスに固定 (B₁(t−2)−Φ(2) ≥ 12)・3位二分法 (t≥4→B₁(t−3)、t=3→Φ(2))・侵入計数 n_d の陽公式 (floor-free・クロス除数問題のd=1側)・below-Φ(2)ティア全クラススコープ決定 (定理T1: 常にB₁(t−1−n₂)・補題W gap₂ ≥ s)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8087
  note: 次回候補③「d=1クラスの位置づけ (G(1)≥28は同閉形式だが主張外・要正式証明)」を解決。ギャップ閉形式 G(d) と単調性補題M1/M2 を d=1 に拡張し、SPINE を Φ(1) まで完結 (full spine Φ(1)>Φ(2)>...>Φ(w)・ギャップ列点ごと厳密減少・レジーム鋭min 28/18/40/10)
- type: extends
  target: K8051
  note: 定理B (d=1ラダー閉形式・crit・チャンピオン超え集合・w≥3タイなし) を基礎として再利用し、crit(t−2) ≥ 12・crit(t−3) の二分法の鋭界を新規に証明。rank(d2champ) = 1+n₂ を回帰
- type: extends
  target: K8052
  note: 定理C (全dチャンピオン一意)・定理E (d≥2 2番手 A) を T1ティアの d≥2 側候補として使用。q=4トップ6観察の全q一般化 (TOP-2/THIRD)
- type: extends
  target: K8053
  note: 系Q4 (q=4トップ6) の1-4位構造を全q≥4に一般化 (グローバルTOP-2・3位二分法)。U3マージ構造の d=1 側を侵入計数 n_d で陽公式化
- type: related
  target: K8059
  note: rank基線+3の構成要素「d=1チャンピオンのリード」を鋭値 ≥28 で確定 (G(1) > G(2) 点ごと)。d3champのグローバル順位 = d≥2内順位 + n₃ (n₃ > n₂ 全称) という接続を記録
- type: related
  target: K8086
  note: TIER-general (m≥3, d≥m側) に対し m=1 インスタンス (below-Φ(2) 全クラススコープ) を全称決定。残る m=2 (below-Φ(3) 全クラス = max{K8067-BT, B₁(t−1−n₃)}) が次インスタンス
- type: related
  target: K8067
  note: below-Φ(3)ティア (d≥2内) と本項のbelow-Φ(2)ティア (全クラス) の対照: m=1ティアはd=1エントリが担う
artifacts:
- path: research/experiments/caps-d1-tier-20261229/README.md
  role: proof
  note: チェーン陽表示・D1-gap証明 (Pascal+M1/M2のd=1適用+コーナー28)・TOP-2/THIRD証明・n_d公式・T1ティア証明 (補題W: gap₂ ≥ s の場合分け証明 t≥5/t=4/t=3)・スコープ明記
- path: research/experiments/caps-d1-tier-20261229/scripts/verify_d1_tier.py
  role: verifier
  note: E1-E11 fail-closed機械検証 (チェーン880点・D1-gap鋭min・全列挙top-3 24レース・H/J鋭界・n_d照合715点・full spine・K8051/K8052/K8053回帰・T1ティア全列挙照合・広域勝者1,001点・補題W 1,044点)
- path: research/experiments/caps-d1-tier-20261229/output/d1_tier_verification.json
  role: evidence
  note: 全ゲート詳細 (all_pass: true)
- path: research/experiments/caps-d1-tier-20261229/MANIFEST.sha256
  role: manifest
scope: "行プロファイル軸 (行内位置不使用)。全q≥4・w≥3の全称定理 (D1-gap・TOP-2・THIRD・n_d公式・T1ティア・補題W・G(2)>s)。T₁−A ≥ 12 は有限観察 (全称は ≥ 1 のみ証明)、n_d (d≥3) の漸近増大則、B₁(x)=Φ(d) (d≥3) タイの全称不在、m=2ティア (below-Φ(3) 全クラススコープ)、d>w境界値単調性、w=2 (K8051の(4,2,1)タイ例外)、q≤3、11×11、ゲーム勝敗、CAPS verdict は主張しない。"
evidence: "手証明 (README完全記述、K8051/K8052/K8087に部品クレジット) + 機械検証 E1-E11 14ゲート ALL PASS (~0.4秒): E1 チェーン恒等式880点・E2 Φ(1)チャンピオン110レース・E3 D1-gap閉形式168点+鋭min28 at (3,3)一意・E4 全列挙グローバルtop-3 (q=4..9,w=3..6) 順位1-3一意・E5 H min12/J二分法 (t=3で≡−4、t≥4でmin17)・E6 n_d照合715点+n₂法則・E7 full spine+ギャップ列厳密減少1,428点・E8 K8051 crit/rank・K8053 Q4・K8052 A回帰・E9 T1ティア全列挙照合24レース・E10 広域勝者スキャン1,001点 (B₁ 1001勝・A 0勝)・E11 補題W 1,044点 (gap₂≥s 等号(3,3)一意・G(2)>s)。検証器: caps-d1-tier-20261229"
---

# K8090: d=1クラスの全称位置づけ (SPINE完結・TOP-3・n_d・below-Φ(2)ティア)

q ≥ 4 (t = q−1)、w ≥ 3、N = t(w−1)。d=1クラスは (x, t^{w−1})
(x ∈ [0,t−1]) のみで、|D|=1 のため**全クラスで唯一の floor-free クラス**:
B₁(x) = 2C(N,t) + x·C(N,t−1) − 2(w−1) + x (厳密増加、ステップ
s = C(N,t−1)+1)。2240zセッション、K8087次回候補③の解決。

**定理D1-gap (SPINE d=1完結・全称)**: Φ(1) − Φ(2) =
**2C(N−1,t−1) + (t−1)C(N−1,t−2) − 2 ≥ 28**、等号は (q,w) = (4,3)
のみ。K8087の閉形式・M1/M2が d=1 でもそのまま成立 (n = N−1 ≥ t
⟺ t(w−2) ≥ 1)。**full spine Φ(1) > Φ(2) > ... > Φ(w)** が確定し、
ギャップ列は点ごと厳密減少、レジーム鋭最小値は
G(1) ≥ 28 > G(2) ≥ 18・内部 ≥ 40・境界 ≥ 10。
d=1チャンピオンのリードは常に G(2) を上回る (rank基線+3の構成要素)。

**系TOP-2 (全称)**: 全クラス中のB最大値 = B₁(t−1) (欠損(1))、
2番値 = B₁(t−2) (欠損(2))、達成一意。
**B₁(t−2) − Φ(2) = C(N−1,t−1) + (t−2)C(N−1,t−2) − 3 ≥ 12**
(等号 (4,3))。グローバル上位2件はすべての (q,w) で d=1クラスが占める
(K8052/K8053 の q=4 観察の全q一般化)。

**系THIRD (全称二分法)**: 3位 = **B₁(t−3)** (t ≥ 4, q ≥ 5) /
**Φ(2)** (t = 3, q = 4)。
B₁(t−3) − Φ(2) = (t−3)C(N−1,t−2) − 4 (t=3で ≡ −4、t≥4で ≥ 17)。

**侵入計数 n_d (全称・陽公式)**: n_d = #{x : B₁(x) > Φ(d)} =
#{j ∈ [0,t−1] : j·s < Φ(1)−Φ(d)}。d=1側は除数なしで閉じる
(クロス除数問題の d=1 インスタンス)。n_d は d 方向非減少、
n₂ ≥ 2 常に・n₂ = 2 ⟺ t=3・n₂ ≥ 3 ⟺ t≥4・
n₃ > n₂ 常に (G(2) > s による)。rank(d2champ) = 1 + n₂ (K8051回帰)。

**定理T1 (below-Φ(2)ティア全クラススコープ・全称)**:
max{B < Φ(2)} = **B₁(t−1−n₂)** (欠損(n₂+1)一意)。d≥2側候補 A は
決して勝たない。証明: d=1側最大 = Φ(2) − ρ (ρ = n₂s − G(1) ∈ [1,s−1])、
**補題W: gap₂ := Φ(2) − A ≥ s (等号 (4,3) 一意)** より
B₁(t−1−n₂) ≥ Φ(2)−(s−1) > A。T₁ − A = gap₂ − ρ ≥ 1 (全称)、
有限min 12 at (4,3)。補題Wの証明は gap₂ = (3a+tb+1+ε)/2
(a=C(N−2,t−1), b=C(N−2,t−2), ε=(a+(t−2)b−5) mod 2) を
s = a+2b+c+1 と比較し a+(t−4)b+ε ≥ 2c+1 を場合分け
(t≥5: a+b>2c、t=4: C(n,3) ≥ 2n+1、t=3: コーナー偶奇)で確定。
**m=1ティアは d=1 エントリが担う** (below-Φ(3) が d≥2内で決まった
K8067 と対照的)。次インスタンスは m=2
(below-Φ(3) 全クラス = max{K8067-BT, B₁(t−1−n₃)})。

主張しないこと: m=2ティア、n_d漸近増大則、T₁−A ≥ 12 の全称証明、
d≥3とのタイの全称不在、d>w境界値、w=2、q≤3、11×11、ゲーム勝敗。

[証明・検証](../../experiments/caps-d1-tier-20261229/README.md)
