---
id: K2756
title: "命題 ep− 条件付きの WINDOW-HOLE 分解と c_max/s_max の交点還元 [PROVED部+COMPUTED部]: (1) **WINDOW-HOLE 分解** [PROVED・全称] — 条件付き位置 = W_hi \\ H。W_hi = {r: |rw−π/4| < ε_hi}（h_hi > 0 位置・開区間・中心 (π/4)/w = (k−1)/2 は鏡映中心そのもの）・H = {r: |2ru−π/4| ≤ ε_lo}（h_lo ≥ 0 位置 = hole・閉区間 [holeL, holeR]・位相 2ru−π/4 ∈ (−π/4, π/4+3u/2) ⊂ (−π/2, π/2) で cos 単調により単一区間・ε_lo = arccos T_lo・ε_hi = arccos T_hi）。(2) **中心跨ぎ** [PROVED・全称] — holeL < k/2 < holeR が常に成立（π/4±ε_lo vs ku = π/4+3u/4 の比較で自明）⟹ hole は常に鏡映中心を跨ぎ左帯 (r < k/2) と右帯 (r > k/2) の条件付きは厳密分離（s 側 = 左・c 側 = 右）。(3) **DEAD-BELOW / HOLE-EMPTY** [PROVED・全称] — T_hi ≥ 1 ⟹ 条件付きゼロ（W_hi 空）・T_lo > 1 ⟹ 全妥当位置 h_lo < 0（hole 空・lo 条件自動充足・条件付き = W_hi ∩ 妥当域）。(4) **単調性** [PROVED・全称] — T_lo・T_hi は k について厳密減少（有理角評価 (j+2)w/2 ≤ π/8 < π/4 等）⟹ ε_lo・ε_hi 非減少。(5) **BIRTH** [COMPUTED j=0..60 + 死側 PROVED] — k_birth(j) = K_hi(j) := min{k ≥ 2j+5: T_hi(j,k) < 1} が 60/60 完全一致（mode 3 B 列）。死側は DEAD-BELOW で PROVED・生側は T_lo(K_hi) > 1（margin min 8.7e-4・D/dropHi ≈ 1.70 安定）+ W_hi が妥当整数を含む（mode 4 全 j 正マージン window-cover）。(6) **CROSSING-REDUCTION（主結果）** [半PROVED+大域COMPUTED] — K_lo′(j) := max{k: T_lo(j,k) > 1} に対し **c_max(j) = ⌈K_lo′/2⌉−1（j ≥ 1）・s_max(j) = ⌊K_lo′/2⌋−j（j ≥ 0）**。k ≤ K_lo′ 側は PROVED の骨格（window-cover 条件 T_hi(K_lo′) < cos(3w/2)（k 偶）/cos(w)（k 奇）を mode 4 で j=1..60 全正マージン検証）・k > K_lo′ 側は上界 PROVED（c_max(k) ≤ ⌈k−1−holeR(k)⌉・s_max(k) ≤ ⌈holeL(k)⌉−1−j・holeR は k 増加率 ≥ 1/2 で増加）+ 大域等値 COMPUTED（mode 3: j=0..60・k ≤ 700 全一致・mode 5: j=20,25,30,35 の全生存窓 k ≤ π(2j+3)²/4+50 で GLOBAL-OK）。j=0 は c 側のみ例外（妥当性 c ≥ j+3 = 3 > 2 で不成立・s 側は成立 s_max(0) = 3）。(7) **census 閉形式の反例** [COMPUTED・j ≤ 60 で確定] — 旧 census 式 c_max(j) = 2j+3+⌊(j−1)/5⌋ は j=1..30 で正確（mode 0 30/30 再現）だが **j=31,36,41,46,51,56,57 で反例**（実際は 1 小さい・mode 3 c_form 列）・s_max(j) = j+3+round(j/5) は j=18,23,28（round タイ）で不一致。正しい生成則は K_lo′ 交点: K_lo′(j) = 4j+7+2⌊(j−1)/5⌋+e(j)・e ∈ {−1,0,1}（j=0..60・E 列）・e=−1 の初出 j=31・K_lo′−K_hi ∈ {0,1}・漸近 K_lo′ ≈ 4.4j+O(1)。census 式は e 項を無視した K_lo′ の閉形式近似であり j ≤ 30 のフィットに過ぎなかった。(8) **K2755 接続** — 家族の生涯窓 [K_hi, k_death] の小 k 端が K_hi ≈ 4.4j+5.6（出生）。LIFE-REDUCTION の k > k_off(j,2) 前提と整合し出生帯メンバーが k < k_off(j,2) 領域の条件付きの正体。"
kind: proposition
status: computed
aliases:
- window-hole
- crossing-reduction
- cmax-reduction
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2753
  note: PHASE-EXACT の2閾値余弦不等式を WINDOW-HOLE 分解で実数幾何に落とす。次課題4（c_max 閉形式の導出）を実質クローズ: 機構解明（出生 = T_hi=1 交点・最大 = T_lo=1 交点）+ 還元 + census 閉形式の反例。全称化ギャップ3点（window-cover 全称・上界等号の全称・e(j) 規則）を次課題へ
