---
id: K2753
title: "定理 ep− 条件付きの2余弦不等式再定式化 (PHASE-EXACT) と LEFT-GATE・死後符号構造 [PROVED]: (1) **恒等式 (A)/(B)** [PROVED・全称・機械 1.11e-15/1.06e-15] — h_r(θ_lo)/√2 = cos(2ru−π/4)−cos(2u−π/4)−2sin((j+2)u+π/4)sin((2j+1)u/2)・h_r(θ_hi)/√2 = cos(rw−π/4)−cos(w−π/4)−2sin((j+2)w/2+π/4)sin(jw/2)（u = π/(4k−3)・w = π/(2k−2)・θ_hi = w/2・K2749 追補⑤積形式の積和公式変形・g(x) = √2cos(x−π/4)・f(π/2−y) = √2cos(y+π/4)・2ku = π/2+3u/2・kw = π/2+w による直接導出）。(2) **PHASE-EXACT** [PROVED・全称] — member (j,k,r) が ep− 条件付き ⟺ cos(2ru−π/4) < T_lo かつ cos(rw−π/4) > T_hi（T_lo = cos(2u−π/4)+2sin((j+2)u+π/4)sin((2j+1)u/2)・T_hi = cos(w−π/4)+2sin((j+2)w/2+π/4)sin(jw/2)・いずれも r 非依存・K2750 M− と合わせ F_j の ep− 条件付き全体が2閾値に対する余弦不等式対に帰着・census 489544 member-eval 不一致 0・退化 (0,1) 除外・T_lo > T_hi は census j≤10 k≤300 min 1.86e-3 + 漸近 √2π/(8k))。(3) **LEFT-GATE 補題** [PROVED・全称・1行] — T_hi−cos((j+1)w−π/4) = 2√2sin(jw/2)sin((j+2)w/2) > 0 (j ≥ 1・(j+2)w/2 ≤ π/4) ⟹ r ≤ j+1 の全 valid メンバーで h_hi < 0（s ≤ 1 は決して ep− 条件付きにならない・K2749 追補⑦ s=1 ep− 非条件のクリーンレンジなし一行再導出・j = 0 は右辺 ≡ 0 で退化 flicker h_hi(1) ≡ 0 をちょうど再現・機械 3.33e-16・帰結違反 0）。(4) **大 k 符号構造法則** [COMPUTED] — h_lo<0 ⟺ r ≤ j+1 ∨ c = k−r ≤ j+1・h_hi>0 ⟺ r ≥ j+2 ∧ c ≥ j+3 が j=0..6・k ∈ {10⁴,10⁵,10⁶}（全 valid メンバー）および k ∈ (k_death(j),1000]・j=0..12 の全 k で完全成立 ⟹ その範囲の条件付きはゼロ（K2749 未解決 (b) の有限検証を j=3,5・k≤300 から j=0..12・k≤1000 に拡張・2符号集合は disjoint・隙間 c=j+2 は除外メンバー・r=j+1 は LEFT-GATE）。(5) **閉じ込め census** [COMPUTED・j=0..30・k≤600] — 条件付きは左（r ≤ k/2）s ≤ 2j+5（鋭い曲線 s_max(j) = j+3+round(j/5) が j=0..30 に一致）・右 c ≤ 3j+5（c_max(j) = 2j+3+⌊(j−1)/5⌋ が j=1..30 で正確一致）・非コア（{j+2, k−j−3} 外）の最後の出現 K2(j) は j=2..21 で s=3 メンバーの死（K2749 追補④ k_death(j,3) 漸近 ±1.5）・j=26..28 では s=3 の ep− interval 開始が k_off(j,3) > 600 に遅く（初観測・拡張走査で interval は (600, k_death(j,3)±1.5] に実際に存在）範囲内最後は s=4（k_death(j,4) ±3.5）・家族の最後は常に linger r=j+2（開始済み j 全て）・sliver 位相窓幅はメンバー単位で → 1/2（各遷移線に高々1本・「右腕は c=j+3 ちょうど」（K2749 追補⑧）の機構の第一原理導出）。"
kind: proposition
status: proved
aliases:
- phase-exact
- left-gate
- epminus-confine
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2749
  note: 追補⑤の積形式を単一余弦形へ変形（(A)/(B)）し、未解決 (b)「死後の内部根不在の全称化」に構造的入口を与える。PHASE-EXACT で条件付き判定が r 非依存の2閾値の余弦不等式対に帰着。LEFT-GATE は追補⑦の s=1 ep− 非条件のクリーンレンジなし一行再導出。(b) の有限検証を j=0..12・k≤1000 に拡張。k_off(j,3) > 600 (j=26..28) の初観測は追補④の一般 s 構造に接続
