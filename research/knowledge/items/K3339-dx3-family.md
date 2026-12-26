---
id: K3339
title: "K63-DX3-FAMILY（全称）: INERT-FREE M の q0=6 k=3 クラスが D_x=3 を取れば、A-gap 18 の close pair (w1,w2) は w1=gα・w2=gβ（g=ガウス gcd・α,β 互いに素・|α|²=|β|²=M/G）と書け、β=単位·conj(α)。単位 ±i は 2進死（Re d = (a∓b)(x±y) が奇奇で ±18 に届かない）、|Re(α)|=1 は 9|G ⟹ 3|M 矛盾死、s=3（|Re(α)|=9）は点合同 S≡0 (mod 6) ⟹ 3|b ⟹ 3|m=81+b² 矛盾死（Family R も同様）。ゆえに s=1 のみ: g=±3+ti・α=±3+bi（Family I）または g=x±3i・α=a±3i（Family R）、t,b,x,a は偶数で、M=(t²+9)(b²+9)・3∤tb"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- kernel-shape
aliases:
- K63-DX3-FAMILY (proved, universal): INERT-FREE M (odd, 3 !| M, all prime factors 1 mod 4), q0=6, w0x in {1,5}, k=3 class with D_x=3. (L0) every class point w=A+iS satisfies w = +-1 mod 3 (S=0 mod 6 gives Im=0 mod 3, A=kx in {1,5} mod 6 gives Re=+-1 mod 3). (L1) D_x=3 => the pair (p,q) with Dx=X-(x_p-x_q) is not the x-endpoint pair, so a consecutive x-gap is 3, i.e. a close pair of class points with raw A-gap exactly 18 exists. (L2) with g=gcd(w1,w2), alpha=w1/g, beta=w2/g coprime and |alpha|^2=|beta|^2=m=M/G, all primes split, so per-prime copies partition: beta = u*conj(alpha), u a unit. (D1, 2-adic) u=+-i gives delta=(a -+ b)(1 -+ i) and Re(d)=(a-+b)(x+-y) = odd*odd = odd != +-18. (D2, 9|G) u=-1 gives delta=2a, Re(d)=2ax=+-18 so ax=+-9; |d|^2=G*4a^2=36(9+t~^2) so G*a^2=9(9+t~^2); |a|=1 forces 9|G hence 3|M, contradiction. (D3, point congruence) |a|=9 gives |x|=1, g=eps1+t'i, alpha=9*eps9+bi, Im(w1)=eps1*b+9*eps9*t' = eps1*b mod 3, so 3|b by L0, but then 3|m=81+b^2, contradiction; Family R symmetric. (C) hence |a|=3 (Family I): |x|=3, a,x odd so b,y even, G=x^2+y^2=t^2+9, m=a^2+b^2=b^2+9, M=(t^2+9)(b^2+9), t,b even >=2, and Re(w1)=9*eps3*eps3'-tb = +-1 mod 3 gives 3 !| tb. Family R yields the same M-form with coordinates swapped. The close pair is w1=(3e3+ti)(3e3'+bi), w2=(3e3+ti)(-3e3'+bi) (Family I) with A-gap 18 and S-gap 6t automatic. Machine: 148 Dx=3 classes <= 1e8 (family scan, set-equal to a family-free census of all 7,618,315 INERT-FREE M with 54,265 k=3 classes) verify all structural identities 296/296 (both w0x); fam3-form candidates <= 1e8: 209 reach k=3, only M=12325 has Dx=3 and its close pair is s=1 (fam1 realization), 0 s=3 close pairs; independent Python path (direct A^2+S^2=M enumeration) 148/148. Close-pair G values over the 148 classes: {25:101, 205:1, 265:35, 493:9, 685:2}.
relations:
- type: depends_on
  target: K3330
  note: INERT-FREE 枠組み（D_x=h ⟹ A-gap=q0·h・M 奇・3∤M・素因数 ≡ 1 mod 4）と D_x の定義を継承
- type: depends_on
  target: K3328
  note: クラス点（生座標 (A,S)・回転としてのノルム M 要素）と (z, D_x, D_y) の定義・鏡映不変性を継承
- type: related
  target: K3335
  note: K3335 は R型の D_x=3 を M 形式レベルで全滅させた。本定理は型を問かず全 INERT-FREE に D_x=3 ⟹ M 形式を課す。合わせて D_x=3 クラスの M は fam1 形式に純化
- type: related
  target: K3340
  note: 25|M 観察の反例は本定理の fam1 形式の t=16・t=22 型。25|M は小 M での t=4 型の支配による副次現象
- type: related
  target: K3337
  note: fam1 形式 M のうちどの (t,b) が k=3 を与えるかは K63-I-EULER の計数理論で決まる（未完の接続・close pair の G 値 {25,205,265,493,685} の理論的特徴づけが次課題）
artifacts:
- path: research/experiments/dx3fam-0541z-20261226/README.md
  role: experiment-report
  note: 定理の証明全文（補題0〜結論・3つの死因）と4経線の検証体制の全文書
- path: research/experiments/dx3fam-0541z-20261226/scripts/dx3fam.js
  role: computation
  note: 構造化ファミリー探索（fam1/fam3 候補全列挙・ground truth 直接列挙・v₅ つき Dx=3 記録）
- path: research/experiments/dx3fam-0541z-20261226/scripts/dx3thm.js
  role: verification
  note: 定理検証器（全構造恒等式 296/296・fam3 候補の s 分類・単一 M check モード）
- path: research/experiments/dx3fam-0541z-20261226/scripts/dx3census.js
  role: verification
  note: 家族仮定なしの全 INERT-FREE センサス（非循環的検証・148件集合一致）
- path: research/experiments/dx3fam-0541z-20261226/scripts/dx3indep.py
  role: verification
  note: Python 独立経路（A²+S²=M 直接整数解走査・ガウスタプル機構不使用）
- path: research/experiments/dx3fam-0541z-20261226/outputs/dx3fam-scan-100000000.json
  role: data
  note: 148 Dx=3 クラスの全データ（M・fac・sh1/sh5・v5・構造タプル）
- path: research/experiments/dx3fam-0541z-20261226/outputs/dx3thm-verify-hits-100000000.json
  role: data
  note: 296/296 構造検証 PASS・famI/famR 内訳・close pair の G 分布
- path: research/experiments/dx3fam-0541z-20261226/outputs/dx3thm-fam3-100000000.json
  role: data
  note: fam3 候補 10,769 件・k=3 は 209・Dx=3 は M=12325 のみ（s=1）・s=3 close pair 0 件（死3 と整合）
- path: research/experiments/dx3fam-0541z-20261226/outputs/dx3census-100000000.json
  role: data
  note: 全 INERT-FREE M ≤ 10⁸（7,618,315 件）・k=3 54,265 件・Dx=3 148 件が家族走査と集合一致
- path: research/experiments/dx3fam-0541z-20261226/outputs/dx3indep-hits-100000000.json
  role: data
  note: Python 独立経路 148/148 PASS
---

# K63-DX3-FAMILY（K3339）

## 命題（全称・手証明）

M を INERT-FREE（奇・3∤M・素因数はすべて ≡ 1 mod 4）、q0=6・
w0x ∈ {1,5} とし、M のクラスが k=3 で D_x = 3 を取るとする。
このとき close pair（生 A-gap 18 のクラス点対 (w1,w2)）が存在し、

- g = gcd(w1,w2)、α = w1/g・β = w2/g は互いに素・|α|² = |β|² = M/G、
- β = u·conj(α)（u ∈ {±1}）と書け、
- **M = (t²+9)(b²+9)**（t,b は正の偶数・3∤tb）

を満たす。Family I（u=−1）では g = ±3+ti・α = ±3+bi、Family R（u=1）
では g = x±3i・α = a±3i（t,b,x,a 偶数）で、close pair は
w1 = (3ε₃+ti)(3ε'₃+bi)・w2 = (3ε₃+ti)(−3ε'₃+bi)（Family I）等の
閉形式を持ち、A-gap 18 と S-gap 6t が自動的に付随する。

## 証明（初等・本文は kit README に全文）

1. **補題0（点合同）**: クラス点 w = A+iS は S ≡ 0 (mod 6)・
   A ≡ kx ∈ {1,5} (mod 6) を満たすので **w ≡ ±1 (mod 3)**。
   goodness 不要の自明な合同。
2. **補題1**: D_x = X − (x_p − x_q) = 3 で (p,q) が x-端点対なら
   D_x = 0 なので端点対ではなく、隣接 x-gap の一方が 3。
   A-gap 18 の点対が存在。
3. **補題2**: α,β は互いに素で等ノルム。INERT-FREE で全素数が分裂
   するので、各 p のガウス素因数コピーは α か β の一方に全て寄り
   **β = u·conj(α)**。
4. **死1（2進）**: u = ±i は δ = (a∓b)(1∓i)・Re(d) = (a∓b)(x±y)。
   M 奇 ⟹ (a,b)・(x,y) とも偶奇混在 ⟹ 積は奇 ≠ ±18。
5. **死2（9|G）**: u = −1 は ax = ±9 かつ G·a² = 9(9+t̃²)。
   |a|=1 なら 9|G ⟹ 3|M 矛盾。
6. **死3（点合同）**: |a|=9 なら Im(w1) ≡ ε₁b (mod 3) で、補題0より
   3|b ⟹ 3|m = 81+b² ⟹ 3|M 矛盾。Family R 対称。
7. **結論**: |a|=3 のみ生存。a,x 奇 ⟹ b,y 偶。G = t²+9・m = b²+9。
   t=0・b=0 は 3|M で死。Re(w1) ≡ ±1 (mod 3) より 3∤tb。∎

## 機器検証（決定的・4経路）

- 構造検証 296/296（148 クラス × 両 w0x・全恒等式）。
- 家族非依存の全数センサス: 全 INERT-FREE M ≤ 10⁸（7,618,315 件）の
  Dx=3 クラスはちょうど148件で家族走査と集合一致（定理の取りこぼしなし）。
- fam3 形式候補 ≤ 10⁸: k=3 は 209 件・Dx=3 は M=12325 のみで
  close pair は s=1（死3 と整合）。
- Python 独立経路（A²+S²=M 直接走査）148/148 PASS。

## 限界・次課題

- 逆方向（fam1 形式 + k=3 + 第3点条件 ⟹ D_x=3）は不成立・未特徴づけ。
- z の (t,b) 閉形式は未解決。z=−3 ∧ D_x=3 は ≤ 10⁸ で 148/148
  不成立だが、(−3,3,0)@q0=6 排除には z=−3 不可能性の証明が要る。
- close pair の G 値が {25, 205, 265, 493, 685} に限られる観察の
  理論化（K3337 計数との接続）は次課題。

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施（慣例開示）。
