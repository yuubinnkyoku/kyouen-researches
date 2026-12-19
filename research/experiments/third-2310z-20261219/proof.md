# third-2310z: X 族 (第三値達成族) + 定理 XV + 定理 NOCOLLIDE + 系 THIRD [PROVED]

K2686 (2200z) §残課題「第三値候補族の特定 + box_q0 > third の全称証明」を解決する。
主成果は 4 つ:

1. **X 族の特定**: 第三値を達成する 5 点集合族 (Klein 軌道込み 4 集合) を
   index 形で特定し、その box 値 X の閉形式 (三角・整数) を導出した。
2. **定理 XV [PROVED]**: box_q0 > box(X 族) = max(w, X) が偶数 s≥6 両分岐で
   認証定数つき厳密成立 (ep>0 は X = F4 に帰着、ep<0 は新規の差恒等式)。
3. **定理 NOCOLLIDE [PROVED]**: minV = F4 となる有理 spot は存在しない
   (有理根定理による無条件証明。mod-p 証明書を不要化し、K2686 が開いた
  ままだった Diophantine 条件を閉じる)。
4. **系 THIRD [PROVED, 無条件]**: q0 族の box 値は偶数 s≥6 の全有理 spot で
   第三値にもならない (rank ≥ 4)。RANK (K2685) + F4RANK (K2686) と合わせ、
   **q0 族は勝者にも第二値にも第三値にもならない**ことが s≥6 全域で確定。

エピステミック状態: 定理 XV・NOCOLLIDE・系 THIRD は手証明 [PROVED]
(§4, §5, §6; 認証定数 §7)。X 族の構造・閉形式・第三値法則は
[COMPUTED] (sweep 9154 spot の ground-truth pin + enum 794 spot 完全列挙)。
手証明の形式検証 (Lean 等) は未実施 (§10)。

記法は K2685/K2686 に従う: t = B/A ∈ (0,1) 有理、φ = arctan(B/A)、
s = round(π/(2φ)) 偶数、k = s/2+1、N = A²+B²、M = N^k、
ep = sφ−π/2、e = |ep|、g(x) = sin x + cos x、f(x) = sin x − cos x
(g(π/2−x) = g(x)、f(π/2−x) = cos x − sin x に注意)。
spot ドメインは 0 < B < A (gcd は仮定しない)。φ ∈ [π/(2s+1), π/(2s−1))
かつ ep≠0・境界非達成 (補題 E0, K2686: Niven)。
box 値は (u,v) = (x−y, x+y) 座標の 5 点集合の max(u 幅, v 幅) (K2680 box 補題)。

## §0 点タイプと rung 補題 (K2685 再録)

model_points 索引: apex が 0, 1、rung r の点タイプ a=(1,1), b=(1,−1),
c=(−1,1), d=(−1,−1) が索引 4r−2, 4r−1, 4r, 4r+1。盤の点数は n = 4k+2。
rung 補題 (K2685): rung r の点 (x_r, ±H_r)、x_r = −M sin 2rφ、H_r = M cos 2rφ。よって

  a(r): (u,v) = (−M g(2rφ), −M f(2rφ))
  b(r): (u,v) = (−M f(2rφ), −M g(2rφ))

x-mirror (a↔c, b↔d, 索引 +2) は (u,v) → (−v,−u)、
y-mirror (a↔b, c↔d) は (u,v) → (v,u)。いずれも u 幅・v 幅を保つ
(交換のみ。box への影響なし)。

## §1 X 族の定義と妥当性

**定義 (X 族)**: k ≥ 4 (s ≥ 6) に対し 4 集合

  S1 = { r(k−3)a, r(k−2)a, r(k−1)a, r(k−1)b, rk b } = [4k−14, 4k−10, 4k−6, 4k−5, 4k−1]
  S2 = S1 + 2 (x-mirror) = [4k−12, 4k−8, 4k−4, 4k−3, 4k+1]
  S3 = y-mirror(S1) = { r(k−3)b, r(k−2)b, r(k−1)b, r(k−1)a, rk a } = [4k−13, 4k−9, 4k−5, 4k−6, 4k−2]
  S4 = S3 + 2 = [4k−11, 4k−7, 4k−3, 4k−2, 4k]

**妥当性 [PROVED]**: 各集合の索引は相異なり (k≥4 で 4k−14 ≥ 2)、
最大索引 4k+1 = n−1 に収まる。よって全て有効な 5 点集合。

**達成値の一致 [PROVED]**: §0 の mirror 変換は (u 幅, v 幅) を交換するだけなので、
4 集合はすべて同じ box 値 V_X = M·max(w, X) を持つ (w, X は §2 の正規化 span)。

