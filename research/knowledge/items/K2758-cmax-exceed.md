
---
id: K2758
title: "命題 c_max 式の反例と EXCEED-EVENT 還元 [PROVED部+COMPUTED部]: (1) **反例 3件** [PROVED級・60桁区間演算] — K2756 主結果 c_max(j) = ⌈K_lo′/2⌉−1（j ≥ 1）は j=375, 5013, 52404 で反例（いずれも +1 超過）。3件とも K_lo′ = K_hi（gap 0・偶数）で BAD_c 発火: T_lo(j,K_lo′+1) − cos(7u/4) > 0（+2.916749e-8 / +9.467518e-10 / +8.362797e-12）∧ cos(w) − T_hi > 0（+3.35e-4 / +2.52e-5 / +2.41e-6）。witness (375,1651,826)→c=825・(5013,21983,10992)→c=10991・(52404,229735,114868)→c=114867（cForm = 824 / 10990 / 114866）。s_max は3件とも不変。η/s₁ = 0.99839 / 0.99993 / 0.999993。j=375・5013 はメンバー全列挙（全生存窓 k ≤ 445622 / 78,999,944）で超過 witness は k=K_lo′+1 の r* のみと完全確定。j=52404 は witness + tail 3 段ブロック（m ≤ 12・m ≤ 3.4j が PROVED・中間帯は g(k) = k − holeR(k) / holeL(k) の格子検証で COMPUTED-grid）で c_max(52404) = 114867・s_max = sForm と確定。(2) **EXCEED-EVENT 還元** [PROVED] — 超過候補は鏡映中心 (k−1)/2 の近傍整数のみ。最小オフセットは c 側 k* = K_lo′+1（偶）/K_lo′+2（奇）・r* = (k*+1)/2、s 側 k*_s = K_lo′+2（偶）/K_lo′+1（奇）・r_s = k*_s/2、位相は厳密に c 側 (7u/4, w)・s 側 (3u/4, w/2)（有理恒等式）。超過 ⟺ **BAD_c(j)** := [K_lo′ 偶 ∧ T_lo(j,K_lo′+1) > cos(7u/4) ∧ T_hi(j,K_lo′+1) < cos(w)]（c_max = ⌈K_lo′/2⌉）または **BAD_s(j)** := [K_lo′ 奇 ∧ T_lo(j,K_lo′+1) > cos(3u/4) ∧ T_hi(j,K_lo′+1) < cos(w/2)]（s_max = ⌊K_lo′/2⌋+1−j）または tail オフセット m ≥ 2 の明示的位相条件。h_lo 側のみ本物の O(u²) frac near-miss（1−T_lo(K_lo′+1) = s₁−η ∈ [0, s₁)）。h_hi 側は実質常に成立（j ≤ 2×10⁶ 全 j 発火・min margin 6.3e-8）。(3) **step 下界ブロック** [PROVED・全称 j ≥ 1] — dT_lo/du ≥ 3.22（k ≥ K_lo′ ≥ K_hi ≥ 4j+5 の明示的三角評価）⟹ step ≥ 4.10u²（実測 min 5.454）⟹ c 側奇数最小オフセット（m=2）と s 側偶数最小オフセット（m=2）は全称ブロック（係数 2.7 / 14.6 倍）。tail は m ∈ {2..5}（c 側偶）・{3..7}（c 側奇）・m ≤ 12（s 側）が定数チェーンで PROVED、j 依存拡張 m ≲ 3.4j、大 m は漸近マージン √2π(1.2j−1.5)/(4k) > 0（j ≥ 2）でブロック。中間帯は COMPUTED（j ≤ 1000 全生存窓 0 違反）。(4) **修正式** — c_max(j) = ⌈K_lo′/2⌉−1+BAD_c(j)・s_max(j) = ⌊K_lo′/2⌋−j+BAD_s(j)。P(BAD_c h_lo 発火) = O(1/j) ⟹ 反例は対数密度で蓄積（「生成的には真、稠密に偽」・実測経験定数 c ≈ 0.21・3件とも gap=0 位相に密集）。e(j) ドリフト・出生 cover と同じ「小 j フィット」クラス。(5) **COMPUTED** — census j ≤ 1000（メンバー全列挙・全生存窓）: c 超過 1（j=375 のみ）・s 超過 0・出生判定 1000/1000・cover FAIL 0。census1 j=375/5013: 超過 witness は r* のみ。diag j ≤ 1000（O(1) 区間判定・独立実装）: 位相恒等式 1000/1000・PROVED ブロック全正。badscan j ≤ 2×10⁶（BAD_c/BAD_s O(1) 事前判定・K_lo′ 二分探索）: BAD_c 発火 3（375, 5013, 52404）・BAD_s 発火 0（sLo min margin +7.88e-15 at j=1156027・倍精度限界）・window-cover（K2756 (1)(a)・k=K_lo′）不成立 0（min margin 2.59e-8 at j=1999974）。 (6) **sgraze PROVED級格上げ** — j ≤ 2×10⁶ 全域を 40 桁厳密区間演算（倍精度 seed + 境界厳密検証・曖昧判定 0）で全走査: BAD_c 発火はちょうど 3件（375, 5013, 52404）・BAD_s 発火 0・window-cover (1)(a) 成立（min margin 2.594140e-8 at j=1999974）が PROVED級で確定（倍精度の s 側信頼限界 ~1.2×10⁶ を解消）。s 側グレージング j=1156027 は sLo margin = +7.916205e-15 ≫ 誤差 1e-28 で厳密に非発火（同 j は全域 η/s₁ max 0.9999997720・gap=0 構造の s 側現出）。経験定数は 3/ln(2×10⁶) = 0.2068。 (7) **badscan-DD 拡張** [PROVED級] — DD certified スキャン（~106 bit・certified 誤差 ≤ 1e-27・判定閾値 1e-26・UNDECIDED 0）で j ≤ 2×10⁷ に拡張: BAD_c はちょうど 3件のまま・**BAD_s 初反例 j = 2781506**（witness (12193534, 6096767)・s = 3315261 = sForm+1・60桁厳密・s_max 形式の初反例）・window-cover/birth-cover 全域成立・gap ∈ {0,1}・対数則定数の正体 = (w_c+w_s)/2 ≈ 0.39（発火バンド理論・K2759）。 (8) **tailpin 格上げ** [PROVED級] — j = 52404 の tail 中間帯（COMPUTED-grid）が 60桁再帰区間被覆+有理数 FAR-LEMMA（単調性不使用）で解消し c_max(52404) = 114867・s_max(52404) = 62463 が PROVED級に確定（K2760・tailpin 0520z）。反例3件（375・5013・52404）+BAD_s1件（2781506）の c_max/s_max がすべて厳密値で完結。"
kind: proposition
status: computed
aliases:
- cmax-exceed
- exceed-event
- bad-event
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2756
  note: 次課題(1)(b)「k > K_lo′ 側で c_max が K_lo′ 値を超えないこと」に否定的解決（反例 3件）。主結果 c_max 式を +BAD_c 補正に修正・s_max 式は j ≤ 2×10⁶ 反例なし。EXCEED-EVENT 還元で超過条件を明示的 frac near-miss イベントに完全還元