- type: related
  target: K2754
  note: T_lo > T_hi（全称）が出生機構の根拠（T_lo(K_hi) > 1 で HOLE-EMPTY 型出生・D/dropHi ≈ 1.70）
- type: related
  target: K2755
  note: 家族生涯窓 [K_hi, k_death] の小 k 端（出生）が K_hi。出生帯 [K_hi, k_off(j,2)) の条件付きの正体を与え LIFE-REDUCTION の前提と接続
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j = {+g_{2r}+f_{2k−4−2j}}・ep− 窓と box の定義）
artifacts:
- path: research/experiments/cmax-reduction-0140z-20261221/README.md
  role: writeup
  note: WINDOW-HOLE・BIRTH・CROSSING-REDUCTION・census 修正の結果概要とエピステミック状態
- path: research/experiments/cmax-reduction-0140z-20261221/PROOF.md
  role: proof
  note: §0記法・§1単調性・§2 WINDOW-HOLE・§3 DEAD-BELOW/HOLE-EMPTY・§4 BIRTH・§5 CROSSING-REDUCTION・§6 census修正・§7次課題・§8エピステミック状態
- path: research/experiments/cmax-reduction-0140z-20261221/cmax.js
  role: verification-script
  note: mode 0: census再現 / 1: 出生構造 / 2: 帯縁診断 / 3: 還元検証 j=0..60 / 4: 出生マージン / 5: 全生存窓大域検証（決定的・2回実行 byte 一致）
- path: research/experiments/cmax-reduction-0140z-20261221/outputs/cmax-results.txt
  role: verification-output
  note: 最終実行の出力（決定的・md5 67c5daca97ae4828235a9836baf1e32f・census反例 j=31,36,41,46,51,56,57 と GLOBAL-OK 4j を含む）
- path: research/experiments/cmax-reduction-0140z-20261221/asym.js
  role: verification-script
  note: 追補 LIMIT-LAW 用。mode 0: α* 閉形式+収束表 / 1: e(j) 非有界ドリフト / 2: gap分布+census誤差増大（決定的・2回実行 byte 一致）
- path: research/experiments/cmax-reduction-0140z-20261221/outputs/asym-results.txt
  role: verification-output
  note: 追補の最終実行出力（決定的・md5 2362183c6e597db8dad08c02870969d4）
- path: research/experiments/cmax-reduction-0140z-20261221/second.js
  role: verification-script
  note: 追補2 第2次交点定数用。mode 0: 閉形式+収束表 / 1: D/dropHi→実gap定数 / 2: 整数gapチェック（決定的・2回実行 byte 一致）
- path: research/experiments/cmax-reduction-0140z-20261221/outputs/second-results.txt
  role: verification-output
  note: 追補2の最終実行出力（決定的・md5 2fe9cb4003e2c840740682e927bc9e51）
---

## 概要

