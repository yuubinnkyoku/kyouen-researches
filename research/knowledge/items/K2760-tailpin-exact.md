---
id: K2760
title: "命題 tail 中間帯の certified 完結と c_max/s_max 厳密値確定 [PROVED級・60桁区間演算+有理数FAR-LEMMA]: (1) **j = 2781506（初の BAD_s 反例・K2759）の厳密値確定** — c_max(2781506) = 6096766 = cForm・s_max(2781506) = 3315261 = sForm+BAD_s。K2759 次課題1（tail 中間帯 3.4j < m < k_death の格子検証 COMPUTED-grid）を解消し、K2758 修正式 s_max = ⌊K_lo′/2⌋−j+BAD_s の BAD_s 項が非自明になる最初の j で c 側・s 側とも全帯を確定。s 側形式の反例が +1 超過で止まることの厳密証明。(2) **j = 52404（BAD_c・K2758）の COMPUTED-grid 格上げ** — c_max(52404) = 114867 = cForm+BAD_c・s_max(52404) = 62463 = sForm が PROVED級に（中間帯 g(k)/holeL 格子検証を certified 区間被覆で置換）。反例3件（375・5013・52404）+BAD_s1件（2781506）の c_max/s_max がすべて厳密値で確定（375・5013 は K2758 メンバー全列挙で確定済み）。(3) **証明構造 (A)〜(F)** — (A) k ≤ K_lo′ は帯サイズの整数算術で自明（位相条件不要）。(B) k = K_lo′ で T_lo > 1（h_lo 全 r 自動）+ window-cover + T_hi < 1（60桁）により cForm/sForm 達成メンバー存在（達成位相は有理恒等式で w・0 / 3w/2・w/2）。(C) k = K_lo′+1 はサイズ上界がパリティ恒等式でちょうど cForm+BAD_c・sForm+BAD_s に一致し BAD witness が +1 側を達成（両側 60桁 margin）。(D) k ≥ K_lo′+2 は超過排除を holeR(k) ≥ k−C* ⟺ ε_lo(k) ≥ 2π(k−C*)/(4k−3)−π/4・holeL(k) ≤ S* ⟺ ε_lo(k) ≥ π/4−2πS*/(4k−3) に還元（K2758 LEMMA 1・C* = ⌈K_lo′/2⌉+BAD_c・S* = ⌊K_lo′/2⌋+1+BAD_s・偶数 k の holeR 端点含入は k ≥ 2C* から reqC で自動）、[K_lo′+2, A] を 60桁再帰区間被覆（ε_lo の k 単調性は K2756 §1 PROVED・reqC/reqS の区間上界一括認証・j=2781506: 33区間 min margin 2.0e-8・j=52404: 27区間 1.06e-6）、[A, ∞) を FAR-LEMMA で一括ブロック（T_lo ≤ √2/2(1+δ̂/2) ≤ cos(π/4−δ̂)・δ̂ = 4u+2Yu+(Yu)²・Y = (4j+5)/2・cosδ+sinδ ≥ 1+δ/2 on [0,π/4] は 3−3δ−δ² ≥ 0・条件 δ̂(A) ≤ π/4 ∧ C* ≥ 3/4+2ĉ/π ∧ S* ≥ 2ĉ/π・ĉ = π(1+(4j+5)/4)(1+3/(4A−3))+(4j+5)²π²A/(4(4A−3)²)・π ∈ [333/106, 355/113] の純有理数認証・A(2781506) = 22768940・A(52404) = 429050 を二分探索で最小化・j=52404 は C*−3/4 = 114867.25 vs 2ĉ/π ≤ 114867.244378 の 0.006 僅差を有理数で決着）。(4) **決定性** — 2 回実行 byte 一致（md5 a3cc45f1・60桁 Machin π・全誤差 ≤ 1e-50）・float 交叉検証（tailblock 方式 201 log 点・独立コードパス・g 単調減少・マージン 1794/246）も PASS。(5) **badpin census** [PROVED級・汎用版 tailpin2.py] — (C) を BAD 非発火 j に一般化（+1 候補の一意性: 奇 K_lo′ は s 側 r = k/2・位相 3u/4・c 側は帯サイズで候補なし / 偶は c 側 r = (k+1)/2・位相 7u/4・s 側候補なし・blocked 認証 60桁・曖昧帯 abort）し、K2758/K2759 の極値・グレージング j 全18件を一括ピン留め: 回帰4件（375・5013・52404・2781506 = 既知厳密値と完全一致）+ 新規14件はすべて c_max = cForm・s_max = sForm（s グレージング 1156027・958766・DD near-miss 4406985/9218503/12404542/17216060・window-cover min 19997561/1999974・birth-cover min 19181152・cover min 554・K_lo′ graze 1091108・K_hi graze 1560559・step-block min 982/995・gap∈{0,1} 両方）。**最接近非発火を j=12404542 の block margin +2.5506683788e-16 に更新**（従来 1156027 の +7.9162054407e-15・c 側でも 9218503 の +9.2375e-16・17216060 の +6.2264e-16 が 1e-15 未満）。sgraze 公表値と2点一致（j=1156027 block・j=1091108 T_lo−1・独立交叉検証）。決定性 2 回 byte 一致（md5 1827dd9d）。"
kind: proposition
status: computed
aliases:
- tailpin
- tail-exact
- far-lemma
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2759
  note: 次課題1（j=2781506 の tail 中間帯格子検証 → s_max 厳密値確定）を解決。BAD_s 反例 j=2781506 の c_max/s_max が PROVED級厳密値に確定し、s 側形式の反例が +1 で止まることが証明された
