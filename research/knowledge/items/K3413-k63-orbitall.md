---
id: K3413
title: "K63-ORBITALL（全称）: M = 5^K q ファミリー全 K・両 γ タイプの軌道レベル大定理。**(G0) 通過判定**: 軌道 O_j が rep r で通過（両 kx クラスにちょうど1点ずつ寄与）⟺ π5^(K−2j)·r_eff ∈ U6 (mod 6) がある ε で成立（r_eff = r (ε=1) または conj(r) (ε=0)）。証明: B_j = π5^j π5c^(K−j) = 5^min(j,K−j)·π5^(2j−K)（Z[i] で正確・負冪は共役）・5²≡1 (mod 6) で 5 は対合・5·U6 = U6・u·B_j·r_eff ≡ (kx,0) となる単元 u が存在 ⟺ B_j·r_eff ∈ U6（U6 = Z[i]/6 の単元群）・5·(1,0)=(5,0) で両 kx 同時通過。タイプ内で rep 非依存（有限表）。**(G1) type R**: 通過 ⟺ K−2j ≡ 0 or 4 (mod 8)（π5 は mod 6 で位数 8・π5^4=(5,0)・π5^8=(1,0)・π5^m ∈ U6 ⟺ m≡0,4）。**(G2) type M**: 全 4 rep で通過 ⟺ K−2j ≡ 2 or 6 (mod 8)。**(G3) 分割と k 値（偶数 K）**: R と M の通過集合は全 K+1 軌道を分割（各軌道はちょうど1タイプで通過）・k_R + k_M = K + 1・k_R = K/2 + [4|K]・k_M = K/2 + [K≡2 mod 4]・**端点優位は交互**（K≡0 mod 4 → type R が端点・K≡2 mod 4 → type M）・両 kx 常時非空・通過軌道ごとちょうど1点（強制単元+共役補題・K3410）。**(G4) 実例化**: K=4 R{0,2,4}k=3/M{1,3}k=2・K=6 R{1,3,5}k=3/M{0,2,4,6}k=4・K=8 R{0,2,4,6,8}k=5/M{1,3,5,7}k=4（既証明）・**K=10 (新): R{1,3,5,7,9}k=5 純持ち上げ（端点なし）・M{0,2,4,6,8,10}k=6 端点あり**・**K=12 (新): R{0,..,12}k=7/M{1,3,..,11}k=6**。K=10 の方向は K3410 次課題の素朴予想（type R が端点獲得）の逆で、交互則 (G3) が正確。**(G5) 奇数 K 真空性 (新)**: 奇数 K では m = K−2j は常に奇数で、奇数 m は両タイプとも一切通過しない（G1/G2 の要件 m≡0,4 / 2,6 はすべて偶数）。よって**奇数 K かつ全 q ≡ 1 mod 12 素数で両 γ タイプとも C_1 = C_5 = ∅ (k=0)**。奇数 K の M = 5^K q ファミリーはクラス点構造に何も寄与しない（奇数 K 構造は I-family レーン・K3349）"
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
- K63-ORBITALL (proved, universal): grand orbit theorem for the whole M = 5^K q family (q = 1 mod 12 prime, q >= 13), all K, both gamma types. (G0) pass criterion: orbit O_j passes for rep r iff pi5^(K-2j)*r_eff in U6 (mod 6) for some eps (r_eff = r or conj(r)); proof via B_j = pi5^j pi5c^(K-j) = 5^min(j,K-j) pi5^(2j-K) exact in Z[i], 5 involution mod 6, 5*U6 = U6, U6 = unit group of Z[i]/6; rep-independent within each type (finite table). (G1) type R passes iff K-2j = 0 or 4 mod 8 (pi5 order 8 mod 6). (G2) type M passes iff K-2j = 2 or 6 mod 8. (G3) R and M passing sets partition all K+1 orbits; k_R + k_M = K+1, k_R = K/2 + [4|K], k_M = K/2 + [K=2 mod 4]; endpoint advantage ALTERNATES (K=0 mod 4 -> type R, K=2 mod 4 -> type M); both kx always nonempty, exactly one point per passing orbit per class (forced unit + conjugation lemma). (G4) instantiations: K=4/6/8 as proved in K3348/K3406/K3407/K3410; NEW K=10: R {1,3,5,7,9} k=5 pure lift (no endpoints), M {0,2,4,6,8,10} k=6 with endpoints - OPPOSITE of K3410's naive next-task guess; NEW K=12: R {0,..,12} k=7, M {1,3,..,11} k=6. (G5) ODD-K VACUITY (new): for odd K, m = K-2j is always odd and no odd m passes for either type, so C_1 = C_5 = EMPTY for all q, both types; the odd-K M = 5^K q family contributes nothing to class-point structure (odd-K lane: K3349 I-family)
relations:
- type: depends_on
  target: K3347
  note: 軌道構造 O_j = unit·π5^j π5c^(K−j) π_q^ε と type R/M の rep 分類が入力
- type: depends_on
  target: K3410
  note: 強制単元と共役補題 (1点/軌道・両 kx 同時) の K=8 での確立形式を全 K に一般化
- type: related
  target: K3404
  note: GAMMATYPE B4 の I2nR1 k 予測を全 K で決定 (k_R = K/2+[4|K]・k_M = K/2+[K≡2 mod 4]・端点優位の交互則)
