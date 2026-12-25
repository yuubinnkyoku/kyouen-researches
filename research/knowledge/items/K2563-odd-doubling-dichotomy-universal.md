---
id: K2563
title: "奇数側倍加二分法の全称証明 first(2q0) ≤ first(q0)−1（全奇数 q0≥3）— 補題 L1 一様パリティ・L2 倍加写像の単一原始像（K2561「2類分裂」の修正）・L3 スパン等式・L4 厳密対角束縛 ndiagMin ≤ 2ncut5−4（正方形bbox飽和ケースの 2進殺し）"
kind: theorem
status: proved
topics:
- first-appearance
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
aliases:
- universal theorem: for every odd q0 >= 3, first(2q0) <= first(q0) - 1 < first(q0); with the published values first(2)=4 < 5=first(1) this closes the odd-side doubling dichotomy for all odd q0 >= 1, resolving the conjecture left in K2557 (finite 25/25 observation, "universal form is a conjecture")
- proof chain: TWO (optimal witness M can be taken odd, self-contained: even-M classes are strictly improved by the (1+i)/2-reduction, using ncut5(C) = ndiagMin(C1)+1 >= ncut5(C1)) + L1 (uniform parity of class points, E/O decided by par(x(w0)+y(w0))) + L2 (doubling map: the image is ALWAYS a single primitive class of 2M mod 2q0, D = S(C) or S(C)-(1/2,1/2), |D|=|C| — no "choice of sub-class" is needed, correcting K2561 next-task-3) + L3 (ncut5(D) = ndiagMin(C)/2+1) + L4 (ndiagMin(C) <= 2*ncut5(C)-4) + K2554 identity at 2q0
- L4 proof core: the only tight case (span-optimal 5-subset with square bbox and a diagonal corner pair) forces m even, the reflection rho(x,y)=(c-y,c-x) to preserve the class, at most one fixed point (q0>=3), |INT|=3 by window counting, hence a fixed point p* exists on the axis, the circle equation at p* gives tau in Q, and tau=A/B ends in contradiction either way: A odd => center denominator 2B even (q0 must be odd), A even => M = 2A'^2 - 2mA'B + m^2B^2 is even (M must be odd)
- machine verification: L4 statement verified on 125,888 wide-scan classes (odd q0=3..33, odd M<=1e6) plus all 444 classes of the 49 published witnesses (q0=3..99) with zero violations of ndiagMin <= 2*ncut5-4 (0730z erratum: the wide-scan minimum slack is 0, realized at M=883745 — L4 is tight; the "minimum slack 4" of the original text held only on the small scan M<=20000 and the witness set, see erratum section and K2567); the tight case realized 0 times among 86,880 square span-optimal subsets; direct circle-geometry enumeration (1,916 circles through (0,0),(m,m), m even 4..40, any rational center with denominator <=48) finds 22 L4 violations and 234 tight-case realizations, ALL with center denominator <= 2 and even M — exactly the range excluded by the hypotheses and by the proof's kill
relations:
- type: depends_on
  target: K2554
  note: 同一性定理 first(q0)=ncut*(q0)（両側初等証明）を q0 と 2q0 の両方で使用。first(2q0) <= ncut5(D) は ncut*(2q0) の定義側、TWO の最適類取り替えも同一性で締める
- type: proves
  target: K2557
  note: 同項の奇数側倍加二分法予想（q0<=50 の 25/25 有限観測・全称形は予想と明記されていた）を全称解決
- type: extends
  target: K2561
  note: 同項の次課題3「M→2M で類は 2 類に分裂し選択された亜類の縮みが鍵」を修正: M 奇数の表現はすべて逆偶奇のため像は常に単一の原始類に落ち、選択は不要。縮みは点ごとの相似 D=S(C) or S(C)-(1/2,1/2) で正確に制御される
- type: related
  target: K2560
  note: 偶数側二分法（first(2q0) > first(q0)・偶数 q0）は本定理の対象外。v2=1 が witness に許される唯一の偶数成分という K2560 の観察と整合し、TWO は v2=1 witness を奇数 companion に置き換える
- type: verifies
  target: K2543
  note: 類=円∩Z² という同一視（剰余類対応）を 126,332 類（広域走査 125,888 + witness 444）の機械検証で再確認
