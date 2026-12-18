---
id: K2616
title: "q0 ∈ {1,2} 領域ギャップ — 未探索分母の failure センサス (0,4e7]（13,948,423 類・1,245 failure・全て平方M）・最小 failure M=25（偶数サイズ12・witness 窓 = 弦2+鏡映対1+上軸点1 の5点）・サイズ12族定理（m = rest·p の failure ⟺ p+a ≥ 2b ⟺ 2v ≤ u ≤ 3v・W = min(2B, m+A)）・T-代数 r-交代（q0=1: m² fail ⟹ 2m² 非 fail ⟹ 4m² fail・全称）・サイズ20族（m = p²）完全列挙 p ≤ 3000（63 failure・条件は open）・ε=1 予想（failure ⟹ witness 窓が上軸点を含む ⟹ M 平方。q0=1 平方M 側は K2622 で・q0=2 側は K2623 で全称証明され ε=1 は q0 ∈ {1,2} で定理化・残りは非平方M の square-M 予想のみ）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- first-appearance
- domain-gap
aliases:
- q0 in {1,2} domain gap (2026-12-18): all previous failure censuses (strict_two_hunt Q0S 3..33, sqhunt 3..99, K2573 root table, K2615 verification) enumerated only q0 odd >= 3; q0 in {1,2} was never explored. Full census of (0,4e7] x q0 in {1,2} x all types: 13,948,423 classes (q0=1: 7,586,775 single-class-per-M full circles; q0=2: 6,361,648 cosets), 1,245 failures (q0=1: 1,115 all type a; q0=2: 130 all type c/d pairs with M = m^2, m odd, M = 1 mod 4), witness-window criterion (K2615) agreement 0 mismatches on every class, ALL failures at square M (0 at non-square M). Smallest failure M = 25 (m=5, size 12, even; W = D = 8; witness window exactly 5 points = chord pair (±4,3) + mirror pair (±3,4) + top axis point (0,5)); previous published minimum was 42025. Even-size failures EXIST (the universal form of the even-size-absence conjecture is false); mechanism = both-axis classes (Lemma A: both axis points in class iff q0 | 2m and w0y = m mod q0, possible only for q0 in {1,2}; impossible for q0 odd >= 3 by the gcd(w0,q0)=1 condition), where eps=1 five-point windows suffice despite even size
- size-12 family theorem (universal, hand proof + full-domain machine verification): for m = rest*p with p = 1 mod 4 prime to the first power and rest = 2^a * (3 mod 4 primes), the full-circle class X_m (q0=1, size 12) has W(X_m) = min(2B, m+A) where (A,B) = (rest*a, rest*b) and (a,b) is the Pythagorean pair of p^2, and X_m fails iff p + a >= 2b iff 2v <= u <= 3v where p = u^2+v^2 = |u+iv|^2, u > v > 0. Verified both directions on all 2,896 family members with m^2 <= 4e7 (963 failures, 0 mismatches); the 963 census size-12 failures are exactly the family failures. Examples: p = 5 (2+i), 29 (5+2i), 73 (8+3i), 97 (9+4i) fail; 13 (3+2i), 17 (4+i) do not; m = 25 = 5^2 leaves the family (size 20)
- T-algebra / r-alternation for q0=1 (universal, elementary): every representation of 2m^2 is (1+i)w with |w|^2 = m^2, so the class of 2m^2 is exactly T(Y_m) with T(x,y) = (x-y, x+y), and the class of 4m^2 is 2*Y_m; since W(T(Y)) = D(Y), D(T(Y)) = W(T^2(Y)) = 2W(Y) (T^2 = 2*rot90), W(2Y) = 2W(Y), D(2Y) = 2D(Y): if Y_m fails then the class of 2m^2 never fails (W = D(Y), D = 2W(Y)) and the class of 4m^2 fails; inductively m^2*4^k fails for all k >= 0 and m^2*2*4^k never fails. Census check: 560/560 (4M side) and 790/790 (2M side), 0 violations. Since 2m^2 is never a square, the eps=1 conjecture predicts D(Y) = 2W(Y) never holds for full circles (0 occurrences in all 2,896 family members)
- size-20 family (m = p^2, p = 1 mod 4 prime): complete enumeration of all 211 primes p <= 3000 by full C(20,5) brute force (M = p^4 up to 7.8e13, far beyond the census range): 63 failures; every failure has the SAME universal witness window {(0,m), (±A,T), (±B,S)} with (A,T) = p*(min(|u^2-v^2|, 2uv), max(...)) and (B,S) = (4uv|u^2-v^2|, |u^4-6u^2v^2+v^4|) = (|Im pi^4|, |Re pi^4|), achieving W = D = 2B as both the W- and D-minimizer. The complete failure criterion (inequality system on (u,v)) is OPEN: the failure set is not a simple ratio band (e.g. (5,4) fail / (3,2) not / (10,1) fail / (6,1) not / (17,2) fail / (7,2) not / (41,4) fail / (25,4) not), and a 16-candidate window list fails to capture W for non-failures (59/80 mismatch, documented negative result). Scaling: m = rest*p^2 fails iff p^2 fails (census size-20 failures = rest*41^2 for rest in {1,2,3} and rest*61^2 for rest = 1). Four large failures (p = 101, 181, 197, 293; M up to 7.4e9) re-verified by independent Python brute force
- eps=1 conjecture (refinement of the square-M observation; NOW A THEOREM for all q0 in {1,2} — q0=1 square-M side by K2622, q0=2 side by K2623 — remaining content is exactly the square-M conjecture): every failure has a witness window containing the (top) axis point, hence M = m^2. K2622 (axis-point witness theorem, 2026-12-18 1245z) proves the q0=1 square-M side universally: a full-circle class X_m is rho-invariant and contains (0,m), so failure(X_m) implies a horizontal witness chord (+/-b, t2) with t2 > 0 whose window contains (0,m) — independent of the factorization of m, covering fam20 / inert rest / split rest / size-12 family and any future q0=1 square-M failure by one argument (the 1110z split-side proof task is closed as a corollary). K2622 corollary 2: for q0=1, eps=1 <==> (failure ==> M square). K2623 (orientation dichotomy theorem, 2026-12-18 1330z) closes the q0=2 orientation residual negatively: for m odd, type c coset points all have x = 0 mod 4 (Lemma 0), so horizontal chords have diff = 0 mod 8 and vertical chords diff = 2 mod 4; W = 4 mod 8 classes cannot fail (no chord with diff = W), and W = 2 mod 4 failures are impossible by S5 (vertical witness windows hold an even number of points, hence >= 6, and two extra mirror pairs at mod-4 distance >= 4 from the chord line yield a 5-subset with span <= W-2, contradicting minimality); hence every type c failure has W = 0 mod 8, a horizontal witness, and a window containing exactly one axis point (0,m) — eps = 1 (type d by the K2622 transpose theorem). The 0900z claim "eps=1 <==> square-M conjecture" is now confirmed for q0=1 and proved in the (==>) direction together with eps=1 for all q0 in {1,2}; the (<==) direction (non-square M never fails) is exactly the still-open square-M conjecture. Finite evidence: 1245/1245 census failures, 948 published witness records (404 distinct), 63/63 size-20 family, 2904/2904 extended census m <= 200000. Mechanism (elementary, z-coords): the top axis point (0,m) always lies in the L1 window of a centered horizontal witness chord (m <= b + t2 from b^2+t^2 = m^2), the bottom (0,-m) never does (m + t2 > b). Unifies the square-M observation and the even-size-absence failure mode: even-size failures exist exactly in both-axis classes (q0 in {1,2}) where eps = 1 is compatible with even size
- verification (finite machine support): all 1,245 failure records independently rebuilt in Python (independent class-point enumeration + C(n,5) brute force for n <= 40, exact candidate sweep for n > 40; the 15 records with n > 40 additionally full-brute-forced, size 84 in JS), 0 mismatches on size/W/D/failure predicate/5-point window structure; full independent re-enumeration of (0,1e5] (40,834 classes, 61 failures) and (1.9e6,2e6] (36,613 classes, 9 failures) with exact class-count and failure-set match; witness criterion 0 mismatches on all 13,948,423 classes; determinism byte-identical except elapsedMs; mutation battery: relaxing the witness window from >= 5 to >= 4 points explodes critTrue from 61 to 19,610 (19,549 mismatches) on (0,1e5]
relations:
- type: depends_on
  target: K2572
  note: failure の定義（ncut5 = ndiagMin+1 ⟺ W = D）と W・D の定義は同項に依存
