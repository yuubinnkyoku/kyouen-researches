---
id: K3271
title: "slack の普遍下界と −2 類の構造特徴づけ — 床補題 slack ≥ −2（全 M・全 q0・3 行証明）・縦横比補題 min(W,H) ≥ span−2−slack・SQ 補題（slack = −2 ⟺ ndiagMin = 2span* で、このとき全 span-argmin 5-部分集合は正方形 bbox かつ対角/反対角コーナー対 = ケース3署名）・定理 OM（奇数 M ⟹ slack ≥ −1・全 q0 ≥ 3・K2606 定理A との合成で厳密）・系（slack = −2 ⟹ M 偶数）・予想 2s²（slack = −2 ⟹ M = 2s²・56/56）・slack 0 の 2 経路（A: |W−H|=2 飽和・B: 正方形非飽和 = K2563 非キル分枝の実現）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- first-appearance
aliases:
- Lemma F (floor, proved, universal): for EVERY class C (>=5 lattice points, any M, any q0>=1), slack(C) = 2*ncut5(C)-4-ndiagMin(C) >= -2. Proof: for u=x-y, v=x+y and any 5-subset S, |u_i-u_j| <= |x_i-x_j|+|y_i-y_j| <= W(S)+H(S) and likewise for v, hence nd(S) = max(u-range, v-range) <= W(S)+H(S) <= 2*span(S); applying this to a span-argmin S* (span(S*) = span* = ncut5-1) gives ndiagMin <= nd(S*) <= 2*span* = 2*ncut5-2. This proves K2567's bare assertion "slack -2 is the smallest possible negative value" and is the trivial half of every slack bound in the K2563 chain
- Lemma AR (aspect ratio, proved, universal): for every span-argmin 5-subset S* of C, min(W(S*),H(S*)) >= span* - 2 - slack(C). Proof: nd(S*) >= ndiagMin = 2*span*-2-slack and nd(S*) <= W+H = span*+min(W,H) (max(W,H)=span* by argmin-ness). Corollaries: slack <= 4 => |W-H| <= 6; slack = 0 => |W-H| <= 2; slack = -2 => W = H = span* (square). All low-slack geometry (e.g. the K3270 counterexample's 195x197 bbox) is forced near-square by this lemma, not by symmetry
- Lemma SQ (proved, universal): slack(C) = -2 iff ndiagMin(C) = 2*span*. In that case EVERY span-argmin 5-subset S* has W=H=span* AND contains a diagonal corner pair {SW,NE} (v-range = W+H, "v-saturation") or an anti-diagonal corner pair {NW,SE} (u-range = W+H, "u-saturation") - exactly the case-3 signature of K2563/K2606. Proof: nd(S*) >= ndiagMin = 2*span* and nd(S*) <= W+H <= 2*span* force equality throughout; v-range = W+H iff SW and NE are both present, u-range = W+H iff NW and SE are both present
- Theorem OM (odd-M floor, proved, new): for every primitive class C with >=5 points, ODD M, and ANY q0 >= 3: slack(C) >= -1, i.e. ndiagMin(C) <= 2*ncut5(C)-3. Proof: by Lemma F, slack >= -2; if slack = -2 then by Lemma SQ a span-argmin subset carries the case-3 signature (u-saturation reduces to v-saturation by the y-flip (x,y)->(x,-y), an isometry of Z^2 mapping the class to the primitive class with w0y -> -w0y mod q0, same M, same ncut5/ndiagMin, and swapping the roles of the u/v ranges); but K2606 Theorem A / Corollary A1 (proved there for all q0 >= 3) states that case-3 saturation of a primitive class with odd M is impossible at EVERY q0. Contradiction. Tightness: at even q0, odd-M classes realize slack = -1 exactly (K2606 case-2 complete enumeration, 532 saturations, 32 with odd M, smallest M=86,138,405); at odd q0 the stronger L4 (K2563, slack >= 0) holds and is tight at M=883745
- Corollary (parity dichotomy of the floor, proved): slack(C) = -2 => M even. At odd q0 slack is even (uniform u-parity, K2567), so odd q0 + odd M => slack >= 0 (consistent with K2563's L4); odd q0 + even M admits exactly the observed -2; even q0 admits -1 (case-2, any M parity with the K2606 parametrization) and -2 (case-3, M even only)
- Conjecture 2s2 (PROVED in K3272, same session, shortly after this item was first published): slack(C) = -2 => M = 2*s^2 (equivalently v2(M) odd). All 40 slack=-2 classes of the 1705z even census (odd q0=3,5,7; 10 distinct M values: 84050=2*205^2, 336200=2*410^2 (v2=3), 638450=2*565^2, 1344800=2*820^2 (v2=5), 1801202=2*949^2, 2150738=2*1037^2, 2553800=2*1130^2 (v2=3), 2622050=2*1145^2, 3447938=2*1313^2, 3511250=2*1325^2) and all 16 published even-q0 case-3 classes (K2606: 84050, 638450, 791282=2*629^2, 949442=2*689^2) are exactly 2*s^2. Reduction: with a = q0*x0-w0x, b = q0*y0-w0y for the SW corner, the corner-pair condition is a+b = -q0*t, so M = a^2+b^2 = ((q0*t)^2+d^2)/2 with d = a-b; M = 2s^2 iff (q0*t)^2 + d^2 = (2s)^2, a Pythagorean condition that should follow from the Theorem-A tau machinery (next task)
- slack-0 routes (finite observation, 832 detail records): slack = 0 is realized by exactly two span-argmin geometries. Route A (|W-H| = 2, corner-saturated, AR equality): all 16 odd-M slack-0 classes (8 v-sat + 8 u-sat) and 16 of 24 even-M ones. Route B (W = H = span*, NOT saturated, nd(S*) = 2*span*-2 by uniform parity): 8 of 24 even-M slack-0 classes, 0 of 16 odd-M ones. Route B is precisely the non-kill branch of the K2563 L4 proof (square span-argmin without a corner pair => both u/v ranges <= 2*span*-2 by parity => slack >= 0); its realization by even-M classes only is an observed bias, not an exclusion (Route B is compatible with odd M)
- machine verification: verify_neg2_structure.js rebuilds all 40 slack=-2 classes from (M,q0,w0) and re-derives ncut5/ndiagMin/slack by FULL C(size,5) enumeration (no pruning, independent of the census early-exit search): 40/40 PASS, every class has a UNIQUE span-argmin 5-subset (1 per class), square, corner-saturated (v/u alternating within each conjugate family, matching the y-flip pairing); analyze_slack_floor.py recomputes W/H/span from the stored argmin subsets of all 832 detail records (632 odd + 200 even): field-consistency, span=n-1, slack identity, Lemma AR (0 violations), slack-0 route classification; both scripts deterministic (neg2-structure.jsonl byte-identical across reruns)
relations:
- type: depends_on
  target: K2606
  note: 定理 OM は同項の定理A・系A1（ケース3飽和は奇数 M で全 q0 ≥ 3 において不可能）をそのまま使用。本項の新規寄与は SQ 補題（slack = −2 ⟹ ケース3署名）という抜け環で、これが「奇数 M ⟹ slack ≥ −1（全 q0）」を定理に昇格させる。2s² 予想の 16/16 偶数q0 側データも同項から
- type: related
  target: K2563
  note: 床補題は同項の L4 証明構造（自明上界 nd ≤ 2n−2 と「唯一のタイトケース」の分割）の明示化・全 q0 への一般化。Route B は同項の非キル分枝（正方形・コーナー対なし ⟹ パリティで slack ≥ 0）の実現例。L4（奇数 q0・奇数 M・slack ≥ 0）は本項の定理 OM の odd-q0 特殊化より強く、影響なし
- type: related
  target: K2567
  note: 同項が観測として記載した「slack −2 は可能な最小の負値」「slack は常に偶数」の前者が本項で初めて証明つき補題（Lemma F）になり、等号条件（SQ）も確定した
- type: related
  target: K3270
  note: 同一セッション（1705z）の偶数 M 拡張センサスの l4viol 40 類が本項の SQ 検証対象。同項の反例類（slack 0・非対称）は本項の Route A（AR 等号・飽和）で幾何的に特徴づけられる: 対称性ではなく縦横比補題がニアタイト幾何を強制する
artifacts:
- path: research/experiments/slack-symmetry-ext-1705z-20261225/scripts/verify_neg2_structure.js
  role: verifier
  note: 40 slack=-2 類の全列挙再構築（span-argmin 一意性・正方形・飽和・n/nd/slack 再導出）40/40 PASS・決定的
- path: research/experiments/slack-symmetry-ext-1705z-20261225/scripts/analyze_slack_floor.py
  role: verifier
  note: 832 明細レコードの構造再計算（W/H/span 一致・AR 補題・slack0 経路分類）0 違反
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/neg2-structure.jsonl
  role: data
  note: 40 類の SQ 検証レコード（satTypes・squareAll・再導出値）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/floor-analysis.json
  role: data
  note: 832 レコードの AR/SQ/経路集計
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-even-summary.json
  role: data
  note: l4viol 40 類（入力）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-details.jsonl
  role: data
  note: 奇数 632 明細（入力）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-even-details.jsonl
  role: data
  note: 偶数 200 明細（入力）
scope: 床補題・縦横比補題・SQ 補題は定義のみから初等証明（全 M・全 q0・全称）。定理 OM は K2606 の定理A（同項で証明済み・全 q0）との合成で全称。2s² は K3272 で証明済み（本項公開時は予想だったが同一セッションで解決）。slack 0 の 2 経路・Route B の偶数 M 偏りは有限観測。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: universal_elementary_proofs_lemma_F_floor_slack_ge_minus2_lemma_AR_aspect_ratio_lemma_SQ_neg2_implies_case3_signature_unique_square_saturated_span_argmin_theorem_OM_odd_M_slack_ge_minus1_all_q0_via_K2606_theorem_A_corollary_A1_yflip_reduction_tight_at_case2_86138405_machine_verified_full_enumeration_40_of_40_neg2_classes_unique_square_saturated_span_argmin_832_detail_records_lemma_AR_zero_violations_conjecture_2s2_56_of_56_deterministic_byte_identical_reruns
---

# slack の普遍下界と −2 類の構造特徴づけ

## 記法

類 C（≥5 点）に対し n = ncut5(C) = span*+1（5 点部分集合の最小
max(x-range, y-range)+1）、ndiagMin(C) = 5 点部分集合の最小
max(u-range, v-range)（u = x−y・v = x+y）、slack = 2n−4−ndiagMin。
S* は span-argmin（span(S*) = span* を達成する 5 点部分集合）。

## 補題 F（床・普遍・初等）

**slack(C) ≥ −2（全 M・全 q0・全類）。**

証明: 任意の 5 点部分集合 S と 2 点 p, p' ∈ S に対し
|u(p)−u(p')| = |(x−x')−(y−y')| ≤ |x−x'|+|y−y'| ≤ W(S)+H(S)、
v についても同様。よって nd(S) ≤ W(S)+H(S) ≤ 2·span(S)。
span-argmin S* に適用して ndiagMin ≤ nd(S*) ≤ 2span* = 2n−2。∎

これにより K2567 の「slack −2 は可能な最小の負値」が証明つき補題になる。
slack = −2 ⟺ ndiagMin = 2n−2（飽和）。

## 補題 AR（縦横比・普遍・初等）

**全 span-argmin S* で min(W(S*), H(S*)) ≥ span* − 2 − slack(C)。**

証明: nd(S*) ≥ ndiagMin = 2span*−2−slack かつ
nd(S*) ≤ W+H = span*+min(W,H)（max(W,H) = span*）。∎

系: slack ≤ 4 ⟹ |W−H| ≤ 6・slack = 0 ⟹ |W−H| ≤ 2・
slack = −2 ⟹ 正方形。K3270 の反例（bbox 195×197・slack 0）の
ニアタイト幾何は対称性ではなくこの補題が強制する（AR 等号:
195 = 197−2−0）。

## 補題 SQ（−2 の構造特徴づけ・普遍・初等）

**slack(C) = −2 ならば、全 span-argmin S* は W = H = span*（正方形）
かつ {SW, NE} ⊆ S*（v 飽和）または {NW, SE} ⊆ S*（u 飽和）。**

証明: slack = −2 ⟹ ndiagMin = 2span*。任意の span-argmin S* で
nd(S*) ≥ 2span* かつ nd(S*) ≤ W+H ≤ 2span* ⟹ 等号。
v-range = W+H ⟺ SW・NE ともに存在、u-range = W+H ⟺ NW・SE ともに
存在（max(x+y) = xmax+ymax ⟺ NE ∈ S* など）。∎

これが K2563/K2606 の「ケース3署名」（正方形 bbox・対角コーナー対）と
slack = −2 を結ぶ抜け環である。

## 定理 OM（奇数 M の床・新規）

**原始類 C・奇数 M・任意 q0 ≥ 3 ⟹ slack(C) ≥ −1
（ndiagMin ≤ 2ncut5−3）。**

証明: 補題 F で slack ≥ −2。slack = −2 と仮定。補題 SQ で
span-argmin はケース3署名をもつ。u 飽和の場合は y-flip
(x,y) ↦ (x,−y)（Z² の等距離変換・類は w0y ↦ −w0y mod q0 の
原始類に写る・ncut5/ndiagMin 不変・u/v レンジ交換）で v 飽和に
帰着できる。よってケース3飽和をもつ原始類が奇数 M で存在するが、
K2606 定理A の系A1（証明済み・全 q0 ≥ 3）はこれを禁止する。矛盾。∎

タイト性: 偶数 q0 ではケース2飽和（|W−H|=1・SW&NE・nd = 2n−3・slack −1）
が奇数 M で実現する（K2606 完全列挙 532 件中 32 件・最小 M=86,138,405）。
奇数 q0 では K2563 の L4（slack ≥ 0）がより強く、M=883745 でタイト。

**系（床のパリティ二分法）**: slack = −2 ⟹ M 偶数。
奇数 q0 では slack は偶数（K2567）なので、奇数 q0 × 奇数 M では
slack ≥ 0（K2563 L4 と整合）。

## 予想 2s²（→ 同一セッションで証明済み・K3272）

**slack = −2 ⟹ M = 2s²（v₂(M) 奇）。**
（本項の公開直後に K3272 が初等証明を発見・本予想は定理になった。）

- 本次偶数センサスの 40 類（奇数 q0 ∈ {3,5,7}）: 10 個の M 値が
  すべて正確に 2s²（v₂ ∈ {1,3,5}）: 84050=2·205²・336200=2·410²・
  638450=2·565²・1344800=2·820²・1801202=2·949²・2150738=2·1037²・
  2553800=2·1130²・2622050=2·1145²・3447938=2·1313²・3511250=2·1325²。
- K2606 の 16 類（偶数 q0 ∈ {4,6}）: 84050・638450・791282=2·629²・
  949442=2·689²。出版データと照合済み。
- 合計 56/56・反例なし。
- 帰着（K3272 で不要になったが記録）: SW コーナー (x₀,y₀) に対し
  a = q0x₀−w0x・b = q0y₀−w0y とおくとコーナー対条件は
  a+b = −q0t（t = 辺長）。よって M = a²+b² = ((q0t)²+d²)/2
  （d = a−b）であり、M = 2s² ⟺ (q0t)²+d² = (2s)²。
  → K3272 が別経路（軸不動点での円方程式）で直接証明。

## slack 0 の 2 経路（有限観測・832 明細）

slack = 0（ndiagMin = 2span*−2）の span-argmin 幾何はちょうど 2 経路:

- **経路 A（|W−H| = 2・コーナー飽和・AR 等号）**: nd(S*) = W+H =
  2span*−2。奇数 M 16/16・偶数 M 16/24。v 飽和と u 飽和は
  y-flip 対で半々（8+8）。
- **経路 B（W = H = span*・非飽和）**: u/v レンジは一様パリティで
  2span*−2 以下に切り詰められ、nd(S*) = 2span*−2。偶数 M のみ
  8/24・奇数 M では 0/16（排除ではない: slack 0 と両立）。

経路 B は K2563 L4 証明の非キル分枝（正方形かつコーナー対なし ⟹
パリティで slack ≥ 0）の実現例であり、slack 0 が対称性と無関係に
成立する機構のもう一つの側面である。

## 機械検証

- **verify_neg2_structure.js**: l4viol 40 類を (M, q0, w0) から再構築し、
  C(size,5) **全列挙**（枝刈りなし・センサスの early-exit 検索と独立）
  で ncut5/ndiagMin/slack を再導出。**40/40 PASS**・全類で span-argmin
  は**一意**（1 個/類）・正方形・飽和（v/u は共役族内で交互 =
  y-flip ペア）。決定的（再実行 byte-identical）。
- **analyze_slack_floor.py**: 832 明細レコード（奇数 632 + 偶数 200）で
  W/H/span 再計算一致・span = n−1・slack 恒等式・**補題 AR 違反 0**・
  slack 0 経路分類。決定的。
- K2606 の 16 類との照合: 4 M 値すべて 2·odd² を Python で再確認。

## 影響と無影響

- **K2567 の「−2 が最小負値」観測が証明に昇格**（補題 F）。
- **K2606 の系A1 が slack の言語に接続**: ケース3分類がそのまま
  slack = −2 類の分類になる（定理 OM・系）。
- **「最適類 ⟹ slack ≥ 4」への寄与**: 最適類の slack ≥ 4 > −1 だから
  定理 OM は直接使えないが、AR 補題は最適類の span-argmin 幾何を
  |W−H| ≤ 6 に制限し、直接証明の幾何的前提を狭める。
- L4（K2563）・「最適類 ⟹ slack ≥ 4」・Lemma CD は影響なし。

## エピステミック状態

補題 F・AR・SQ は定義からの初等証明（全称・機械検証不要の厳密性）。
定理 OM は K2606 定理A（証明済み）との合成で全称。2s² は予想。
経路 A/B の分布と偶数 M 偏りは有限観測。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）。