K2753 次課題4「c_max(j) = 2j+3+⌊(j−1)/5⌋ の導出」に着手し、機構が完全に解けた。
PHASE-EXACT の条件付き（2つの余弦不等式）を実数解析に落とすと、条件付き位置集合は
**WINDOW-HOLE 分解**（h_hi > 0 の単一区間 W_hi から h_lo ≥ 0 の単一区間 H = hole
を除いたもの）で完全に記述される。出生 k_birth は T_hi = 1 の交点 K_hi、
両側最大値 c_max・s_max は T_lo = 1 の交点 K_lo′ に還元される
（c_max = ⌈K_lo′/2⌉−1・s_max = ⌊K_lo′/2⌋−j）。
そして census の閉形式 c_max(j) = 2j+3+⌊(j−1)/5⌋ は **j=31 で反例が見つかり
偽陽性と確定**した（j ≤ 30 のフィットに過ぎなかった）。正しい生成則は
K_lo′ 交点そのものである。

## WINDOW-HOLE 分解 [PROVED・全称]

h_lo(r) := cos(2ru−π/4) − T_lo・h_hi(r) := cos(rw−π/4) − T_hi とおくと
条件付き ⟺ h_lo(r) < 0 ∧ h_hi(r) > 0。

- W_hi := {r: h_hi(r) > 0} = {r: |rw−π/4| < ε_hi} は開区間、
  中心 (π/4)/w = (k−1)/2（鏡映中心そのもの）。
- H := {r: h_lo(r) ≥ 0} = {r: |2ru−π/4| ≤ ε_lo} は閉区間 [holeL, holeR]
  （位相 2ru−π/4 ∈ (−π/4, π/4+3u/2) ⊂ (−π/2, π/2) で cos 単調・単一交叉）。
- **条件付き位置 = W_hi \ H**（妥当域 [j+2, k−j−3] 内）。

**中心跨ぎ**: ku = π/4+3u/4 と π/4±ε_lo の比較で holeL < k/2 < holeR が常に成立。
hole は常に鏡映中心を跨ぐため、左帯 (r < k/2) と右帯 (r > k/2) の条件付きは
厳密に分離する（s 側 = 左帯・c 側 = 右帯）。

## DEAD-BELOW / HOLE-EMPTY / 単調性 [PROVED・全称]

- **DEAD-BELOW**: T_hi ≥ 1 ⟹ ε_hi = 0（または h_hi < 0 全 r）⟹ 条件付きゼロ。
- **HOLE-EMPTY**: T_lo > 1 ⟹ h_lo(r) ≤ 1−T_lo < 0（全妥当位置）⟹ hole 空・
  lo 条件自動充足・条件付き = W_hi ∩ 妥当域。
- **単調性**: T_lo・T_hi は k について厳密減少（w = π/(2k−2) 減少に対し
  cos(w−π/4) と 2sin((j+2)w/2+π/4)sin(jw/2) の両方が減少・
  (j+2)w/2 ≤ π/8 < π/4 の位相評価）。⟹ ε_lo・ε_hi は k について非減少。

## BIRTH [COMPUTED j=0..60 + 死側 PROVED]

K_hi(j) := min{k ≥ 2j+5: T_hi(j,k) < 1} とすると **k_birth(j) = K_hi(j)**
が j=0..60 で 60/60 完全一致（mode 3 B 列）。

- 死側（k < K_hi で条件付きゼロ）: DEAD-BELOW で PROVED。
- 生側（k = K_hi で条件付き存在）: T_lo(K_hi) > 1（margin min 8.7e-4・
  D/dropHi ≈ 1.70 が j=1..60 で安定・K2754 T-GAP の帰結）で HOLE-EMPTY 型
  出生（lo 条件自動充足）+ W_hi が妥当整数を含む（mode 4 window-cover
  正マージン）。COMPUTED（j ≤ 60）。

## CROSSING-REDUCTION [主結果・半PROVED+大域COMPUTED]