- type: extends
  target: K2750
  note: 系 E−（edge-sign 判定・M− 単調性・全称）を PHASE-EXACT の前提として使用。大 k 符号構造法則は M− と合わせ死後条件付きゼロを導く
- type: related
  target: K2752
  note: sliver 位相窓幅 → 1/2 メンバーが「各遷移線に高々1本の条件付き」（ep+ band の BAND-NEG・右腕 c=j+3 ちょうど）の ep− 側統一機構
- type: related
  target: K2748
  note: k_off(j,3) > 600 (j ≥ 26) の初観測が ep+ 側 k_last 構造（追補②）との対応の入口
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j = {+g_{2r}+f_{2k−4−2j}}・ep− 窓と box の定義・famdrift.js 規約）
- type: related
  target: K2754
  note: T_lo > T_hi の全称証明（次課題1 クローズ・PHASE-GAP 分解・定量下界 D > (19093/5250)δ）
- type: related
  target: K2755
  note: 次課題2 の目的（(b) の全称化）をクローズ（ARM-DOMINANCE + LIFE-REDUCTION・0130z）。「家族の最後は常に linger」が本 item の census [COMPUTED] から全称定理に昇格
- type: related
  target: K2756
  note: 次課題4（c_max 閉形式の導出）を実質クローズ（0140z・WINDOW-HOLE 分解 + 交点還元）。census の閉形式 c_max = 2j+3+⌊(j−1)/5⌋ は j=31,36,41,46,51,56,57 で反例と判明（本 item の (5) は j≤30 のフィット）。出生 k_birth = K_hi（T_hi=1 交点）と s_max/c_max の交点還元が機構
artifacts:
- path: research/experiments/epminus-confine-0100z-20261221/README.md
  role: writeup
  note: PHASE-EXACT・LEFT-GATE・符号構造法則・閉じ込め census の結果概要とエピステミック状態
- path: research/experiments/epminus-confine-0100z-20261221/PROOF.md
  role: proof
  note: (A)/(B)・PHASE-EXACT・LEFT-GATE の手証明（初等変形のみ・各ステップの機械検証指示つき）と次課題
- path: research/experiments/epminus-confine-0100z-20261221/confine.js
  role: verification-script
  note: モード [0]〜[6]: 恒等式・PHASE-EXACT 等価 census・閉じ込め census（K2・s=3 anomaly・s_max/c_max 曲線）・漸近と sliver・死後符号構造+直接 (b) 拡張・死テーブル+tail・LEFT-GATE
- path: research/experiments/epminus-confine-0100z-20261221/outputs/confine-results.txt
  role: verification-output
  note: 最終実行の出力（16 OK・違反 0・2 回実行で byte 一致・決定的）
---

## 概要

K2749 未解決 (b)「死後の内部根不在の全称化」への構造的入口として、ep− の両窓端値
を単一余弦の形に落とし、条件付き判定を r についての2つの明示的な余弦不等式
（r 非依存の閾値 T_lo, T_hi）に再定式化した。あわせて LEFT-GATE 補題（s ≤ 1 の
全メンバーが h_hi < 0・全称1行証明）、大 k 符号構造法則（死後の条件付きゼロの
構造的原因）、閉じ込め census（左右の線形閉じ込めと s_max/c_max の経験閉形式）を得た。