- type: related
  target: K2757
  note: 警告された「小 j フィット」クラスの frac near-miss が実際に主結果を破った。step 下界ブロックは PRE-BIRTH（K_lo′ ≥ K_hi ≥ 4j+5）に依存。出生パリティ則のメンバーベース拡張（j ≤ 1000）も実施
- type: related
  target: K2753
  note: PHASE-EXACT の記法・2閾値余弦不等式（h_lo/h_hi）を引き継ぎ鏡映中心近傍の位相評価に落とす
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j・ep− 窓・c = k−r / s = r−j の帯定義）
artifacts:
- path: research/experiments/cmax-exceed-0300z-20261221/README.md
  role: writeup
  note: 反例 3件・EXCEED-EVENT 還元・step ブロック・修正式の概要とエピステミック表
- path: research/experiments/cmax-exceed-0300z-20261221/PROOF.md
  role: proof
  note: §0記法・§1 LEMMA 1（候補局所・区間判定）・§2 LEMMA 2（最小オフセット・位相厳密値）・§3 THEOREM（EXCEED-EVENT 還元）・§4 LEMMA 3（step 下界ブロック）・§5 反例 3件と gap=0 構造・§6 修正式と統計・§7エピステミック状態・§8次課題
- path: research/experiments/cmax-exceed-0300z-20261221/verify375.py
  role: verification-script
  note: 反例 j=375 の 60 桁区間演算検証（decimal・Machin π・Taylor 剰余・全誤差 ≤ 1e-50・決定的）
