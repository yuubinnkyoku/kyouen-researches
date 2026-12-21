# PROOF: CROSSING-REDUCTION ギャップ(b)の鋭化と c_max(j) の反例 (K2758)

famlane 0300z 2026-12-21。K2756 CROSSING-REDUCTION の残課題 (1)(b)
「k > K_lo′ 側で c_max が K_lo′ 値を超えないことの全称証明」に着手し、
**反例を3件発見**（j = 375, 5013, 52404）、超過条件を単一の明示的
frac near-miss イベントに完全還元した。

## §0 記法（K2753 PHASE-EXACT・K2756 と同一）

- u = π/(4k−3), w = π/(2k−2)
- T_lo(j,k) = cos(2u−π/4) + 2sin((j+2)u+π/4)sin((2j+1)u/2)
- T_hi(j,k) = cos(w−π/4) + 2sin((j+2)w/2+π/4)sin(jw/2)
- 条件付き (j,k,r) ⟺ h_lo(r) < 0 ∧ h_hi(r) > 0、
  h_lo(r) = cos(2ru−π/4)−T_lo、h_hi(r) = cos(rw−π/4)−T_hi
- 妥当域: j+2 ≤ r ≤ k−j−3、r ≠ k−j−2、k ≥ 2j+5
- c = k−r（右帯 r > k/2）、s = r−j（左帯 r ≤ k/2）
- K_hi(j) = min{k ≥ 2j+5: T_hi < 1}、K_lo′(j) = max{k: T_lo > 1}（K2756）
- K_lo′ ≥ K_hi ≥ 4j+5 [PROVED・K2757 BIRTH-UNIV + PRE-BIRTH]
- hole = [holeL, holeR]（h_lo ≥ 0 位置・T_lo ≤ 1 のとき非空）、
  W_hi = (loT, hiT)（h_hi > 0 位置・T_hi < 1 のとき非空）
- 中心跨ぎ holeL < k/2 < holeR [PROVED・K2756 §2] ⟹ 左帯条件付き = W_hi ∩ (loT, holeL)、
  右帯条件付き = W_hi ∩ (holeR, hiT)
- s_i := T_lo(K_lo′+i−1) − T_lo(K_lo′+i) > 0（単調性・K2756 §1）、
  η := T_lo(K_lo′) − 1 ∈ (0, s_1]（K_lo′ 定義より T_lo(K_lo′+1) ≤ 1）

## §1 LEMMA 1（候補局所・区間判定）[PROVED・全称 j ≥ 1]

k > K_lo′ に対し:

- **c 側超過**（妥当右帯条件付きで c ≥ ⌈K_lo′/2⌉ を実現するものが存在）
  ⟺ 整数 r ∈ I_c(k) := [j+2, k−⌈K_lo′/2⌉] ∩ (max(holeR, k/2), hiT) が存在。
- **s 側超過**（s ≥ ⌊K_lo′/2⌋−j+1）⟺ 整数 r ∈ I_s(k) := [⌊K_lo′/2⌋+1, min(⌊k/2⌋, k−j−3)] ∩ (loT, holeL) が存在。

証明: 帯分離（K2756 §2）より右帯条件付きは (holeR, hiT) ∩ 妥当域、左帯は
(loT, holeL) ∩ 妥当域。c ≥ ⌈K_lo′/2⌉ ⟺ r ≤ k−⌈K_lo′/2⌉、
s ≥ ⌊K_lo′/2⌋−j+1 ⟺ r ≥ ⌊K_lo′/2⌋+1。除外位置 r = k−j−2 は
c 側では r ≤ k−⌈K_lo′/2⌉ ≤ k−j−3（⌈K_lo′/2⌉ ≥ j+3 ⟸ K_lo′ ≥ 4j+5）、
s 側では r ≤ ⌊k/2⌋ < k−j−2（k > K_lo′ ≥ 4j+5 > 2j+4）で自動的に除外される。∎

この判定は各 (j,k) で O(1)（区間端点の整数空性）であり、diag.js は
全生存窓に対してこれを厳密に適用する（メンバー列挙と独立）。

## §2 LEMMA 2（最小オフセット候補と位相の厳密値）[PROVED・全称 j ≥ 1]