## 恒等式 (A)/(B) [PROVED]

θ_lo = u = π/(4k−3) では 2ku = π/2+3u/2・fi·u = π/2−(4j+5)u/2、
θ_hi = w/2（w = π/(2k−2)）では kw = π/2+w・fi·w/2 = π/2−(j+1)w。
g(x) = √2cos(x−π/4)・f(π/2−y) = √2cos(y+π/4) で各原子を単一余弦に変換し、
j 項を積和公式 cos X−cos Y = −2sin((X+Y)/2)sin((X−Y)/2) でまとめると:

    (A) h_r(θ_lo)/√2 = cos(2ru−π/4) − cos(2u−π/4)
                      − 2 sin((j+2)u+π/4) sin((2j+1)u/2)
    (B) h_r(θ_hi)/√2 = cos(rw−π/4) − cos(w−π/4)
                      − 2 sin((j+2)w/2+π/4) sin(jw/2)

K2749 追補⑤の積形式（PROVED）と等価（純代数）。機械 1.11e-15/1.06e-15。

## PHASE-EXACT [PROVED]

T_lo := cos(2u−π/4)+2sin((j+2)u+π/4)sin((2j+1)u/2)・
T_hi := cos(w−π/4)+2sin((j+2)w/2+π/4)sin(jw/2)（いずれも r 非依存）とすると

    条件付き ⟺ cos(2ru−π/4) < T_lo かつ cos(rw−π/4) > T_hi

（K2750 M− により edge-sign ⟺ 条件付き）。census 489544 member-eval・不一致 0。
T_lo > T_hi は census で常に正（min 1.86e-3）・漸近 T_lo−T_hi ~ √2π/(8k)。
T_lo−√2/2 ~ √2u(2j+3)/2・T_hi−√2/2 ~ √2w(j+1)/2（k=10⁶ で比 1.000005）。
両方を満たす位相窓（sliver）の幅はメンバー単位で → 1/2：各遷移線
（2ru ≈ π/2・rw ≈ π/2）に高々1本のメンバーしか掛からない。これが
「右腕は c = j+3 ちょうど」（K2749 追補⑧）の機構の第一原理からの導出。

## LEFT-GATE 補題 [PROVED・全称]

    T_hi − cos((j+1)w−π/4) = 2√2 sin(jw/2) sin((j+2)w/2)

j ≥ 1・k ≥ j+3 では右辺 > 0（(j+2)w/2 ≤ π/4）⟹ cos((j+1)w−π/4) < T_hi。
r ≤ j+1 では |rw−π/4| ≥ |(j+1)w−π/4| より cos(rw−π/4) ≤ cos((j+1)w−π/4) < T_hi
⟹ **h_hi(r) < 0（全 r ≤ j+1・全称）**。s ≤ 1 のメンバーは j ≥ 1 で決して
ep− 条件付きにならない（K2749 追補⑦の s=1 ep− 非条件の、クリーンレンジなしの
一行再導出）。j = 0 では右辺 ≡ 0 で h_hi(1) ≡ 0（退化 flicker・K2752
FLICKER-CLOSE の境界ケース）がちょうど再現。機械: 恒等式 3.33e-16・帰結違反 0。

## 大 k 符号構造法則 [COMPUTED]

    h_lo < 0 ⟺ r ≤ j+1 または c ≤ j+1
    h_hi > 0 ⟺ r ≥ j+2 かつ c ≥ j+3