- type: depends_on
  target: K2615
  note: witness-window criterion（同項）を全 13,948,423 クラスで判定一致照合（不一致 0）。failure 判定は本項では直接 ncut5/ndiagMin でも行う
- type: corrects
  target: K2615
  note: C2 の「偶数サイズ type c/d 類は軸点なし（ε=0）」は q0 odd ≥ 3 でのみ有効（補題A: 両軸点類は q0 ∈ {1,2} でのみ存在）。q0=2 type c/d の ε=1・5点窓 failure 130 件が反例。正しい全称形は「類が軸点を含まない偶数サイズ failure は窓内6点以上必要」。旧ドメインでは C2 結論は不変
- type: corrects
  target: K2573
  note: Lemma 2「failure ⟹ type c/d」も q0 ∈ {1,2} では不成立（q0=1 は全類 type a・1,115 failure、q0=2 type a（M ≡ 2 mod 4 全クラス）からは failure 0 件という非対称も記録）。旧ドメイン（q0 odd ≥ 3）では Lemma 2 の観測は不変
- type: related
  target: K2622
  note: ε=1 予想の q0=1 平方M 側は K2622（軸点 witness 定理）で全称証明。q0=1 では ε=1 ⟺ square-M 予想に帰着（K2622 系2）。q0=2 は転置対定理（K2622 定理B）で type c/d の W・D・failure 対応が全称化