K_lo′(j) := max{k ≥ 2j+5: T_lo(j,k) > 1}（単調性より区間 [2j+5, K_lo′] で
T_lo > 1）とすると:

    c_max(j) = ⌈K_lo′/2⌉ − 1   (j ≥ 1)
    s_max(j) = ⌊K_lo′/2⌋ − j   (j ≥ 0)

- **k ≤ K_lo′ 側（PROVED の骨格）**: HOLE-EMPTY 型では条件付き = W_hi ∩ 妥当域。
  W_hi の右端 hiT = (π/4+ε_hi)/w の増加（ε_hi 非減少）と妥当域上限の組合せで
  c 側 argmax は K_lo′ 近傍の偶奇で決まり、window-cover 条件
  T_hi(K_lo′) < cos(3w/2)（k 偶）/ cos(w)（k 奇）が成立すれば c_max = ⌈K_lo′/2⌉−1。
  mode 4 で j=1..60 全正マージン（≥ +1.91e-3）。
- **k > K_lo′ 側（上界 PROVED + 等値 COMPUTED）**: hole が空でなくなると
  c_max(k) ≤ ⌈k−1−holeR(k)⌉・s_max(k) ≤ ⌈holeL(k)⌉−1−j。holeR は k に
  対し増加率 ≥ 1/2 で増加（ε_lo 非減少 + 2u 縮小）するため k > K_lo′ での
  右帯 c 値は K_lo′ での値を超えない。大域等値は mode 3（j=0..60・k ≤ 700
  全一致）と mode 5（j=20,25,30,35・k ≤ π(2j+3)²/4+50 全生存窓）で GLOBAL-OK。
- **j=0 の例外**: c 側は妥当性 c ≥ j+3 = 3 > ⌈K_lo′(0)/2⌉−1 = 2 で不成立。
  s 側は成立（s_max(0) = 3）。

## census 閉形式の修正 [COMPUTED・反例確定]

| 式 | 範囲 | 判定 |
|---|---|---|
| c_max(j) = 2j+3+⌊(j−1)/5⌋ | j=1..30 | 正確（mode 0 30/30 再現） |
| c_max(j) = 2j+3+⌊(j−1)/5⌋ | j=31,36,41,46,51,56,57 | **反例**（実際は 1 小さい） |
| s_max(j) = j+3+round(j/5) | j=18,23,28 | 不一致（round タイ） |

正しい生成則は K_lo′ 交点:

    K_lo′(j) = 4j + 7 + 2⌊(j−1)/5⌋ + e(j),  e(j) ∈ {−1, 0, 1}

（j=0..60・mode 3 E 列。e=−1 の初出は j=31・census 反例の位置と一致）。
K_lo′−K_hi ∈ {0,1}（j=0..60）・漸近 K_lo′ ≈ 4.4j+O(1)。
census 式は e(j) 項を無視した近似であり、j ≤ 30 でたまたま e ≥ 0 だった
ため正確に見えていた。

## K2755 (b)-CLOSE との接続

家族 F_j の ep− 生涯窓 [K_hi, k_death] の小 k 端（出生）が K_hi ≈ 4.4j+5.6。
K2755 LIFE-REDUCTION は k > k_off(j,2) を前提としており、本 item の出生帯
（[K_hi, k_off(j,2)) の条件付き = W_hi ∩ 妥当域 がその正体）と完全に補完し合う。
これで F_j の生涯が出生（T_hi = 1 交点）から死（k_death・linger h_lo 交叉）まで
閾値交点の言語で統一的に記述された。

## エピステミック状態

- WINDOW-HOLE・中心跨ぎ・DEAD-BELOW・HOLE-EMPTY・単調性: PROVED（手証明）。
- BIRTH: 死側 PROVED・生側 COMPUTED（j ≤ 60）+ 機構。
- CROSSING-REDUCTION: 下界側 PROVED の骨格（cover 条件は j ≤ 60 数値検証）・
  上界側上界 PROVED・大域等値 COMPUTED（j ≤ 60, k ≤ 700 + 4j 全生存窓）。