- type: related
  target: K2567
  note: 0730z erratum・次課題2の確定判定は同項に移管（類レベル −8/−6 は反例で偽・L4 はタイト・最適類版は全データで成立）
- type: related
  target: K2568
  note: L3 を代入した倍化スラック恒等式 slack = 2(ncut5(C)−ncut5(S(C))−1) が同項で全 M に拡張・機械検証済み
- type: related
  target: K2570
  note: 本文証明鎖ステップ1と 0530z キット README の TWO 行 ncut5(C₁) ≤ ndiagMin(C₁)/2+1 への erratum（反例 M=650・修正議論で結論は無傷）。下記 Erratum 2 参照
- type: related
  target: K3270
  note: 次課題2の構造ルート (i)（K2569 対称性強制予想経由: 非対称 ⟹ slack ≥ 6）は K3270 が反証（非対称 slack 0 類 M=3265445 ほか 88 類）で閉鎖。残る経路は「最適類 ⟹ slack ≥ 4」の直接証明のみ（反例類は全て非最適・witness と交差 0 で無影響）。L4 の機械支持は拡張センサス 622,388 奇数類（M ≤ 4e6・q0 ≤ 49）でも違反 0 に拡張
artifacts:
- path: research/experiments/doubling-dichotomy-proof-0530z-20261217/README.md
  role: proof
  note: 定理と補題 L1-L4 の証明全文・機械検証の構成・エピステミック状態
- path: research/experiments/doubling-dichotomy-proof-0530z-20261217/scripts/verify_doubling.js
  role: verifier
  note: 主検証器（Node）: 49 witness 全類で L1-L4・ncut5(D)<=first-1・ncut5(D)>=first(2q0) + 小規模全列挙 1,124 類
- path: research/experiments/doubling-dichotomy-proof-0530z-20261217/scripts/verify_doubling.py
  role: verifier
  note: 独立実装（Python・中心全走査+combinations・別アルゴリズム）: 18 witness 交叉照合 + 340 類
- path: research/experiments/doubling-dichotomy-proof-0530z-20261217/scripts/mutations.js
  role: verifier
  note: 変異テスト 4/4 KILL（パリティ分岐反転・シフト除去・L3 の +1 除去・w0'' 交換）
- path: research/experiments/doubling-dichotomy-proof-0530z-20261217/scripts/probe_hardcase.js
  role: verifier
  note: 125,888 類での L4 直接検証（違反 0）と困難ケース探索（0 件）
- path: research/experiments/doubling-dichotomy-proof-0530z-20261217/scripts/probe_critical2.js
  role: verifier
  note: 円幾何直接全列挙: L4 違反・困難ケースは中心分母 <= 2 でのみ実現（証明の排除範囲と一致）
- path: research/experiments/doubling-dichotomy-proof-0530z-20261217/outputs/outputs-verify.json
  role: data
  note: 主検証結果（49 witness・ncut5D 15 本が first(2q0) とちょうど一致・小規模全列挙 1,124 類合格）
- path: research/experiments/doubling-dichotomy-proof-0530z-20261217/outputs/outputs-python.json
  role: data
  note: 独立検証結果（Node と数値完全一致・非最適類の allClassMin 追加データつき）
- path: research/experiments/doubling-dichotomy-proof-0530z-20261217/outputs/outputs-mutations.json
  role: data
  note: 変異テスト結果（baseline PASS・4/4 KILL）
- path: research/experiments/doubling-dichotomy-proof-0530z-20261217/MANIFEST-sha256
  role: manifest
  note: 全ファイル SHA-256・決定性 3 回 byte-identical
scope: 定理は全称（奇数 q0 >= 3・初等証明・K2554 同一性定理に依存）。q0=1 は出版値。機械検証は有限（広域走査 125,888 類 + witness 類 444 + 1,916 円）で、定理の成立は証明に依る。偶数側二分法は未解決のまま。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: universal_elementary_proof_via_TWO_reduction_L1_uniform_parity_L2_single_primitive_image_L3_span_identity_L4_diagonal_bound_with_2adic_kill_machine_verified_125888_wide_scan_plus_444_witness_classes_zero_violations_tight_case_zero_over_86880_independent_python_implementation_agreement_mutation_4_4_kill_determinism_3x_byte_identical_circle_geometry_enumeration_1916_circles_all_violations_at_denominator_le_2
---