- path: research/experiments/cmax-exceed-0300z-20261221/verifyfires.py
  role: verification-script
  note: 反例 j=5013, 52404 の 60 桁区間演算検証（同機構・決定的）
- path: research/experiments/cmax-exceed-0300z-20261221/census.js
  role: verification-script
  note: メンバー全列挙 census（全生存窓・帯分離修正版・決定的・2回実行 byte 一致）
- path: research/experiments/cmax-exceed-0300z-20261221/census1.js
  role: verification-script
  note: 単一 j メンバー全列挙・witness 詳細出力（決定的・2回実行 byte 一致）
- path: research/experiments/cmax-exceed-0300z-20261221/diag.js
  role: verification-script
  note: O(1) 区間判定診断 + BAD_c/BAD_s イベント追跡 + 位相恒等式チェック + step 下界マージン（決定的・2回実行 byte 一致）
- path: research/experiments/cmax-exceed-0300z-20261221/badscan.js
  role: verification-script
  note: BAD_c/BAD_s の O(1) 事前判定・K_lo′ 二分探索・大域スキャン（反例の発見手段・決定的・2回実行 byte 一致）
- path: research/experiments/cmax-exceed-0300z-20261221/tailblock.js
  role: verification-script
  note: 中間帯上界 g(k) = k − holeR(k) / holeL(k) の格子検証（114 j 値・COMPUTED-grid・決定的・2回実行 byte 一致）
- path: research/experiments/cmax-exceed-0300z-20261221/sgraze.py
  role: verification-script
  note: 40 桁厳密区間演算による BAD_c/BAD_s/cover 全域スキャン（倍精度 seed + 境界厳密検証・決定的・グレージング窓 2 回実行 byte 一致）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/sgraze.txt
  role: verification-output
  note: sgraze グレージング窓 [1146027, 1166027] 出力（j=1156027 の厳密値・sLo = +7.916205e-15 非発火）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/sgraze-c1.txt
  role: verification-output
  note: sgraze chunk 1（j ≤ 400000）JSON サマリ（BAD_c 発火 3件・曖昧 0）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/sgraze-c2.txt
  role: verification-output
  note: sgraze chunk 2（400001〜800000）JSON サマリ（発火 0・曖昧 0）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/sgraze-c3.txt
  role: verification-output
  note: sgraze chunk 3（800001〜1200000）JSON サマリ（sLo min 7.916e-15 at j=1156027・η/s₁ max 同 j）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/sgraze-c4.txt
  role: verification-output
  note: sgraze chunk 4（1200001〜1600000）JSON サマリ（発火 0・min 1−T_hi(K_hi) 1.98e-14 at j=1560559）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/sgraze-c5.txt
  role: verification-output
  note: sgraze chunk 5（1600001〜2000000）JSON サマリ（cover min 2.594140e-8 at j=1999974）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/sgraze-full.txt
  role: verification-output
  note: sgraze 全域結合サマリ（j ≤ 2×10⁶・PROVED級・badscan との交叉検証と対数則定数）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/verify375.txt
  role: verification-output
  note: verify375.py 最終出力（K_lo′/K_hi 同定・BAD_c 両側発火・witness 妥当性・c−cForm = 1）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/verifyfires.txt
  role: verification-output
  note: verifyfires.py 最終出力（j=5013, 52404 の同構造検証）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/census380.txt
  role: verification-output
  note: census j ≤ 380 出力（c 超過 1・s 超過 0・出生 380/380）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/census1000.txt
  role: verification-output
  note: census j ≤ 1000 出力（c 超過 1・s 超過 0・出生 1000/1000・cover FAIL 0）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/census5013.txt
  role: verification-output
  note: census1 j=5013 出力（全生存窓 k ≤ 78,999,944・超過 witness は r*=10992 のみ）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/diag400.txt
  role: verification-output
  note: diag j ≤ 400 出力（BAD_c h_lo 発火 1・PROVED ブロック全正）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/diag1000.txt
  role: verification-output
  note: diag j ≤ 1000 出力（BAD_s h_lo min margin +2.225e-8・cover min margin 8.16e-8 at j=554 を含む）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/badscan1000.txt
  role: verification-output
  note: badscan j ≤ 1000 出力（diag と独立実装・gap 分布と発火 [375] で一致）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/badscan100k.txt
  role: verification-output
  note: badscan j ≤ 10⁵ 出力（j=5013, 52404 の発見）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/badscan1m.txt
  role: verification-output
  note: badscan j ≤ 10⁶ 出力（追加発火なし・sLo min margin 1.07e-12 at j=958766・cover min margin 5.20e-8）