- census 反例: COMPUTED（j ≤ 60 で確定・反例は有限検証で十分）。
- LIMIT-LAW（α\* 収束・出生=最大の漸近的縮退）: PROVED（単調性+一様収束・初等）
  + 数値確認 j ≤ 3200。
- e(j) 非有界ドリフト: PROVED（LIMIT-LAW の系）+ COMPUTED（j ≤ 300）。
- gap K_lo′−K_hi ∈ {0,1}: COMPUTED（j ≤ 400）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. CROSSING-REDUCTION の全称化ギャップ3点: (a) window-cover 条件の全 j 証明、
   (b) k > K_lo′ 側で上界の等号が達成されること（c_max が K_lo′ 値を超えない
   こと）の全称証明、(c) e(j) ∈ {−1,0,1} の規則の決定（e=−1 の周期性）。
2. K_lo′ の摂動論的閉形式（4.4j の正体 = K_lo′/j → 4.4 の導出）と
   k_birth = K_hi の生側の全称化。
3. K2755 との統合: 出生帯 [K_hi, k_off(j,2)) の条件付きの完全記述と
   生涯窓 [K_hi, k_death] の両端の一般則。

## 追補（2026-12-21 0140z 第4成果・同セッション）: LIMIT-LAW と e(j) の非有界ドリフト

次課題2 が LIMIT-LAW で解けた。**e(j) に周期規則はなく、非有界の線形ドリフトだった**
（本体 §6 の「e ∈ {−1,0,1}」も j ≤ 60 のフィットに過ぎなかった）。

**LIMIT-LAW** [PROVED・全称漸近]: k = αj で T_lo → F(t)・T_hi → F(t)
（**同一の極限関数**・t = π/(4α)・
F(t) = (√2/2)(1+2(cos t+sin t)sin t) = (√2/2)(2+sin2t−cos2t)・一様収束）。
F′(t) = √2(cos2t+sin2t) > 0（t ∈ [0, π/4]）で F(0) = √2/2 < 1 < F(π/4) = 3√2/2
より F(t\*) = 1 の解は唯一:

    t* = (π/4 + asin(1−√2))/2 ≈ 0.179159789
    α* = π/(4t*) ≈ 4.383785949

T_lo・T_hi の厳密単調性（本体 §1）+ 挟みうちで
**K_hi(j)/j → α\* かつ K_lo′(j)/j → α\***（出生と最大が漸近的に同一点に縮退）。
数値: j=3200 で K_hi/j = 4.385625・K_lo′/j = 4.385937（単調収束・
K_hi−α\*j ≈ 5.9・K_lo′−α\*j ≈ 6.9 は O(1)）。

**系（e(j) 非有界）** [PROVED（LIMIT-LAW の系）+ COMPUTED]:
e(j) = K_lo′−(4j+7+2⌊(j−1)/5⌋) ≈ (α\*−4.4)j+O(1)（傾き −0.016214・
−1 低下 per ≈ 61.7j）で線形に −∞ へ。e=−2 初出 j=91・−3 は 156・−4 は 216・
−5 は 281（ステップ 60-65 が予測 61.67 と一致）。**census 式
c_max = 2j+3+⌊(j−1)/5⌋ の誤差は (α\*/2−2.2)j ≈ −0.0081j で線形・非有界に増大**
（j=400 で誤差 −3・予測 −3.2）。「7 点の反例」ではなく漸近的不正。

**gap** [COMPUTED j=1..400]: K_lo′−K_hi ∈ {0,1}（分布 {0: 118, 1: 282}）。
T_lo−T_hi = O(1/k)（K2754）と同一 F 収束から O(1) gap は自然。

**残る次課題（更新）**: (1) の (a)(b) は不変。第2次定数の決定
（K_lo′−α\*j ≈ 6.9 の O(1) 有界性の証明と閉形式・摂動展開の次項）。
gap ∈ {0,1} の全称化。

## 追補2（2026-12-21 0140z 第5成果・同セッション）: 第2次交点定数の閉形式

第2次定数が閉形式で完全決定された（追補1の残課題をクローズ）。

