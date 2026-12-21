# PROOF — ep− 条件付きの2余弦不等式再定式化 (PHASE-EXACT) と死後符号構造・LEFT-GATE

Session: 0100z 2026-12-21 (fast lane s11)。規約は K2701/K2749/K2750 に従う:
g(x) = cos x + sin x = √2 cos(x−π/4)・f(x) = sin x − cos x・fi = 2k−4−2j・
ep− 窓 θ ∈ (π/(4k−3), π/(4k−4))・box = g(2θ)+g(2kθ)・
u = π/(4k−3)・w = π/(2k−2)・θ_hi = w/2・
h = g(2rθ)+f(fiθ)−box・conditional ⟺ 内部根 ⟺ h_lo < 0 < h_hi（K2750 M−・全称）。

## 恒等式 (A)/(B) [PROVED・純代数・機械 1.11e-15 / 1.06e-15]

θ_lo = u では 2ku = π/2+3u/2（2k = (4k−3+3)/2）・fi·u = π/2−(4j+5)u/2 なので

- g(2ru) = √2 cos(2ru−π/4)
- f(fi·u) = √2 cos((4j+5)u/2+π/4)　（f(π/2−y) = cos y−sin y = √2 cos(y+π/4)）
- g(2u) = √2 cos(2u−π/4)
- g(2ku) = √2 cos(3u/2+π/4)

θ_hi = w/2 では kw = π/2+w（k = (k−1)+1）・fi·w/2 = π/2−(j+1)w なので

- g(rw) = √2 cos(rw−π/4)
- f(fi·w/2) = √2 cos((j+1)w+π/4)
- g(w) = √2 cos(w−π/4)
- g(kw) = √2 cos(w+π/4)

積和公式 cos X − cos Y = −2 sin((X+Y)/2) sin((X−Y)/2) で j 項をまとめると:

    (A) h_r(θ_lo)/√2 = cos(2ru−π/4) − cos(2u−π/4)
                      − 2 sin((j+2)u+π/4) sin((2j+1)u/2)
    (B) h_r(θ_hi)/√2 = cos(rw−π/4) − cos(w−π/4)
                      − 2 sin((j+2)w/2+π/4) sin(jw/2)

（(A) の j 項は X = (4j+5)u/2+π/4・Y = 3u/2+π/4 ⟹ (X±Y)/2 = (j+2)u+π/4・(2j+1)u/2。
(B) の j 項は X = (j+1)w+π/4・Y = w+π/4 ⟹ (X±Y)/2 = (j+2)w/2+π/4・jw/2。）
K2749 追補⑤の積形式（PROVED）から積和公式でも同値。機械検証 mode[0]。

## PHASE-EXACT [PROVED・(A)+(B) の直接の系]

    T_lo := cos(2u−π/4) + 2 sin((j+2)u+π/4) sin((2j+1)u/2)
    T_hi := cos(w−π/4) + 2 sin((j+2)w/2+π/4) sin(jw/2)

とおくと（いずれも r 非依存）:

    h_lo < 0 ⟺ cos(2ru−π/4) < T_lo
    h_hi > 0 ⟺ cos(rw−π/4) > T_hi

よって **member (j,k,r) が ep− 条件付き ⟺ cos(2ru−π/4) < T_lo かつ cos(rw−π/4) > T_hi**
（M− により edge-sign ⟺ 条件付き）。F_j の ep− 条件付きの全体が、
√2/2+O(j/k) 近傍の2つの (j,k) 依存閾値に対する r の単一余弦不等式対に帰着する。
機械: 489544 member-eval・不一致 0（退化 (0,1) は除外・FLICKER-CLOSE）。

## LEFT-GATE 補題 [PROVED・全称・1行]

    T_hi − cos((j+1)w−π/4) = 2√2 sin(jw/2) sin((j+2)w/2)

（導出: cos(w−π/4)−cos((j+1)w−π/4) = 2 sin((j+2)w/2−π/4) sin(jw/2) を T_hi の
第1項に代入し、sin(A−B)+sin(A+B) = 2 sin A cos B（A = (j+2)w/2・B = π/4）でまとめる。）
j ≥ 1・k ≥ j+3 では jw/2, (j+2)w/2 ∈ (0, π/2)（(j+2)w/2 ≤ π/4）より右辺 > 0 ⟹

- cos((j+1)w−π/4) < T_hi。r ≤ j+1 では |rw−π/4| ≥ |(j+1)w−π/4| より
  cos(rw−π/4) ≤ cos((j+1)w−π/4) < T_hi ⟹ **h_hi(r) < 0（全 r ≤ j+1・全称）**。
  よって s ≤ 1 のメンバーは j ≥ 1 で決して ep− 条付きにならない
  （K2749 追補⑦の s=1 ep− 非条件の、範囲制約なしの一行再導出）。