- path: research/experiments/cmax-exceed-0300z-20261221/outputs/tailblock.txt
  role: verification-output
  note: tailblock.js 出力（114 j 値・中間帯 c/s 両側ブロック・単調減少違反 0・j=52404 で g_max = 66519 vs target 114867）
- path: research/experiments/tailpin-0520z-20261221/README.md
  role: writeup
  note: 追補6・j=52404 tail 格上げキット（c_max/s_max PROVED級確定・K2760）
---

## 概要

K2756 CROSSING-REDUCTION の残課題 (1)(b) に取り組み、**主結果
c_max(j) = ⌈K_lo′/2⌉−1 の反例を3件発見**した（j = 375, 5013, 52404。
いずれも +1 超過・K_lo′ = K_hi の gap 0・偶数）。ただし超過の機構は
完全に解明された: 超過は鏡映中心 (k−1)/2 の近傍整数でのみ起こり、
条件は単一の明示的 frac near-miss イベント
（BAD_c: T_lo(j,K_lo′+1) > cos(7u/4)、BAD_s: T_lo(j,K_lo′+1) > cos(3u/4)）に
還元される。h_hi 側は実質常に成立し、h_lo 側は 1−T_lo(K_lo′+1) = s₁−η ∈ [0, s₁)
が O(u²) 窓に入る frac near-miss で一般には防げない。発生確率は O(1/j) で
反例は対数密度で蓄積する（「生成的には真、稠密に偽」・実測経験定数 ≈ 0.21）。
e(j) ドリフト・出生 cover と同じ「小 j フィット」クラスであり、
K2757 が警告した frac near-miss が主結果を実際に破った最初の事例。

## 反例 3件 [PROVED級]

| j | K_lo′ = K_hi | witness (k, r) | c | cForm | h_lo margin | h_hi margin | η/s₁ |
|---|---|---|---|---|---|---|---|
| 375 | 1650 | (1651, 826) | 825 | 824 | +2.916749e-8 | +3.3548e-4 | 0.99839 |
| 5013 | 21982 | (21983, 10992) | 10991 | 10990 | +9.467518e-10 | +2.5182e-5 | 0.99993 |
| 52404 | 229734 | (229735, 114868) | 114867 | 114866 | +8.362797e-12 | +2.4096e-6 | 0.999993 |

- 60 桁区間演算（全誤差 ≤ 1e-50）で K_lo′/K_hi 同定・BAD_c 両側発火・
  witness 妥当性（妥始妥終・≠ 除外位置・右帯）・c−cForm = 1 を厳密検証。
- j=375・5013: メンバー全列挙（全生存窓 k ≤ 445622 / 78,999,944）で
  c 超過 witness は k = K_lo′+1 の r* のみ・s 超過なしと完全確定。
- j=52404: witness 検証済み + tail 3 段ブロックで **c_max(52404) = 114867・
  s_max(52404) = 62463 = sForm と確定**（m ≤ 12 定数チェーン PROVED・
  m ≤ 3.4j の j 依存チェーン PROVED・中間帯 m > 3.4j は上界
  g(k) = k − holeR(k) < ⌈K_lo′/2⌉（c 側）・holeL(k) < ⌊K_lo′/2⌋+1（s 側）の
  格子検証（tailblock.js・114 j 値・対数等間隔 201 点・k ≤ 8.6e9・
  格子単調減少・違反 0・最大は左端・マージン 42%）・COMPUTED-grid）。
- **gap = 0 構造（3/3）**: 一次漸近（K2756 追補2 の実交点 x_lo = α\*j+c₀・
  x_hi = α\*j+chi0・c₀−chi0 = 1.697）で η/s₁ ≈ frac(x_lo)・gap = [frac(x_hi) ≥ 0.303]。
  発火は frac(x_lo) > 1−O(1/j) ⟺ frac(x_hi) が境界 0.303 の直下の位相でのみ
  起こり、これは gap = 0 側。3/3 で支持（COMPUTED + 一次漸近説明）。

## EXCEED-EVENT 還元 [PROVED]

超過候補は鏡映中心 (k−1)/2 の近傍整数のみ（LEMMA 1: 候補局所・区間判定。
LEMMA 2: 最小オフセットと位相の厳密値）:

