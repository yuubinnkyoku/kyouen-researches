---
id: K2615
title: "witness-window 定理 — failure（W = D）の完全特徴付け（任意有限 X ⊂ ℝ²・|X| ≥ 5）: X が failure ⟺ X に witness 弦（等 y または等 x の2点 A,C・座標差 = W(X)）が存在し、弦中点まわり半径 W(X)/2 の閉 L1 球に X の点が5点以上入る。全称・初等・円不要。系 C1（t2=0 は witness 不可・下側弧の窓内点なし・シングル高さ t ∈ [max(b,t2), R]）・C2（偶数サイズ軸類は witness に窓内6点以上必要）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- first-appearance
aliases:
- witness-window criterion (universal, elementary, hand proof; no circle assumption): for any finite X subset R^2 with |X| >= 5, let W(X) = min over 5-subsets of max(range_x, range_y) and D(X) = the same in rotated coords (x-y, x+y). Then X fails (W = D, equivalently ncut5 = ndiagMin+1) IF AND ONLY IF X contains a witness chord: two points A, C with y(A) = y(C) (horizontal) or x(A) = x(C) (vertical), with |x(A)-x(C)| = W(X) (resp. y-difference), such that the closed L1 ball of radius W(X)/2 centered at the chord midpoint (the 45-degree square with the chord as a diagonal) contains >= 5 points of X. Proof chain: Lemma 1 (span <= span_rot pointwise since x = (u+v)/2, y = (v-u)/2, hence W <= D always); Prop 1 (W = D iff a span-optimal 5-set Q has range_u = range_v = span(Q)); Prop 2 (corner tightness: such a Q contains an equal-y pair A, C with x(C)-x(A) = span, and all of Q lies in the (u,v) box which equals the L1 window); converse by direct construction from 5 window points. The size-5 box criterion of K2573 is the size-5 type c special case (only candidate chord is the widest pair (+-b, y2); window condition = the three inequalities)
- corollary C1 (circle structure): with the chord at A = (-b, t2), C = (b, t2) relative to the circle center, b^2 + t2^2 = R^2: t2 = 0 (diameter chord) cannot be a witness (on the circle |x|+|y| >= R with equality only at the 4 axis points, so the window holds < 5 points); for t2 > 0 no lower-arc point lies in the window ((|x|-b)(|x|+t2) >= 0 contradicts |x| <= b); all singles lie on the upper arc with heights t in [max(b,t2), R] subset [max(b,t2), t2+b]; equal-height pairs on a circle are mirror pairs (C1(d)); machine-checked on all 948 witness records (404 distinct failures; every failure list is a subset of the axis m^2 <= 4e7 404) with 0 violations
- corollary C2 (parity): in a type c class (x-mirror symmetric, center on the axis) the window is axis-symmetric, so |X intersect window| = 2 (chord) + 2k (mirror pairs) + eps (axis point in {0,1}); an even-size type c/d class has no axis point (eps = 0), hence an even-size failure needs >= 6 window points (chord + 2 pairs), while odd size suffices with 5 (chord + 1 pair + axis point). Structural first step toward the even-size absence conjecture; not an impossibility proof. DOMAIN BOUNDARY (2026-12-18, K2616): the inference "even-size type c/d class has no axis point" holds only for q0 odd >= 3 (both-axis classes are impossible there by gcd(w0,q0)=1); for q0 in {1,2} both-axis even-size classes exist and 130 type c/d failures with eps=1 (5-point windows) are known; corrected universal form: an even-size failure whose class contains no axis point needs >= 6 window points
- machine verification (finite support, not part of the proof): criterion === (ncut5 === ndiagMin+1) with 0 mismatches on every class of: all types (0,1e6] 225,024 classes / (1e6,2e6] 280,840 / (2e6,4e7] 14,825,956 in 10 chunks / axis m^2 <= 1e7 3,608 / m^2 <= 4e7 8,700 (total 16,414,732 classes); the 364 full-type failures in (2e6,4e7] are set-equal to the square-M axis hunt failures with M > 2e6 (independent enumerations); independent Python brute-force C(n,5) on subrange 1,356 classes; all 564 published+extended failure records (hunt 20 + sqhunt 1e7 140 + 4e7 404; 404 distinct, duplicates re-verified) independently rebuilt and verified; C1 machine-checked on all 948 witness records (404 distinct failures, 0 violations); mutation battery kills W=2b-drop (428 fp), >=4-points (4 fp), vertical-chord-drop (70 fn); window+1 mutation undetected on both corpora (no borderline classes, disclosed); determinism byte-identical
relations:
- type: depends_on
  target: K2572
  note: failure の定義（ncut5 = ndiagMin+1 ⟺ W = D）と W・D の定義は同項に依存