s=6,8,10,12 の 794 spot 完全列挙で、第三値の達成集合は常に X 族の 4 集合
ちょうどであることを確認 [COMPUTED] (enum xAchievers, §8)。
ep>0 では X 族は F4 族 (K2682) と同一の 4 集合である [COMPUTED]。

## §2 Lemma X1 (X 族の range 特定, ep<0) [PROVED]

ep<0 (sφ = π/2 − e) とする。2(k−1)φ = sφ、2kφ = (s+2)φ に注意して
S1 の u/v 値 (M 倍を除く係数) を計算する:

  v-set(S1) = { f((s−4)φ), f((s−2)φ), f(sφ), g(sφ), g((s+2)φ) }
            = { cos(e+4φ)−sin(e+4φ), cos(e+2φ)−sin(e+2φ), cos e−sin e,
                cos e+sin e, cos δ−sin δ }        (δ := 2φ−e)
  u-set(S1) = { g((s−4)φ), g((s−2)φ), g(sφ), f(sφ), f((s+2)φ) }
            = { g(e+4φ), g(e+2φ), g(e), cos e−sin e, g(δ) }

ここで e+4φ = π/2−(s−4)φ、e+2φ = π/2−(s−2)φ ∈ (0, π/2)
((s−4)φ, (s−2)φ ∈ (0, π/2) は s≥6 で自明)、e ∈ (0, π/26]
(e ≤ π/(2(2s+1)) ≤ π/26)、δ = (s+2)φ−π/2 ∈ (0, π/6) である。

**(a) v-set の max = cos e + sin e** [PROVED]:
- vs cos e−sin e: 差 2 sin e > 0。
- vs cos(e+2φ)−sin(e+2φ): 差 = [cos e−cos(e+2φ)]+[sin e+sin(e+2φ)]
  = 2 sin(e+φ)[sin φ+cos φ] > 0 (e+φ = π/2−(s−1)φ ∈ (0, π/2)、g(φ) > 1)。
- vs cos(e+4φ)−sin(e+4φ): 差 = 2 sin(e+2φ) g(2φ) > 0
  (e+2φ ∈ (0, π/2)、2φ ∈ (0, π/6) ⊂ (0, π/4) で g > 1)。
- vs cos δ−sin δ: 差 = 2 sin φ [cos(e−φ)−sin(e−φ)]
  = 2√2 sin φ cos(e−φ+π/4) > 0
  (e−φ+π/4 ∈ (π/6, π/4+π/26) ⊂ (0, π/2))。

**(b) v-set の min = cos(e+4φ)−sin(e+4φ)** [PROVED]:
- vs cos(e+2φ)−sin(e+2φ): 差 = −2 sin φ·g(e+3φ) < 0 (e+3φ = π/2−(s−3)φ ∈ (0, π/2))。
- vs cos e−sin e: 差 = −2 sin 2φ·g(e+2φ) < 0。
- vs cos δ−sin δ: 差 = −2 sin(φ+e)·g(3φ) < 0 (φ+e = π/2−(s−1)φ ∈ (0, π/2)、3φ < π/4)。
- vs max は (a) 済み。

**(c) v-span の閉形式** [PROVED]: (a)+(b) より

  X/M = [cos e−cos(e+4φ)] + [sin e+sin(e+4φ)]
      = 2 sin(e+2φ) sin 2φ + 2 sin(e+2φ) cos 2φ
      = **2 sin(e+2φ)·g(2φ)** = 2 cos((s−2)φ)·g(2φ)。

**(d) u-set の span 上界 (w-bound)** [PROVED]:
u-set の要素は g(e+4φ), g(e+2φ), g(e), g(δ) (いずれも引数 ∈ (0, π/2) で
値 > 1) と cos e−sin e ∈ (0,1)。よって min = cos e−sin e、max ≤ √2 であり

  w/M ≤ √2 − (cos e−sin e) ≤ √2 − (cos(π/26)−sin(π/26)) < 1.415 − 0.87 = 0.545 < 1。

**(e) 鏡像**: S2, S4 (x-mirror) は u/v span を交換、S3 (y-mirror) も交換。
よって 4 集合とも (u-span, v-span) = (w, X) の順不同で box = M·max(w, X)。

**ep>0**: 同様の計算で v-set の span は 2 sin 2φ·g(2φ−e) となる
(g((s−2)φ) = g(π/2+e−2φ) = g(2φ−e)、g の対称性)。これは K2682 の F4 形
と一致し、**X = F4** [PROVED, 恒等式]。factor grid 624 点 (両分岐 312+312)
で span 特定・恒等式を float 検証 [COMPUTED] (maxErr < 10⁻¹⁵)。

