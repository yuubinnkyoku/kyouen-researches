# w83 proof — k=5 PSL 分裂トリコトミー（定理W）の導出

範囲: q は任意の素数冪。S ⊂ P¹(F_q)、|S| = 5。
N₅^PGL(q) は K1541 の全称 Burnside 閉形式、N₅^PSL(q) は K1542 の閉形式、
G_split(5,q) は PGL 軌道のうち PSL(2,q) で 2 分裂するものの数
（N₅^PSL = N₅^PGL + G_split、K1543 定理1）。
本証明は有限計算に依存しない。機械検証は w83.js（levelA / census / witness）。

## 定理W（トリコトミー）

q 偶のとき PSL = PGL で G_split = 0。q 奇に対し:

1. **q ≡ 1 (mod 8)**: G_split(5,q) = N₅^PGL(q)。全 PGL 軌道が分裂。
2. **q ≡ 5 (mod 8)**: G_split(5,q) = N₅^PGL(q) − 1。非分裂軌道はちょうど 1 本で、
   char q ≠ 5 なら C4 型（4+1 pentad）、char q = 5 なら F20 型（素体アフィン pentad）。
3. **q ≡ 3 (mod 4)**: G_split(5,q) = N₅^PGL(q) − (q−3)/4。
   非分裂軌道は C2/S3/D5 型の全体（ちょうど (q−3)/4 本）で、T1 軌道は全て分裂。

## 系

- **系1（N₅^PSL の簡約閉形式）**: q 奇に対し
  N₅^PSL(q) = 2·N₅^PGL(q) − [q≡5 mod 8] − [q≡3 mod 4]·(q−3)/4。
  K1542 の Burnside 和（divisor sum）と同じ値を q mod 8 だけで与える。
- **系2（構造則）**: q ≡ 1 (mod 8) ⟺ 任意の 5 点部分集合 S に対して
  Stab_PGL(S) ⊆ PSL(2,q)。
- **系4**: q ≡ 3 (mod 4) では C2/S3/D5 型軌道はすべて非分裂、T1 はすべて分裂。
  （C4/F20 は 4∤q−1・char5∧q≡3 mod 4 が不能のため出現しない。）

## 証明

### 前提（出版済み全称定理）

- **K1543 定理1**: PSL は PGL の指数 2 正規部分群。PGL 軌道 O は
  Stab_PGL(rep O) ⊆ PSL のとき（のみ）2 個の PSL 軌道に分裂する。
- **K1545 定理A**: Stab_PGL(S)（|S|=5、q 奇、5 ≤ q−2）は
  T1, C2, C4, S3, D5, F20 の 6 型のいずれかに同型（他は出現しない）。
- **K1545 定理B（型別分裂則）**: T1 は常に分裂。C2/S3/D5 は q ≡ 1 (mod 4)
  のとき（のみ）、C4/F20 は q ≡ 1 (mod 8) のとき（のみ）Stab ⊆ PSL。
- **K1545 定理E（型別軌道数の全称閉形式）**:
  - S3 = [3|q−1]
  - D5 = [5|q−1] + [5|q+1]
  - F20 = [char5]
  - C4 = [4|q−1][char≠5]
  - C2 = (q−3)/4 − S3 − D5 − [char5]/2 − C4/2
  - T1 = N₅^PGL − (q−3)/4 − [char5]/2 − C4/2
  （6 型の総和は N₅^PGL に一致する。）
- **要素所属則（K1545 定理B の根拠・w80 L1/L2・w82 L1–L3 の再利用）**:
  奇数位数元は常に PSL 所属。k=5 の安定化群の偶数位数元は
  K1545 補題2′ より split semisimple で位数 2 または 4（char5 の
  unipotent 位数 5 を除く）。split 対合は det = −c（c = ĝ²、平方）
  なので PSL 所属 ⟺ −1 が平方 ⟺ q ≡ 1 (mod 4)。位数 4 の split
  semisimple 元は w82 L1（位数 d の split semisimple は 2d | q−1 で
  PSL 所属）より 8 | q−1 が必要十分。
  また C2/S3/D5 の対合は常に split である:
  - C2 は 2+2+1 パターン（fp_S = 1）ゆえ大域不動点 2 個 = split。
  - S3 の反転対合は x ↦ x²λ^k/y 型。⟨λ⟩（位数 3）は奇位数なので
    2 乗写像が ⟨λ⟩ 上全単射、λ^k は常に平方、ゆえ a = x²λ^k は平方で
    x² = a が解を持つ = split。
  - D5 の鏡映は split 側（5|q−1）は上と同じく a ∈ 平方で split、
    nonsplit 側（5|q+1）は torus を反転する Frobenius 型
    （det = −1、c = 1 平方）で常に split（w82 L3 の D14 議論と同型）。