# 奇数側倍加二分法の全称証明

## 主定理

> **定理**: すべての奇数 q0 ≥ 3 に対し
> **first(2q0) ≤ first(q0) − 1 < first(q0)**。
> q0 = 1 は出版値 first(2) = 4 < 5 = first(1) で成立するので、
> すべての奇数 q0 ≥ 1 で倍加二分法が成り立つ。

K2557 が q0 ≤ 50 の認証値 25/25 で観測し「全称形は予想」と残した
奇数側倍加二分法予想の解決である。

## 証明の鎖

1. **TWO（最適 witness は奇数 M・自己完結）**:
   ncut5min(M) = first(q0) を達成する偶数 M を取る。v2(M) = s ≥ 1。
   - s = 2k: z = 2^k z'' の全単射から C = 2^k C'' + t で
     ncut5(C) ≥ 2^k(ncut5(C'')−1)+1 > ncut5(C'')。C は最適でない。
   - s = 2k+1: |z|² = 2M'（M' 奇）⟹ z の両座標は奇数で
     **z = (1+i)w は一意**（w = z/(1+i)・reps(2M') ↔ reps(M') 全単射）。
     (1+i) の mod q0 可逆性から w は単一剰余類を走り
     C = (1+i)C₁ + t（|C₁| = |C|・C₁ は奇数 M' の原始類）。
     x = x₁−y₁+t_x, y = x₁+y₁+t_y の下で ncut5(C) = ndiagMin(C₁)+1 かつ
     ncut5(C₁) ≤ ndiagMin(C₁)/2+1 = (ncut5(C)+1)/2 ≤ ncut5(C)。
     K2554 同一性から ncut5(C₁) = first(q0)。奇数 witness が存在。
     （0715z erratum: 「ncut5(C₁) ≤ ndiagMin(C₁)/2+1」の行は偽。
     修正版 ncut5(C₁) ≤ ndiagMin(C₁) = ncut5(C)−1 で結論は不変。
     下記 Erratum 2 参照。）
2. **L1（一様パリティ）**: M 奇 ⟹ 表現は逆偶奇 ⟹ 類の点はすべて
   x ≡ y (mod 2)（E）またはすべて x ≢ y（O）。
   E ⟺ x(w0)+y(w0) が奇。系として range_u・range_v は常に偶数。
3. **L2（倍加写像）**: w0'' = C⊂E ? (a−b, a+b) : (a−b−q0, a+b−q0)
   （w0 = (a,b)）とおくと、gcd(w0'', 2q0) = 1・(2M−|w0''|²) ≡ 0 mod 2q0
   で、**像は常に単一の原始類 D に入る**（M 奇の表現はすべて逆偶奇
   なので (1+i)z mod 2q0 の剰余類は一意。2 類への「分裂」は起きない）。
   点ごとに D = S(C)（E）または D = S(C)−(1/2,1/2)（O）、|D| = |C|。
4. **L3（スパン等式）**: ncut5(D) = ndiagMin(C)/2 + 1
   （S の相似性から各 5 点部分集合で ncut5(S(Q)) = ndiag(Q)/2+1）。
5. **L4（厳密対角束縛）**: ndiagMin(C) ≤ 2·ncut5(C) − 4
   （証明は kit README の通り。核は正方形 bbox 飽和ケースで
   m 偶数・鏡映 ρ の不動点 p* の存在（|INT| = 3 の対合）から
   τ ∈ Q を導き、τ = A/B として A 奇数なら q0 = 2B が偶数で矛盾、
   A 偶数なら M = 2A'²−2mA'B+m²B² が偶数で矛盾する 2進殺し）。
6. **結合**: first(2q0) = ncut*(2q0) ≤ ncut5(D) = ndiagMin(C)/2+1
   ≤ (2n−4)/2+1 = n−1 < n = first(q0)。∎

## 機械検証（有限・整合確認）

- **主検証（Node）**: 49 witness（奇数 q0 = 3..99）の全類 444 個で
  L1/L2（公式 vs 円直接走査の点集合一致）/L3/L4 と
  ncut5(D) ≤ first(q0)−1 を検証。うち 15 分母（q0 = 3,5,7,11,17,27,29,
  31,33,35,37,41,43,45,49）で ncut5(D) = first(2q0) がちょうど達成。
  2q0 ≤ 100 では ncut5(D) ≥ first(2q0) も全成立。
  小規模全列挙（奇数 q0 3..25 × 奇数 M ≤ 20000・1,124 類）全合格。