- type: related
  target: K2623
  note: ε=1 予想の q0=2 側（向き残差）は K2623（向き二分法定理・補題0・S5）で全称証明。ε=1 は q0 ∈ {1,2} で定理化され、本項の ε=1 の残り全内容は square-M 予想（非平方 M の非 failure）のみ
- type: related
  target: K2624
  note: 本項の T-代数（r-交代）の「m² fail ⟹ 2m² 非 fail」は条件付きだった（m² 非 fail のときの 2m² は open）。K2624（点集合レベル T1' 定理）が D(X_M) < 2W(X_M)（M ≠ 2a²）を全称証明し、2m² の非 failure を無条件化・even 側（failure(X_N) ⟺ N = 4a² ∧ failure(X_{a²})）を点集合レベルで完全決着
artifacts:
- path: research/experiments/failure-q012-gap-0900z-20261218/README.md
  role: report
  note: 領域ギャップの発見経緯・センサス集計・定理・予想・検証・制限の開示
- path: research/experiments/failure-q012-gap-0900z-20261218/proof.md
  role: proof
  note: 補題A（両軸点補題）・C2 領域境界・ε=1 機構・サイズ12族定理・T-代数定理・サイズ20族観測の手証明とエピステミック状態
- path: research/experiments/failure-q012-gap-0900z-20261218/scripts/q012_hunt.js
  role: verifier
  note: センサス本体（q0 ∈ {1,2}・全タイプ・witness criterion 照合・failure レコード記録）
- path: research/experiments/failure-q012-gap-0900z-20261218/scripts/family12_check.js
  role: verifier
  note: サイズ12族定理の全数両方向検証（m² ≤ 4e7・2,896 族員・0 不一致）
- path: research/experiments/failure-q012-gap-0900z-20261218/scripts/family20_check.js
  role: verifier
  note: サイズ20族の完全列挙（p ≤ 3000・C(20,5) 総当たり・63 failure）
- path: research/experiments/failure-q012-gap-0900z-20261218/scripts/crosscheck.py
  role: verifier
  note: Python 独立実装（Part A 全 failure 再検証・Part B サブレンジ全再列挙）
- path: research/experiments/failure-q012-gap-0900z-20261218/outputs/summary-q012-0-40000000.json
  role: data
  note: 全 1,245 failure 一覧と集計（サイズ分布・q0 別）