**第2次展開** [PROVED・漸近展開]: k = α\*j+c（c 固定・j → ∞）で
T_lo = F(t\*)+(t\*/j)G(c)+O(1/j²)・T_hi = F(t\*)+(t\*/j)G_hi(c)+O(1/j²)。
G・G_hi は c の一次関数で、交点定数は G(c₀) = 0・G_hi(chi0) = 0 の根。

1. **chi0 = α\*+1 が厳密に成立** [PROVED・三角恒等式]:
   √2+4cos(π/4+t\*)sin t\* = 2sin(π/4+2t\*)（恒等式）により約分されて
   **K_hi(j) = α\*(j+1)+1+O(1/j)**。出生点の閉形式が異常に綺麗。
   数値: j=10⁷ で実交点 5.383786431 vs 閉形式 5.383785949（誤差 4.8e-7）。
2. **c₀ = α\*+3/4+α\*sin(π/4+t\*)cos t\*/(2sin(π/4+2t\*)) ≈ 7.081159000**
   [PROVED・漸近]: **K_lo′(j) = α\*j+c₀+O(1/j)**。
   数値: j=10⁷ で実交点 7.081159403（誤差 4.0e-7・O(1/j) ✓）。
   （追補1で観測した「K_lo′−α\*j ≈ 6.9」の揺れは frac(α\*j) による。
   実交点は 7.081 で K_lo′ = ⌊α\*j+7.081⌋。）
3. **実gap定数 1.697373051 = mode-4 の「D/dropHi ≈ 1.70」の正体** [PROVED]:
   G−G_hi が c 非依存（両曲線は O(1/j) で平行）なので交点の実gap =
   D/|slope| = c₀−chi0 = α\*·sin(π/4+t\*)cos t\*/(2sin(π/4+2t\*))−1/4 が厳密に成立。
   D/dropHi は j=25600 で 1.697377 → 1.697373 へ収束。
4. **整数gap K_lo′−K_hi ∈ {0,1} の機構** [PROVED（大 j）+ COMPUTED j≤400]:
   実gap 1.697 ∈ (1,2) の floor/ceil 圧縮（K_lo′ = ⌊x+c₀⌋・
   K_hi = ⌊x+chi0⌋+1 ⟹ gap = ⌊x+c₀⌋−⌊x+chi0⌋−1 ∈ {0,1}）。
   分布 {0: 118, 1: 282}。

**帰結**: c_max(j) ≈ (α\*/2)j+c₀/2−1 ≈ 2.191893j+2.54。
F_j 族の出生・最大・gap が全て t\* = (π/4+asin(1−√2))/2 だけで書ける
閉形式で決定された（追補1・2で次課題2と「第2次定数」をクローズ）。

残る次課題（更新2）: (1)(a) window-cover の全 j 証明・(b) k > K_lo′ 側
等号の全称証明。第3次展開（O(1/j) 項の閉形式）。

## 追補3（2026-12-21 0210z・別セッション）: BIRTH 生側の全称化と出生パリティ則（K2757）

次課題2「k_birth = K_hi の生側の全称化」が K2757 で完全解決された
（kit: research/experiments/birth-univ-0210z-20261221/）。

1. **STEP-GAP 恒等式** [PROVED・初等]: T_lo(j,k) − T_hi(j,k−1) = C − B′ − A′
   （積和差公式による厳密分解）。出生証明に必要なのは段差比較（O(1/k)）で
   あり、K2754 T-GAP（同一 k・差 O(1/k²)）の下界では強さ不足だった。
2. **STEP-GAP 領域不等式** [PROVED・全称]: k ≥ 4j+5, ≠(0,5) で
   T_lo(j,k) > T_hi(j,k−1)。有理定数チェーン（π < 22/7 のみ）+
   k 単調・j 単調（margin′ ≥ 1.455 > 0）で 2 点 (0,6),(1,9) の
   BigInt 厳密検証に帰着。
