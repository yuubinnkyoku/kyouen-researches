# cmax-exceed 0300z (2026-12-21): CROSSING-REDUCTION ギャップ(b) — 反例 3件と EXCEED-EVENT 還元 (K2758)

fast lane 0300z セッション（famladder 系）。K2756 CROSSING-REDUCTION の残課題
(1)(b)「k > K_lo′ 側で c_max が K_lo′ 値を超えないことの全称証明」に着手し、
**主結果 c_max(j) = ⌈K_lo′/2⌉−1 の反例を3件発見**（j = 375, 5013, 52404）、
超過条件を単一の明示的 frac near-miss イベント（BAD_c/BAD_s）に完全還元した（K2758）。

## 主要結果

1. **反例 3件** [PROVED級・60桁区間演算]:

   | j | K_lo′ = K_hi | gap | witness (k, r) | c | cForm | η/s₁ |
   |---|---|---|---|---|---|---|
   | 375 | 1650 | 0 | (1651, 826) | **825** | 824 | 0.99839 |
   | 5013 | 21982 | 0 | (21983, 10992) | **10991** | 10990 | 0.99993 |
   | 52404 | 229734 | 0 | (229735, 114868) | **114867** | 114866 | 0.999993 |

   全て BAD_c 発火（h_lo: T_lo(K_lo′+1) − cos(7u/4) > 0・h_hi: cos(w) − T_hi > 0）。
   verify375.py / verifyfires.py が 60 桁区間演算（Machin π・Taylor 剰余・
   全誤差 ≤ 1e-50）で厳密検証。j=375・5013 はメンバー全列挙（全生存窓
   k ≤ 445622 / 78,999,944）で c 超過 witness は k=K_lo′+1 の r* のみと確定。
   j=52404 は witness + tail 3 段ブロック（m ≤ 12・m ≤ 3.4j が PROVED・
   中間帯は g(k) = k − holeR(k) / holeL(k) の格子検証で COMPUTED-grid）で
   **c_max(52404) = 114867・s_max(52404) = sForm と確定**。
   **3件とも K_lo′ = K_hi（gap 0・偶数）**: 一次漸近では発火は
   frac(x_hi) が境界 0.303 の直下に密集する位相でのみ起こり、これは gap = 0 側。
2. **EXCEED-EVENT 還元** [PROVED]: 超過候補は鏡映中心 (k−1)/2 の近傍整数のみ。
   最小オフセット（c 側 k* = K_lo′+1（偶）/K_lo′+2（奇）・r* = (k*+1)/2、
   s 側 k*_s = K_lo′+2（偶）/K_lo′+1（奇）・r_s = k*_s/2）の位相は厳密に
   c 側 (h_lo, h_hi) = (7u/4, w)・s 側 (3u/4, w/2)（有理恒等式・機械検証）。
   **超過 ⟺ BAD_c(j) := [K_lo′ 偶 ∧ T_lo(j,K_lo′+1) > cos(7u/4) ∧ T_hi(j,K_lo′+1) < cos(w)]**
   または **BAD_s(j) := [K_lo′ 奇 ∧ T_lo(j,K_lo′+1) > cos(3u/4) ∧ T_hi(j,K_lo′+1) < cos(w/2)]**
   または tail オフセット m ≥ 2 の明示的位相条件。
   h_lo 側だけが本物の O(u²) frac near-miss（1−T_lo(K_lo′+1) = s₁−η ∈ [0, s₁)）。
3. **step 下界ブロック** [PROVED・全称 j ≥ 1]: dT_lo/du ≥ 3.22（k ≥ K_lo′ ≥ 4j+5
   の明示的三角評価）⟹ step ≥ 4.10u²（実測 min 5.454）⟹ c 側奇数最小
   オフセット（m=2）・s 側偶数最小オフセット（m=2）は全称ブロック。
   tail は m ∈ {2..5}（c 側偶）・{3..7}（c 側奇）・m ≤ 12（s 側）が定数チェーンで
   PROVED、j 依存拡張で m ≲ 3.4j、大 m は漸近マージン √2π(1.2j−1.5)/(4k) > 0
   （j ≥ 2）でブロック。中間帯は COMPUTED（j ≤ 1000 全生存窓 0 違反）。
4. **修正式**: **c_max(j) = ⌈K_lo′/2⌉−1+BAD_c(j)**・**s_max(j) = ⌊K_lo′/2⌋−j+BAD_s(j)**。
   統計: P(BAD_c h_lo 発火) = O(1/j) ⟹ 反例は対数密度で蓄積
   （「生成的には真、稠密に偽」）。実測経験定数 c ≈ 0.21（3件/ln(2×10⁶)）。
   h_hi 側は全 j 成立（j ≤ 2×10⁶・min margin 6.3e-8）で実質常に真。