scope: 補題A・サイズ12族定理・T-代数（r-交代）は全称・初等証明。センサス・Python 交叉検証・変異電池・サイズ20族列挙は有限機械結果で全称の一部ではない。ε=1 は q0=1 平方M 側が K2622 で・q0=2 側が K2623 で全称証明済み（ε=1 は q0 ∈ {1,2} で定理化）・残る open は非平方M の square-M 予想のみ。サイズ20族の完全 failure 条件は open。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: domain_gap_q012_never_enumerated_before_full_census_0_4e7_13948423_classes_1245_failures_all_square_M_witness_criterion_zero_mismatch_min_failure_M25_even_size_failures_exist_both_axis_lemma_universal_size12_family_theorem_hand_proof_full_domain_machine_verification_2896_members_963_failures_T_algebra_r_alternation_universal_q0_1_census_560_560_790_790_zero_violations_size20_family_complete_enumeration_p_le_3000_63_failures_open_criterion_eps1_now_theorem_for_q0_1_and_q0_2_K2622_axis_point_witness_theorem_q0_1_square_M_K2623_orientation_dichotomy_lemma0_S5_q0_2_side_remaining_open_square_M_conjecture_only_all_1245_plus_948_plus_63_plus_2904_extended_census_m_200000_python_independent_partA_1245_records_partB_two_subranges_exact_match_determinism_mutation_battery
---

# q0 ∈ {1,2} 領域ギャップ: failure センサスと新定理

## 発見

K2573/K2615 の failure センサスは q0 odd ≥ 3 のみを列挙していた
（strict_two_hunt.js の Q0S = 3..33 ハードコード、sqhunt 3..99）。
q0 ∈ {1,2} は一度も探索されていなかった。この領域を全列挙した結果:

- **M = 25 は failure**（q0=1, m=5, サイズ12・偶数・W = D = 8）。
  witness 窓 = 弦対 (±4,3) + 鏡映対 (±3,4) + 上軸点 (0,5) のちょうど5点。
  公表最小 failure（従来 42025）。
- **偶数サイズ failure は実在**（1,245 件全て偶数サイズ）。
  K2615 C2 の「偶数サイズ ⟹ ε=0」が q0 ∈ {1,2} では偽だから（補題A）。
- **全 1,245 failure が平方 M**。「failure ⟹ 平方M」観測は新領域でも成立し、
  真の内容は ε=1 予想（failure ⟹ witness 窓が上軸点を含む ⟹ M 平方）。

## 補題A（両軸点補題・全称）

M = m² の円の軸点 (0,±m) が類（q0, M, w0）に両方含まれる
⟺ 2m ≡ 0 (mod q0) かつ w0y ≡ m (mod q0)。
q0 = 1 では常に成立、q0 = 2・m 奇数・type c（w0=(0,1)）でも成立、
**q0 odd ≥ 3 では不成立**（q0 | m ⟹ w0y ≡ 0 ⟹ gcd(w0, q0) > 1 で類の正当性に矛盾）。
よって K2615 C2 の推論「偶数サイズ ⟹ ε=0」は q0 odd ≥ 3 のみで有効。

## サイズ12族定理（全称・手証明 + 全数機械検証）

m = rest·p（p ≡ 1 mod 4 素数・指数1、rest = 2^a·3mod4 素数）の full circle クラスは
W = min(2B, m+A)（(A,B) = (rest·a, rest·b)、(a,b) は p² のピタゴラス対）で

**failure ⟺ p + a ≥ 2b ⟺ 2v ≤ u ≤ 3v**（p = u²+v², π = u+iv）。

m² ≤ 4×10⁷ の全 2,896 族員で 0 不一致（failure 963 件はセンサスの
サイズ12 failure と完全一致）。

## T-代数（r-交代・q0=1・全称）

2m² のクラスは T(Y_m)（全表現が (1+i)w 形）、4m² のクラスは 2Y_m。
W(T(Y)) = D(Y)、D(T(Y)) = 2W(Y)、W(2Y) = 2W(Y)、D(2Y) = 2D(Y) より