I_c(k) ≠ ∅ は k ≥ k*_c でのみ可能:
- K_lo′ 偶数: k*_c = K_lo′+1、このとき I_c(k*_c) の唯一候補 r* = (k*_c+1)/2 = K_lo′/2+1
- K_lo′ 奇数: k*_c = K_lo′+2、唯一候補 r* = (k*_c+1)/2 = (K_lo′+3)/2

I_s(k) ≠ ∅ は k ≥ k*_s でのみ可能:
- K_lo′ 偶数: k*_s = K_lo′+2、唯一候補 r_s = k*_s/2 = K_lo′/2+1
- K_lo′ 奇数: k*_s = K_lo′+1、唯一候補 r_s = k*_s/2 = (K_lo′+1)/2

最小オフセットでの位相は**厳密に**（有理恒等式・diag.js が 1e-14 で機械検証）:

| 側 | K_lo′ | k* | r* | h_lo 位相 2r*u−π/4 | h_hi 位相 r*w−π/4 |
|---|---|---|---|---|---|
| c | 偶 | K_lo′+1 | (k*+1)/2 | **7u/4** | **w** |
| c | 奇 | K_lo′+2 | (k*+1)/2 | **7u/4** | **w** |
| s | 偶 | K_lo′+2 | k*/2 | **3u/4** | **w/2** |
| s | 奇 | K_lo′+1 | k*/2 | **3u/4** | **w/2** |

（c 側: 8r* = 4k*+4、2r* = k*+1。s 側: 2r_s = k*_s、8r_s = 4k*_s−3+3。）
つまり**超過候補は鏡映中心 (k−1)/2 の直近整数**であり、
超過条件は中心直近整数での 2 余弦不等式に落ちる。∎

## §3 THEOREM（EXCEED-EVENT 還元）[PROVED（tail 条件付き）]

j ≥ 1, k > K_lo′ とする。超過が起こるのは次の場合のみ:

- **BAD_c(j)**: K_lo′ 偶数 ∧ T_lo(j, K_lo′+1) > cos(7u/4) ∧ T_hi(j, K_lo′+1) < cos(w)
  （u,w は k = K_lo′+1 で評価）このとき r* = K_lo′/2+1 が条件付きで
  c = K_lo′/2 = ⌈K_lo′/2⌉（式+1）。
- **BAD_s(j)**: K_lo′ 奇数 ∧ T_lo(j, K_lo′+1) > cos(3u/4) ∧ T_hi(j, K_lo′+1) < cos(w/2)
  このとき r_s = (K_lo′+1)/2 が条件付きで s = (K_lo′+1)/2−j = ⌊K_lo′/2⌋+1−j（式+1）。
- **TAIL(j,m)**: オフセット m ≥ 2 での明示的位相条件
  （c 側: T_lo > cos((4m+3)u/4) ∧ T_hi < cos((m+1)w/2)（偶）/ cos((4m−1)u/4) ∧ cos(mw/2)（奇）。
  s 側: ε_lo < (4m−11)u/4（偶）/ (4m−7)u/4（奇）∧ h_hi 条件）。

h_lo 側は 1−T_lo(K_lo′+1) = s_1−η ∈ [0, s_1) が O(u²) 窓
（1−cos(7u/4) ≤ 49u²/32、1−cos(3u/4) ≤ 9u²/32）に入る frac near-miss であり
**一般には防げない**。h_hi 側は 1−T_hi(K_lo′+1) ≥ dropHi ≫ 1−cos(w) が
典型的に成立（j ≤ 1000 で 500/500・min margin 1.3e-4、j ≤ 2×10⁶ で
min margin 6.3e-8 と縮小するが正）し、崩れるのは出生極限 near-miss
（K2757 の 1−T_hi ~ 1e-13 クラス）と K_lo′ = K_hi が重なる場合のみ。

## §4 LEMMA 3（step 下界による PROVED ブロック）[PROVED・全称 j ≥ 1]

dT_lo/du = 2sin(π/4−2u) + 2(j+2)cos((j+2)u+π/4)sin((2j+1)u/2)
+ (2j+1)sin((j+2)u+π/4)cos((2j+1)u/2)。