- type: extends
  target: K2758
  note: j=52404 の tail 中間帯 COMPUTED-grid を certified 区間被覆+FAR-LEMMA で格上げし c_max(52404) = 114867・s_max(52404) = 62463 を PROVED級に。EXCEED-EVENT 還元の修正式 c_max = cForm+BAD_c・s_max = sForm+BAD_s が2つの BAD j で全帯完結
- type: depends_on
  target: K2756
  note: window-cover (1)(a)（k = K_lo′ 達成・奇偶両版）と ε_lo の k 単調性（T_lo 厳密減少・§1 PROVED）を消費。帯分離（§2）も K2756
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j・c = k−r / s = r−j の帯定義）
artifacts:
- path: research/experiments/tailpin-0520z-20261221/README.md
  role: writeup
  note: 主結果2件・証明構造表・ファイル一覧・再現手順・エピステミック表
- path: research/experiments/tailpin-0520z-20261221/PROOF.md
  role: proof
  note: §0記法・§1主定理・§2 (A)帯サイズ・§3 (B)達成と有理恒等式・§4 (C) BAD witness・§5 (D) hole還元+区間被覆+FAR-LEMMA全文・§6 (E) float交叉検証・§7決定性・§8エピステミック状態・§9次課題
- path: research/experiments/tailpin-0520z-20261221/tailpin.py
  role: verification-script
  note: 60桁区間演算+有理数FAR-LEMMA検証器（全セグメント FAIL で abort・決定的・2回実行 byte 一致）
- path: research/experiments/tailpin-0520z-20261221/explore.py
  role: analysis-script
  note: float 設計スクリプト（マージン・許容区間幅・FAR 閾値の設計・添付資料）
- path: research/experiments/tailpin-0520z-20261221/outputs/tailpin-run1.txt
  role: verification-output
  note: j=2781506・52404 の全セグメント認証出力 run1（md5 a3cc45f1）
- path: research/experiments/tailpin-0520z-20261221/outputs/tailpin-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
- path: research/experiments/tailpin-0520z-20261221/tailpin2.py
  role: verification-script
  note: 汎用版（BAD 非発火 j の (C) 一般化・18 j badpin census・決定的・2回実行 byte 一致）
- path: research/experiments/tailpin-0520z-20261221/outputs/badpin-run1.txt
  role: verification-output
  note: badpin census 18 j の全セグメント認証出力 run1（md5 1827dd9d）
- path: research/experiments/tailpin-0520z-20261221/outputs/badpin-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
---

## 概要

K2759 次課題1と K2758 の中間帯 COMPUTED-grid 残件を、有限格子検証を
certified 証明に置き換えることで解決した。中間帯（3.4j < m < k_death）は
これまで g(k) = k−holeR(k)・holeL(k) の対数等間隔格子検験
（tailblock.js・COMPUTED-grid）しかなかったが、本キットは

1. 超過条件を ε_lo(k) ≥ reqC(k)・reqS(k) の点条件に還元し（K2758 LEMMA 1
   の hole 形式・holeR(k) = (π/4+ε_lo)(4k−3)/(2π)・holeL(k) = (π/4−ε_lo)(4k−3)/(2π)）、
2. ε_lo の単調性（K2756 §1 PROVED）で区間 [a,b] を左端 1 点の 60 桁認証で
   まとめて被覆し（33/27 区間）、