**m² failure ⟹ 2m² 非 failure ⟹ 4m² failure**（帰納的に 4^k 交代）。

センサス照合: 4M 側 560/560・2M 側 790/790・違反 0。

**K2624 による強化（2026-12-18 1506z）**: 上の交代は m² が failure のときのみ 2m² の非 failure を
与える条件付き結果だった（m² 非 failure のときの 2m² は open だった）。K2624 の点集合レベル
T1' 定理（M ≠ 2a² ⟹ D(X_M) < 2W(X_M)・全称・初等・手証明）により、2m² の非 failure は
**全 m で無条件に成立**（2m² = 2·(m²) で m² ≠ 2a² なので T1' の対偶で D(X_{m²}) ≠ 2W(X_{m²})）、
さらに D(X_M) = 2W(X_M) が起こるのは例外族 M = 2a² のみで、そこでは基底 failure と同値
（本項の T-恒等式そのもの）。M = 2·非平方でも D < 2W が新たに決着。

## サイズ20族（m = p²）: 完全列挙・条件は open

p ≤ 3000 の全 211 素数を C(20,5) 総当たりで判定: **63 failure**
（p = 41, 61, 101, 113, 181, 197, …, 2917, 2969。M ≤ 7.8×10¹³）。
全 failure が同一 witness 窓 {(0,m), (±A,T), (±B,S)}（(B,S) = (|Im π⁴|, |Re π⁴|)）
で W = D = 2B。**完全条件は open**（単純な比の帯ではない。
16 候補窓リストでは非 failure の W を取り逃す、fam20fit.js に Negative result 記録）。
大きい方の 4 failure は Python 独立再計算で確認。

## ε=1（q0 ∈ {1,2} で定理化・残りは square-M 予想のみ）

failure ⟹ witness 窓が上軸点を含む（⟹ M = m²）。
上軸点 (0,m) は中心付き水平 witness 弦の L1 窓に常に含まれ（m ≤ b + t2）、
下軸点 (0,−m) は決して含まれない（m + t2 > b）。
「平方M」観測と「偶数サイズ不在」の失敗形を統一する。

**K2622（軸点 witness 定理・1245z）で解決した部分**:
q0=1 平方M クラス（full circle X_m）は ρ 不変かつ (0,m) ∈ X_m なので、
failure ⟹ 水平 witness 弦 (±b, t2)（t2 > 0）の窓が (0,m) を含む。
因数分解ケースワークなしで fam20・不活性・スプリット・サイズ12族に一律適用
（1110z resume 項目③「スプリット側証明」は系として閉じた）。
q0=1 では ε=1 ⟺ failure ⟹ M 平方（K2622 系2）。

**K2623（向き二分法定理・1330z）で解決した部分**:
q0=2 の向き残差（type c の failure が垂直のみ witness を持ち得るか）は否と確定。
補題0（B の点は x ≡ 0 mod 4）より水平弦の差 ≡ 0 (mod 8)・垂直弦の差 ≡ 2 (mod 4)
なので W ≡ 4 (mod 8) は failure 不可能・W ≡ 2 (mod 4) は S5 で failure 不可能
（垂直 witness 窓は偶数点 ≥ 6 → 弦外鏡映対 2 組の mod 4 分離で
5 点 span ≤ W−2 が構成でき W の最小性と矛盾）。
よって type c failure は W ≡ 0 (mod 8)・水平 witness・窓が (0,m) を
ちょうど 1 個含む（ε=1）。type d は転置で垂直・(m, 0)。

**帰結**: ε=1 は q0 ∈ {1,2} で完全に定理化された。
**残る open は square-M 予想のみ**（非平方 M のクラスは failure しない）。

## 検証と制限

README.md の検証セクション参照（Part A 1,245/1,245・Part B 2 サブレンジ完全一致・
witness criterion 全クラス 0 不一致・決定性・変異電池）。
センサスは有限（(0,4×10⁷]・K2623 により q0=2 側は m ≤ 2×10⁵ に延長済み）。
全称主張は補題A・サイズ12族定理・T-代数（ε=1 は K2622+K2623 で全称証明）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