- **独立実装（Python）**: 類構築を中心全走査・ncut5 を combinations に
  交代した別アルゴリズムで 18 witness を交叉照合（数値完全一致）+ 
  340 類全合格。非最適類も含めた ncut5D の全類最小も記録
  （q0 = 9, 13, 19 では非最適類が first(2q0) をちょうど達成）。
- **L4 広域**: 125,888 類で ndiagMin ≤ 2n−4 を直接検証・違反 0。
  困難ケース（正方形 span 最適 + 対角コーナー対）は
  86,880 個の正方形 span 最適部分集合中 0 件。
  （0730z erratum: 当時の「最小 slack 4」は小走査の値の取り違え。
  広域走査の最小 slack は 0（M=883745 で L4 等号）。下記 erratum 参照。）
- **円幾何直接全列挙**: (0,0),(m,m) を通る 1,916 円
  （m 偶 4..40・中心分母 ≤ 48）で L4 違反 22 件・困難ケース 234 件が
  **すべて中心分母 ≤ 2（q0 ∈ {1,2}）かつ M 偶数**。
  証明の排除範囲と完全に一致。
- **変異テスト**: パリティ分岐反転・(1/2,1/2) シフト除去・
  L3 の +1 除去・w0'' 成分交換の 4 変異がすべて KILL。
- **決定性**: 主検証 3 回 byte-identical。

## Erratum（0730z・2026-12-17）

本文と frontmatterの「広域走査 125,888 類で最小 slack 4
（ndiagMin ≤ 2n−8 on all data）」、および続報の
「slack < 4 は奇数 q0 ≥ 3 では 0 件」「slack = 4 の実現は走査全域で
q0 = 3・M = 325 のみ」は **corpus 取り違え**だった。

- 0530z の probe_l4.js が slack を計算したのは (a) witness 類 444 個と
  (b) 小走査（奇数 q0 = 3..25・奇数 M ≤ 20000・1,124 類）のみ。
  この範囲では最小 slack は実際に 4（M = 325）。
- 広域走査（probe_hardcase.js・125,888 類）は L4 違反の有無のみを
  検査しており、slack 最小値は計算していなかった。
- 0730z の広域 slack センサス（K2567）で広域走査の最小 slack は
  **0**（M = 883745・q0 = 3・4 類・n = 230・ndiagMin = 456 = 2n−4）。
  slack < 4 は奇数で 8 類（M = 883745 の 4 類と M = 576665 の 4 類）、
  slack = 4 は 68 類。1,916 円コーパスと小走査の主張はそれぞれの
  corpus 内では正しい。
- **主定理 first(2q0) ≤ first(q0)−1 と L4（奇数 M）への影響はない**
  （slack 0 は L4 の等号で、違反ではない）。次課題2の類レベル補題は
  K2567 で反例により反証、最適類版は全データで成立（392/392）。

## Erratum 2（0715z・2026-12-17）— TWO 証明行

本文「証明の鎖」ステップ 1（s = 2k+1 ケース）と 0530z キット README
の行

> ncut5(C₁) ≤ ndiagMin(C₁)/2 + 1 = (ncut5(C)+1)/2 ≤ ncut5(C)

のうち、点ごとの主張「任意の 5 点部分集合で
max(range x₁, range y₁) ≤ ndiag/2」と、そこから出る不等式
**ncut5(C₁) ≤ ndiagMin(C₁)/2+1** は偽。

- **反例**: q0 = 3・M = 650 = 2·5²·13・w0 = (1,1) で
  ncut5(C) = 17・ndiagMin(C₁) = 16・**ncut5(C₁) = 12 > 9**。
  フル走査 56,044 ペア（q0 = 3..33 奇数・M ≡ 2 mod 4・M ≤ 1e6）と
  witness 1,716 ペアで出版行に適合するペアは 0（K2570）。
- **修正（初等）**: x = (u+v)/2・y = (v−u)/2（u = x−y・v = x+y）から
  range(x) ≤ (range_u+range_v)/2 ≤ ndiag（y も同様）。よって任意の
  5 点部分集合で max(range x, range y) ≤ ndiag（/2 なし）。最小化して
  **ncut5(C₁) ≤ ndiagMin(C₁) = ncut5(C) − 1 < ncut5(C)**。
