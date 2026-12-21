# PROOF — K2755: ep− (b) universal closure (ARM-DOMINANCE + LIFE-REDUCTION)

対象: K2749 未解決 (b)「死後の内部根不在の全称化」。
すべての証明は初等変形のみ。既証明部品は明示的に引用する。
機械検証は bclose.js（決定的・2 回実行 byte 一致・全 20 チェック OK）。

## 0. 記法と既存部品

- u = π/(4k−3), w = π/(2k−2)。valid メンバー: j ≥ 0, k ≥ 2j+5,
  r ∈ [j+2, k−j−3]（2r = fi ⟺ r = k−j−2 は範囲外 = 除外メンバー）。
- **PHASE-EXACT** [K2753・PROVED・全称]: member (j,k,r) が ep− 条件付き
  ⟺ h_lo(r) < 0 かつ h_hi(r) > 0。ここで（√2 正規化 h/√2 を h と書く）
  h_lo(r) = cos(2ru−π/4) − T_lo, h_hi(r) = cos(rw−π/4) − T_hi、
  T_lo = cos(2u−π/4)+2sin((j+2)u+π/4)sin((2j+1)u/2),
  T_hi = cos(w−π/4)+2sin((j+2)w/2+π/4)sin(jw/2)（いずれも r 非依存）。
- **edge-sign 全称化** [K2750 追補⑨ + K2752 追補⑩・PROVED]: 内部根 ⟺ h_lo < 0 < h_hi
  は両窓・全メンバーで成立（条件付き判定として PHASE-EXACT の使用を正当化）。
- **LEFT-GATE** [K2753・PROVED・全称]: r ≤ j+1 ⟹ h_hi(r) < 0（j ≥ 1。
  j = 0 は h_hi(1) ≡ 0 の退化 flicker・K2752。r = 0 は h_hi(0) < 0）。
- **MIRROR** [K2750 追補⑨・PROVED・機械 8.88e-16]: h_shared(k−c) = h_shared(c−1)。
  ep− θ_hi = 共有境界 π/(4k−4) = w/2 なので h_shared = h_hi であり、
  r = k−c と書き直すと **h_hi(r) = h_hi(k−1−r)**（全称・恒等式。
  (k−1)w = π/2 ⟹ cos((k−1−r)w−π/4) = cos(π/4−rw) = cos(rw−π/4)）。
- **両窓端単一交叉** [K2749 追補⑥・PROVED・全 j ≥ 1・s=2 member]:
  linger r = j+2 の h_lo は k について単一交叉（h_lo(j+2) < 0 ⟺ k < k*_death、
  実数交叉の floor が整数死 K2750 で 12/12）、h_hi は単一交叉
  （h_hi(j+2) > 0 ⟺ k > k_off(j,2)）。
- **順序** [K2750 (a)・PROVED・全称]: k_off(j,2) < k_death(j)。
- j = 0: h_hi(2) > 0 は全 valid k（交叉は実数 k* = 4 < 5 = 最小 valid k。
  G_j 因数分解 §5 で独立に確認）、h_lo(2) は k = 7.6 付近で単一交叉
  （bclose.js mode [7]: k ≤ 10⁵ で符号変化 1 回・h_lo(2) < 0 ⟺ k ≤ 7）。

## 1. 補題 A（GATE）[PROVED・全称]

**h_hi(r) > 0 ⟹ j+2 ≤ r ≤ k−j−3。**

証明: r ≤ j+1 なら LEFT-GATE（j=0 は h_hi ≤ 0）で h_hi(r) > 0 に反する。
よって r ≥ j+2。MIRROR で h_hi(k−1−r) = h_hi(r) > 0 ⟹ 同様に k−1−r ≥ j+2、
すなわち r ≤ k−j−3。∎

（機械 mode [1]: j=0..30・k ≤ 300・全 r で違反 0。j=0 の r ∈ {1, k−2} は
h_hi ≡ 0（flicker の MIRROR 像）で浮動小数点ノイズ ≤ 2.2e-16 のみ。）

## 2. 補題 B（FULL-INTERVAL）[PROVED・全称]

**h_hi(j+2) > 0 ならば h_hi(r) > 0 が全 r ∈ [j+2, k−j−3] で成立。**

証明: (j+2)w ≤ π/4 ⟺ 4(j+2) ≤ 2k−2 ⟺ k ≥ 2j+5（validity そのもの）。
r ∈ [j+2, (k−1)/2] では rw−π/4 ∈ [(j+2)w−π/4, 0] ⊆ [−π/4, 0] で cos は
単調増加 ⟹ cos(rw−π/4) ≥ cos((j+2)w−π/4) > T_hi。
r ∈ [(k−1)/2, k−j−3] では MIRROR で左半分に帰着。∎

h_hi(j+2) > 0 ⟺ k > k_off(j,2)（追補⑥・単一交叉）なので、
**k > k_off(j,2) で h_hi は区間 [j+2, k−j−3] 全体で正**。
（機械 mode [2]: j=0..20・k ≤ 600・違反 0。）

## 3. 補題 C（H-LO-STRUCTURE）[PROVED・全称]