3. **PRE-BIRTH** [PROVED・全称 j ≥ 1]: T_hi(j,4j+4) ≥ 1.03116 > 1
   ⟹ K_hi(j) ≥ 4j+5。
4. **BIRTH-UNIV** [PROVED・全称]: T_lo(j,K_hi(j)) > 1。j=0 は直接認証
   （T_lo(0,5) ≥ 1.07923 > 1）・j ≥ 1 は PRE-BIRTH × STEP-GAP × K_hi 最小性。
   **出生は常に HOLE-EMPTY 型**。系: K_lo′ ≥ K_hi が PROVED 昇格
   （追補2の整数 gap ∈ {0,1} の下側が全称確定。上側 ≤1 は COMPUTED のまま）。
5. **BIRTH-MEMBER パリティ則** [PROVED・全称]: k = K_hi で
   - K_hi 奇数 ⟹ 中心整数 r = (K_hi−1)/2（rw = π/4 ちょうど・妥当域内・
     除外 r = k−j−2 は不成立）が常にメンバー ⟹ **k_birth = K_hi 無条件**。
   - K_hi 偶数 ⟹ **k_birth = K_hi ⟺ T_hi(j,K_hi) < cos(w/2)**（同値・両方向）。
   - 本体 §4 BIRTH の census 60/60 は「奇数 30（無条件 PROVED）+
     偶数 31（cover 成立）」として構造説明された。
   - cover の全称成立は非主張（1−T_hi ~ O(1/k) vs 1−cos(w/2) ~ π²/8k² の
     frac near-miss で破れうる。e(j)・census 閉形式と同じ「小 j フィット」
     の教訓を適用）。COMPUTED: j ≤ 10⁶ で違反 0（偶数 500000 件・
     min margin 7.96e-13 at j=973784・float horizon k ~ 2.4e7）。

**エピステミック表の更新**: BIRTH は「死側 PROVED・生側 COMPUTED (j ≤ 60)」
から「**生側・死側とも PROVED（全称）+ メンバー側は奇数 PROVED・
偶数 cover 同値（cover は COMPUTED j ≤ 10⁶ 違反 0）**」へ。

**残る次課題（更新3）**: (1)(a) window-cover の全 j 証明（c_max 側）は
K2757 §8 の候補3（同手法の適用・端点 argmax で cos(3w/2)/cos(w) 条件）。
偶数出生 cover の全称決定・カバー不成立時の k_birth 決定は K2757 次課題。

## 追補4（2026-12-21 0300z・別セッション）: ギャップ(b)の解決 — 反例 3件と EXCEED-EVENT 還元（K2758）

次課題(1)(b)「k > K_lo′ 側で c_max が K_lo′ 値を超えないこと」に着手した結果、
**主結果の c_max 式は j = 375, 5013, 52404 で反例**であることが確定し（K2758・kit:
research/experiments/cmax-exceed-0300z-20261221/）、超過条件が単一の
明示的 frac near-miss イベントに完全還元された。

1. **反例 3件** [PROVED級・60桁区間演算]: いずれも K_lo′ = K_hi（gap 0・偶数）で
   BAD_c 発火（T_lo(j,K_lo′+1) > cos(7u/4) ∧ T_hi(j,K_lo′+1) < cos(w)）。
   witness (375,1651,826)→c=825（cForm=824）・(5013,21983,10992)→c=10991（10990）・
   (52404,229735,114868)→c=114867（114866）。η/s₁ = 0.99839/0.99993/0.999993。
   j=375・5013 はメンバー全列挙（全生存窓）で超過 witness は k=K_lo′+1 の r* のみ
   と完全確定。j=52404 は witness 検証済み（全列挙は次課題）。s_max は3件とも不変。
   e(j) ドリフト・出生 cover と同じ「小 j フィット」クラス（K2757 が警告した frac near-miss）。