### 集計

K1543 定理1 と K1545 定理A/B より、分裂軌道数は型別に

  G_split = T1 + e₄·(C2 + S3 + D5) + e₈·(C4 + F20),
  e₄ = [q≡1 mod 4], e₈ = [q≡1 mod 8]

（T1 は常に分裂、C2/S3/D5 は e₄、C4/F20 は e₈ のみ分裂）。
定理E の C2 に S3・D5 を足すと S3・D5 の項が打ち消し

  C2 + S3 + D5 = (q−3)/4 − [char5]/2 − C4/2。

#### (a) q ≡ 1 (mod 8)

e₄ = e₈ = 1。4 | q−1 より C4 = [char≠5]、F20 = [char5] で
C4 + F20 = 1。

  G_split = T1 + (C2+S3+D5) + 1
          = N₅^PGL − (q−3)/4 − [char5]/2 − C4/2
                     + (q−3)/4 − [char5]/2 − C4/2 + 1
          = N₅^PGL − [char5] − C4 + 1
          = N₅^PGL − [char5] − [char≠5] + 1 = N₅^PGL。

全軌道が分裂し、系2（任意の Stab ⊆ PSL）が従う。

#### (b) q ≡ 5 (mod 8)

e₄ = 1、e₈ = 0。4 | q−1 より C4 = [char≠5] で [char5] + C4 = 1。

  G_split = T1 + (C2+S3+D5) = N₅^PGL − [char5] − C4 = N₅^PGL − 1。

非分裂軌道数 = N₅^PGL − G_split = 1。それは C4/F20 型
（char≠5 なら C4、char5 なら F20 — このとき 4+1 pentad {0}∪x·μ₄ は
x·F₅ 加法直線として F20 軌道に吸収される。witness q=125 で直接確認）。

#### (c) q ≡ 3 (mod 4)

e₄ = e₈ = 0。4 ∤ q−1 より C4 = 0。char5 なら q = 5^f ≡ 1 (mod 4) なので
この場合には現れず [char5] = 0。

  G_split = T1 = N₅^PGL − (q−3)/4。

非分裂軌道 = C2 + S3 + D5 = (q−3)/4 本（ちょうど）。∎

### K1542 Burnside との独立恒等性

G_split の上の導出（型理論）と K1542 の要素別 Burnside 差
N₅^PSL − N₅^PGL は独立な全称計算である。両者が一致することは
levelA 検証（q ≤ 100000 の全素数冪 9700 体・うち奇 9684 体）で
BigInt により機械照合した（G_burnside === G_trichotomy === G_typesum、
積分性・非負性・型総和 = N₅^PGL・補対称性 N₅ = N_{q−4} の同時検証、
不一致 0）。census（17 体）は軌道ごとの直接 PSL-BFS で同じ値を
第三の方法で確認する。

## w82（k=7）との構造比較（観察・主張外）

「全安定化群が PSL に入る」ための q の剰余条件は
k=5 では q ≡ 1 (mod 8)、k=7（w82）では q ≡ 1 (mod 4)。
k=7 では安定化群の偶数位数元の位数が 2 まで（C6 は 6|q−1 ∧ q≡1 mod 4
から自動的に 12|q−1 で所属）、k=5 では位数 4 元（C4/F20）が現れるため
2·4 = 8 が必要、という機構。奇数 k に対する一般則
（閾値 = 2·(k-点集合に現れる最大偶数位数)）は k=9 以上では
位数 8 元（8+1 パターン）が現れるかどうか次第で、未解決。