領域 k ≥ K_lo′ ≥ 4j+5（j ≥ 1）で u ≤ π/33・(j+2)u+π/4 ≤ 1.071 < π/2・
(2j+1)u/2 ≤ 0.143 より各項を下から評価し

    dT_lo/du ≥ 2sin(π/4−π/16.5) + (2j+1)·sin(π/4)·cos(0.143) ≥ 3.22

（j ≥ 1）。|du/dk| = 4u²/π より **step s(k) ≥ C·u(k+1)²、C = 4·3.22/π = 4.10**。
機械検証: 実測 min step/u² = 5.454（j=1, k=14・diag400）で定数は安全側。

1−T_lo(K_lo′+m) = Σ_{i=1}^m s_i − η ≥ (m−1)·C·u²（η ≤ s_1）。よって:

1. **c 側奇数最小オフセット（m=2, 位相 7u/4）**: (m−1)C = 4.10 > 49/32 = 1.53
   ⟹ **ブロック PROVED**（係数 2.7 倍）。
2. **s 側偶数最小オフセット（m=2, 位相 3u/4）**: 4.10 > 9/32 = 0.28
   ⟹ **ブロック PROVED**（14.6 倍）。
3. **c 側 tail（偶数・位相 (4m+3)u/4）**: (m−1)·4.10 ≥ (4m+3)²/32
   ⟺ 16m²−107.2m+140.2 ≤ 0 ⟺ m ∈ [1.7, 5.0] ⟹ **m ∈ {2,...,5} ブロック PROVED**。
4. **c 側 tail（奇数・位相 (4m−1)u/4）**: m ∈ [3, 7] ブロック PROVED。
5. **s 側 tail**: ε_lo ≤ √(2(1−T_lo)) ≤ √(8.2(m−1))·u ≥ (4m−11)u/4 は
   m ≤ 12（偶数）/ m ≤ 12（奇数・(4m−7)）で成立 ⟹ **m ≤ 12 ブロック PROVED**。
6. **j 依存拡張**: dT_lo/du ≥ (2j+1)·sin(π/4)·cos(π/8) より
   s ≥ 0.894(2j+1)u² ⟹ 28.6(2j+1)(m−1) ≥ (4m+3)² は m ≲ 3.4j まで成立。
7. **大 m 漸近**: k ≫ j で T_lo = √2/2 + √2π(j+3/2)/(4k) + O((ju)²)、
   cos((4m+3)u/4) = √2/2 + √2π(K_lo′−3/4)/(8k) + O(1/k²) より
   cos − T_lo ~ √2π(1.2j−1.5)/(4k) > 0（j ≥ 2）⟹ h_lo 側ブロック
   [PROVED・漸近]。中間帯（3.4j < m < k_death）は COMPUTED（§6）。

## §5 反例 3件 [PROVED級・60桁区間演算]

badscan.js（BAD_c/BAD_s の O(1) 事前判定・K_lo′ 二分探索）の j ≤ 2×10⁶
スキャンで BAD_c 発火 3件。全て verify375.py / verifyfires.py が 60 桁区間演算
（decimal・Machin π・Taylor 剰余評価、全誤差 ≤ 1e-50）で厳密検証:

| j | K_lo′ = K_hi | gap | witness (k, r) | c | cForm | η/s₁ | h_lo margin |
|---|---|---|---|---|---|---|---|
| 375 | 1650 | 0 | (1651, 826) | **825** | 824 | 0.99839 | +2.916749e-8 |
| 5013 | 21982 | 0 | (21983, 10992) | **10991** | 10990 | 0.99993 | +9.467518e-10 |
| 52404 | 229734 | 0 | (229735, 114868) | **114867** | 114866 | 0.999993 | +8.362797e-12 |

（h_lo margin は T_lo(K_lo′+1) − cos(7u/4) > 0・h_hi 側も全て発火
（margin 3.35e-4 / 2.52e-5 / 2.41e-6）。witness は妥始妥終・≠ 除外位置。）

- **c_max(375) = 825・c_max(5013) = 10991**: メンバー全列挙（census.js /
  census1.js・全生存窓 k ≤ 445622 / 78,999,944）で超過 witness は
  k = K_lo′+1 の r* のみと確定し、s 側超過なし・s_max = sForm。