## COMPUTED 検証（決定的・2 回実行 byte 一致）

- **census.js**（メンバー全列挙・全生存窓・帯分離修正版）: j ≤ 1000 で
  c 超過 1（j=375 のみ）・s 超過 0・出生判定 1000/1000・cover FAIL 0。
- **census1.js**（単一 j・全生存窓・witness 詳細出力）: j=375・5013 で
  c 超過 witness は k=K_lo′+1 の r* のみ・s 超過なし。
- **diag.js**（O(1) 区間判定・メンバー列挙と独立）: j ≤ 1000 で
  c 超過 1（375:1651:r826）・s 超過 0・位相恒等式 1000/1000・
  PROVED ブロック全正（c-odd min 7.88e-5・s-even min 7.86e-5）。
- **badscan.js**（BAD_c/BAD_s の O(1) 事前判定・K_lo′ 二分探索）:
  j ≤ 2×10⁶ で BAD_c 発火 3（375, 5013, 52404）・BAD_s 発火 0
  （sLo min margin +7.88e-15 at j=1156027・倍精度限界）・
  window-cover（K2756 (1)(a)）不成立 0（min margin 2.59e-8 at j=1999974）。
  発見手段（verifyfires.py の厳密検証と二重検証構造）。
- **tailblock.js**（中間帯上界の格子検証・COMPUTED-grid）: 114 j 値で
  g(k) = k − holeR(k) < ⌈K_lo′/2⌉（c 側）・holeL(k) < ⌊K_lo′/2⌋+1（s 側）が
  中間帯 [K_lo′+max(13, 3.4j), k_death] 全域で成立・格子単調減少（違反 0）・
  最大は常に左端（j=52404 で g_max = 66519 vs target 114867・マージン 42%）。
- **verify375.py / verifyfires.py**: 60 桁区間演算による反例の厳密検証
  （K_lo′/K_hi 同定・BAD_c 両側発火・witness 妥当性・c−cForm = 1）。
- **sgraze.py**（40 桁厳密区間演算による全域スキャン・倍精度 badscan の
  PROVED 級格上げ）: j ≤ 2×10⁶ を 5 chunk×400000 で全走査。
  全 K_lo′/K_hi 同定・イベント・cover 符号判定が誤差界（~1e-28）超過の
  マージンで決着、**曖昧判定 0**。結果: **BAD_c 発火はちょうど 3件
  （375, 5013, 52404）・BAD_s 発火 0・window-cover (1)(a) 不成立 0**
  （min margin 2.594140e-8 at j=1999974）がいずれも PROVED 級で確定。
  **s 側グレージング j=1156027 は厳密に正**（sLo margin = +7.916205e-15
  ≫ 誤差 1e-28 → 非発火）。同 j は全域 η/s₁ max（0.9999997720）かつ
  全域 min s₁（1.467e-14）でもあり、gap=0・η→1⁻ 構造の s 側現出。
  境界グレージング: min T_lo(K_lo′)−1 = 2.381e-14（j=1091108）・
  min 1−T_hi(K_hi) = 1.980e-14（j=1560559）。倍精度 badscan の
  c 側一致（cLo min −2.916749e-8 at j=375）を交叉検証。

## ファイル

| ファイル | 役割 |
|---|---|
| PROOF.md | 証明メモ（§0 記法・§1 LEMMA 1・§2 LEMMA 2・§3 THEOREM・§4 LEMMA 3・§5 反例 3件・§6 修正式と統計・§7 エピステミック・§8 次課題） |
| census.js | メンバー全列挙 census（`node census.js J`・決定的） |
| census1.js | 単一 j メンバー全列挙・witness 詳細（`node census1.js J`・決定的） |
| diag.js | O(1) 区間判定診断 + BAD_c/BAD_s イベント追跡（`node diag.js J`・決定的） |
| badscan.js | BAD_c/BAD_s の O(1) 事前判定・大域スキャン（`node badscan.js J`・決定的・K_lo′ 二分探索） |
| tailblock.js | 中間帯上界 g/holeL の格子検証（`node tailblock.js`・決定的・COMPUTED-grid） |
| verify375.py | 反例 j=375 の 60 桁区間演算検証 |
| verifyfires.py | 反例 j=5013, 52404 の 60 桁区間演算検証 |
| sgraze.py | 40 桁厳密区間演算による BAD_c/BAD_s/cover 全域スキャン（`python3 sgraze.py J0 J1 [detail]`・決定的・倍精度 seed + 境界厳密検証） |
| outputs/census380.txt | census j ≤ 380 出力 |
| outputs/census1000.txt | census j ≤ 1000 出力 |
| outputs/census5013.txt | census1 j=5013 出力（全生存窓・witness） |
| outputs/diag400.txt | diag j ≤ 400 出力 |
| outputs/diag1000.txt | diag j ≤ 1000 出力 |
| outputs/badscan1000.txt | badscan j ≤ 1000 出力（diag と独立実装で一致） |
| outputs/badscan100k.txt | badscan j ≤ 10⁵ 出力（5013・52404 発見） |
| outputs/badscan1m.txt | badscan j ≤ 10⁶ 出力（追加発火なし・sLo/cover margin 測定） |
| outputs/verify375.txt | verify375.py 出力 |
| outputs/verifyfires.txt | verifyfires.py 出力 |
| outputs/tailblock.txt | tailblock.js 出力（114 j 値・中間帯ブロック） |
| outputs/sgraze.txt | sgraze グレージング窓 [1146027, 1166027] 出力（detail 付き・j=1156027 の厳密値） |
| outputs/sgraze-c1.txt〜sgraze-c5.txt | sgraze 5 chunk（各 400000 j）の JSON サマリ |
| outputs/sgraze-full.txt | sgraze 全域結合サマリ（j ≤ 2×10⁶・PROVED 級） |
| MANIFEST-sha256.txt | 全ファイル sha256 |

