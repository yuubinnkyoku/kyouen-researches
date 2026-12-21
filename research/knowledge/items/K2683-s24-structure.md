---
id: K2683
title: "定理 S24 (s ∈ {2,4} の D 構造 3 分類) [COMPUTED 1156 spot] + q0 族の閉形式 [PROVED]: s=4 は ep 符号で完全分離 (ep<0: D = D(T)・勝者 T 族 4・第 2 値 = minV 8 集合 = s>=6 法則と同一 / ep>0: D = 2M sin2φ = 4AB(A²+B²)^(k−1)・勝者 q0 族 2・第 2 値 = D(T) 値 12 集合)、s=2 (t>1 で常に ep<0): D = 2Mcosφ(sin3φ−cos3φ) = 2A(A²+B²)^(k−2)(A+B)(2AB−(A−B)²)・勝者 q0 族 2・第 2 値 = D(T) 値 22 集合。q0 族 = {q0+, rung1 x 鏡像対, rung k x 鏡像対} + y 鏡像は反対角線対称 (u-span = v-span、正方形 box)。minV 値は s=2 (2M < D) と s=4 ep>0 (D < minV < D(T)) で達成されない。K2681 s24probe 190 行と 190/190 一致。SHARP-core (K2681) と第 2 値法則 (K2682) の s >= 6 境界がともに最適"
kind: computation
status: proved-partial
topics:
- k-ladder
- s24-regime
- q0-family
- closed-form
- equality-classification
- sharpness-boundary
relations:
- type: extends
  target: K2681
  note: K2681 s24probe の「s ∈ {2,4} で 130/190 spot が D ≠ D(T) (s=2 全滅・s=4 は 60/123 のみ達成)」観察を構造的に完全決定。190 行との D = D(T) 判定が 190/190 一致 (probe の 60 達成 = 本項目の s=4 ep<0、130 不達成 = s=2 または s=4 ep>0)。SHARP-core の前提 s 偶数 >= 6 の下界の計算的支持が、s=4 ep>0 と s=2 での q0 族による厳密な敗北 (閉形式で D < D(T) を確認) に昇格
- type: related
  target: K2682
  note: 第 2 値法則 second = min{minV, F4box} の s >= 6 境界も最適であることを示す。s ∈ {2,4} では F4 族が存在せず (rF = s/2−2 < 1)、第 2 値は s=2・s=4 ep>0 では D(T) 値 (T が最適でなくても値は達成される)、s=4 ep<0 では minV (s>=6 と同じ)。minV 値がどの 5 点集合にも達成されない初の実例 (s=2: minV = 2M < D、s=4 ep>0: D < minV < D(T))
- type: related
  target: K2680
  note: s=4 ep<0 で K2680 の family 法則 (D = D(T)、勝者 4 集合、第 2 値 = minV、達成 8) がそのまま成立することが 369 spot で確認 [COMPUTED]。s >= 6 の証明の s=4 への適合は未解析 (本項目の残課題)
- type: related
  target: K2671
  note: k2map (k=2 の D(t) 全称記述、t ∈ (1, √3) で D = x₁+x₂−h₁+h₂) と本項目の s=2 結果は一致する見通し (2145z claim が K2671 還元による s=2 全称定理化を進行中。D(T) = M(1+sin4φ−cos4φ) = 2Msin2φ(sin2φ+cos2φ) の両表記も一致確認済み)
- type: related
  target: K2684
  note: 残課題「s=2 の K2671 k2map による全称定理化 (2145z claim が進行中)」が K2684 で完了。定理 S24 の s=2 行 (D・勝者 q0 族 2 集合・D(T) 値の達成) が [COMPUTED 413 spot] から全称 [PROVED] に昇格。s=4 側の 3 分類は B <= 600 (73,469 spot) で再確認 (minimality は残課題)
artifacts:
- path: research/experiments/s24-structure-2135z-20261219/proof.md
  role: proof
  note: 3 分類の結果表 (§0)、q0 族の定義と反対角線対称 (§2)、閉形式の手証明 (s=4 ep>0: 恒等式 g̃₁−(s₃−c₃) = −2cos4φ·f̃₁、f̃₁−(s₃+c₃) = −2cos4φ·g̃₁。s=2: u-span = (s₄−c₄)+f̃₁ = 2cosφ(sin3φ−cos3φ)、§3)、ep 分離の機構 (§4)、機械検証 (§5)、既存結果との関係 (§6)、残課題 (§7)。[PROVED]/[COMPUTED]/[OBSERVED] ラベル分離
- path: research/experiments/s24-structure-2135z-20261219/scripts/s24_structure.js
  role: verifier
  note: census / spot 2 モード。census は B<=60 A<=500 gcd=1 s∈{2,4} の 1156 spot を C(n,5) (252/2002) BigInt 厳密全列挙し、D・勝者・第 2 値・整数閉形式一致 (DcfMatch)・予想勝者族一致 (winOK)・予想第 2 値一致 (secondOK) を検査。model.js は 1930z kit verbatim (sha256 0819e248…)。決定性 2 回バイト一致
- path: research/experiments/s24-structure-2135z-20261219/outputs/s24-census.json
  role: data
  note: 1156 行 (s=2: 413、s=4 ep>0: 374、s=4 ep<0: 369)。checks 全項目満点 (s2_DcfMatch 413/413、s4p_DcfMatch 374/374、s4n_DcfMatch 369/369、secondOK 全満点、nWinners 2/2/4、nSecond 22/12/8)