- type: generalizes
  target: K2573
  note: サイズ5ボックス条件（同項）は witness-window 定理のサイズ5 type c 特殊例。同項のルート表は m² ≤ 4e7 に拡張（66 軌道・サイズ13/27・q0=11/13/17/19 初出現）
artifacts:
- path: research/experiments/failure-witness-window-0720z-20261218/proof.md
  role: proof
  note: 補題1・Prop 1・Prop 2・witness-window 定理・系 C1/C2 の手証明とエピステミック状態
- path: research/experiments/failure-witness-window-0720z-20261218/scripts/witness_window.js
  role: verifier
  note: Prop 2′ 実装・全コーパスで ncut5/ndiagMin 直接判定と全数照合（不一致 0）
- path: research/experiments/failure-witness-window-0720z-20261218/scripts/python_crosscheck.py
  role: verifier
  note: Python 独立実装・C(n,5) 総当たりサブレンジ + 全 564 failure レコード（ユニーク 404 類）独立再構成
- path: research/experiments/failure-witness-window-0720z-20261218/scripts/window_structure_check.py
  role: verifier
  note: 系 C1/C2 の機械検証（948 witness レコード・ユニーク 404 failure・0 違反）
- path: research/experiments/failure-witness-window-0720z-20261218/outputs/failure-roots-4e7.json
  role: data
  note: m² ≤ 4e7 ルート表（404 failure・66 軌道）
scope: witness-window 定理と系 C1/C2 は全称・初等証明（任意有限 X ⊂ ℝ²・依存は補題1のみ・K2573 の Lemma 2 には非依存）。全数照合・独立検証・変異電池は有限機械結果で全称の一部ではない。「failure ⟹ type c/d」は機械観測のまま（Lemma 2）。偶数サイズ failure の不在は q0 odd ≥ 3 ドメインでは open（C2 は必要条件の強化のみ）。2026-12-18 追記: q0 ∈ {1,2} では偶数サイズ failure が反例として実在（K2616・最小 M=25・type c/d では M=7225）
evidence: universal_elementary_proof_lemma1_prop1_prop2_witness_window_no_circle_assumption_size5_box_criterion_derived_as_special_case_machine_zero_mismatch_all_types_1e6_2e6_280840_classes_axis_4e7_8700_classes_independent_python_bruteforce_subrange_1356_classes_all_564_failure_records_404_distinct_rebuilt_c1_zero_violations_948_witness_records_mutation_battery_3_of_4_kill_window_plus1_undetected_disclosed_determinism_byte_identical
---

# witness-window 定理: failure の完全特徴付け

## 定理

有限 X ⊂ ℝ²（|X| ≥ 5）に対し W(X) = min_{|Q|=5} max(range_x(Q), range_y(Q))、
D(X) = min_{|Q|=5} max(range(x−y)(Q), range(x+y)(Q)) とおく。
**X が failure（W = D ⟺ ncut5 = ndiagMin + 1）⟺ 次を満たす witness 弦が存在:**

X の2点 A, C で y(A) = y(C)（水平弦）または x(A) = x(C)（垂直弦）かつ

1. |x(A) − x(C)| = W(X)（垂直弦なら |y(A) − y(C)| = W(X)）、
2. 弦中点まわり半径 W(X)/2 の閉 L1 球に X の点が5点以上。

証明の骨格（proof.md 参照）:

- 補題 1: x = (u+v)/2・y = (v−u)/2 より各 Q で span(Q) ≤ span_rot(Q)、
  よって常に W ≤ D。
- Prop 1: W = D ⟺ span-最適5点集合 Q で range_u(Q) = range_v(Q) = span(Q) の
  ものが存在（D 達成集合の tightness）。
- Prop 2: そのような Q は（転置して）等 y の2点 A, C（x距離 = span）を含み、
  全点が (u,v) ボックス = 弦中点まわりの L1 窓に入る
  （max x ≤ (max u + max v)/2 の等号条件）。
- 逆向き: 窓内の5点（弦2点+任意3点）は u, v ともに幅 2b のボックスに
  A, C を両端として収まるので span_rot = span = 2b = W。

**証明はどの段階でも円を仮定しない**。failure ⟹ type c/d（Lemma 2）は
使わず、したがって本定理は K2573 のサイズ5ボックス条件を
任意サイズ・任意タイプ・非円集合に一般化する
（サイズ5 type c では候補弦が最幅ペア (±b, y2) に限られ、窓条件が
|y0−y2| ≤ b ∧ |y1−y2| ≤ b−a ∧ y範囲 ≤ 2b と同値）。