が (i) j=0..6・k ∈ {10⁴,10⁵,10⁶}（全 valid メンバー・端点で厳密）、
(ii) **k ∈ (k_death(j), 1000]・j = 0..12 の全 k** で完全成立。2つの符号集合は
disjoint（隙間の c = j+2 は除外メンバー 2r = fi・r = j+1 は LEFT-GATE で h_hi < 0）
⟹ その範囲の条件付きメンバーはゼロ。**K2749 未解決 (b) の有限検証を
j=3,5・k ≤ 300 から j=0..12・k ≤ 1000 に拡張**（構造的な原因つき）。
死テーブル（K2749）との一致と +120 tail 空も再確認。

## 閉じ込め census [COMPUTED・j=0..30・k ≤ 600]

- 左側（r ≤ k/2）: s = r−j ≤ 2j+5。鋭い曲線は s_max(j) = j+3+round(j/5)
  （j=0..30 に一致・~1.2j+3）。
- 右側: c ≤ 3j+5。鋭い曲線は **c_max(j) = 2j+3+⌊(j−1)/5⌋（j=1..30 で正確一致）**
  （0140z 追補: この閉形式は j=31 で反例・K2756 が T_lo=1 交点への還元で修正）。
- 非コア（{j+2, k−j−3} 外）の最後の出現 K2(j) は j=2..21 で s=3 メンバーの死
  （K2749 追補④ k_death(j,3) 漸近式 ±1.5）。
- j=26..28 では s=3 の ep− interval の開始が k_off(j,3) > 600 に遅い
  （**初観測**: k_off(j,3) の j 増大による遅れ）。範囲内の最後の非コアは s=4
  （k_death(j,4) ±3.5）。拡張走査で s=3 の interval は (600, k_death(j,3)±1.5]
  に実際に存在し一般 s 死の漸近式を追加検証。
- 家族の最後は常に linger r=j+2（開始済みの全 j で family maxK = linger maxK）。

## エピステミック状態

- (A)/(B)・PHASE-EXACT・LEFT-GATE は全称 PROVED（初等変形のみ・機械は補助確認）。
- T_lo > T_hi は [PROVED・全称]（2026-12-21 0110z に K2754 で昇格・PHASE-GAP 分解）。
- 符号構造法則・閉じ込め曲線・K2 一致は有限計算 [COMPUTED]。
- k_death(j,s) 漸近式自体は K2749 の [ASYMPTOTIC]（本 item は有限確認の拡張）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## 追補（2026-12-21 0110z・K2754）: T_lo > T_hi 全称証明 [PROVED]

次課題1 を K2754 がクローズ。m := k−j−2・δ := t−u = π/((4k−4)(4k−3)) とおくと
D := T_lo−T_hi = 2[c1·sin(kδ)+c2·sin(mδ)−c3·sin(δ)]（PHASE-GAP 分解・
c1 = cos(π/4−(3/4)u−t) ∈ [√2/2,1]・c2 = cos(π/4−m(u+t)) ∈ [√2/2,1]・
c3 = sin(π/4−(u+t)) ∈ (0,√2/2)）に完全分解し、k ≥ 3・0 ≤ j ≤ k−3 で
D > (19093/5250)δ ≈ 3.6368δ > 0 [PROVED・全称・初等三角のみ]。
全寄与が δ の定数倍（kδ・mδ・δ）になるため k+m ≥ 4 の粗い評価で全域正。
sliver 位相窓（幅 → 1/2）と「右腕は c = j+3 ちょうど」（K2749 追補⑧）の
機構記述が全称基盤を得た。系 [ASYMPTOTIC]:
D/δ → √2k+2m·cos(π/4−(m/k)(π/2))−√2（j=0: √2π/(8k) = 本 item の漸近と一致・
j=k−3: √2π/(16k) 全域最小・j~k/2: c2 → 1 で plateau 比 1.138 の正体）。
次課題2（符号構造法則の全称化）は PHASE-EXACT の r 依存余弦と閾値の分離を
そのまま使う（K2754 §次課題）。

## 追補（2026-12-21 0130z・K2755）: (b) 全称クローズ [PROVED]