(i) **T_lo > √2/2**: cos(2u−π/4) = cos(π/4−2u) > √2/2（0 < 2u < π/4 ⟺ k ≥ 3）。
第 2 項は非負: (j+2)u+π/4 ∈ (π/4, π/2]（(j+2)u ≤ π/4 ⟺ k ≥ j+3）で
sin > 0、(2j+1)u/2 ∈ [0, π/4]（⟺ k ≥ j+2）で sin ≥ 0。∎

(ii) **{r ∈ [0,k]: h_lo(r) < 0} は [0, r1] ∪ [r2, k] 型（または全域）**:
2ru−π/4 は r ∈ [0,k] で [−π/4, π/4+3u/2] を動き、cos(2ru−π/4) は
2ru = π/4（r ≈ (4k−3)/8）でただ一度ピークを持つ単峰関数。
T_lo ≥ 1 なら全域（2ru = π/4 は整数 r を持たない: (4k−3)/8 ∉ ℤ なので
cos(2ru−π/4) < 1 が全整数 r で厳密成立）。
√2/2 < T_lo < 1 なら水平集合は両端から連続な 2 区間。∎

（機械 mode [3]: j=0..20・k ≤ 600 で T_lo > √2/2 違反 0・穴なし違反 0。
T_lo ≥ 1 のケースは 553 ペア（いずれも小 k 側）。）

## 4. 補題 D（ARM-DOMINANCE）[新恒等式・PROVED・全称]

**h_lo(k−j−3) − h_lo(j+2) = 2 sin(u/4) sin(π/4 − (2j+17/4)u)。**

特に **k ≥ 2j+6 なら h_lo(k−j−3) > h_lo(j+2) が厳密に成立**
（k = 2j+5 では arm = linger 同一メンバーで両辺 0）。
MIRROR（θ_hi 側・h_hi の対称性）の θ_lo 側対応物であり、
「右腕は linger より長生きできない」ことの代数的正体。

証明: T_lo は r 非依存なので差は cos 項のみ。
2ku = π/2+3u/2（K2753）より
angle_arm := 2(k−j−3)u−π/4 = π/4−(2j+9/2)u、
angle_linger := 2(j+2)u−π/4。
(angle_arm+angle_linger)/2 = −u/4、
(angle_arm−angle_linger)/2 = π/4−(2j+17/4)u。
積和公式 cos A − cos B = −2sin((A+B)/2)sin((A−B)/2) で直ちに従う。
符号: sin(u/4) > 0。π/4−(2j+17/4)u > 0 ⟺ 8j+17 < 4k−3 ⟺ k ≥ 2j+6
（k = 2j+5 で = 0）。∎

（機械 mode [0]: j=0..40・k ≤ 400 + 大 k サンプルで恒等式残差 3.0e-16、
k ≥ 2j+6 で違反 0・最小差 4.2e-5、k = 2j+5 で両辺 0。）

## 5. 補題 E（LIFE-REDUCTION）[PROVED・全称]

**k > k_off(j,2) において: F_j はレベル k に ep− 条件付きメンバーを持つ
⟺ h_lo(j+2) < 0（linger が条件付き）。**

証明 (⟸): h_lo(j+2) < 0 と h_hi(j+2) > 0（補題 B・k > k_off）で
linger 自身が条件付き。∎

証明 (⟹): 条件付き r があれば補題 A で r ∈ [j+2, k−j−3]。
h_lo(j+2) < 0 なら完了。そうでないと仮定する（h_lo(j+2) ≥ 0）。
- T_lo ≥ 1 なら補題 C(ii) で h_lo(j+2) < 0 となり矛盾。
- よって √2/2 < T_lo < 1 で h_lo < 0 集合は [0, r1] ∪ [r2, k]。
  - r ≤ r1（左側）なら j+2 ≤ r ≤ r1 ⟹ j+2 ∈ [0, r1] ⟹ h_lo(j+2) < 0。矛盾。
  - r ≥ r2（右側）なら r2 ≤ r ≤ k−j−3 ⟹ k−j−3 ∈ [r2, k] ⟹
    h_lo(k−j−3) < 0。k = 2j+5 なら r = j+2 = k−j−3 なので
    h_lo(j+2) ≥ 0 と直接矛盾。k ≥ 2j+6 なら ARM-DOMINANCE で
    h_lo(j+2) < h_lo(k−j−3) < 0。矛盾。∎

（機械 mode [4]: j=0..20・k ≤ 1500・k > k_off 全 (j,k) で違反 0。）

**系（家族の最後は常に linger）**: k > k_off(j,2) では生存 ⟺ linger 生存。
k ≤ k_off(j,2) < k_death(j) の条件付きはすべて k_death(j) 未満。
よって family maxK = linger maxK = k_death(j)。
K2753 census の「家族の最後は常に linger（開始済み j 全て）」[COMPUTED] が
全称定理に昇格。

## 6. 定理 F（(b)-CLOSE）[PROVED・全称]

**全 j ≥ 0・全 k > k_death(j) で、F_j の ep− 条件付きメンバーは存在しない。
すなわち F_j の ep− 生涯は有限区間 [2j+5, k_death(j)] に含まれ、死は永久。**