## 決定性

- census.js・census1.js・diag.js・badscan.js・tailblock.js は日時・乱数・並列性を
  出力に含まない。2 回実行で byte-identical（md5 は MANIFEST 参照）。
  verify375.py・verifyfires.py・sgraze.py も決定的（decimal・固定式・
  sgraze はグレージング窓で 2 回実行 byte 一致を確認済み）。
- census.js の帯分離バグ（c = k−r を r > k/2 の右帯のみに限定しない
  初期版）は本セッションで発見・修正済み。修正前の「全 j 超過」はアーティファクト。
- badscan.js の h_hi 側符号バグ（fire ⟺ cos(w) − T_hi > 0 を誤実装）も
  発見・修正済み（diag.js の符号約定と照合し j=375 の既知発火で回帰確認）。

## エピステミック状態

| 主張 | 状態 |
|---|---|
| LEMMA 1（候補局所・区間判定） | PROVED（帯分離は K2756 §2 に依存） |
| LEMMA 2（最小オフセット・位相厳密値） | PROVED（有理恒等式） |
| EXCEED-EVENT 還元 | PROVED（tail ブロック範囲を除く） |
| step 下界・最小オフセットブロック | PROVED（定数チェーン・j ≥ 1 全称） |
| tail ブロック m ≤ 5/7/12・m ≲ 3.4j・漸近 | PROVED |
| tail 中間帯（3.4j < m < k_death） | COMPUTED（j ≤ 1000 全生存窓 0 違反） |
| 反例 j = 375, 5013, 52404 | PROVED級（60 桁区間演算・3/3 gap=0） |
| BAD_c 発火ちょうど 3件・BAD_s 0・cover 成立（j ≤ 2×10⁶） | PROVED級（sgraze 40 桁厳密区間・曖昧 0・倍精度 badscan と交叉検証） |
| s 側グレージング j=1156027 非発火 | PROVED級（sLo = +7.916205e-15 > 誤差 1e-28） |
| c_max(375) = 825・c_max(5013) = 10991 完全確定 | COMPUTED（メンバー全列挙・全生存窓） |
| c_max(52404) = 114867・s_max = sForm | PROVED級 witness + tail 3 段ブロック（中間帯は COMPUTED-grid） |
| 修正式 c_max/s_max | PROVED 部 + COMPUTED 部 |
| 対数則・経験定数 c ≈ 0.21・gap=0 構造 | COMPUTED + 一次漸近説明 |
| 出生パリティ則メンバーベース拡張 | COMPUTED（j ≤ 1000・K2757 と独立） |

- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. TAIL 中間帯ブロックの PROVED 昇格（g(k) = k − holeR(k)・holeL(k) の単調減少の
   全称証明・tailblock.js の格子検証が 114 j 値で支持）。
2. BAD_c の更なる拡張（j > 2×10⁶・sgraze 方式の chunk 継続・~180s/400000 j。
   経験定数は 3/ln(2×10⁶) = 0.2068・ln(1e8) まで走れば累積期待 ~3.9件）。
3. ~~BAD_s の s 側発火監視（j ≈ 1.16×10⁶ で判定不能）~~ → **クローズ**
   （sgraze 40 桁厳密で +7.916205e-15・非発火と確定。次は j > 2×10⁶ の
   s 側グレージング監視を sgraze chunk で継続）。
4. K2756 (1)(a) window-cover 全称化への EXCEED-EVENT 手法の適用
   （cover 条件も中心直近整数の位相条件に統一される。
   badscan は j ≤ 2×10⁶ で cover 不成立 0・min margin 2.6e-8 を測定済み）。
5. gap = 0 構造の厳密命題化。