## §3 X の整数形

**ep<0** [PROVED, 導出]: X/M = 2 cos((s−2)φ)·g(2φ)、
cos((s−2)φ) = Re((A+Bi)^{s−2})/N^{(s−2)/2}、g(2φ) = (A²+2AB−B²)/N より

  **X = 2N·(A²+2AB−B²)·Re((A+Bi)^{s−2})**   (N 冪は s 非依存)

整数恒等式 **X·N = minV·(A²+2AB−B²)** (minV = 2N²Re((A+Bi)^{s−2})、K2679)。
X = minV·g(2φ) (M 規準)。sweep 4573 spot (ep<0 全て) で BigInt 完全一致
[COMPUTED]。

**ep>0**: X = F4 = 4AB·N·[Re+Im]((A+Bi)^{s−2}) (K2686 整数形)。
sweep 4581 spot (ep>0 全て) で X = F4 の BigInt 恒等一致 [COMPUTED]。

**X 族の ground-truth pin** [COMPUTED]: sweep 9154 spot 全てで、
4 X 集合の box5 (盤面モデルからの直接計算) が X 整数形と BigInt で一致。

## §4 定理 XV [PROVED]

**定理**: 偶数 s ≥ 6・有理 spot (0 < B < A) で box_q0 > X かつ box_q0 > wM。
よって **box_q0 > box(X 族) = M·max(w, X)** (達成値のどちら側でも上)。

**(a) ep>0**: X = F4 (§2) なので K2686 定理 F4RANK がそのまま box_q0 > X を与える。
wM < 0.545M < M ≤ g(2φ)M ≤ box_q0 は ep>0 でも同一の w-bound 評価で成立
(u-set の要素評価は e の符号に依存しない)。

**(b) ep<0, s = 6**: box_q0/M = cos δ−sin δ + g(2φ) (K2685)、
X/M = 2 sin(e+2φ) g(2φ) より差恒等式

  D/M = box_q0/M − X/M = cos δ−sin δ + g(2φ)(1 − 2 sin(e+2φ))。

s=6 では e+2φ = π/2−4φ ∈ (π/6, 5π/26) (φ ∈ (π/13, π/12)) なので
1−2sin(e+2φ) ∈ (−(2sin(5π/26)−1), 0)。また δ < π/s = π/6、2φ < π/6。
cos−sin と g は (0, π/4) で単調減少・増加なので

  D/M > (√3−1)/2 − ((1+√3)/2)(2 sin(5π/26)−1)
      > 366/1000 − (1367/1000)(1370/10000) = 1787210/10⁷ > 0.178 > 0。

**(c) ep<0, s ≥ 8**: e+2φ ≤ 5π/(2(2s+1)) ≤ 5π/34 < π/6 より
1−2sin(e+2φ) > 0、g(2φ) > 1 > 0 なので

  D/M > cos δ−sin δ > cos(π/8)−sin(π/8) > 54/100 > 0   (δ < π/s ≤ π/8)。

**(d) w 側**: wM < 0.545M (§2d) に対し box_q0/M = cos δ−sin δ + g(2φ)
> g(2φ) ≥ 1 > 0.545 (2φ ∈ (0, π/6) ⊂ (0, π/4) で g > 1)。∎

## §5 定理 NOCOLLIDE [PROVED, 無条件・全偶数 s≥6]

**補題 (F_s 恒等式, ep>0)** [PROVED]: z = A+Bi とおくと
C1 := Re(z⁴)+2ABN = A⁴+2A³B−6A²B²+2AB³+B⁴、
D1 := Im(z⁴)−2ABN = 2AB(A²−3B²) に対し

  minV − F4 = −2·F_s(A,B),  F_s(A,B) := Re(z^{s−2})·C1 − Im(z^{s−2})·D1。

導出: minV = −2Re(z^{s+2})、F4 = 4ABN[Re+Im](z^{s−2}) (ep>0)。
z^{s+2} = z^{s−2}·z⁴ より Re(z^{s+2}) = Re(z^{s−2})Re(z⁴) − Im(z^{s−2})Im(z⁴)
を代入して整理すると C1, D1 の定義式が現れる。
sweep 4581 spot (ep>0 全て) で BigInt 一致 [COMPUTED]。

**定理**: 偶数 s ≥ 6・整数 0 < B < A (gcd 任意) に対し ep>0 spot では
minV ≠ F4。

