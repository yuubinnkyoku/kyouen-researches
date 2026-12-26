---
id: K3407
title: "K63-M6ORBIT（全称）: I6R1 type M クラス幾何の軌道レベル定理 (M = 5⁶q)。(M1) 各 type M クラス C_kx (kx ∈ {1,5}) はちょうど k = 4 点・通過軌道 {O_0, O_2, O_4, O_6} に各1点・両 kx クラス常に非空（K3404 B4 の I6R1 type M k=4 予測の構成的証明）。持ち上げペア (O_2, O_4) = 5×K=4 type M (O_1, O_3)（点ごと・kx スワップ・K3406 L0 転移で K3348 の対幾何が 5 倍で完全転移）・端点軌道 O_0 (π5c⁶ = −117−44i)・O_6 (π5⁶ = −117+44i) は強制単元で通過（有限 mod-6 検証・奇数軌道 {1,3,5} は全 type M rep で不成立）。(M2) ε 4 つ組 (kx=1・kx=5 は全反転): (3,2)→(0,1,1,e6) e6=1⟺117b>44a・(2,3)→(0,0,e4,1) e4=1⟺3a>4b・(3,4)→(1,0,0,e6) e6=1⟺44a>117b・(4,3)→(1,1,e4,0) e4=1⟺4b>3a。各 rep ちょうど1自由軌道 (O_6 or O_4)・閾値は π5^m 係数比 (m = |K−2j|): 44/117 (m=6) と 3/4 (m=2)。**K3403 ETHRESH E7 の K=6 予測 {3/4, 7/24, 44/117} の3つすべてを確認**（7/24 は K3406 type R・44/117 と 3/4 は本結果）。境界等号は不可能: 3a=4b → q=25t²・44a=117b/117b=44a → q=5⁶t²。(M3) G 公式 G(O_i,O_j) = 5^{min(xi,xj)+min(6−xi,6−xj)}·q^[同一ε] (xi = j (ε=1) or 6−j (ε=0))・Gt も同様。新値: 5⁶=15625 出現・**G(O_0,O_6) = q**（(3,2) e6=0・(3,4) e6=1）・**Gt = 1**（(3,2) e6=0・(3,4) e6=1・4点全体が互いに素・M = 5^K q ファミリーで初めての Gt=1・K=4 の最小 Gt は 25）・Gt = q は非出現（ε 4つ組は常に混合）。(M4) 全 6 ペア re-gap は (a,b) の一次形式で 18 で整除（type M 残差で内部形式 ≡ 3 mod 6・K=4 type R と同じ 18 整除）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- gaussian-integers
- orbit-structure
aliases:
- K63-M6ORBIT (proved, universal): for type-M I6R1 (M = 15625q, q = 1 mod 12 prime, q >= 13; type M iff pi_q mod 6 in {(3,2),(2,3),(3,4),(4,3)}, K3347): (M1) every type M class C_kx (kx in {1,5}) has exactly k = 4 points, one per passing orbit O_0, O_2, O_4, O_6; both kx classes always nonempty (constructive proof of GAMMATYPE B4's I6R1 type M k=4 prediction). Lifted pair (O_2, O_4) = 5x K=4 type M (O_1, O_3) pointwise with kx swapped (K3406 L0 transfer; K3348's pair geometry transfers x5); endpoint orbits O_0 (base pi5c^6 = -117-44i), O_6 (pi5^6 = -117+44i) pass with forced units per rep (finite mod-6 check; odd orbits {1,3,5} fail for all type M reps). (M2) eps quadruples for kx=1 (kx=5 flips all): (3,2)->(0,1,1,e6) e6=1 iff 117b>44a; (2,3)->(0,0,e4,1) e4=1 iff 3a>4b; (3,4)->(1,0,0,e6) e6=1 iff 44a>117b; (4,3)->(1,1,e4,0) e4=1 iff 4b>3a. Exactly one free orbit per rep; thresholds are pi5^m coefficient ratios (m = |K-2j|): 44/117 (m=6) and 3/4 (m=2). Together with K3406's 7/24 this confirms ALL THREE ETHRESH E7 K=6 predictions {3/4, 7/24, 44/117}. Border equalities impossible: 3a=4b -> q=25t^2; 44a=117b or 117b=44a -> q=5^6 t^2. (M3) G(O_i,O_j) = 5^(min(xi,xj)+min(6-xi,6-xj)) * q^[same eps], xi = orbit exponent (j if eps=1 else 6-j); Gt analogous. NEW: 5^6=15625 appears; G(O_0,O_6) = q for (3,2) e6=0 and (3,4) e6=1; Gt = 1 for (3,2) e6=0 and (3,4) e6=1 (four points JOINTLY COPRIME, first Gt=1 in the M = 5^K q family; K=4 minimum was 25); Gt = q never occurs (eps quadruples always mixed). (M4) all 6 pairwise re-gaps are linear forms in (a,b) divisible by 18 (inner forms = 3 mod 6 on type M residues, same 18-divisibility as K=4 type R)
relations:
- type: depends_on
  target: K3347
  note: K=6 軌道構造 (O_j = unit·π5^j π5c^(6−j)·π_q^ε) と q ≡ 1 mod 12 による type R/M の rep 分類が入力