次課題2 の目的（(b) の全称化）を K2755 がクローズ。新恒等式 ARM-DOMINANCE
（h_lo(k−j−3)−h_lo(j+2) = 2sin(u/4)sin(π/4−(2j+17/4)u) > 0・MIRROR の θ_lo 側
対応物）により右腕は linger より長生きできず、GATE + FULL-INTERVAL +
H-LO-STRUCTURE の組立で k > k_off(j,2) の生存が linger 1 体の h_lo 符号に帰着
（LIFE-REDUCTION）。追補⑥（K2749）の linger h_lo 単一交叉と K2750 (a) の順序で
全 j ≥ 0・全 k > k_death(j) の条件付きゼロが全称導出された。符号構造法則の
k ≥ K(j) 証明は (b) には不要と判明（法則自体は独立課題）。「家族の最後は
常に linger」は本追補で [COMPUTED] → [PROVED・全称] に昇格。

## 追補（2026-12-21 0140z・K2756）: c_max/s_max の交点還元と census 閉形式の反例

次課題4 を K2756 が実質クローズ。PHASE-EXACT の条件付き位置集合が
**WINDOW-HOLE 分解**（W_hi \ H・W_hi = h_hi > 0 の単一区間・中心は鏡映中心
(k−1)/2・H = h_lo ≥ 0 の閉区間 hole・hole は常に中心を跨ぐ）で完全記述され、
出生は **k_birth(j) = K_hi(j)**（T_hi = 1 の交点・j=0..60 で 60/60）、
両側最大値は **c_max(j) = ⌈K_lo′/2⌉−1・s_max(j) = ⌊K_lo′/2⌋−j**
（K_lo′ = max{k: T_lo > 1}・T_lo = 1 の交点）に還元された。
**本 item (5) の census 閉形式 c_max(j) = 2j+3+⌊(j−1)/5⌋ は j=31,36,41,46,51,56,57
で反例**（実際は 1 小さい・j ≤ 30 のフィットに過ぎなかった）、
s_max(j) = j+3+round(j/5) も j=18,23,28 の round タイで不一致。
正しい生成則は K_lo′ 交点（K2756 §6）。K2755 の生涯窓 [K_hi, k_death] の
小 k 端（出生）が K_hi で、LIFE-REDUCTION の k > k_off(j,2) 前提と補完し合う。

## 次課題

1. ~~T_lo > T_hi の全称証明~~ クローズ（K2754・PHASE-GAP 分解・定量下界 D > (19093/5250)δ）。
2. ~~符号構造法則の k ≥ K(j) 全称証明~~ [(b) の目的は K2755 で別経路により達成
   （0130z・ARM-DOMINANCE + LIFE-REDUCTION: k > k_off(j,2) で生存 ⟺ linger の
   h_lo < 0・法則の全体証明は不要と判明）。法則自体の全称化は独立課題として
   残存（(b) クローズ後は情報価値低）]。
3. k_off(j,s) の増大の定式化（K2748 k_last と接続・j=26 で s=3 開始 > 600）。
4. ~~c_max(j) = 2j+3+⌊(j−1)/5⌋ の導出~~ [実質クローズ（K2756・0140z）:
   機構は解明（WINDOW-HOLE 分解・出生 = T_hi=1 交点 K_hi・最大 = T_lo=1 交点
   K_lo′ への還元 c_max = ⌈K_lo′/2⌉−1・s_max = ⌊K_lo′/2⌋−j）したが
   **閉形式自体は反例で否定**（j=31,36,41,46,51,56,57 で実際は 1 小さい。
   正しい生成則は K_lo′ = 4j+7+2⌊(j−1)/5⌋+e(j)・e ∈ {−1,0,1}・e=−1 初出 j=31）。
   残る全称化ギャップ3点は K2756 次課題へ（window-cover 全称・上界等号の全称・
   e(j) の規則）]。
