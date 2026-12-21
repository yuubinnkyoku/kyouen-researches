# Claim 0300z 2026-12-21: c_max 式の反例 3件と EXCEED-EVENT 還元

- status: CLOSED (kit + K2758 + K2756 追補4 published)
- session: fast lane, 0300z 2026-12-21 (単独セッション・famladder 系)
- outcome: **K2756 残課題 (1)(b)「k > K_lo′ 側で c_max が K_lo′ 値を超えないこと」に
  否定的解決（反例 3件発見）+ 超過条件の完全還元（K2758）**。
  - 反例 3件 [PROVED級・60桁区間演算]: c_max(j) = ⌈K_lo′/2⌉−1 は
    j = 375, 5013, 52404 で反例（いずれも +1 超過・K_lo′ = K_hi gap 0・偶数）。
    witness: (375,1651,826)→c=825・(5013,21983,10992)→c=10991・
    (52404,229735,114868)→c=114867（cForm = 824/10990/114866）。
    η/s₁ = 0.99839/0.99993/0.999993。j=375・5013 はメンバー全列挙
    （全生存窓 k ≤ 445622/78,999,944）で超過 witness は r* のみと完全確定。
    j=52404 は witness + tail 3 段ブロック（m ≤ 12・m ≤ 3.4j が PROVED・中間帯は tailblock.js の格子検証で COMPUTED-grid・114 j 値・単調減少違反 0・マージン 42%）で c_max(52404) = 114867・s_max = sForm と確定。s_max は3件とも不変。
  - EXCEED-EVENT 還元 [PROVED]: 超過候補は鏡映中心 (k−1)/2 の近傍整数のみ。
    最小オフセット位相は厳密に c 側 (7u/4, w)・s 側 (3u/4, w/2)（有理恒等式）。
    超過 ⟺ BAD_c(j) := [K_lo′ 偶 ∧ T_lo(j,K_lo′+1) > cos(7u/4) ∧ T_hi(j,K_lo′+1) < cos(w)]
    ∨ BAD_s(j) := [K_lo′ 奇 ∧ T_lo(j,K_lo′+1) > cos(3u/4) ∧ T_hi(j,K_lo′+1) < cos(w/2)]
    ∨ tail m ≥ 2 の明示的位相条件。h_lo 側のみ本物の frac near-miss
    （1−T_lo(K_lo′+1) = s₁−η ∈ [0, s₁)）。h_hi 側は実質常に成立
    （j ≤ 2×10⁶ 全 j 発火・min margin 6.3e-8）。
  - step 下界ブロック [PROVED・全称 j ≥ 1]: dT_lo/du ≥ 3.22 ⟹ step ≥ 4.10u²
    （実測 min 5.454）⟹ c 側奇数最小オフセット・s 側偶数最小オフセットは全称ブロック。
    tail は m ∈ {2..5}（c 側偶）・{3..7}（c 側奇）・m ≤ 12（s 側）PROVED・
    j 依存拡張 m ≲ 3.4j・大 m 漸近ブロック（j ≥ 2）。中間帯は COMPUTED。
  - 修正式: c_max(j) = ⌈K_lo′/2⌉−1+BAD_c(j)・s_max(j) = ⌊K_lo′/2⌋−j+BAD_s(j)。
    P(BAD_c h_lo) = O(1/j) ⟹ 反例は対数密度で蓄積
    （「生成的には真、稠密に偽」・実測経験定数 ≈ 0.21・gap=0 構造 3/3）。
  - COMPUTED: census j ≤ 1000（メンバー全列挙）: c 超過 1（j=375 のみ）・
    s 超過 0・出生判定 1000/1000・cover FAIL 0。census1 j=375/5013: witness r* のみ。
    diag j ≤ 1000（独立実装）: 位相恒等式 1000/1000・PROVED ブロック全正。
    badscan j ≤ 2×10⁶: BAD_c 発火 3（375, 5013, 52404）・BAD_s 発火 0
    （sLo min margin +7.88e-15 at j=1156027）・window-cover (1)(a) 不成立 0
    （min margin 2.59e-8 at j=1999974）。K2757 パリティ則メンバーベース 1000/1000。
  - tailblock（COMPUTED-grid）: 114 j 値で中間帯の c/s 両側上界ブロック確認
    （g = k−holeR < ⌈K_lo′/2⌉・holeL < ⌊K_lo′/2⌋+1・格子単調減少・違反 0）。
  - sgraze（40 桁厳密区間演算・PROVED級格上げ）: j ≤ 2×10⁶ を 5 chunk で全走査
    （倍精度 seed + 境界厳密検証・曖昧判定 0）。**BAD_c 発火はちょうど 3件・
    BAD_s 0・cover (1)(a) 成立が PROVED 級で確定**（倍精度 s 側限界 ~1.2×10⁶ を解消）。
    s 側グレージング j=1156027 は sLo = +7.916205e-15 ≫ 誤差 1e-28 で厳密に非発火
    （同 j は全域 η/s₁ max 0.9999997720・gap=0 構造の s 側現出）。
    経験定数 3/ln(2×10⁶) = 0.2068。バグ修正 2件（cos/sin 割当・atan term 更新）は
    double との成分比較で検出。
  - 機械: census/census1/diag/badscan 決定的 2 回 byte 一致・
    verify375/verifyfires 60 桁区間演算。
  - バグ修正 2件: census.js 帯分離（c = k−r は右帯 r > k/2 のみ）・
    badscan.js h_hi 側符号（fire ⟺ cos(w) − T_hi > 0）。
- published: research/experiments/cmax-exceed-0300z-20261221/ (README・PROOF・
  verify375.py・verifyfires.py・census.js・census1.js・diag.js・badscan.js・
  tailblock.js・sgraze.py・outputs 18 件・MANIFEST) + K2758-cmax-exceed.md (computed) +
  K2756 追補4 + log + 本 claim CLOSED。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
