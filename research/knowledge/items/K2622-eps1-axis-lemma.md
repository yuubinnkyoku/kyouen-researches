---
id: K2622
title: "軸点 witness 定理（全称・初等）: ρ 不変・上軸点を含む円集合の failure は上軸点を含む水平 witness 窓を持つ — ε=1 予想の q0=1 平方M 側を因数分解ケースワークなしで一律解決（fam20・不活性・スプリット・サイズ12族の個別証明プログラムを閉じる）+ 補題C 軸点恒等式（t2>0 の鏡映弦の窓は幾何軸点 (0,m) のみを厳密に内部に含む）+ q0=2 転置対定理（type c/d の W・D・failure が完全一致・センサス 65 対観測の全称化）+ 鋭敏性（ρ 不変性なしでは (0,m) ∈ X でも反例: X6 6点構成・m=325/493 の A∪{(0,±m)} は垂直のみ witness・m=85/255 は軸点追加で failure 破壊）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- symmetry
- number-theory
- eps1
aliases:
- axis-point witness theorem (universal, elementary, hand proof): X subset C_m (origin-centered radius-m circle), |X| >= 5, rho-invariant (rho(x,y) = (-y,x), 90-degree rotation), (0,m) in X, failure(X) ==> there is a horizontal witness chord (+/-b, t2) with t2 > 0, 2b = W(X), b^2+t2^2 = m^2, whose L1 window contains (0,m). Proof = K2615 witness-window theorem (chord exists) + horizontalization by rho (vertical chord maps to horizontal chord, coordinate diff and window point count preserved, rho X = X) + sign correction by rho^2 (180-degree, t2 < 0 becomes t2 > 0) + t2 = 0 excluded (window intersect circle = 4 axis points < 5, K2615 C1(a) argument) + the axis-point identity m - t2 <= b from b^2 = (m-t2)(m+t2) >= (m-t2)^2
- corollary 1 (q0=1 eps=1 universally solved): the full-circle class X_m (M = m^2, q0=1) satisfies all hypotheses, so failure(X_m) ==> a witness window contains the top axis point (0,m) (eps = 1). Independent of the factorization structure of m: fam20 (m = p^2), inert rest, split rest (m = l^h p^2), size-12 family (m = rest*p), size 36/60/84 families, and any future q0=1 square-M failure are covered uniformly by one argument; the 1110z resume item (eps=1 split-side proof, 209/209 observation) is closed as a corollary
- corollary 2 (equivalence for q0=1): eps=1 <==> (failure ==> M square). The remaining open content of eps=1 for q0=1 is exactly the square-M conjecture (non-square M never fails)
- lemma C (axis-point identity, geometric, universal): the window of a mirror chord (+/-b, t2) with t2 > 0 contains strictly inside exactly one of the four geometric axis points, namely (0,m), and excludes (0,-m) and (+/-m, 0) (m - t2 < b since b^2 = (m-t2)(m+t2) > (m-t2)^2; m + t2 > b; m + |t2| > b); t2 < 0 gives (0,-m) only; t2 = 0 windows intersect the circle in the 4 axis points only. The "top axis point" of eps=1 is geometrically forced
- theorem B (q0=2 transpose pairing, universal, elementary): for m odd the two cosets A = {x odd, y even} (type d, w0 = (1,0)) and B = {x even, y odd} (type c, w0 = (0,1)) are exchanged by tau(x,y) = (y,x); W(tau Y) = W(Y) (range swap) and D(tau Y) = D(Y) (u = x-y maps to -u, v = x+y invariant), hence W(A) = W(B), D(A) = D(B), failure(A) <==> failure(B); witness chords correspond h <--> v with window point counts preserved; axis points (0,+/-m) in B correspond to (+/-m, 0) in A; also p_d(tau z) = tau(p_c(z)) so the statement is coordinate-system independent. Universalizes the census "type c/d pair" observation (65 pairs); if a type c failure has a horizontal witness chord then its window contains (0,m) (eps=1) by lemma C
- sharpness (necessity of hypotheses; counterexamples are universal evidence that dropping an assumption falsifies the conclusion): (a) X6 = {(+/-4,-3), (+/-3,-4), (0,-5), (0,5)} subset C_5 is a failure (W = D = 8) with the only witness chord at t2 = -3 whose window does NOT contain (0,5); X6 is not rho-invariant; the y-mirror X6flip has its only chord at t2 = +3 with the window containing (0,5) — the 180-degree step is essential. (b) natural lattice examples m = 325, 493: X = A (type d coset) union {(0,+/-m)} remains a failure (W = D = 160 / 464) with vertical-only witness chords (x = +/-315 / +/-435, 5-point windows) and no window contains (0,m) — hypothesis (ii) alone does not suffice. (c) m = 85, 255: adding the axis point DESTROYS the failure (W = 77 < D = 80 / W = 231 < D = 240) — the axis point is not harmless
- residual open problems after this item: (1) square-M conjecture (non-square M classes never fail; for q0=1 this is the entire remaining content of eps=1 by corollary 2); (2) q0=2 orientation residual: can a type c failure have vertical-only witness chords (window would need >= 6 points)? observed 0/65 census pairs + 0/14 published-record re-verification + 0/4 independent enumeration m <= 500; if impossible then eps=1 becomes a theorem for all q0 in {1,2} square M. The 0900z claim "eps=1 <==> square-M conjecture" is confirmed for q0=1 and remains one-directional (==>) for q0=2 pending this residual
- verification (finite machine support, all zero mismatch): P1 independent JS enumeration q0=1 m <= 500 (268 classes, exact sliding-window W/D): 90 failures exactly match the 0900z census (M <= 250,000 q0=1 subset), all 90 topWindow/identityAllHpos/rhoCorrespondence true, brute C(n,5) recomputation 116/0; P2 q0=2 odd m <= 500 (286 classes = 143 pairs): transposeMismatch = 0, the 4 failing pairs (m = 85, 255, 325, 493) match the census (W_p = 2 W_z), B topWindow / A rightWindow / tau correspondence all OK, zero vertical-only witnesses; P3/P3b hand constructions brute-verified; P4 published chunk records (358 records, 6 chunks): q1 top 330/0, type c top 14/0, type d right 14/0, transpose pair 14/14; P6 large fam20/split direct verification m = 845, 169, 1681, 2969^2 = 8,814,961, 5*2969^2 = 44,074,805 all matching published values with topWindow and brute OK; Python independent implementation xcheck.py (definition-first brute force) X1 m <= 100 / X2 q0=2 odd m <= 99 transpose 24 pairs / X3-X5 vs JS: ALL_OK; determinism byte-identical across two runs; two own-bugs found and fixed during development (discarded sorted copy in feasible(); double-transpose in P4 pairing), final run is post-fix only
relations:
- type: depends_on
  target: K2572
  note: W・D・failure の定義は同項に依存