証明: k_death(j) > k_off(j,2)（K2750 (a)・全称。j=0 は 7 > 4）。
k > k_death(j) ⟹ k > k_off(j,2) なので補題 E が適用でき、
生存 ⟺ h_lo(j+2) < 0。linger の h_lo 単一交叉（追補⑥・j ≥ 1 PROVED。
j = 0 は mode [7] で k ≤ 10⁵ 単一交叉 + K2749 追補⑥と同じ R1 凹性評価が
j = 0 でも (log R1)″ ≤ −7.3 < 0 を与える）より
h_lo(j+2) < 0 ⟺ k ≤ k_death(j)。よって k > k_death(j) では
h_lo(j+2) ≥ 0 ⟹ 死亡。∎

これが **K2749 未解決 (b) の全称クローズ**。
有限検証（追補⑪: j=0..12・k ≤ 1000）は本証明で全 k・全 j に昇格。
（機械 mode [5]: j=0..20・k ≤ 1600・22,291 (j,k) ペアで条件付き 0 件。）

## 7. 補足: G_j 因数分解（k_off 交叉の独立再導出と閉形式）

**T_hi − cos((j+2)w−π/4) = √2(cos(w/2)+sin(w/2))·G_j(w)、
G_j(w) = √2cos(π/4+w/2) − cos((2j+3)w/2)。**

導出: 積和公式のみ（§4 と同型の計算）。G_j(0) = 0, G_j′(0) = −1/2、
G_j″(w) = −(√2/4)cos(π/4+w/2) + ((2j+3)²/4)cos((2j+3)w/2)。
valid 範囲 w ≤ π/(4j+8) では (2j+3)w/2 ≤ 3π/16 なので
cos((2j+3)w/2) ≥ cos(3π/16) > 4/5、よって
G_j″ ≥ (9/4)(4/5) − √2/4 ≥ 9/5 − 9/20 = 27/20 > 0（有理数評価のみ）。
G_j は厳密凸・G_j(0) = 0・G_j′(0) < 0 ⟹ 交叉は高々 1 回
（h_hi(j+2) > 0 ⟺ w < w*(j) ⟺ k > k*(j)）— 追補⑥ R2 の
log 凹性による単一交叉の独立な再導出。経験閉形式:
**k_off(j,2) ≈ π(2j+3)²/8 + 1**（j=1..20 で整数表と ±0.52 一致・
mode [6] 20/20 表一致は別途厳密）。

## 補題 G（PAIR-DOMINANCE・s 一般化）[PROVED・全称]

ARM-DOMINANCE（§4・s=2 の場合）の s 一般化。s ≥ 2・k ≥ 2j+2s+2
（両メンバー valid・r2 が r1 の厳密右）に対して:

    h_lo(k−j−s−1) − h_lo(j+s) = 2 sin(u/4) sin((k−2j−2s−1)u) > 0
    h_hi(k−j−s−1) = h_hi(j+s)   （MIRROR 対: k−1−(k−j−s−1) = j+s）

証明: §4 と同じ計算の一般形。(a1+a2)/2 = (r1+r2)u−π/4、
r1+r2 = (j+s)+(k−j−s−1) = k−1、(k−1)u = π/4−u/4（2ku = π/2+3u/2 より）
⟹ (a1+a2)/2 = −u/4。(a2−a1)/2 = (r2−r1)u = (k−2j−2s−1)u。
符号: sin(u/4) > 0・0 < (k−2j−2s−1)u ≤ (k−5)u < ku = π/4+3u/4 < π
（s ≥ 2 ⟹ 2j+2s+1 ≥ 5）。∎

**系: 右メンバー (c = j+s+1) が条件付きなら左メンバー (s) も条件付き**
（h_lo(r2) > h_lo(r1) かつ h_hi 相等）。右側の条件付き構造は項ごとに
左側の鏡像に従属し、「右腕は c = j+3 ちょうど」（s=2 ペア）・
右側の最後 ≤ 左側の最後 = linger が一般 s でも構造化される。
k < 2j+2s+1 では r1/r2 の左右が入れ替わる（ペアの交叉）ので
定理条件は k ≥ 2j+2s+2 が本質。

（機械 mode [9]: j=0..20・s=2..6・k ≤ 600・59,955 ペアで恒等式残差
3.0e-16・MIRROR 相等 2.2e-16・正値違反 0・含意違反 0。）

## 8. エピステミック状態

- 補題 A–E・定理 F: [PROVED・全称・初等変形のみ]。使用部品はすべて
  repo 内 PROVED（PHASE-EXACT・edge-sign・LEFT-GATE・MIRROR・追補⑥・K2750 (a)）。
- j = 0 の linger h_lo 単一交叉のみ機械検証（k ≤ 10⁵・符号変化 1 回）+
  同一の R1 凹性評価の j=0 適用。j ≥ 1 は追補⑥で全称 PROVED 済み。
- k_off/k_death の閉形式は [ASYMPTOTIC]（±0.5 級の O(1) 揺れ・floor(k*) は 20/20）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。