証明: minV = F4 ⟺ F_s(A,B) = 0。F_s は (A,B) の斉 s+2 次多項式
(整数係数)。F_s(A,B) = 0 とし g = gcd(A,B) ≥ 1、a = A/g, b = B/g とすると
F_s(a,b) = 0 (斉次性)。b = 0 なら F_s(a,0) = a^{s+2} ≠ 0 なので b ≥ 1。
斉次性より F_s(a,b) = a^{s+2}·f_s(b/a)、f_s(t) := F_s(1,t) ∈ Z[t]。
f_s は c₀ = f_s(0) = 1、次数 s+2、首項係数 Re(i^{s−2}) = ±1
(s−2 偶数なので Im(i^{s−2}) = 0、D1(1,t) = 2t−6t³ は次数 3 < 4 = deg C1(1,t)
でトップ項は消えない)。有理根定理より f_s の有理根は ±1 のみ。
しかし b/a ∈ (0,1) は ±1 でない。矛盾。∎

**補足 (境界の衝突)**: s ≡ 2 (mod 4) では f_s(1) = 4·Im((1+i)^{s−2}) = 0
((s−2)π/4 ∈ πZ) なので t=1、すなわち境界 A = B で実際に minV = F4 が
起こる (例: (A,B)=(1,1), s=6 で minV = F4 = −32、両分岐閉形式が一致)。
これは spot ドメイン 0 < B < A の外であり、定理を破らない。
s ≡ 0 (mod 4) では f_s(±1) ≠ 0 で有理根は存在しない。
この s mod 4 の差が collide モードの mod-p 証明書の可否
(s ≡ 2 mod 4 では全素数で根が存在し証明書が原理的に不可能) の正体である。
nocollide モードで s ∈ [6,300] の 148 偶数 s 全てについて
c₀ = 1・次数 s+2・首項 ±1・f_s(1) = 0 ⟺ s ≡ 2 (mod 4)・f_s(−1) ≠ 0・
斉次性・dehomogenization を機械検証 [COMPUTED]。

ep<0 では minV < F4 は K2682 命題C による (本項の系には不要、§6 参照)。

## §6 系 THIRD (q0 は第三値にならない) [PROVED, 無条件]

**系**: 偶数 s ≥ 6・有理 spot (0 < B < A) で、q0 族の box 値より小さい
相異なる達成値が少なくとも 3 つ存在する。よって **q0 族は第三値に
ならない (rank ≥ 4)**。

証明:
- **ep<0**: D(T) < minV (K2680/K2682)、minV < X = minV·g(2φ)
  (g(2φ) > 1)、X ≤ V_X := box(X 族) (§1e)。また V_X < box_q0 (定理 XV:
  X < box_q0 かつ wM < box_q0 なので max も下)。よって
  D < minV < V_X < box_q0 で 3 つの相異なる達成値が box_q0 未満。∎
- **ep>0**: D < min{minV, F4} (K2682 第二値法則と D < second)、
  minV ≠ F4 (定理 NOCOLLIDE)、minV < box_q0 (K2685 RANK)、
  F4 < box_q0 (K2686 F4RANK)。よって D, minV, F4 は相異なる 3 達成値で
  すべて box_q0 未満。∎

**帰結 [PROVED]**: RANK + F4RANK + 系 THIRD より、**q0 族は偶数 s≥6 の
全有理 spot で勝者にも第二値にも第三値にもならない**。
K2686 が有限列挙 [COMPUTED] として残していた第三値非達成が全称 [PROVED]
に昇格した。第四値以降 (rank ≥ 5) は本項では扱わない。

## §7 認証定数 (certify, 厳密有理数) [COMPUTED]

π は arctan(1/2)+arctan(1/3) = π/4 の交互級数で 333/106 < π < 355/113 を
BigInt 有理数で認証 (K2686 と同一手法)。sin/cos は交替級数の次項剰余で
上下を押さえる。third-certify.json allOK (17 項目):

- s=6 チェーン: sin(5π/26) < 5685/10000 (5π/26 < 1775/2938 = (5/26)·(355/113))、
  √3 > 1.732 ((√3−1)/2 > 366/1000)、√3 < 1.7339 ((1+√3)/2 < 1367/1000)、
  積 1367·1370 < 3660000 (単位 10⁻⁷)・マージン > 1700000。