3. 大 k 側 [A, ∞) は T_lo ≤ cos(π/4−δ̂(k)) の解析的上界（FAR-LEMMA・
   δ̂ = 4u+2Yu+(Yu)²）で一括ブロックする（純有理数・π は 355/113 で上評価）

という構成で、tail まで含む全帯の超過排除を PROVED級に完結させた。
単調性の一般則（K2758 次課題1）を使わない点が本質的で、区間被覆は
単調性を要求しない。

## 主結果 [PROVED級]

| j | K_lo′ = K_hi | gap | parity | c_max | s_max | 根拠 |
|---|---|---|---|---|---|---|
| 2781506 | 12193533 | 0 | 奇 | **6096766** = cForm | **3315261** = sForm+1 | (A)〜(F) 全 certified |
| 52404 | 229734 | 0 | 偶 | **114867** = cForm+1 | **62463** = sForm | (A)〜(F) 全 certified |

- j=2781506 は s 側形式の（そして BAD_s の）初反例で、その s_max が
  sForm+1 ちょうどであることが全帯で確定。c 側は反例でないことも確定。
- j=52404 は K2758 で witness + tail 3 段ブロック（中間帯 COMPUTED-grid）
  だった最後の未確定 tail が解消。反例3件+BAD_s1件の c_max/s_max が
  すべて厳密値で揃った。

## 証明構造

- (A) k ≤ K_lo′: 帯分離より c ≤ ⌈k/2⌉−1 ≤ cForm・s ≤ ⌊k/2⌋−j ≤ sForm
  （整数算術・位相不要）。
- (B) k = K_lo′: T_lo > 1 で h_lo 全 r 自動。達成メンバーの h_hi 位相は
  有理恒等式で厳密値（奇: w・0 / 偶: 3w/2・w/2）で、cos(位相)−T_hi > 0 を
  60 桁認証（j=2781506: +1.865e-8/+1.865e-8・j=52404: +9.900e-7/+9.900e-7）。
- (C) k = K_lo′+1: サイズ上界がパリティ恒等式でちょうど cForm+BAD_c・
  sForm+BAD_s に一致（超過不可能）。BAD witness は両側 60 桁 margin で
  +1 側を達成（j=2781506: h_lo +8.512e-16・h_hi +4.540e-8 /
  j=52404: h_lo +8.363e-12・h_hi +2.410e-6）。
- (D) k ≥ K_lo′+2: LEMMA T（ε_lo ≥ reqC ∧ reqS ⟹ 超過なし・偶数 k の
  holeR 端点含入は k ≥ 2C* から reqC で自動）を、[K_lo′+2, A] は区間被覆
  （reqC(k) ≤ reqC(a,b)・reqS(k) ≤ reqS(b) の一括上界と ε_lo(a) ≥ req の
  60 桁認証・FAIL で半減し点同値にフォールバック）、[A, ∞) は FAR-LEMMA
  （δ̂(A) ≤ π/4 ∧ C* ≥ 3/4+2ĉ/π ∧ S* ≥ 2ĉ/π・有理数）で全て満たす。
- (E) float 交叉検証（tailblock 方式）・(F) 4値の確定。

## 追試（同セッション）: badpin census — 汎用版 (C) と18 j 一括ピン留め [PROVED級]

tailpin2.py は (C) を BAD 非発火 j に一般化する（PROOF.md §10）。k = K_lo′+1
のサイズ上界はパリティ恒等式で BAD 側だけが +1 を許し、+1 候補は一意
（奇 K_lo′ は s 側 r = k/2・位相 3u/4・c 側は帯サイズで候補なし /
偶 K_lo′ は c 側 r = (k+1)/2・位相 7u/4・s 側候補なし）。候補の blocked を
60 桁認証（曖昧帯は abort）すれば (A)〜(E) PASS の任意 j で
c_max = cForm+BAD_c・s_max = sForm+BAD_s が PROVED級で確定する。
(A)(B)(D)(E) は tailpin.py と完全不変。

K2758/K2759 の極値・グレージング j 全18件に適用
（outputs/badpin-run{1,2}.txt・決定性 2 回 byte 一致・md5 1827dd9d）:

