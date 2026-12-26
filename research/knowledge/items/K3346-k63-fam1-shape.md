---
id: K3346
title: "K63-FAM1-SHAPE（全称）: fam1 I4R1/I1I5 クラスの形状完全決定。補題S0: 5部方向 j∈{0,K'} は s mod 25 で決まり q 部方向 c は j で強制（j=K' ⟹ β=π_q・j=0 ⟹ β=−conj(π_q)）でブランチ表は各族2本に崩壊。補題S1: クラス3点は常に軌道 {O_{K−4},O_{K−2},O_K} から恰好1点（A=w1点・B=w2点・close pair は生A-gap 18）。補題C: canonical G=25 の全称証明（gcd(α₀,ᾱ₀)=1・共通素因子は 6 と 2si を割り (1+i) は s 偶で・3 は 3∤s で死去）。定理S2: 全 fam1 インスタンス（s偶・3∤s・s>4・q素数・8 sub-class s≡{4,104,46,146} mod 150 (I4R1) / {46,296,454,704} mod 750 (I1I5)）で k=3（両w0x）・close pair 唯一・Dx=3・Dy=0・z=−(8s+168)/25 (j=K') / −(8s+7)/25 (j=0) の族非依存閉形式（vC−vA=31(s−4)/25・uC−uA=17(s−4)/25・xC−xA=24(s−4)/25・yA−yB=4・xA−xB=3）。反例: M=98125=5⁴·157 は k=3 非fam1 で Dx=9≠3、「k=3 I4R1⟹Dx=3」の字義全称版は偽（fam1 スコープ版が正しい）。K3342 の次課題「z の (t,b) 閉形式」「canonical G=25 全称証明」を閉じる"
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
- K63-FAM1-SHAPE (proved, universal): for every fam1 instance (s even, 3!|s, s>4, q=(s^2+9)/25 resp. /125 prime) of the I4R1 (M=625q) / I1I5 (M=3125q) patterns, both w0x classes have exactly k=3 points, a unique close pair (raw A-gap 18, canonical G=25), Dx=3, Dy=0, and z given by the family-independent linear closed form -(8s+168)/25 (j=K', s=4 mod 25) resp. -(8s+7)/25 (j=0, s=-4 mod 25). LEMMA-S0 (c-forcing): the 5-part direction j in {0,K'} is fixed by s mod 25 and the q-part direction c is forced (c=1 iff j=K') because beta=alpha0/F is first-quadrant with Re>Im>0 (=> beta=pi_q) for j=K' and second-quadrant with -conj(beta)=pi_q for j=0; the (j,c) branch table collapses from 4 to 2 per family. LEMMA-S1 (orbits): the 3 class points always come from orbits O_{K-4}, O_{K-2}, O_K (one each); A is always the w1=g0*alpha0 point, B the w2=-g0*conj(alpha0) point. LEMMA-C (canonical G): gcd(w1,w2)=g0 up to units since any common prime divisor of alpha0 and conj(alpha0) divides 6 and 2si, and (1+i) dies by s even, 3 dies by 3!|s; hence canonical G=25 universally, closing K3342's open task. COUNTEREXAMPLE: M=98125=5^4*157 (I4R1 pattern, q=157=1 mod 12) has k=3 but is non-fam1 (25*157-9=3916 not a square) with Dx=9: the literal universal claim "k=3 I4R1 => Dx=3" is FALSE; the correct universal statement is fam1 => (k=3 and Dx=3). Machine: 8-sub-branch symbolic verification (536 checks ALL PASS, exact Fraction arithmetic, mod-6 selection constant on residue classes + slope positivity => universal); census s<=31622 (219+41 instances, 520 classes, 0 violations, cross-check 52+12 @1e9 with the 0535z census); out-of-sample 147+29 instances beyond the census bound, all predictions hold; pattern scan <=1e9: within k=3, fam1<=>Dx=3 in BOTH directions over 15105+6906 classes (52+12 fam1 all Dx=3, 15053+6894 non-fam1 all Dx!=3), all I1I5 classes have k=3 (6906/6906), I4R1 k in {2,3} only (15100+15105), orbit lemma extends to ALL k=3 classes (I4R1 always (0,2,4); I1I5 (1,3,5) or (0,2,4)), non-fam1 k=3 dichotomy (Dx!=0,Dy=0) or (Dx=0,Dy!=0) with z=0 mod 6 iff Dx=0, non-fam1 Dx always divisible by 3 (I1I5: by 15).
relations:
- type: depends_on
  target: K3339
  note: fam1 形式（M=(t²+9)(b²+9)・close pair の g=gcd 構造・canonical G の定義）を継承
- type: depends_on
  target: K3342
  note: FAM1-PAT の I4R1/I1I5 分解（M=625q/3125q・{t,b}={4,s}・s²+9=25q/125q）を前提に形状を決定。本項目が K3342 の次課題「z の (t,b) 閉形式」「canonical G=25 の全称証明」を閉じる
- type: depends_on
  target: K3343
  note: close pair の構造（A-gap 18・goodness・kx クラスの割当）を継承し、fam1 での close pair が w1/w2 要素と一致することを軌道 census で確定
- type: depends_on
  target: K3353
  note: XMOD3（全点 A ≡ a₀ mod 18・Dx ≡ 0 mod 3）の枠組みの上で Dx=3 を fam1 スコープで確定
- type: related
  target: K3344
  note: Z3-DEAD（Dx=3 ⟹ z≠−3）と本定理（fam1 ⟹ Dx=3・z 閉形式）の合成で fam1 の (Dx,z) は (3, −(8s+168)/25) または (3, −(8s+7)/25) に完全決定され、いずれも z≠−3（s>4 で −(8s+7)/25 ≤ −15・−(8s+168)/25 ≤ −40）
- type: related
  target: K3345
  note: NO-MIDDLE（close pair の中間点は k=3 で不可能）は本定理の fam1 クラスにも適用され、第 3 点の生 A-gap ≥ 36 と整合
- type: related
  target: K3354
  note: ITYPE-PARITY の γ 経路とは独立に、軌道 census による直接全称証明で fam1 k=3 を確定。γ=0 ⟹ k=3（I4R1 全般）は本項目では扱わず非 fam1 側に残る
artifacts:
- path: research/experiments/i4r1shape-0645z-20261226/README.md
  role: experiment-report
  note: 補題 S0/S1/C・定理 S2 の証明と sub-class 表・反例 98125・機械検証設計・旧計画からの修正 (I1I5 residue class 誤りの訂正を含む)
- path: research/experiments/i4r1shape-0645z-20261226/scripts/i4r1shape.py
  role: verification
  note: 記号一次 sub-branch 検証器 (branch/census/pattern/oos 4 モード・Fraction 厳密演算)
- path: research/experiments/i4r1shape-0645z-20261226/outputs/branch.json
  role: data
  note: 8 sub-class 536 チェック ALL PASS の記号検証出力
- path: research/experiments/i4r1shape-0645z-20261226/outputs/census-31622.json
  role: data
  note: fam1 インスタンス 219+41 件 520 クラスの地上真理検証 (違反 0・旧 census 52+12 と一致)
- path: research/experiments/i4r1shape-0645z-20261226/outputs/pattern-1000000000-compact.json
  role: data
  note: M≤10⁹ 全クラス掃引の compact 版 (tally・fam1 レコード・反例・分布・full 出力 sha256)
- path: research/experiments/i4r1shape-0645z-20261226/outputs/oos-31622-60000.json
  role: data
  note: census 境界外 out-of-sample 147+29 インスタンス 352 クラス全予測成立
- path: research/experiments/i4r1shape-0645z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
---

# K63-FAM1-SHAPE（K3346）

## 主張（全称・証明つき）

fam1（K3339/K3342: M = (t²+9)(b²+9)、{t,b} = {4,s}、s 偶・3∤s・s>4）
の I4R1（M = 625q・s²+9 = 25q）・I1I5（M = 3125q・s²+9 = 125q）パターンに
対し、q 素数インスタンスの**両 w0x クラス**で:

1. **k = 3**。クラス点は軌道 O_{K−4}, O_{K−2}, O_K から恰好 1 点ずつ。
2. close pair は唯一（生 A-gap 18）で、A = w1 = g0·α₀ 点・B = w2 = −g0·ᾱ₀ 点。
   **canonical G = 25**。
3. **Dx = 3・Dy = 0**。
4. **z = −(8s+168)/25**（j = K'・s ≡ 4 mod 25）または **−(8s+7)/25**（j = 0・
   s ≡ −4 mod 25）。族 (I4R1/I1I5) 非依存。
   付随閉形式: vC−vA = 31(s−4)/25 resp. (31s−51)/25・
   uC−uA = 17(s−4)/25 resp. (17s+93)/25・xC−xA = 24(s−4)/25 resp. (24s+21)/25・
   yA−yB = 4・xA−xB = 3。

## 証明の構成

- **補題 S0 (c 強制)**: 5 部方向 j は s mod 25 で決まり、q 部 β = α₀/F は
  j = K' で第一象限 (Re>Im>0) ⟹ β = π_q (c=1)、j = 0 で第二象限 ⟹
  −conj(β) = π_q (c=0)。ブランチ表は各族 2 本に崩壊。
- **補題 S1 (軌道)**: w1 ∈ O_K (j=K') / O_{K−2} (j=0)、w2 がもう一方、
  第 3 点は O_{K−4}。
- **補題 C (canonical G)**: gcd(α₀, ᾱ₀) = 1（共通素因子は 6 と 2si を割る、
  (1+i) は s 偶で、3 は 3∤s で死去）⟹ gcd(w1,w2) = g0、N = 25。
- **定理 S2**: インスタンスは 8 sub-class
  (I4R1: s ≡ 4,104,46,146 mod 150・I1I5: s ≡ 46,296,454,704 mod 750) に分解し、
  各 sub-class で (i) 全要素の一次形式整分性 (ii) mod 6 選択の類不変性と
  軌道 census（3 軌道・各 1 点・im>0 保存）(iii) 順序不等式の傾き条件
  (iv) 形状定数 (v) gcd、を Fraction 厳密演算で検証
  （branch モード・536 チェック ALL PASS）。手証明部分（S0/S1/C と
  sub-class 分解の完全性）は kit README に全文。

## 反例（スコープの確定）

**M = 98125 = 5⁴·157**（I4R1 パターン・q = 157 ≡ 1 mod 12）は
k = 3 だが非 fam1（3916 非平方）で **Dx = 9 ≠ 3**。
「k=3 I4R1 ⟹ Dx=3」の字義全称版は偽。正しい全称命題は
**fam1 ⟹ (k=3 ∧ Dx=3)** であり、k=3 内の逆方向
**Dx=3 ⟹ fam1** は ≤10⁹ で完全支持（52+12 対 0+0）だが未証明（次課題）。

## 機械検証（決定的）

- census s ≤ 31622: 219+41 インスタンス・520 クラス違反 0
  （M ≤ 10⁹ で 52+12・旧 0535z census と一致）。
- out-of-sample (31622, 60000]: 147+29 インスタンス・352 クラス全予測成立。
- pattern ≤ 10⁹: I4R1 30205 クラス（k=2: 15100・k=3: 15105・k∈{2,3} のみ）・
  I1I5 6906 クラス（すべて k=3）。k=3 内で fam1 ⟺ Dx=3 両方向完全一致。
  観察: 非 fam1 k=3 の二分法 (Dx≠0∧Dy=0) / (Dx=0∧Dy≠0)、
  z ≡ 0 (mod 6) ⟺ Dx = 0、非 fam1 Dx はすべて 3 の倍数（I1I5 は 15 の倍数）、
  軌道補題の全 k=3 クラスへの拡張。

## 限界・次課題

- Dx=3 ⟹ fam1（k=3 内逆方向）の全称証明。
- 非 fam1 側の観察（Dx ≡ 0 mod 3・z≡0 ⟺ Dx=0・I1I5 常に k=3・
  I4R1 k∈{2,3}）の理論化。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。