| 側 | K_lo′ | k* | r* | h_lo 位相 | h_hi 位相 |
|---|---|---|---|---|---|
| c | 偶 | K_lo′+1 | (k*+1)/2 | 7u/4 | w |
| c | 奇 | K_lo′+2 | (k*+1)/2 | 7u/4 | w |
| s | 偶 | K_lo′+2 | k*/2 | 3u/4 | w/2 |
| s | 奇 | K_lo′+1 | k*/2 | 3u/4 | w/2 |

超過 ⟺ BAD_c(j) ∨ BAD_s(j) ∨ TAIL(j,m)（m ≥ 2 の明示的位相条件）。
h_lo 側だけが本物の frac near-miss:
1−T_lo(K_lo′+1) = s₁−η ∈ [0, s₁) が窓 1−cos(7u/4) ≤ 49u²/32（c 側）・
1−cos(3u/4) ≤ 9u²/32（s 側）に入るかどうか。h_hi 側は
1−T_hi(K_lo′+1) ≥ dropHi ≫ 1−cos(w) が典型的に成立
（j ≤ 2×10⁶ 全 j 発火・min margin 6.3e-8）。

## step 下界ブロック [PROVED・全称 j ≥ 1]

dT_lo/du ≥ 3.22（k ≥ K_lo′ ≥ K_hi ≥ 4j+5・明示的三角評価）より
step s(k) ≥ 4.10u²（実測 min 5.454）。1−T_lo(K_lo′+m) ≥ (m−1)·4.10u² により:

- c 側奇数最小オフセット（m=2・窓 49u²/32）: 係数 2.7 倍で全称ブロック。
- s 側偶数最小オフセット（m=2・窓 9u²/32）: 係数 14.6 倍で全称ブロック。
- tail: m ∈ {2..5}（c 側偶）・{3..7}（c 側奇）・m ≤ 12（s 側）が PROVED。
  j 依存拡張で m ≲ 3.4j。大 m は漸近マージン √2π(1.2j−1.5)/(4k) > 0（j ≥ 2）。
  中間帯（3.4j < m < k_death）は COMPUTED（j ≤ 1000 全生存窓 0 違反）。

## 修正式と統計

    c_max(j) = ⌈K_lo′(j)/2⌉ − 1 + BAD_c(j)
    s_max(j) = ⌊K_lo′(j)/2⌋ − j + BAD_s(j)

P(BAD_c h_lo 発火) ≈ (49u²/32)/s₁ = O(1/j) ⟹ 発火数は O(ln J) で対数増加。
実測: j ≤ 2×10⁶ で 3件・経験定数 ≈ 0.21（発火 ln 間隔 2.59・2.35）。
BAD_s の窓は 5.4 倍狭く、sgraze の 40 桁厳密スキャンでも j ≤ 2×10⁶ で 0
（最接近は j=1156027 の sLo = +7.916205e-15・厳密に非発火。
同 j は全域 η/s₁ max（0.9999997720）かつ全域 min s₁ で gap=0 構造の s 側現出）。

## COMPUTED 検証

- census.js（メンバー全列挙・全生存窓・決定的）: j ≤ 1000 で
  c 超過 1（j=375 のみ）・s 超過 0・出生判定 1000/1000・
  偶数 K_hi cover FAIL 0（min margin 8.16e-8 at j=554）。
- census1.js（単一 j・決定的）: j=375・5013 で超過 witness は r* のみ。
- diag.js（O(1) 区間判定・独立実装・決定的）: j ≤ 1000 で
  位相恒等式 1000/1000・PROVED ブロック全正（c-odd min 7.8751e-5 at j=982・
  s-even min 7.8569e-5 at j=995）・step/u² min 5.4540。
- badscan.js（BAD_c/BAD_s O(1) 事前判定・K_lo′ 二分探索・決定的）:
  j ≤ 2×10⁶ で BAD_c 発火 3（375, 5013, 52404）・BAD_s 発火 0・
  window-cover（K2756 (1)(a)・k = K_lo′）不成立 0
  （min margin 2.59e-8 at j=1999974）・h_hi 側全 j 発火。
  K_lo′ 二分探索は diag の線形探索と j ≤ 1000 で一致。