| j | K_lo′ | gap | parity | c_max | s_max | 役割 |
|---|---|---|---|---|---|---|
| 375 | 1650 | 0 | 偶 | 825 = cForm+1 | 450 = sForm | 回帰（K2758 全列挙） |
| 5013 | 21982 | 0 | 偶 | 10991 = cForm+1 | 5978 = sForm | 回帰 |
| 52404 | 229734 | 0 | 偶 | 114867 = cForm+1 | 62463 = sForm | 回帰（tailpin.py） |
| 2781506 | 12193533 | 0 | 奇 | 6096766 = cForm | 3315261 = sForm+1 | 回帰 |
| 1156027 | 5067781 | 0 | 奇 | 2533890 = cForm | 1377863 = sForm | s グレージング |
| 958766 | 4203031 | 0 | 奇 | 2101515 = cForm | 1142749 = sForm | sLo min@1e6 |
| 4406985 | 19319285 | 0 | 奇 | 9659642 = cForm | 5252657 = sForm | DD near-miss |
| 9218503 | 40411950 | 0 | 偶 | 20205974 = cForm | 10987472 = sForm | DD near-miss |
| 12404542 | 54378863 | 0 | 奇 | 27189431 = cForm | 14784889 = sForm | DD near-miss（最接近非発火） |
| 17216060 | 75471528 | 0 | 偶 | 37735763 = cForm | 20519704 = sForm | DD near-miss |
| 19997561 | 87665033 | 0 | 奇 | 43832516 = cForm | 23834955 = sForm | window-cover min@2e7 |
| 1999974 | 8767464 | 0 | 偶 | 4383731 = cForm | 2383758 = sForm | window-cover min@2e6 |
| 19181152 | 84086071 | 1 | 奇 | 42043035 = cForm | 22861883 = sForm | birth-cover min@2e7 |
| 554 | 2435 | 1 | 奇 | 1217 = cForm | 663 = sForm | cover min@j≤1000 |
| 1091108 | 4783191 | 1 | 奇 | 2391595 = cForm | 1300487 = sForm | K_lo′ グレージング |
| 1560559 | 6841163 | 1 | 奇 | 3420581 = cForm | 1860022 = sForm | K_hi グレージング |
| 982 | 4311 | 0 | 奇 | 2155 = cForm | 1173 = sForm | step-block min c-odd |
| 995 | 4368 | 0 | 偶 | 2183 = cForm | 1189 = sForm | step-block min s-even |

- 回帰4件は既知厳密値と完全一致（K2758 メンバー全列挙・tailpin.py との
  二重交叉検証）。新規14件はすべて c_max = cForm・s_max = sForm。
  gap ∈ {0,1} の両方で成立（gap=1 では k = K_lo′ が (A) のサイズ域に入る
  ため追加工件なし）。
- **最接近非発火の更新**: j=12404542 の block margin +2.5506683788e-16
  （s 側）が従来の最接近 j=1156027（+7.9162054407e-15）を下回る。
  c 側も j=9218503（+9.2375e-16）・j=17216060（+6.2264e-16）が 1e-15 未満。
- sgraze 公表値との独立交叉検証一致: j=1156027 block +7.9162054407e-15・
  j=1091108 の T_lo(K_lo′)−1 = 2.380931e-14（K2758 の 40 桁値と一致）。
- (B) 最タイト認証: j=19997561 window-cover +2.5947266158e-9
  （badscan-DD の min 2.5947e-9 と一致・60 桁で正）。

## エピステミック状態

- 厳密値（c_max・s_max）: 主結果2 j + badpin census 18 j = 20 j 分が
  PROVED級（60桁 certified・決定性 2 回 byte 一致・FAR-LEMMA は有理数
  認証）。有限個の j への全称主張で有限完全検証で十分。
- K2758 修正式の一般 j 全称: 別問題（BAD 発火判定は K2759 DD スキャン
  j ≤ 2×10⁷ で PROVED級・tail 一般則は未証明）。
- 中間帯単調減少の一般則: 使わずに回避（K2758 次課題1は一般則として残る）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. ~~同一手法の他 j への適用~~ → **クローズ（同セッション追試・badpin census）**:
   汎用版 tailpin2.py で極値・グレージング j 全18件（near-miss 1156027・
   12404542・4406985 を含む）を一括ピン留め。全件 PASS・回帰4件一致・
   新規14件は c_max = cForm・s_max = sForm。
2. FAR-LEMMA 定数の精密化（δ̂ の 4u 項改善による A の縮小）。
3. window-cover (1)(a) 全称化への本還元手法の適用（K2758 次課題4 と共通）。
4. 11×11 長期レーンへの接続: 区間被覆は単調性を要求しないため、
   中間帯単調則が不要になる枝刈りとして転用可能かの検討。