- **c_max(52404) = 114867・s_max(52404) = 62463 = sForm**: witness は 60 桁
  検証済み。tail 側は 3 段ブロックで完全排除: m ≤ 12（定数チェーン・PROVED）・
  12 < m ≤ 3.4j（j 依存チェーン・PROVED）・m > 3.4j（中間帯）は上界
  g(k) = k − holeR(k) < ⌈K_lo′/2⌉（c 側）・holeL(k) < ⌊K_lo′/2⌋+1（s 側）の
  格子検証（tailblock.js・114 j 値・対数等間隔 201 点・k ≤ 8.6e9・
  格子単調減少・違反 0・最大は左端・マージン ≥ 42%・COMPUTED-grid）。
  g・h の単調減少の全称証明ができれば COMPUTED-grid は PROVED に昇格する。
- **結論: K2756 主結果「c_max(j) = ⌈K_lo′/2⌉−1（j ≥ 1）」は j = 375, 5013,
  52404 で反例**（いずれも +1 超過）。K2756 自身の検証範囲（j ≤ 60 mode 3・
  j = 20,25,30,35 mode 5・j ≤ 200）では全て一致しており、主張は有限検証の
  範囲内では正しかった。

**gap = 0 構造（3/3）[COMPUTED + 一次漸近説明]**: 3件とも K_lo′ = K_hi（gap 0・
偶数）。一次漸近（K2756 追補2 の実交点 x_lo = α\*j+c₀・x_hi = α\*j+chi0・
c₀−chi0 = 1.697）では η/s₁ ≈ frac(x_lo)・gap = [frac(x_hi) ≥ 0.303] なので、
発火は frac(x_lo) > 1−O(1/j)、すなわち frac(x_hi) が境界 0.303 の直下に
密集する位相でのみ起こる。これは gap = 0 側であり、3/3 の gap = 0 と整合。
（一次近似に基づく構造説明・COMPUTED 3/3 で支持。厳密命題化は次課題。）

## §6 修正式、大域 COMPUTED、統計

    c_max(j) = ⌈K_lo′(j)/2⌉ − 1 + BAD_c(j)
    s_max(j) = ⌊K_lo′(j)/2⌋ − j + BAD_s(j)

（tail ブロック: PROVED は §4 の範囲・中間帯は COMPUTED。）

COMPUTED 検証（決定的・2 回実行 byte 一致）:
- census.js（メンバー全列挙・全生存窓）: j ≤ 1000 で c 超過 1（j=375 のみ）・
  s 超過 0・出生判定（奇数⟹K_hi / 偶数∧cover⟹K_hi）1000/1000・偶数 cover 不成立 0。
- census1.js（単一 j・全生存窓）: j=375・5013 で c 超過 witness は k=K_lo′+1
  の r* のみ・s 超過なし。
- diag.js（区間判定・O(1)・メンバー列挙と独立）: j ≤ 1000 で c 超過 1
  （375:1651:r826 のみ・最小オフセット m=1）・s 超過 0・BAD_c h_lo 発火 1
  （j=375）・BAD_s h_lo 発火 0・位相恒等式 1000/1000・PROVED ブロック
  （c-odd min margin 7.88e-5・s-even min margin 7.86e-5・全て正）。
- badscan.js（BAD_c/BAD_s の O(1) 事前判定・K_lo′ 二分探索）:
  j ≤ 2×10⁶ で BAD_c 発火 3（375, 5013, 52404）・BAD_s 発火 0
  （sLo min margin +7.88e-15 at j=1156027・倍精度の限界付近）・
  window-cover（k = K_lo′・cos(3w/2)/cos(w)）不成立 0
  （min margin 2.59e-8 at j=1999974）・h_hi 側は全 j 発火（min margin 6.3e-8）。
  K_lo′ 二分探索は diag.js の線形探索と j ≤ 1000 で一致
  （gap 分布 {0:300, 1:700}・発火 [375]）。
