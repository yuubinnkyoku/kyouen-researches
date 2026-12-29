---
id: K8087
title: 定理SPINE-complete — Φ-spine全ギャップの単一閉形式 G(d) = 2C(N−d,t−1)+(t−1)C(N−d,t−2)−2 と全称鋭最小値 (チャンピオン鎖ギャップ≥18 等号(4,3,2)、内部≥40 等号(4,4,3)、境界G(w)≥10 等号(4,3))。(1,1)クラス位置づけ B(1,1) = Φ(2) ≥ Φ(3)+18 (2115z候補④解決・予想+14を上回る鋭値)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8078
  note: Φスパイン D7/D8 (Φ(4)−Φ(5) ≥ 28・Φ(3)−Φ(4) ≥ 10) を単一閉形式の領域別インスタンスに統一
- type: extends
  target: K8086
  note: L10 (Φ(m)−Φ(m+1) ≥ 28 for m≥4) を精密化: w ≥ m+1 なら鋭値 ≥ 40、w = m なら境界ギャップ ≥ 28
- type: related
  target: K8059
  note: rank基線+3の構成要素「(1,1)クラスの全称位置づけ」を正式証明 (B(1,1) ≥ Φ(3)+18)
- type: related
  target: K8061
  note: below-Φ(3)ティアの構造入力: d=2チャンピオンはd=3チャンピオンを常に18以上上回る
artifacts:
- path: research/experiments/caps-spine-complete-20261229/README.md
  role: proof
  note: ギャップ閉形式 (一行Pascal) + 単調性補題M1-M3 (厳密・n≥t入力) + 定理SPINE-complete組立 + 系1 ((1,1)位置づけ・2115z候補④) + 系2 (K8086 L10精密化)
- path: research/experiments/caps-spine-complete-20261229/scripts/verify_spine_complete.py
  role: verifier
  note: 9ゲート fail-closed ALL PASS (V1-V9)
- path: research/experiments/caps-spine-complete-20261229/output/spine_complete_verification.json
  role: data
  note: 全ゲート詳細
- path: research/experiments/caps-spine-complete-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸。閉形式・単調性・鋭最小値・(1,1)位置づけは全 q≥4・w≥3・d≥2 の全称定理 (手証明 + 全リンクengine対照)。d=1 (G(1)≥28は同閉形式だが主張外)、d>w の境界値単調性 (Φはd>wで増加しうる)、below-Φ(m+1)ティアのd≤m−1側 (クロス除数問題)、d=2 NT帰納の修復、w=2、q≤3、11×11、ゲーム勝敗には主張しない。CAPS verdict は消費しない。"
evidence: "手証明 (README完全記述) + 機械検証 9ゲート ALL PASS: V1 閉形式vs Φ差 1,105点 (t=3..15,w=3..12,d=2..w+2) 0 bad、V2 G(2)≥18 最小18 at (3,3) 一意 130点、V3 G(d)≥40 (3≤d≤w−1) 最小40 at (3,4,3) 一意 585点、V4 G(w)≥10 最小10 at (3,3) 一意・次点28 130点、V5 チャンピオン鎖厳密減少 715比較、V6 B(1,1)=Φ(2) engine照合+B(1,1)−Φ(3)≥18+2115z恒等式 S(1,1)−2Φ(3)=2G(2) 130点、V7 t/w/d単調性厳密 2,065比較、V8 証明鎖多項式恒等式 (t(w−3)+(w−d)≥1・n≥t・コーナー18/40/10)、V9 K8078 D7/D8+K8086 L10回帰 (10 at (4,3)・28 at (4,4)・L10違反0)。"
---

q ≥ 4 (t = q−1)、w ≥ 3、N = t(w−1)。2135zセッション第4成果。
2115zセッションの次回候補④「(1,1)クラスの全称位置づけ (S(1,1)−2Φ(3) ≥ 28
の様子・要正式証明)」を解決し、Φ-spineの全ギャップを単一閉形式に統一。

**ギャップ閉形式 (全称・一行Pascal)**: G(d) := Φ(d) − Φ(d+1) =
**2C(N−d, t−1) + (t−1)C(N−d, t−2) − 2** (d ≥ 2、Φ(d+1)はd+1>wなら境界値)。
d=2は2115zの (1,1) 恒等式 S(1,1)−2Φ(3) = 4C(N−2,t−1)+2(t−1)C(N−2,t−2)−4
= 2G(2) に正確に一致。

**単調性補題 (全称・厳密)**: n := N−d ≥ t が領域で常に成立
((t−1)(w−1) ≥ t+1)。M1: G(d) はt方向厳密増加 (C(n+w−1,k+1) ≥
C(n+1,k+1) = C(n,k+1)+C(n,k) > C(n,k)、n ≥ t = k+1)。M2: w方向厳密増加。
M3: d方向厳密減少。

**定理SPINE-complete (全称、q ≥ 4, w ≥ 3)**:
1. **チャンピオン鎖**: Φ(2) > Φ(3) > ... > Φ(w) (厳密)、全ギャップ
   G(d) (2 ≤ d ≤ w−1) ≥ **18**、等号は (q,w,d) = (4,3,2) のみ。
2. **内部ギャップ**: 3 ≤ d ≤ w−1 では G(d) ≥ **40**、等号は (4,4,3) のみ。
3. **境界ギャップ**: G(w) = Φ(w)−Φ(w+1) ≥ **10**、等号は (q,w) = (4,3)
   のみ (= K8078 D8の min 10 at (4,3))。それ以外は ≥ 28 (K8078 D7の
   min 28 at (4,4) を含む)。

*組立*: (i) d ≤ w−1: n ≥ (t−1)(w−1) ≥ 4、コーナー (3,3,2):
2C(4,2)+2C(4,1)−2 = 18。d ≥ 3 なら w ≥ 4 で n ≥ 6、コーナー (3,4,3):
2C(6,2)+2C(6,1)−2 = 40。(ii) d = w: n = (t−1)(w−1)−1 ≥ 3、コーナー (3,3):
2C(3,2)+2C(3,1)−2 = 10、次点 (3,4): 2C(5,2)+2C(5,1)−2 = 28。等号一意性は
M1/M2の厳密性による。∎

**系1 ((1,1)クラスの全称位置づけ・2115z候補④の解決)**:
B(1,1) = Φ(2) ≥ **Φ(3) + 18** (等号 (4,3) のみ)。2115zの予想
S(1,1)−2Φ(3) ≥ 28 (⟺ Φ(2)−Φ(3) ≥ 14) に対し、鋭最小値は
S(1,1)−2Φ(3) = 2G(2) ≥ **36**。d=2チャンピオンはd=3チャンピオンを常に
18以上上回る (rank基線+3の構成要素・K8059)。

**系2 (K8086 L10の精密化)**: m ≥ 4, w ≥ m の Φ(m)−Φ(m+1) ≥ 28 は本定理の
帰結で、w ≥ m+1 なら鋭値 ≥ 40、w = m なら境界 ≥ 28 (等号 (4,4))。

主張しないこと: d=1 (G(1) ≥ 28 at (3,3) は同閉形式だが主張外)、d > w の
境界値単調性、below-Φ(m+1)ティアの d ≤ m−1 側 (クロス除数問題)、d=2 NT
帰納の修復 (K8069 conjectured のまま)、w=2、q ≤ 3、11×11、ゲーム勝敗。

[証明・検証](../../experiments/caps-spine-complete-20261229/README.md)
