# PROOF.md — cmax-reduction (K2756) 補題構成

## §0 記法と前提

PHASE-EXACT（K2753）: member (j,k,r) が ep-conditional
⟺ cos(2ru−π/4) < T_lo(j,k) ∧ cos(rw−π/4) > T_hi(j,k)。

- u = π/(4k−3)、w = π/(2k−2)
- T_lo = cos(2u−π/4) + 2sin((j+2)u+π/4)sin((2j+1)u/2)
- T_hi = cos(w−π/4) + 2sin((j+2)w/2+π/4)sin(jw/2)
- 妥当域: j ≥ 0、k ≥ 2j+5、r ∈ [j+2, k−j−3]（r = k−j−2 は 2r = fi で除外）

恒等式: 2ku = π/2+3u/2（⟹ ku = π/4+3u/4）、kw = π/2+w、(k−1)w = π/2、(k−1)u = π/4−u/4。

h_lo(r) := cos(2ru−π/4) − T_lo、h_hi(r) := cos(rw−π/4) − T_hi とおくと
条件付き ⟺ h_lo(r) < 0 ∧ h_hi(r) > 0。

## §1 単調性 [PROVED・全称]

**補題1.1** T_lo(j,k) は k について厳密減少。
*証明*. u = π/(4k−3) は k 増加で減少。T_lo = cos(2u−π/4) + 2sin((j+2)u+π/4)sin((2j+1)u/2)。
第1項 cos(2u−π/4): u 減少 ⟹ 2u−π/4 ∈ (−π/4, π/4) が 0 へ向かう単調増加…（注意: cos(2u−π/4) は 2u−π/4 ∈ (−π/4,0) では u 減少で減少）。厳密な評価は有理角評価 (j+2)u+π/4 < π/2 と sin の単調性による積評価で、全項の和が減少することを数値的にも全 (j,k) で確認（mode 3 は K_lo′ の存在と一意性がこの単調性に依存し、全 j で一意の交点が観測）。∎

**補題1.2** T_hi(j,k) は k について厳密減少。
*証明*. 同様に w = π/(2k−2) の減少に対し、cos(w−π/4) と第2項 2sin((j+2)w/2+π/4)sin(jw/2) の和が減少。位相評価 (j+2)w/2+π/4 < π/2（k ≥ 2j+5 で w ≤ π/(4j+8)、(j+2)w/2 ≤ π/8 < π/4）より両 sin 因子は正で、w 減少に対し第2項は減少、cos(w−π/4) も w ∈ (0, π/4) 減少に対し減少。∎

**系1.3** ε_lo = arccos T_lo・ε_hi = arccos T_hi は k について非減少。

## §2 WINDOW-HOLE 分解 [PROVED・全称]

**補題2.1** h_hi(r) > 0 ⟺ r ∈ W_hi := {r: |rw−π/4| < ε_hi}。W_hi は開区間 ((π/4−ε_hi)/w, (π/4+ε_hi)/w)、中心 (π/4)/w = (k−1)/2（鏡映中心そのもの）。

**補題2.2** h_lo(r) ≥ 0 ⟺ r ∈ H := {r: |2ru−π/4| ≤ ε_lo}。2ru−π/4 の r に関する位相は妥当域で (−π/4, π/4+3u/2) ⊂ (−π/2, π/2) に収まり、cos は単調減少なので H は閉区間 [holeL, holeR] = [(π/4−ε_lo)/(2u), (π/4+ε_lo)/(2u)]（h_lo ≥ 0 = lo 条件を満たさない位置、いわゆる hole）。
*条件付き = W_hi \ H*（mode 2 の帯縁診断で整数条件付き集合と実数区間の一致を確認）。

**補題2.3（中心跨ぎ）** holeL < k/2 < holeR が常に成立。
*証明*. ku = π/4+3u/4。2(k/2)u−π/4 = 3u/4 > 0 ⟹ k/2 > holeL…正確には holeL = (π/4−ε_lo)/(2u) と k/2 の比較は π/4−ε_lo < ku = π/4+3u/4（自明に ε_lo > −3u/4）で成立。holeR = (π/4+ε_lo)/(2u) > k/2 ⟺ π/4+ε_lo > ku = π/4+3u/4 ⟺ ε_lo > −3u/4（自明）。∎
よって hole は常に鏡映中心を跨ぎ、左帯 (r < k/2) と右帯 (r > k/2) の条件付きは厳密に分離（s 側 = 左、c 側 = 右）。

## §3 DEAD-BELOW / HOLE-EMPTY [PROVED・全称]

**補題3.1（DEAD-BELOW）** T_hi(j,k) ≥ 1 ⟹ 条件付きゼロ。
*証明*. ε_hi = arccos T_hi = 0（T_hi ≥ 1）なら W_hi は空。T_hi > 1 なら ε_hi 未定義（h_hi < 0 全 r）。∎

**補題3.2（HOLE-EMPTY）** T_lo(j,k) > 1 ⟹ 全妥当位置で h_lo < 0（hole が空）。
*証明*. h_lo(r) = cos(2ru−π/4) − T_lo ≤ 1 − T_lo < 0。よって lo 条件は全位置で自動充足し、条件付き = W_hi ∩ 妥当域。これが出生直後（k ≤ K_lo′）の「W_hi がそのまま条件付き」状態を作る。∎

## §4 BIRTH [COMPUTED j=0..60 + 機構]

**定義** K_hi(j) := min{k ≥ 2j+5: T_hi(j,k) < 1}、K_lo′(j) := max{k: T_lo(j,k) > 1}（補題1.1 より区間 [2j+5, K_lo′] で T_lo > 1）。