- tailblock.js（中間帯上界の格子検証・COMPUTED-grid）: 114 j 値
  （j ≤ 100 全て + 150..1000 + 2000, 5000, 5013, 10000, 52404）で
  各 j の中間帯 [K_lo′+max(13, 3.4j), k_death] を対数等間隔 201 点で
  サンプルし、g(k) = k − holeR(k) < ⌈K_lo′/2⌉（c 側）・
  holeL(k) < ⌊K_lo′/2⌋+1（s 側）が全域で成立・格子単調減少（違反 0）・
  最大は常に左端・最小マージンは j=1 の 2.34（絶対）/
  j=52404 で 48348（target の 42%）を確認。

統計: P(BAD_c h_lo 発火) ≈ (49u²/32)/s₁ = O(1/j) ⟹ 発火数は O(ln J) で
対数増加。実測: 3件 / ln(2×10⁶) ⟹ 経験定数 c ≈ 0.21（理論一次評価 0.8 は
s₁ の典型値を過小評価していた）。発火間の ln 間隔: ln(5013/375) = 2.59・
ln(52404/5013) = 2.35（1/c ≈ 4.7 予測に対しやや密）。BAD_s の h_lo 窓は
9u²/32 と 5.4 倍狭く j ≤ ~1.2×10⁶（倍精度限界）で 0。h_hi 側は実質常に成立。
**c_max 式は「生成的には真、稠密に偽」**: 反例は対数密度で蓄積し続ける。

## §7 エピステミック状態

- LEMMA 1（候補局所・区間判定）: PROVED（手証明・帯分離は K2756 §2 に依存）。
- LEMMA 2（最小オフセット・位相厳密値）: PROVED（有理恒等式）。
- THEOREM EXCEED-EVENT 還元: PROVED（§4 の tail ブロック範囲を除く）。
- LEMMA 3 step 下界・最小オフセットブロック: PROVED（定数チェーン・機械検証済）。
- 反例 j = 375, 5013, 52404: PROVED級（60 桁区間演算・誤差 ≤ 1e-50・有限検証で十分）。
  c_max(375) = 825・c_max(5013) = 10991 はメンバー全列挙で完全確定。
  c_max(52404) = 114867・s_max(52404) = sForm は witness（PROVED級）+
  tail 3 段ブロック（m ≤ 12・m ≤ 3.4j が PROVED・中間帯は COMPUTED-grid）。
- 修正式の tail 部分: PROVED（m ≤ 5/7/12・m ≲ 3.4j・漸近 j ≥ 2）+
  COMPUTED-grid（中間帯・114 j 値・g/h 単調減少）+ COMPUTED（j ≤ 1000 全生存窓・badscan j ≤ 2×10⁶ は最小オフセットのみ）。
- gap = 0 構造・対数則定数: COMPUTED（3/3・c ≈ 0.21）+ 一次漸近説明。
- 出生パリティ則のメンバーベース拡張: COMPUTED（j ≤ 1000・K2757 の不等式チェック j ≤ 10⁶ と独立）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## §8 次課題

1. TAIL 中間帯ブロックの PROVED 昇格: g(k) = k − holeR(k) と holeL(k) の
   中間帯での単調減少の全称証明（dg/dk = 1/2 − 2ε_lo/π − |dT_lo/dk|(2k−3/2)/(π sin ε_lo)
   の符号の明示的評価。tailblock.js の格子検証は 114 j 値で支持）。
   これができれば c_max(52404) = 114867 と修正式 tail 部分が PROVED に昇格。
2. BAD_c 発火の j ≤ 10⁷⁺ 分布スキャン（拡張精度・double-double 或いは
   Decimal が必要。倍精度は j ~ 2×10⁶ が限界）。対数則の定数の確定。
3. BAD_s の s 側発火の監視（j ≈ 1.16×10⁶ で margin 7.9e-15・倍精度では
   判定不能。拡張精度で sLo の符号を確定させる価値がある）。
4. K2756 (1)(a) window-cover 全称化への本還元手法の適用
   （cover 条件も「中心直近整数の位相条件」に統一される。
   badscan は j ≤ 2×10⁶ で cover 不成立 0・min margin 2.6e-8 を既に測定）。
5. gap = 0 構造の厳密命題化（一次漸近を剛性不等式に置換）。