## 系

- **C1(a)** t2 = 0（直径弦）は witness にならない（円上 |x|+|y| ≥ R・
  等号は軸上4点のみ）。
- **C1(b)** t2 > 0 で下側弧に窓内点なし。**C1(c)** シングルは片側の弧のみで
  高さ t ∈ [max(b,t2), R] ⊆ [max(b,t2), t2+b]。
- **C1(d)** 等高2点は鏡映対（type c では等 y ペア = 鏡映対）。
- **C2** type c で |X ∩ 窓| = 2 + 2k + ε（ε = 軸点の有無）。
  偶数サイズ軸類は ε = 0 なので witness には窓内6点以上が必要
  （奇数サイズは5点で足りる）。

## 機械検証（有限・proof ではない）

- 全数照合（witness_window.js）: 全タイプ (0,1e6] 225,024 類・
  (1e6,2e6] 280,840 類・(2e6,4e7] 14,825,956 類（10チャンク）・
  軸類 m² ≤ 1e7 3,608 類・m² ≤ 4e7 8,700 類で
  判定と ncut5/ndiagMin 直接判定の不一致 0（計 16,414,732 類）。
- **独立列挙の交叉検証**: 全タイプハント (2e6,4e7] の 364 failure と
  平方M軸類ハント（m² ≤ 4e7・M > 2e6 側）の 364 failure は
  (q0, M, w0) キーで完全一致（2つの独立列挙コード）。
- Python 独立実装: サブレンジ (1e6,1.005e6] 1,356 類を C(n,5) 総当たりで
  直接計算して一致。全 failure レコード 564 件（hunt 20・sqhunt 1e7 140・
  4e7 404・ユニーク 404 類・重複レコードも再検証）を
  独立再構成・size/n/d・W=D・witness 成立を全検証。
- 系 C1（window_structure_check.py）: 948 witness レコード
  （ユニーク 404 failure・全コーパス）の
  全 witness 弦で t2 ≠ 0・シングル同一側・|t′| ≥ max(b, |t2′|) が 0 違反。
  type c/d の witness 向きは h/v に 70/70 完全分離（転置対称の直接確認）。
- 変異電池: W = 2b 条件削除（偽陽性 428）・窓内 ≥ 4点（4）・垂直弦無効化
  （type d 70 類を見逃し）を検出。窓半径 +1 は両コーパスで不検出
  （窓±1の境界クラスなし・開示）。
- 決定性: 2 回実行 byte-identical。

## エピステミック状態

定理と系は全称・初等証明。全数照合・独立検証・変異電池は有限の支持証拠。
「failure ⟹ type c/d」は Lemma 2（K2573）の機械観測のまま。
偶数サイズ failure の不在は open（C2 は必要条件の強化）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。

## 領域境界 addendum（2026-12-18・K2616・failure-q012-gap-0900z）

本項の機械検証コーパスは q0 odd ≥ 3 のみを列挙していた
（strict_two_hunt.js の Q0S ハードコード 3..33・sqhunt 3..99）。
q0 ∈ {1,2} を全列挙した結果（K2616）:

- **C2 の「偶数サイズ軸類は ε = 0」は q0 ∈ {1,2} では偽**。
  両軸点が類に含まれる条件は 2m ≡ 0 (mod q0) ∧ w0y ≡ m (mod q0) で、
  これは q0 ∈ {1,2} でのみ達成可能（q0 odd ≥ 3 では gcd(w0, q0) = 1 と矛盾）。
  q0 = 2・type c（w0=(0,1)・M ≡ 1 mod 4・m 奇数）の半円 coset は両軸点を含む
  偶数サイズ類で、ε=1（窓内ちょうど5点 = 弦2+鏡映対1+上軸点1）の
  failure が 130 件（最小 M = 7225 = 85²）。
  正しい全称形: 「**類が軸点を含まない**偶数サイズ failure は窓内6点以上必要」。
  q0 odd ≥ 3 の旧ドメインでは C2 の結論は不変。
- 偶数サイズ failure は全ドメインで実在（q0=1 でも 1,115 件・最小 M = 25）。
  「偶数サイズ不在」予想の全称文は反例あり。ε=1 予想（K2616）が正しい精密化。
- witness-window criterion 自体は q0 ∈ {1,2} の全 13,948,423 クラスでも
  不一致 0（K2616 のセンサスで追加照合）。