---

## 内容

K2681 s24probe が残した s ∈ {2,4} の反例構造を、n = 10/14 の
C(n,5) 完全列挙 (BigInt 厳密) で決定した。1156 spot
(有理 B <= 60、A <= 500、gcd = 1) が 3 クラスに完全分離し、
非自明な閉形式 2 つが得られた。

### 定理 S24 (3 分類) [COMPUTED 1156/1156]

| クラス | 数 | D | 勝者 | 第 2 値 (達成集合数) |
|---|---|---|---|---|
| s=4, ep<0 | 369 | D(T) | T 族 4 | minV (8) |
| s=4, ep>0 | 374 | 2M sin2φ | q0 族 2 | D(T) 値 (12) |
| s=2 | 413 | 2Mcosφ(sin3φ−cos3φ) | q0 族 2 | D(T) 値 (22) |

- s=4 の ep 符号による分離は例外なし (743 spot)。
- s=2 は t > 1 ⟹ 2φ < π/2 で常に ep < 0 だが、それでも
  T は最適でない (T 構成は rung 0 を必要とし存在しない)。
- 整数閉形式 (N = A²+B²、k = s/2+1):
  s=2: D = 2A·N^(k−2)·(A+B)·(2AB−(A−B)²)、
  s=4 ep>0: D = 4AB·N^(k−1)、
  s=4 ep<0: D = D(T) = 4AB·N^(k−3)·[4AB(A²−B²)+(A²−B²)²−4A²B²]。

### q0 族と反対角線対称 [PROVED]

勝者 q0 族 = {q0+, Pa@1, Pc@1, Pb@k, Pd@k} + y 鏡像
(q0+ = (0,M)、rung 1 と rung k の x 鏡像対、全点 y > 0)。
x 鏡映 (x,y)→(−x,y) は (u,v)→(−v,−u) を誘導し、q0+ は不動、
2 対は交換。よって u 値多重集合 = −v 値多重集合となり
u-span = v-span (box は正方形)。

### 閉形式導出 [PROVED]

- s=4 ep>0 (φ ∈ (π/8, π/7]): 恒等式
  g̃₁−(s₃−c₃) = −2cos4φ·f̃₁ >= 0、
  f̃₁−(s₃+c₃) = −2cos4φ·g̃₁ >= 0 (cos4φ <= 0、f̃₁ >= 0)
  から min u = −g̃₁、max u = f̃₁、u-span = f̃₁+g̃₁ = 2sin2φ。
- s=2 (φ ∈ (π/5, π/4)): max u = f̃₁ (f̃₁ > 0 > s₄+c₄)、
  min u = c₄−s₄ (s₄−c₄ >= 1、(s₄−c₄)−g̃₁ = −2cos3φ(cosφ−sinφ) > 0)、
  u-span = (s₄−c₄)+f̃₁ = 2cosφ(sin3φ−cos3φ)。

### addendum: ep<0 での q0 族 box と交叉点 [PROVED]

- **s=4 ep<0: box_q0 = cot2φ·D(T) > D(T)** (等号はちょうど ep = 0)。
  導出: max u = s₃+c₃ (> 0 > f̃₁)、min u = −g̃₁ (恒等式
  g̃₁−(s₃−c₃) = −2cos4φ·f̃₁ > 0)、
  box = M(s₃+c₃+g̃₁) = 2Mcos2φ(sin4φ+cos4φ) = cot2φ·D(T)。
  これが ep 符号分離の完全な機構: q0 族は ep = 0 で T と同値、
  ep > 0 で勝ち、ep < 0 で cot2φ 倍で負ける。
  機械検証: 369/369 で box_q0·2AB = (A²−B²)·D(T) (BigInt)。
- **s=2 gap 恒等式: D(T)−D = M(1−sin2φ+cos2φ) = 2A(A−B)·N^(k−1)
  > 0** (積和公式 2cosφsin3φ = sin4φ+sin2φ 等で sin4φ・cos4φ 項が
  打ち消し 3 行証明)。413/413 BigInt 検証。2145z claim が予告した
  式と同一。

### minV の不達成

s=2: minV = 2M < D (413/413)。s=4 ep>0: D < minV < D(T)
(374/374) で厳密にはさまれ、どの 5 点集合も box = minV を
持たない (持てば第 2 値 <= minV < D(T) となり矛盾)。
minV 族構成の前提が壊れる初の実例。

### 交差検証

K2681 s24probe (独立実装 sharp_s6.js、Bmax=24、190 spot) と
D = D(T) 判定が 190/190 一致。

## 残課題

- s=4 ep<0 の D = D(T) の証明 (K2680 型の s=4 適合)。
- ~~ep<0 での q0 族 box の一般式~~ → addendum で解決
  (box_q0 = cot2φ·D(T)、交叉点は ep = 0)。
- s=2 の K2671 k2map による全称定理化 (2145z claim が進行中)。
- 第 2 値達成集合 (22/12) の構造整理。

詳細は kit `research/experiments/s24-structure-2135z-20261219/`
(proof.md・README.md・MANIFEST-sha256.txt・scripts 2・outputs 3)。