2. **EXCEED-EVENT 還元** [PROVED]: 超過候補は鏡映中心 (k−1)/2 の近傍整数のみ
   （最小オフセット: c 側 k* = K_lo′+1（偶）/K_lo′+2（奇）・r* = (k*+1)/2、
   s 側 k*_s = K_lo′+2（偶）/K_lo′+1（奇）・r_s = k*_s/2）。位相は厳密に
   c 側 (h_lo,h_hi) = (7u/4, w)・s 側 (3u/4, w/2)（有理恒等式）。
   **超過 ⟺ BAD_c(j) := [K_lo′ 偶 ∧ T_lo(j,K_lo′+1) > cos(7u/4) ∧ T_hi(j,K_lo′+1) < cos(w)]**
   （このとき c_max = ⌈K_lo′/2⌉）または BAD_s(j)（奇・cos(3u/4)/cos(w/2)・
   s_max = ⌊K_lo′/2⌋+1−j）または tail オフセット m ≥ 2 の明示的位相条件。
   h_lo 側だけが本物の frac near-miss（1−T_lo(K_lo′+1) = s₁−η ∈ [0, s₁)）。
   h_hi 側は実質常に成立（j ≤ 2×10⁶ 全 j 発火・min margin 6.3e-8）。
3. **step 下界ブロック** [PROVED・全称 j ≥ 1]: dT_lo/du ≥ 3.22
   （k ≥ K_lo′ ≥ K_hi ≥ 4j+5 の明示的三角評価）⟹ step ≥ 4.10u²（実測 min 5.454）
   ⟹ c 側奇数最小オフセット（m=2）と s 側偶数最小オフセット（m=2）は全称ブロック。
   tail は m ∈ {2..5}（c 側偶）・{3..7}（c 側奇）・m ≤ 12（s 側）が定数チェーンで
   PROVED、j 依存拡張 m ≲ 3.4j、大 m は漸近マージン √2π(1.2j−1.5)/(4k) > 0
   （j ≥ 2）でブロック。中間帯は COMPUTED（j ≤ 1000 全生存窓 0 違反）。
4. **修正式**: **c_max(j) = ⌈K_lo′/2⌉−1+BAD_c(j)**・**s_max(j) = ⌊K_lo′/2⌋−j+BAD_s(j)**
   （tail 部分は PROVED 範囲 + COMPUTED j ≤ 1000 全生存窓 0 違反）。
   統計: P(BAD_c h_lo 発火) = O(1/j) ⟹ 反例は対数密度で蓄積
   （「生成的には真、稠密に偽」・実測経験定数 ≈ 0.21・3件とも gap=0 位相
   （frac(x_hi) が境界 0.303 直下）に密集）。
5. **COMPUTED**: census j ≤ 1000（メンバー全列挙・全生存窓）: c 超過 1（j=375 のみ）・
   s 超過 0・出生判定 1000/1000・偶数 cover FAIL 0（min margin 8.16e-8 at j=554）。
   diag j ≤ 1000（O(1) 区間判定・独立実装）: 位相恒等式 1000/1000・PROVED ブロック全正。
   badscan j ≤ 2×10⁶（BAD_c/BAD_s の O(1) 事前判定）: BAD_c 発火 3（375, 5013, 52404）・
   BAD_s 発火 0（sLo min margin +7.88e-15 at j=1156027）・
   window-cover（(1)(a)・k = K_lo′）不成立 0（min margin 2.59e-8 at j=1999974）。

**エピステミック表の更新**: CROSSING-REDUCTION は「k ≤ K_lo′ 側 PROVED 骨格 +
k > K_lo′ 側 上界 PROVED・大域等値 COMPUTED」から
「**上界の等号は全称では達成されない（反例 3件）。正しい c_max 式は +BAD_c 補正。
s_max 式は j ≤ 2×10⁶ 反例なし（BAD_s h_lo 発火 0）**」へ。

**残る次課題（更新4）**: (1)(a) window-cover 全 j 証明は EXCEED-EVENT と同じ
中心直近整数位相に還元可能（候補）。TAIL 中間帯（3.4j < m < k_death）の全称化。
BAD_c の拡張精度による j ≤ 10⁷⁺ 分布スキャン（倍精度は j ~ 2×10⁶ が限界）。