- s≥8 チェーン: π/8 < 393/1000、cos(393/1000)−sin(393/1000) > 54/100。
- w-bound: π/26 < 355/2938、cos−sin > 87/100、√2 < 1.415、差 < 1。
- 整数条件: 2(2s+1) ≥ 26 (s≥6)、2s+1 ≥ 17 (s≥8)、5·6 < 2(2s+1) など
  s∈[6,400] 偶数で機械確認。

## §8 機械検証 [COMPUTED]

`scripts/thirdrank.js` (依存: Node.js BigInt 標準のみ、model.js は 2150z kit
verbatim)。全モード 2 回実行でバイト一致 (決定性)。

- **sweep**: B≤60, A≤1200, gcd=1, 偶数 s∈[6,30] の 9154 spot
  (ep>0 4581 / ep<0 4573)。X 族 4 集合の box5 === X 整数形 9154/9154
  (ground-truth pin)、box_q0 > X 9154/9154、minV ≠ F4 (衝突 0)、
  ep>0: minV−F4 = −2F_s 4581/4581、ep<0: X·N = minV·(A²+2AB−B²) 4573/4573、
  float 十字 9154/9154。最小相対マージン (box_q0−X)/box_q0 ≈ 5.25×10⁻²。
- **factor**: φ grid 624 点 (s∈[6,30] 両分岐 312+312)。
  v-span = X 閉形式 624/624、w ≤ X 624/624、ep>0: X = 2sin2φ·g(2φ−e) 312/312
  (= F4 形)、ep<0: XV 差恒等式 312/312、差 > 0.18 312/312、
  w ≤ √2−(cos e−sin e) かつ w < 1 312/312。maxErr < 10⁻¹⁵。
- **certify**: 17 項目 allOK (§7)。
- **enum**: s=6 (B≤40, 319) / s=8 (B≤40, 316) / s=10 (B≤25, 127) /
  s=12 (B≤12, 32) の完全列挙 794 spot。全 spot で
  D < second = min{minV,F4} < third < box_q0、
  **第三値法則** third = ep>0 ? max{minV,F4} : min{F4,X} が 794/794、
  q0 rank ≥ 4 794/794、minV/F4/X の達成確認、
  third = X のときの達成集合が X 族 4 集合と厳密一致
  (ep>0 で F4 < minV の spot 4 件は third = minV、ep>0 は X = F4 なので
  期待どおり。F4 = X・minV = X の値衝突は 0 件)。
- **collide**: F_s 恒等式 1147 spot、衝突ハント 40463 spot で 0、
  mod-p 証明書 74 件 (s ≡ 0 mod 4 のみ。s ≡ 2 mod 4 は §5 のとおり
  境界根 t=1 のため原理的に不可能で、NOCOLLIDE の無条件証明で不要化)。
- **nocollide**: §5 の全代数ステップを s ∈ [6,300] の 148 偶数 s で検証
  (c₀ = 1・次数 s+2・首項 ±1・f_s(1) = 0 ⟺ s ≡ 2 (mod 4)・f_s(−1) ≠ 0・
  斉次性 F_s(gA,gB) = g^{s+2}F_s(A,B)・dehomogenization f_s = F_s(1,·)・
  境界デモ (1,1) で minV = F4 ⟺ s ≡ 2 (mod 4)、両分岐閉形式の境界一致)。

## §9 既存成果との関係

- K2686 (F4RANK): 残課題「第三値候補族の特定 + box_q0 > third 全称証明」を
  完全解決。ep>0 の X = F4 恒等式と F4RANK を再使用。
- K2685 (RANK・box_q0 閉形式・rung 補題): box_q0/M = cos δ−sin δ + g(2φ)
  (ep<0) と rung 補題の (u,v) 値を再使用。
- K2682 (第二値法則・F4 族の達成可能性・命題C): second = min{minV,F4}、
  ep>0 での F4 族達成、ep<0 での minV < F4 を再使用。
- K2679/K2680 (minV・D の閉形式と達成、box 補題): minV 整数形・D < minV・
  box 評価を再使用。
- 2200z claim の仮記載「mod-p 証明書で s>300 は開いた条件」は本項の
  NOCOLLIDE により完全に閉じた (証明書は不要)。

## §10 慣例開示

repo checkout なし (check.py/build.py 未実施・本項は items/log/experiments/
claims の新規追加と claim の status 更新のみで generated 領域は不触)。
PC 到達不可 (scheduled task)。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
手証明 (§2, §4, §5, §6) の形式検証は未実施。第三値法則 (§8) は
s ≤ 12 の有限列挙 [COMPUTED] であり全称主張ではない
(ただし系 THIRD の rank ≥ 4 は §6 のとおり全称 [PROVED] で、
法則の真偽に依存しない)。