- type: related
  target: K3348
  note: K=4 の軌道決定 R{0,2,4}/M{1,3} は G3 の最初の実例化
- type: related
  target: K3406
  note: K=6 type R {1,3,5} と持ち上げ補題 L0 は G3/G4 の実例
- type: related
  target: K3407
  note: K=6 type M {0,2,4,6} は G3 の実例 (K≡2 mod 4 で type M が端点)
- type: related
  target: K3403
  note: ETHRESH E7 の閾値系列 (π5^m 係数比) は自由軌道の ε に現れる m = K−2j の値を G3 が決定
- type: related
  target: K3349
  note: 奇数 K の I-family との接続: G5 は 5^K q ファミリーの奇数 K が空虚であることを示し、奇数 K 構造の担い手が I-family 側であることを確定
artifacts:
- path: research/experiments/korbitall-0645z-20261226/README.md
  role: experiment-report
  note: 大定理 G0-G5・証明骨格・検証設計・K=10 次課題 (type M 端点 O_0/O_10・閾値比 3116/237)
- path: research/experiments/korbitall-0645z-20261226/scripts/korbitall.py
  role: verification
  note: 検証器 (subcase / sweep 2 モード・決定的・stdlib のみ)
- path: research/experiments/korbitall-0645z-20261226/outputs/korbitall-subcase.json
  role: data
  note: 有限証明核 8 checks ALL PASS (π5 位数 8 表・B_j 恒等式 K=2..16・判定表 8rep×m mod 8 両 ε・分割 K=2..16・強制単元 K∈{4,6,8,10}・grounding K∈{4,6,8,10,12}・奇数 K 真空性 K∈{3,5,7})
- path: research/experiments/korbitall-0645z-20261226/outputs/korbitall-sweep-1000000.json
  role: data
  note: K∈{4,6,8,10}・q<1e6 各 19,564 q・39,128 クラス違反 0 (R 9,760 / M 9,804)
- path: research/experiments/korbitall-0645z-20261226/outputs/korbitall-sweep-oos-2000000.json
  role: data
  note: oos [1e6, 2e6) 各 17,616 q・35,232 クラス違反 0
- path: research/experiments/korbitall-0645z-20261226/outputs/korbitall-sweep-K12-100000.json
  role: data
  note: K=12・q<1e5 2,374 q・4,748 クラス違反 0 (K=12 新予測の独立確認)
---
# K63-ORBITALL

## 主張

M = 5^K q ファミリー (q ≡ 1 mod 12 素数)・全 K・両 γ タイプ:

- **G0 通過判定**: O_j が通過 ⟺ π5^(K−2j)·r_eff ∈ U6 (mod 6)
  がある ε で成立。タイプ内 rep 非依存。
- **G1 type R**: K−2j ≡ 0, 4 (mod 8)。
- **G2 type M**: K−2j ≡ 2, 6 (mod 8)。
- **G3 分割**: R/M 通過集合は全 K+1 軌道を分割。
  k_R = K/2 + [4|K]・k_M = K/2 + [K≡2 mod 4]・
  k_R + k_M = K + 1・**端点優位は交互**。
- **G4 実例化**: K=4/6/8 は既証明と一致。K=10 は R が純持ち上げ
  k=5・M が端点付き k=6 (K3410 の素朴予想の逆)。K=12 は
  R k=7・M k=6。
- **G5 奇数 K 真空性**: 奇数 K では両タイプとも C_1 = C_5 = ∅。

## 検証

subcase 8 checks ALL PASS (π5 位数表・B_j 恒等式・判定表・
分割・強制単元・grounding K∈{4,6,8,10,12}・奇数 K 真空性
K∈{3,5,7})。sweep K∈{4,6,8,10} q<1e6: 各 19,564 q・
39,128 クラス違反 0。oos [1e6,2e6): 各 17,616 q・35,232
クラス違反 0。K=12 q<1e5: 2,374 q・4,748 クラス違反 0。

## 証明骨格

B_j = π5^j π5c^(K−j) = 5^min(j,K−j)·π5^(2j−K) (Z[i] で正確)。
mod 6 では 5 は対合 (5²≡1) なので 5^min は偶奇のみ。
U6 = Z[i]/6 の単元群で 5·U6 = U6・π5 は mod 6 で位数 8
(π5^4=(5,0)・π5^8=(1,0))。よって u·B_j·r_eff ≡ (kx,0) が
成立する ⟺ B_j·r_eff ∈ U6 で、これは π5^(K−2j)·r_eff の
有限表 (8 rep × m mod 8 × 両 ε) で完全に決まる。m = K−2j
の偶奇・法 8 剰余から G1/G2、m≡0,4 と m≡2,6 の偶数 m
が全偶数 m を分割することから G3、奇数 m が全不成立な
ことから G5。1点/軌道は強制単元 (有限検証・mod-6 データは
K 周期)。よって全称 (sweep は確認であって証明ではない)。

## 次課題

- K=10 type M 端点 O_0/O_10 の ε (π5^10 = −237−3116i・閾値比
  3116/237 > 1 は正規順序補題の向きに注意) と type R 純持ち
  上げの ε 表 (K63-K10ORBIT)。
- Gt=1 出現条件の一般則 (min s = min(K−s) = 0 と ε 混合)。
- ETHRESH E7 の m=10 拡張 (3116/237)。
- 11×11 接続: 分割則は全 K の k を固定するので枝刈りの
  構造的事前情報として使える。