- j = 0 では右辺 ≡ 0 ⟹ h_hi(1) ≡ 0・退化 flicker メンバーがちょうど再現。

機械: 恒等式 3.33e-16・帰結の違反 0（j=1..12, k ≤ 300）・j=0 は |h_hi| ≤ 5.6e-16。

## 漸近構造 [ASYMPTOTIC・mode[3] で数値確認]

T_lo − √2/2 ~ √2u(2j+3)/2・T_hi − √2/2 ~ √2w(j+1)/2（k=10⁶ で比 1.000005）・
T_lo − T_hi ~ √2π/(8k) > 0（census: 常に正・min 1.86e-3）。両不等式を満たす位相窓
(sliver) の幅は (α_hi−α_lo) ~ π/(4k) ⟹ メンバー単位で (α_hi−α_lo)/w → **1/2**。
各遷移線（rw ≈ π/2・2ru ≈ π/2）に高々1本のメンバーしか掛からない。
これが「右腕は c = j+3 ちょうど」（K2749 追補⑧）の機構の第一原理からの導出になる。

## 大 k 符号構造法則 [COMPUTED]

    h_lo < 0 ⟺ r ≤ j+1 または c = k−r ≤ j+1
    h_hi > 0 ⟺ r ≥ j+2 かつ c ≥ j+3

が j=0..6・k ∈ {10⁴, 10⁵, 10⁶} で完全成立（全 valid メンバー・端点で厳密に）。
さらに **k ∈ (k_death(j), 1000]・j = 0..12 の全 k でも完全成立** ⟹ その範囲の
条件付きメンバーはゼロ（M− と合わせ、未解決 (b)「死後の内部根不在」の有限検証を
j=3,5・k ≤ 300 から j=0..12・k ≤ 1000 に拡張）。2つの符号集合は disjoint で、
隙間 c = j+2 は除外メンバー（2r = fi）・r = j+1 は LEFT-GATE で h_hi < 0。

## 閉じ込め census [COMPUTED・j=0..30, k ≤ 600]

条件付きメンバーは左側（r ≤ k/2）では s = r−j ≤ 2j+5（鋭い曲線は ~1.2j+3・
実測 s_max(j) = j+3+round(j/5) が j=0..30 に一致）、右側（r > k/2）では
c ≤ 3j+5（鋭い曲線は **c_max(j) = 2j+3+⌊(j−1)/5⌋ が j=1..30 で正確に一致**）。
非コア（{j+2, k−j−3} 外）の最後の出現 K2(j) は j=2..21 では s=3 メンバーの死
（K2749 追補④の k_death(j,3) 漸近式 ±1.5）。j=26..28 では s=3 の ep− interval
の開始が k_off(j,3) > 600 に遅れ、範囲内の最後の非コアは s=4（k_death(j,4) ±3.5）・
拡張走査で s=3 の interval は (600, k_death(j,3)±1.5] に実際に存在。
家族の最後は常に linger r=j+2（開始済みの j 全てで family maxK = linger maxK）。

## エピステミック状態

- (A)/(B)・PHASE-EXACT・LEFT-GATE は全称 PROVED（初等変形のみ・機械は補助確認）。
- T_lo > T_hi は census（j ≤ 10, k ≤ 300）+ 漸近論証 [COMPUTED+ASYMPTOTIC]（全称証明は次課題）。
- 符号構造法則・閉じ込め曲線・K2 の一致は有限計算 [COMPUTED]。
- k_death(j,s) 漸近式自体は K2749 の [ASYMPTOTIC]（本 kit はその有限確認を拡張）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## 次課題

1. T_lo > T_hi の全称証明（有理数評価・BAND-NEG 流）。
2. 符号構造法則の k ≥ K(j) 全称証明（一様誤差評価）。LEFT-GATE は左端 h_hi 側の
   全称を既にカバー。残るは (i) r ≥ j+3 での h_hi > 0、(ii) c ≥ j+2 側の h_lo ≥ 0・
   c ≤ j+1 の h_lo < 0、(iii) r = j+2 の h_lo の単一交叉（追補⑥で PROVED 済み）。
   これらと linger 死・腕死の順序（K2751）が揃えば (b) が全称クローズ。
3. k_off(j,s) の増大（j=26 で s=3 の開始 > 600）の定式化（K2748 の k_last と接続）。
4. c_max(j) = 2j+3+⌊(j−1)/5⌋ の導出（右側の閉じ込め曲線の閉形式）。
