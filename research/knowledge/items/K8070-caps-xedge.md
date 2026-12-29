---
id: K8070
title: CAPS X-edge 空性定理 — K8058 の量 X は全 w≥3・q≥5 で値 0・1 を取らず、定理U4 のケース分岐はタイなしで全称確定。K8066 (W領域) + K8068 (X領域) + 本項で U4 が全 (w,q) の陽函数として完全閉包
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8058
  note: 彼らの定理U4 ケース分岐 (X≤−1→B(3,1); X≥2,W≤1→Φ(3); X≥2,W≥2→B(4,1)) で未処理だった X∈{0,1} エッジの空性を全称証明 (彼らの宣言済み未解決課題・エンジンスキャンで実例なしの観察のみだった)。G1 ゲートで彼らの恒等式 floor(X/2)=B(3,1)−Φ(3) を回帰。これで U4 は全 w≥3・q≥5 で (w,q) の陽函数として完全確定
- type: extends
  target: K8068
  note: 彼らの証明のジャンプ構造 (閾値未満で num₁+6 = A·H₁/den₁ < 0 → num₁ ≤ −7、閾値以上で A·H₁ ≥ 8·den₁ → num₁ ≥ 2) から num₁ ∉ [−6,1] が即座に従い、floor 代数 (X∈{0,1} ⟺ num₁∈{0,1}) で X ∉ {0,1} が従う。S1–S6 ゲートで境界部品を自己完結に再検証
- type: related
  target: K8066
  note: W ≥ 2 領域 = {w=3, q≥28} の回帰 (G7 ゲート) と W 閉形式 = num₂ エンジン照合 (G6 ゲート)。U4 陽函数の第3ケース (w=3, q≥28 → B(4,1)) の根拠
- type: related
  target: K8062
  note: floor 規約 (violation ⟺ num ≥ 2) と同じ B = floor(S/2) 規約の下での値域の隙間の解析。q\*_1 = 10 (j=1 閾値) での「抜け」がなく閾値が唯一の遷移点
artifacts:
- path: research/experiments/caps-xedge-20261229/README.md
  role: proof
  note: 定理 (X∉{0,1} と U4 完全閉包の陽函数)・証明 ((i) K8058恒等式 (ii) floor代数 (iii) K8068ジャンプのアセンブリ)・値域の隙間 [−6,1] が本質という構造の指摘
- path: research/experiments/caps-xedge-20261229/scripts/verify_xedge.py
  role: verifier
  note: 14ゲート fail-closed (G1 K8058恒等式・G2 floor代数・G3/G4 エンジンスキャン・G5 per-wジャンプ・S1–S6 K8068境界部品再検証・G6/G7 K8066交叉・G8 U4 closed map vs 直接ケース評価)
- path: research/experiments/caps-xedge-20261229/output/xedge_verification.json
  role: data
  note: 全ゲート詳細
- path: research/experiments/caps-xedge-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸。全 w≥3・q≥5 (t≥4) の X の値域と U4 ケースマップの全称定理。U4 の意味での最良手の実現可能性、q=4 (K8058 系U5)、w≤2、非ラダー d=2 (K8060/K8061)、d≥3、11×11 実盤は主張しない。"
evidence: "K8068 証明部品のアセンブリ + 機械検証 14ゲート ALL PASS: G1 floor(X/2)=B(3,1)−Φ(3) (w=3..12×t=4..60)、G2 X∈{0,1}⟺num₁∈{0,1} (合成floor代数+グリッド)、G3 X∉{0,1} (w=3..15×t=4..100)、G4 num₁∉[−6,1] (同上)、G5 per-wジャンプ (t<T₁ で ≤−7、[T₁,T₁+60] で ≥2)、S1–S6 H₁=t³−Tt²+(4w+3)t−6・den₁=t(w−2)((w−1)t−2)>0・H₁(T−1) の u=w−5 展開全負・H₁(T) 全正・w=3,4 直接値・A·H₁≥8·den₁ 厳密整数、G6 W閉形式=num₂、G7 W≥2⟺(w=3,t≥27)、G8 U4 closed map==直接ケース評価+述語整合性 (B(4,1)>Φ(3)⟺W≥2、B(3,1)>Φ(3)⟺X≥2)。"
---

w ≥ 3、q ≥ 5 (t = q−1 ≥ 4) に対する全称定理。K8058 の宣言済み未解決課題
(X ∈ {0,1} エッジの空性) を解決し、K8058 定理U4 のケースマップを
タイなしで完全閉包する。

**定理 (X-edge 空性)**: K8058 の量
X = (t−3)C(N−3,t−3) − 2C(N−3,t−1) − 2C(N−3,t−2) − 6 (N = t(w−1)) は
すべての w ≥ 3、q ≥ 5 で値 0 も 1 も取らない。

**証明**: (i) X ∈ {0,1} ⟺ floor(X/2) = 0 ⟺ B(3,1) = Φ(3)
(K8058 恒等式 floor(X/2) = B(3,1) − Φ(3))。(ii) B(3,1) = Φ(3) ⟺
floor(S/2) = Φ(3) ⟺ S ∈ {2Φ(3), 2Φ(3)+1} ⟺ num₁ = S − 2Φ(3) ∈ {0,1}
(純粋な floor 代数)。(iii) K8068 の証明はジャンプを与える: t < T₁(w) では
H₁ < 0 より num₁+6 = A·H₁/den₁ < 0 (整数) → num₁ ≤ −7、t ≥ T₁(w) では
A·H₁ ≥ 8·den₁ → num₁ ≥ 2。よって num₁ ∉ [−6,1] → X ∉ {0,1}。
符号判定 (num₁ < 2) より強い**値域の隙間 [−6,1]** が本質。

**系 (U4 完全閉包)**: K8058 のケース分岐・K8066 の W ≥ 2 領域
(w=3, q ≥ 28 のみ)・K8068 の X ≥ 2 領域 (t ≥ T₁(w)) と組み合わせて、
**U4 は全 w≥3・q≥5 で (w,q) の陽函数**:
t < T₁(w) → B(3,1)、t ≥ T₁(w) かつ (w,q) ≠ (3, q≥28) → Φ(3)、
w=3, q ≥ 28 → B(4,1)。タイケースは存在しない。

主張しないこと: U4 の意味での最良手の実現可能性、q = 4、w ≤ 2、
非ラダー d=2、d ≥ 3、11×11 実盤への直接の主張。

[証明・検証](../../experiments/caps-xedge-20261229/README.md)