- **影響**: TWO の結論（最適 witness は奇数 M）は修正議論で成り立ち
  （L4 不要）。修正版は「偶数 M 類が first(q0) を達成する」仮定と直接
  矛盾するため結論は強まる。**主定理・L1-L4・本項 aliases 行
  「ncut5(C) = ndiagMin(C1)+1 >= ncut5(C1)」への影響はない**。
- **副次**: 「M = 2M'（M' 奇数）」は v2 = 1（k = 0）のみを直接扱う。
  v2 ≥ 3 は先の 2^k スケーリング（s = 2k ケースと同じ全単射）で
  v2 = 1 に帰着させる必要がある（結論不変）。
- 詳細・恒等式群（I1・I2-A/B・正確な恒等式 ncut5(C₁) = ndiagMin(C)/2+1・
  同値系）は K2570 と同キット
  （two-erratum-similarity-identities-0715z-20261217）参照。


## Erratum 3（0945z・2026-12-17）— Erratum 2 修正TWO行の +1

Erratum 2 が採用した修正行 ncut5(C₁) ≤ ndiagMin(C₁) = ncut5(C)−1 < ncut5(C)
にもオフバイワンがある（ncut5 = minSpan + 1 の +1 が最小化で消えない）。
正しい全称束縛は ncut5(X) ≤ ndiagMin(X) + 1 で、強形は同一コーパス内の
20 類（最小 q0 = 3・M = 42025・n = 105 = d+1）・ペア形式 8/56,044 で反例。

- 主定理 first(2q0) ≤ first(q0)−1 は無傷: TWO の結論は非増大
  ncut5(C₁) ≤ ncut5(C)（I2-A から全称・56,044/56,044 機械検証）で復旧し、
  証明鎖の他ステップ（L1-L4・K2554 同一性）への影響はない。
- 詳細は K2572（erratum）・K2573（failure 構造）・キット
  strict-two-offbyone-0945z-20261217。

## エピステミック状態

定理は全称・初等証明（K2554 同一性定理に依存）。機械検証は有限の
整合確認で、定理の成立は証明に依る。L2 は K2561 次課題3の
「2 類分裂・選択亜類」記述の修正（同項に erratum 的追記済み）。
偶数側二分法（first(2q0) > first(q0)・偶数 q0）は下界構成が必要で
未解決。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）。

## 次課題

1. **偶数側二分法の理論化**: 偶数 q0 で first(2q0) > first(q0) となる
   下界の構成（観測では 25/25）。奇数側の鏡映に相当する構造は
   「分母 2q0 の円を q0 に縮小すると非原始になる」ことに関係すると
   推測されるが、未定式化。
2. **first(2q0) ≤ first(q0) − 3 の全称証明**: 類レベルの −8 補題は
   K2567 で反証済み（M = 576665・883745）。残る経路は
   **「ncut5 最適類 ⟹ slack ≥ 4」**の全称証明（有限裏付け:
   49 witness 全 392 類で最小 slack 4・出版表で奇数 q0 = 3..49 の
   24/24 が first(q0) − first(2q0) ≥ 3・等号は q0 = 3 のみ。
   0715z（K2570）で first(2q0) ≤ first(q0)−3 は奇数 q0 = 3..99
   全部で有限確定済み・2q0 = 106..198 は新規上界）。
   K2568 の恒等式で「最適類では倍化で ncut5 が 3 以上落ちる」と
   読み替えられる。構造ルートの K2569 対称性強制予想
   （非対称 ⟹ slack ≥ 6）は 2026-12-25 に K3270 が反証
   （非対称 slack 0 類 M=3265445 ほか 88 類・拡張センサス
   622,388 類）。残るのは「最適類 ⟹ slack ≥ 4」の直接証明
   （反例類はすべて非最適・witness と交差 0 でこの経路に無影響）。
3. **倍加鎖の極値構造**: K2557 観測「各倍加鎖 {m, 2m, 4m, ...} の最小は
   v2 = 1 に位置する」の全称化。本定理から鎖の奇数側単調性
   （first(2q0) < first(q0)）は出るが、鎖全体の形状は未解決。