- sgraze.py（40 桁厳密区間演算・決定的）: j ≤ 2×10⁶ を 5 chunk×400000 で
  全走査（倍精度 seed + 境界値厳密検証・全符号判定は誤差界 ~1e-28 超過の
  マージンで決着・**曖昧判定 0**）。BAD_c 発火ちょうど 3件・BAD_s 0・
  cover 不成立 0 が PROVED級で確定。境界グレージング: min T_lo(K_lo′)−1 =
  2.381e-14（j=1091108）・min 1−T_lo(K_lo′+1) = 1.467e-14（j=1156027）・
  min 1−T_hi(K_hi) = 1.980e-14（j=1560559）。cLo min −2.916749e-8（j=375）
  は倍精度 badscan と一致（交叉検証）。
- tailblock.js（中間帯上界の格子検証・決定的）: 114 j 値で g(k) = k − holeR(k) <
  ⌈K_lo′/2⌉（c 側）・holeL(k) < ⌊K_lo′/2⌋+1（s 側）が中間帯全域で成立・
  格子単調減少（違反 0）・最大は左端（最小マージン j=1 の 2.34・
  j=52404 で 48348 = target の 42%）。
- 出生パリティ則（K2757）のメンバーベース確認: 1000/1000
  （K2757 の不等式チェック j ≤ 10⁶ と独立な検証）。

## エピステミック状態

- LEMMA 1・LEMMA 2・EXCEED-EVENT 還元・step 下界ブロック: PROVED
  （手証明・帯分離は K2756 §2・PRE-BIRTH は K2757 に依存）。
- 反例 3件: PROVED級（60 桁区間演算・有限検証で十分）。
  c_max(375) = 825・c_max(5013) = 10991 はメンバー全列挙で完全確定。
  c_max(52404) = 114867・s_max(52404) = sForm は witness（PROVED級）+
  tail 3 段ブロック（m ≤ 12・m ≤ 3.4j が PROVED・中間帯は COMPUTED-grid）。
- 修正式の tail 部分: PROVED（m ≤ 5/7/12・m ≲ 3.4j・漸近 j ≥ 2）+
  COMPUTED-grid（中間帯・114 j 値・g/h 単調減少）+
  COMPUTED（j ≤ 1000 全生存窓）。
- **BAD_c/BAD_s/cover の j ≤ 2×10⁶ 全域判定: PROVED級**（sgraze・40 桁
  厳密区間・曖昧 0）。s 側グレージング j=1156027 の非発火も PROVED級。
- 対数則経験定数・gap = 0 構造: COMPUTED + 一次漸近説明（厳密命題化は次課題）。
- 出生パリティ則メンバーベース拡張: COMPUTED（j ≤ 1000）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 追補5（2026-12-21 0405z・別セッション）: DD 拡張スキャン j ≤ 2×10⁷ と初の s 側反例（K2759）

次課題2と次課題3残件（j > 2×10⁶ の s 側グレージング監視）が K2759 で解決された
（kit: research/experiments/badscan-dd-0405z-20261221/）。倍精度限界を超える
double-double（~106 bit・certified 誤差 ≤ 1e-27・判定閾値 1e-26・UNDECIDED 0・
決定性 2 回実行結果行 byte 一致）で j ≤ 2×10⁷ を全走査:

- **BAD_c 発火はちょうど {375, 5013, 52404} のまま**（新規なし・2×10⁷ まで）。
- **BAD_s 初反例 j = 2781506** [PROVED級・60桁区間演算]: K_lo′ = K_hi = 12193533
  （gap 0・奇）・witness (k, r) = (12193534, 6096767)・s = 3315261 = sForm+1
  （h_lo margin T_lo−cos(3u/4) = +8.512e-16・h_hi margin cos(w/2)−T_hi = +4.540e-8・
  両側厳密・witness 妥当性込み）。**s_max(j) = ⌊K_lo′/2⌋−j の初反例**
  （s_max(2781506) ≥ sForm+1・厳密値は tail 中間帯格子検証が次課題）。
  修正式の BAD_s 項が初めて非自明に。η/s₁ = 0.9999999882 は全域新 max。
  gap=0 構造は s 側初例でも維持。
- window-cover (1)(a) 全域成立（min margin 2.5947e-9 at j=19997561）・
  birth-cover 全域成立（min margin 1.246e-16 at j=19181152・2e5 の 2.7e-12
  から 4 桁タイト化・監視継続）・gap ∈ {0,1}（{0: 6052532, 1: 13947468}）・
  h_hi 側全 j 発火（min margin 6.31e-9）。
