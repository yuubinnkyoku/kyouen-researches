---
id: K3410
title: "K63-K8ORBIT（全称）: K = 8 族 (M = 5⁸q = 390625q) の軌道レベル定理・両 γ タイプ完結。**LEMMA G（一般・M = 5^K q ファミリー全体）**: クラス点 w = u·π5^s π5c^(K−s) π_q^ε・w' = u'·π5^s' π5c^(K−s') π_q^ε' に対し gcd(w,w') = π5^min(s,s') π5c^min(K−s,K−s') π_q^[ε=ε']（単元違い・π5/π5c/π_q は非同伴のガウス素数・UFD）よって **G(w,w') = 5^{min(s,s')+min(K−s,K−s')}·q^[ε=ε']** — K3348 (K=4)・K3406・K3407 の G 表の共通エンジン。(R1) type R K=8: 各クラス k = 5 点・通過軌道 {O_0,O_2,O_4,O_6,O_8}・両 kx 非空（K3404 B4 の I8R1 type R k=5 予測の構成的証明）。持ち上げ {2,4,6} = 5×K=6 {1,3,5}（点ごと・K3406 L0）・端点 O_0 (π5c⁸ = −527+336i)・O_8 (π5⁸ = −527−336i) は強制単元で通過（奇数軌道 {1,3,5,7} 不成立）。(R2) ε 5 つ組 (kx=1・kx=5 は全反転・共役補題で aq=0 候補の im 形式 ≡ −f1): (1,0)→(e0,1,1,0,0) e0⟺336a>527b・(5,0)→(e0,0,0,1,1) e0⟺527b>336a・(0,1)→(1,e2,0,0,1) e2⟺24b>7a・(0,5)→(0,e2,1,1,0) e2⟺7a>24b。各 rep ちょうど1自由軌道。**新閾値 336/527 (m=8・π5⁸ 係数比)** が新端点 O_0 (b≡0 rep) に・a≡0 rep は持ち上げ 7/24 (m=4) を O_2 に維持。**正規順序補題: a≥b ⟹ 527a−336b ≥ 191a > 0 で O_8 は固定**（(0,1) は ε=1・(0,5) は ε=0）— m=8 閾値の a 方向は正規表現の順序で決まり自由でない。境界 336a=527b → q=5⁸t²・7a=24b → 625t²。(R3) G 表 (LEMMA G): 新値 5⁸=390625（G(O_0,O_8)・(1,0) e0=1/(5,0) e0=0）・G(O_0,O_8)=q（他分岐）・25q（G(O_2,O_8)・(0,1)/(0,5) e2=1）・**Gt = 1（5 点全体が互いに素・(0,1)/(0,5) 常に・(1,0) e0=0/(5,0) e0=1・type R で初めての Gt=1・K=6 type R の最小は 625）**・相補分岐は Gt=625。(R4) re-gap 整除（全 rep/分岐・鏡像 (0,j)↔(8−j,8)）: 18|gap(0,2),gap(6,8)・288|gap(0,4),gap(4,8)・702|gap(0,6),gap(2,8)・450|gap(2,4),gap(4,6)・4032|gap(0,8)・7200|gap(2,6)。(M1) type M K=8: k = 4 点・通過軌道 {O_1,O_3,O_5,O_7} = 5×K=6 {0,2,4,6}（点ごと・**純持ち上げ**: 端点 {0,8} は全 type M rep で不成立・B4 の I8R1 type M k=4 予測の構成的証明）。ε 4 つ組 = K3407 の kx=5 表の反転: (3,2)→(1,0,0,e) e⟺44a>117b・(2,3)→(1,1,e,0) e⟺4b>3a・(3,4)→(0,1,1,e) e⟺117b>44a・(4,3)→(0,0,e,1) e⟺3a>4b。閾値不変 (44/117 m=6・3/4 m=2)・G 表 = 25×K3407・Gt ∈ {25,625}（K=6 の Gt=1 → 25・sweep の m_gt25=2,245 q は K3407 の gt1=2,245 q と正確一致）・gap = 5×K3407 (90/1440/2250/3510)。**非対称性: K=6→K=8 の持ち上げは type R に端点 2 軌道を追加 (k 3→5・偶数軌道) し type M には追加なし (k 4→4・奇数軌道) — 2 つの γ タイプは持ち上げで軌道の偶奇を交互に入れ替える**"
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
- K63-K8ORBIT (proved, universal): K = 8 family (M = 5^8 q = 390625q, q = 1 mod 12 prime, q >= 13) orbit-level theorem, both gamma types complete. LEMMA G (general for the whole M = 5^K q family): for class points w = u*pi5^s pi5c^(K-s) pi_q^e, w' = u'*pi5^s' pi5c^(K-s') pi_q^e', gcd(w,w') = pi5^min(s,s') pi5c^min(K-s,K-s') pi_q^[e=e'] up to a unit (pi5/pi5c/pi_q pairwise non-associate Gaussian primes, UFD), so G(w,w') = 5^(min(s,s')+min(K-s,K-s')) * q^[e=e'] - the common engine behind the G tables of K3348 (K=4), K3406, K3407. (R1) type R K=8: k = 5, orbits {0,2,4,6,8}, both kx nonempty (constructive proof of GAMMATYPE B4's I8R1 type R k=5); lifted {2,4,6} = 5x K=6 {1,3,5} pointwise (K3406 L0); endpoints O_0 (pi5c^8 = -527+336i), O_8 (pi5^8 = -527-336i) pass with forced units (odd orbits fail). (R2) eps 5-tuples kx=1 (kx=5 flips; conjugation lemma: aq=0 candidate im form = -f1): (1,0)->(e0,1,1,0,0) e0 iff 336a>527b; (5,0)->(e0,0,0,1,1); (0,1)->(1,e2,0,0,1) e2 iff 24b>7a; (0,5)->(0,e2,1,1,0). One free orbit per rep; NEW threshold 336/527 (m=8) at new endpoint O_0 for b=0 reps; a=0 reps keep lifted 7/24 (m=4) at O_2; CANONICAL-ORDERING LEMMA: a>=b => 527a-336b >= 191a > 0 so O_8 is FIXED (eps=1 for (0,1), 0 for (0,5)); borders 336a=527b -> q=5^8 t^2, 7a=24b -> 625t^2. (R3) G tables by LEMMA G: NEW 5^8=390625, G(O_0,O_8)=q, 25q, and Gt=1 for (0,1)/(0,5) always and (1,0) e0=0 / (5,0) e0=1 (FIVE jointly coprime points, first Gt=1 for type R; K=6 type R min was 625); Gt=625 otherwise. (R4) re-gap divisibility: 18|gap(0,2),gap(6,8); 288|gap(0,4),gap(4,8); 702|gap(0,6),gap(2,8); 450|gap(2,4),gap(4,6); 4032|gap(0,8); 7200|gap(2,6). (M1) type M K=8: k = 4, orbits {1,3,5,7} = 5x K=6 {0,2,4,6} pointwise (PURE LIFT: endpoints {0,8} fail for all type M reps; constructive proof of B4's I8R1 type M k=4); eps quadruples = K3407's kx=5 tables flipped: (3,2)->(1,0,0,e) e iff 44a>117b; (2,3)->(1,1,e,0) e iff 4b>3a; (3,4)->(0,1,1,e) e iff 117b>44a; (4,3)->(0,0,e,1) e iff 3a>4b; thresholds unchanged (44/117 m=6, 3/4 m=2); G = 25x K3407, Gt in {25,625} (K=6's Gt=1 -> 25; sweep m_gt25=2245 q exactly matches K3407's gt1=2245 q); gaps = 5x K3407 (90/1440/2250/3510). ASYMMETRY: K=6 -> K=8 adds 2 endpoint orbits to type R (k 3->5, even orbits) and none to type M (k 4->4, odd orbits) - the two gamma types alternate orbit parity under lifting
relations:
- type: depends_on
  target: K3347
  note: K=8 軌道構造と type R/M の rep 分類が入力
- type: depends_on
  target: K3406
  note: 持ち上げ補題 L0 と type R K=6 の軌道決定 {1,3,5}・7/24 閾値が {2,4,6} に転移
- type: depends_on
  target: K3407
  note: type M K=6 の軌道決定 {0,2,4,6}・ε 表・Gt=1 が K=8 type M の純持ち上げの入力
- type: related
  target: K3403
  note: ETHRESH E7 の閾値系列 (π5^m 係数比) に m=8 の 336/527 を追加。正規順序補題は閾値 < 1 の場合の新現象
- type: related
  target: K3404
  note: GAMMATYPE B4 の I8R1 両タイプ予測 (type R k=5・type M k=4) の構成的証明。K=4/6/8 で I2nR1 は両タイプ完結
- type: related
  target: K3348
  note: LEMMA G は K3348 の K=4 G 表の一般化 (UFD による全称化)
- type: related
  target: K3346
  note: Gt=1 (5点全体が互いに素) は fam1 の s²+9=25q と並ぶ「クラス全体の既約性」現象の type R 初出
artifacts:
- path: research/experiments/k8orbit-0645z-20261226/README.md
  role: experiment-report
  note: LEMMA G・定理 R1-R4/M1・ε 表・検証設計・K=10 次課題
- path: research/experiments/k8orbit-0645z-20261226/scripts/k8orbit.py
  role: verification
  note: 検証器 (subcase / sweep 2 モード・決定的・stdlib のみ)
- path: research/experiments/k8orbit-0645z-20261226/outputs/k8orbit-subcase.json
  role: data
  note: 有限証明核 8 checks ALL PASS (強制単元・共役補題・ε 形式・正規順序補題・境界・L0・記号 gap 整除 6-格子・grounding 16 キー)
- path: research/experiments/k8orbit-0645z-20261226/outputs/k8orbit-sweep-1000000.json
  role: data
  note: q < 1e6 両タイプ全 19,564 q・39,128 クラス違反 0 (type R Gt=1 が 6,225 q・type M Gt=25 が 2,245 q)
- path: research/experiments/k8orbit-0645z-20261226/outputs/k8orbit-sweep-oos-1600000.json
  role: data
  note: oos [1e6, 1.6e6) 全 10,641 q・21,282 クラス違反 0 (r_gt1=3,429・m_gt25=1,215)
- path: research/experiments/k8orbit-0645z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
---
# K63-K8ORBIT

## 主張

K = 8 族 (M = 5⁸q・q ≡ 1 mod 12 素数) の I8R1 クラスについて:

- **LEMMA G** (一般): G(w,w') = 5^{min(s,s')+min(K−s,K−s')}·q^[ε=ε']
  — M = 5^K q ファミリー全体の G 表の共通エンジン (UFD)。
- **R1** type R: k=5・軌道 {0,2,4,6,8}・端点は強制単元。
- **R2** ε 5 つ組・各 rep 1 自由軌道・新閾値 336/527 (m=8)・
  正規順序補題 (a≥b で O_8 固定)。
- **R3** G 表・新値 390625・q・25q・**Gt=1 (type R 初出)**。
- **R4** gap 整除 18/288/702/450/4032/7200 (鏡像対称)。
- **M1** type M: k=4・{1,3,5,7} の純持ち上げ (端点不成立)・
  ε 表は K3407 の反転・G は 25 倍・Gt ∈ {25,625}。
- **非対称性**: 持ち上げで type R は偶数軌道に +2、type M は
  奇数軌道で +0 — 偶奇交互。

## 検証

subcase 8 checks ALL PASS (grounding 16/16 キー)。
sweep q < 1e6: 19,564 q・39,128 クラス違反 0。
oos [1e6, 1.6e6): 10,641 q・21,282 クラス違反 0。
合計 30,205 q・60,410 クラス。

## 証明骨格

O1 (強制単元) は有限 mod-6 計算。共役補題 (aq=0 候補の im 形式
≡ −f1) により ε は aq=1 強制単元の im 一次形式の符号で確定。
自由軌道の閾値は π5^m 係数比そのもの (m = 8: 336/527)。
正規順序補題は 527−336 = 191 > 0 から。G は LEMMA G (UFD)。
持ち上げは K3406 L0。type M の端点不成立は有限 mod-6 検証。
よって全称 (sweep は確認であって証明ではない)。

## 次課題

- K = 10: type R は端点 {0,10} (π5^10 = −237−3116i 型・閾値比
  m=10)、type M は持ち上げ {2,4,6,8}+端点判定。パリティ予想:
  type R 偶数 / type M 奇数交互の一般則 (K3404 B4 の k 予測と
  突き合わせ)。
- Gt=1 の出現条件の一般則 (min xi = min(K−xi) = 0 と ε 混合)。
- 11×11 への接続: gap 整除 (4032|gap(0,8) 等) は盤面制約の
  枝刈りに使えるか。