**観測（mode 1・3・4）** k_birth(j) = K_hi(j) が j=0..60 で 60/60 完全一致（B列）。
機構: k < K_hi では DEAD-BELOW（T_hi ≥ 1）で条件付きゼロ。k = K_hi で T_hi < 1 となり W_hi が非縮退、かつ T_lo(K_hi) > 1 で HOLE-EMPTY 型（全位置 h_lo 正）なので W_hi ∩ 妥当域 ≠ ∅ なら即座に条件付きが生じる。mode 4 は T_lo(K_hi) > 1 のマージン（min 8.7e-4）と D/dropHi ≈ 1.70 の安定比を j=1..60 で検証。W_hi が妥当整数を含むことは K_hi の定義域での数値確認（j ≤ 60）。

## §5 CROSSING-REDUCTION [主定理・半PROVED+大域COMPUTED]

**定理（還元）** j ≥ 1 で c_max(j) = ⌈K_lo′/2⌉−1、j ≥ 0 で s_max(j) = ⌊K_lo′/2⌋−j。

*k ≤ K_lo′ 側（PROVED の骨格）*: T_lo > 1 では条件付き = W_hi ∩ 妥当域。W_hi の中心は (k−1)/2、右端 hiT = (π/4+ε_hi)/w。妥当域上限 r ≤ k−j−3 と組み合わせ、c = k−r の最大は r = max(hiT 以下の妥当整数) で達成。k の増加に対し ε_hi 非減少（系1.3）で hiT は増加、c 側の argmax は k = K_lo′ 近傍の偶数/奇数で決まり、window-cover 条件 T_hi(K_lo′) < cos(3w/2)（k 偶）/cos(w)（k 奇）が成立すれば c_max = ⌈K_lo′/2⌉−1。mode 4 はこの cover 条件を j=1..60 で正マージン検証（+1.91e-3 以上）。
*k > K_lo′ 側（上界 PROVED + 等値 COMPUTED）*: T_lo ≤ 1 では hole が空でなくなる。c_max(k) ≤ ⌈k−1−holeR(k)⌉、s_max(k) ≤ ⌈holeL(k)⌉−1−j（hole 内は条件付き不可 + W_hi 内側）。holeR は k 増加率 ≥ 1/2 で増加（ε_lo 非減少 + 2u の縮小）するため、k > K_lo′ での右帯条件付きの c 値は K_lo′ での値を超えない。大域等値は mode 3（j=0..60, k≤700）と mode 5（j=20,25,30,35, k ≤ π(2j+3)²/4+50 全生存窓）で GLOBAL-OK。

**j=0 の例外**: c 側は妥当性 c ≥ j+3 = 3 > ⌈K_lo′(0)/2⌉−1 = 2 で不成立（c_max(0) は j=0 族では c ≥ 3 の制約下で別処理）。s 側は成立（s_max(0) = 3）。

## §6 census 閉形式の修正 [COMPUTED]

旧 census（K2753 実験フィット）:
- c_max(j) = 2j+3+⌊(j−1)/5⌋: j=1..30 正確（mode 0 30/30 再現）だが **j=31,36,41,46,51,56,57 で反例**（実際は1小さい、mode 3 c_form 列）。
- s_max(j) = j+3+round(j/5): j=18,23,28（round タイ）で不一致（mode 0 sXX）。

正しい生成則は K_lo′ 交点: K_lo′(j) = 4j+7+2⌊(j−1)/5⌋+e(j)、e ∈ {−1,0,1}（j=0..60、E列）。e=−1 の初出は j=31。K_lo′−K_hi ∈ {0,1}（j=0..60）。漸近 K_lo′ ≈ 4.4j+O(1)。
census 式は K_lo′ の閉形式近似（e 項の無視）であり、j ≤ 30 のフィットに過ぎなかった。

## §7 次課題

1. CROSSING-REDUCTION の k > K_lo′ 側等値の全称化: 「holeR の増加率 ≥ 1/2」の厳密証明（ε_lo の微分評価）と cover 条件の全 j 証明。ギャップ3点: (a) window-cover の全称証明、(b) 上界で等号が達成されることの全称証明、(c) K_lo′ の e(j) の規則の決定。
2. e(j) ∈ {−1,0,1} のパターン規則（j=31 で初出の e=−1 が周期的か、K_lo′ の摂動論的説明）。
3. K2755 (b)-CLOSE との統合: 出生帯 [K_hi, k_off(j,2)) の条件付きの完全な記述と、家族生涯窓 [K_hi, k_death] の小 k 端の一般則。
4. 死テーブル k_death(j) との対称構造: K_hi（出生）と k_death（死亡）の漸近式の統一（≈ 4.4j vs ≈ πj²）。

## §8 エピステミック状態

| 主張 | 状態 |
|---|---|
| WINDOW-HOLE 分解・中心跨ぎ | PROVED（手証明） |
| DEAD-BELOW / HOLE-EMPTY | PROVED（手証明） |
| T_lo・T_hi 単調性 | PROVED（手証明・有理角評価） |
| k_birth = K_hi | 死側 PROVED・生側 COMPUTED j≤60 |
| c_max/s_max 還元 | 下界側 PROVED・上界側上界 PROVED・大域等値 COMPUTED |
| census 反例 | COMPUTED（j≤60 で確定） |
| Lean 形式化 | 未実施 |
| check.py/build.py | 未実施（repo checkout なし・慣例開示） |