- type: depends_on
  target: K3406
  note: 持ち上げ補題 L0 とフィルタ転移 (5 可逆 mod 6) が (O_2,O_4) = 5×(O_1,O_3) の根拠
- type: related
  target: K3348
  note: K=4 type M の 2 点対幾何が 5 倍で (O_2,O_4) に完全転移 (kx スワップ込み)
- type: related
  target: K3403
  note: ETHRESH E7 の K=6 予測 {3/4, 7/24, 44/117} のうち 44/117 と 3/4 を本結果が確認 (7/24 は K3406)
- type: related
  target: K3404
  note: GAMMATYPE B4 の I6R1 type M k=4 予測の構成的証明。K=6 I6R1 は type R (K3406) と type M (本結果) で完結
- type: related
  target: K3346
  note: Gt = 1 (4 点全体が互いに素) は fam1 の s²+9=25q と並ぶ「クラス全体の既約性」現象
artifacts:
- path: research/experiments/m6orbit-0645z-20261226/README.md
  role: experiment-report
  note: 定理 M1-M4・ε 表・検証設計・K=8 次課題
- path: research/experiments/m6orbit-0645z-20261226/scripts/m6orbit.py
  role: verification
  note: 検証器 (subcase / sweep 2 モード・決定的・stdlib のみ)
- path: research/experiments/m6orbit-0645z-20261226/outputs/m6orbit-subcase.json
  role: data
  note: 有限証明核 5 checks ALL PASS (強制単元・ε 記号形式+鏡像否定+自由軌道 1 つ+π5^m 比・境界 t² 恒等式・L0 持ち上げ j∈{2,4}・grounding 8 キー)
- path: research/experiments/m6orbit-0645z-20261226/outputs/m6orbit-sweep-1000000.json
  role: data
  note: q < 1e6 全 9,804 type M q・19,608 クラス違反 0 (Gt=1 が 2,245 q)
- path: research/experiments/m6orbit-0645z-20261226/outputs/m6orbit-sweep-oos-1600000.json
  role: data
  note: oos [1e6, 1.6e6) 全 5,296 q・10,592 クラス違反 0 (Gt=1 が 1,215 q)
- path: research/experiments/m6orbit-0645z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
---
# K63-M6ORBIT

## 主張

M = 5⁶q (type M・q ≡ 1 mod 12 素数・π_q = a+bi 正規) の I6R1 クラスについて:

- **M1** 各クラス k = 4 点・通過軌道 {0,2,4,6}・両 kx 非空。
  持ち上げペア (O_2,O_4) = 5×K=4 (O_1,O_3)・端点 {0,6} は強制単元。
- **M2** ε 4 つ組 (上表)・各 rep ちょうど1自由軌道・
  閾値 44/117 (m=6) と 3/4 (m=2)。ETHRESH E7 の K=6 予測が
  {3/4, 7/24, 44/117} 全部で確認。
- **M3** G 公式 (min 指数)・新値 15625・G(O_0,O_6)=q・**Gt=1**。
- **M4** re-gap は全て 18 の倍数。

## 検証

subcase 5 checks ALL PASS（強制単元 4 rep × 軌道 × 2 kx・
ε 記号形式と鏡像否定・境界 t² 恒等式・L0 恒等式 j∈{2,4}・
grounding 8 (rep, ε分岐) キー）。sweep q < 1e6: 9,804 q・
19,608 クラス違反 0。oos [1e6, 1.6e6): 5,296 q・10,592 クラス
違反 0。合計 15,100 q・30,200 クラス。

## 証明骨格

O1 (強制単元) は rep × 軌道 × kx の有限 mod-6 計算で各 1 通り
（奇数軌道は 0 通り）。ε は各軌道で im の一次形式 (a,b) の符号で
確定し、自由軌道の閾値は π5^m の係数比そのもの。G 公式は
gcd の斉次性 (5^min + π_q の素性) から。持ち上げは K3406 L0。
よって全称 (sweep は確認であって証明ではない)。

## 次課題

- K = 8 type R (I8R1): 持ち上げ {2,4,6} = 5×K=6 {1,3,5} は
  K3406 で決定済み・新端点 {0,8} (π5⁸ = −527−336i 型・閾値比
  527/336・m=8) の 2 軌道が新規幾何。
- type M の 4 点対幾何の詳細 (re/im gap の全記号形式・G 表の
  完全列挙) は本 kit の拡張として可能。
- K = 6 I6R1 は type R + type M で軌道レベル完結したので、
  11×11 への構造補題接続 (Dx/gap の一般則) が次の価値。