- **発火の Diophantine 構造** [COMPUTED + 一次漸近説明]: 発火 ⟺
  frac(α*j+c₀)·j ∈ (γ−w, γ)（γ ≈ 0.9399・二次補正の新経験定数・w_c·j = 0.658・
  w_s·j = 0.121）。j ≥ 375 で 4/4 完全予測・0 偽陽性。独立候補ルート
  （35 候補・倍精度）が DD スキャンを交叉検証。**対数則定数の正体 =
  (w_c+w_s)/2 ≈ 0.39**（パリティ因子 1/2・積分予測 [375, 2×10⁷] 4.24 vs
  観測 4・追補4 の経験定数 0.2068〜0.2379 は小 j の漸近破れによる見かけの低下）。

## 追補6（2026-12-21 0520z・別セッション）: j = 52404 の tail 格上げと c_max/s_max 全確定（K2760）

次課題1の中間帯 COMPUTED-grid が、単調性を要求しない certified 証明で解消された
（kit: research/experiments/tailpin-0520z-20261221/）。超過条件を
ε_lo(k) ≥ reqC(k) = 2π(k−C*)/(4k−3)−π/4・ε_lo(k) ≥ reqS(k) = π/4−2πS*/(4k−3)
（LEMMA 1 の hole 形式・C* = ⌈K_lo′/2⌉+BAD_c・S* = ⌊K_lo′/2⌋+1+BAD_s）に還元し、
[K_lo′+2, A] を 60 桁再帰区間被覆（j=52404: 27 区間・min certified margin
1.06e-6）、[A, ∞) を有理数 FAR-LEMMA（δ̂ = 4u+2Yu+(Yu)²・A = 429050・
π ∈ [333/106, 355/113]・C*−3/4 = 114867.25 vs 2ĉ/π ≤ 114867.244378 の
0.006 僅差を有理数で決着）で一括ブロック:

- **c_max(52404) = 114867 = cForm+BAD_c・s_max(52404) = 62463 = sForm が
  PROVED級に確定**（(1) の COMPUTED-grid 中間帯を解消・witness は不変）。
- 同一手法で j = 2781506（BAD_s・K2759）も c_max = 6096766 = cForm・
  s_max = 3315261 = sForm+1 が確定（K2760）。**反例3件+BAD_s1件の
  c_max/s_max がすべて厳密値で完結**（375・5013 はメンバー全列挙で確定済み・
  52404・2781506 は本キット）。
- 決定性: 2 回実行 byte 一致（md5 a3cc45f1）・float 交叉検証
  （tailblock 方式 201 log 点・g 単調減少・マージン 246）PASS。
- 単調減少の全称命題（次課題1）は本ルートでは不要化したが、一般則としての
  価値は残る（11×11 枝刈りへの転用可能性）。

## 次課題

1. TAIL 中間帯ブロックの PROVED 昇格（g(k) = k − holeR(k) と holeL(k) の
   中間帯での単調減少の全称証明・tailblock.js の格子検証が 114 j 値で支持）。
   ※単調性を要求しない別ルート（60桁区間被覆+有理数 FAR-LEMMA）で
   j = 52404・2781506 の2点は K2760 で PROVED級確定済み。全称命題としては残る。
2. ~~BAD_c 発火の j > 2×10⁶ 分布スキャン~~ → **クローズ**: K2759（badscan-DD・
   DD certified）で j ≤ 2×10⁷ を走査・BAD_c は 3件のまま・対数則定数は理論値
   (w_c+w_s)/2 ≈ 0.39 に精密化（発火バンド理論・パリティ因子込み）。
3. ~~BAD_s の s 側発火監視（j ≈ 1.16×10⁶・倍精度判定不能）~~ →
   **クローズ**: sgraze 40 桁厳密で +7.916205e-15・非発火と確定。
   ~~次は j > 2×10⁶ の s 側グレージング監視~~ → **クローズ**: K2759 が
   j = 2781506 で初の BAD_s 発火を検出（s 側形式の初反例・60桁厳密・PROVED級）。
4. K2756 (1)(a) window-cover 全称化への本還元手法の適用
   （cover 条件も中心直近整数の位相条件に統一される。
   badscan は j ≤ 2×10⁶ で cover 不成立 0・min margin 2.6e-8 を測定済み）。
5. gap = 0 構造の厳密命題化（一次漸近を剛性不等式に置換）。