- type: depends_on
  target: K2615
  note: witness-window 定理（弦の存在）が証明のエンジン。水平化・正号化・軸点恒等式を追加
- type: supports
  target: K2616
  note: ε=1 予想の q0=1 平方M 側を全称証明（系1）。q0=1 では ε=1 ⟺ square-M 予想（系2）。
    q0=2 は転置対定理で W・D・failure 対応を全称化し、向き残差（type c 垂直のみ witness）のみが残る
- type: related
  target: K2617
  note: fam20 の witness 窓 {(0,m),(±A,T),(±B,S)} は定理A の具象インスタンス。
    family 個別の ε=1 プログラムは一律引数で不要になった（完全 failure 条件は open のまま）
- type: related
  target: K2618
  note: 不活性 rest 側も系1 に一律包含
- type: related
  target: K2619
  note: スプリット 209/209 観測は系1 の当然の帰結。F_h 特徴付けは独立に open
artifacts:
- path: research/experiments/eps1-axis-lemma-1245z-20261218/README.md
  role: report
  note: 発見経緯・定理・鋭敏性・検証表（P1-P6・Python・決定性・own-bug 開示）・制限
- path: research/experiments/eps1-axis-lemma-1245z-20261218/proof.md
  role: proof
  note: 定理A・系1/2・補題C・定理B・鋭敏性 (a)(b)(c) の手証明全文と残る open・エピステミック状態
- path: research/experiments/eps1-axis-lemma-1245z-20261218/scripts/eps1_axis_lemma_check.js
  role: verifier
  note: P1/P2/P3/P3b/P4/P6 検証本体（CHUNKS 環境変数で chunk 指定・OUT で出力先）
- path: research/experiments/eps1-axis-lemma-1245z-20261218/scripts/eps1_axis_lemma_xcheck.py
  role: verifier
  note: Python 独立実装（定義からの総当たり・X1-X5）
- path: research/experiments/eps1-axis-lemma-1245z-20261218/outputs/main-check.json
  role: data
  note: 最新実行出力（P1-P6 全検証結果）
- path: research/experiments/eps1-axis-lemma-1245z-20261218/outputs/main-check-run1.json
  role: data
  note: 決定性比較用の第 1 回実行出力（byte-identical）
- path: research/experiments/eps1-axis-lemma-1245z-20261218/outputs/xcheck-python.json
  role: data
  note: Python 独立検証出力（ALL_OK）
scope: 定理A・系1・系2・補題C・定理B は全称・初等・手証明（proof.md）。機械検証（P1-P6・Python・出版レコード照合・決定性）は有限支持で全称性の根拠ではない。鋭敏性 (a)(b)(c) は有限構成だが「仮定を外せば結論は偽」の全称的主張の反例による証拠。残る open は square-M 予想（q0=1 の ε=1 の残り全内容）と q0=2 向き残差。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: axis_point_witness_theorem_universal_elementary_hand_proof_rho_invariant_top_axis_point_in_X_failure_implies_horizontal_witness_chord_t2_positive_window_contains_top_axis_point_identity_m_minus_t2_le_b_eps1_q0_1_square_M_universally_solved_no_factorization_casework_fam20_inert_split_size12_all_covered_1110z_resume_item3_closed_corollary2_equivalence_q0_1_eps1_iff_square_M_conjecture_lemma_C_axis_point_identity_strict_interior_exactly_one_geometric_axis_point_transpose_pairing_theorem_q0_2_type_c_d_W_D_failure_identical_65_pairs_universalized_sharpness_X6_not_rho_invariant_t2_sign_essential_m325_m493_axis_point_added_coset_failure_vertical_only_witness_m85_m255_axis_point_destroys_failure_P1_90_failures_census_match_P2_transposeMismatch_zero_P4_358_records_330_14_14_14_P6_large_fam20_split_python_xcheck_ALL_OK_determinism_byte_identical_two_own_bugs_fixed
---

# 軸点 witness 定理・q0=2 転置対定理・鋭敏性

## 何が証明されたか

**定理A（軸点 witness 定理・全称・初等）.**
X ⊂ C_m、|X| ≥ 5、ρX = X（90° 回転不変）、(0,m) ∈ X、failure(X)
⟹ 水平 witness 弦 (±b, t2)（t2 > 0, 2b = W(X), b² + t2² = m²）が存在し、
その窓が (0,m) を含む。

証明は 3 要素の合成: K2615 witness-window 定理（弦の存在）→ ρ による水平化・
ρ² による正号化・t2 = 0 排除（窓∩円 = 4 軸点）→ 軸点恒等式
m − t2 ≤ b（b² = (m−t2)(m+t2) ≥ (m−t2)²・一行）。

**系1.** M = m² の q0=1 full circle クラスは仮定をすべて満たすので
failure ⟹ ε=1。**因数分解構造に依存しない**ので fam20・不活性 rest・
スプリット rest・サイズ12族・任意の将来の q0=1 平方M failure に一律適用され、
family 個別の ε=1 証明プログラム（1110z resume 項目③）は閉じた。

**系2.** q0=1 では ε=1 ⟺ failure ⟹ M 平方。ε=1 の残り全内容は
square-M 予想（非平方 M は failure しない）に帰着。

**補題C.** t2 > 0 の鏡映対弦の窓は幾何軸点 (0,m) のみを厳密に内部に含む。
ε=1 の「上軸点」指定は幾何的に強制される。

**定理B（q0=2 転置対定理）.** m 奇数の 2 コセット A（type d）/ B（type c）は
τ(x,y) = (y,x) で対応し W(A) = W(B)、D(A) = D(B)、
failure(A) ⟺ failure(B)。witness 弦は h ↔ v・窓点数保存・
軸点 (0,±m) ∈ B ↔ (±m,0) ∈ A。センサス「type c/d 対」65 対観測の全称化。
type c failure が水平 witness 弦を持てば補題C により ε=1。

**鋭敏性.** (a) X6 ⊂ C_5（ρ 不変でない）は failure だが (0,5) はどの窓にも
入らない（唯一の弦は t2 = −3）。y-鏡映は t2 = +3 で入る。180° ステップが本質。
(b) m = 325, 493 では A ∪ {(0,±m)} が failure のまま垂直のみ witness で
(0,m) はどの窓にも入らない（仮定 (ii) があっても (i) が必要）。
(c) m = 85, 255 では軸点追加が failure を破壊（W < D）。軸点は無害ではない。

## 残る open

1. **square-M 予想**: 非平方 M のクラスは failure しない（q0=1 の ε=1 の残り全内容）。
2. **q0=2 向き残差**: type c の failure が垂直のみ witness を持ち得るか
   （窓は 6 点以上を要求）。観測 0/65 + 0/14 + 0/4。持てないなら ε=1 は
   q0 ∈ {1,2} 平方M で完全に定理化される。

## 検証

P1（q0=1 m ≤ 500 独立列挙・90 failure センサス完全一致・全 90 件
topWindow/identityAllHpos/rhoCorrespondence）・P2（q0=2 m ≤ 500・
transposeMismatch = 0・4 対センサス一致）・P3/P3b（手構成 brute）・
P4（出版 358 レコード・330/14/14/14 全一致）・P6（m = 845/169/1681/
2969²/5·2969² 出版値完全一致）・Python 独立実装 ALL_OK・決定性
byte-identical・own-bug 2 件は開発中に発見・修正済み（最終実行は修正後のみ）。

詳細は research/experiments/eps1-axis-lemma-1245z-20261218/（README.md・
proof.md・scripts・outputs・MANIFEST-sha256.txt）。

## エピステミック状態

定理・系・補題は全称・初等・手証明。機械検証は有限支持。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
