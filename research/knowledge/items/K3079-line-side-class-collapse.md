---
id: K3079
title: "線側クラス崩壊定理・線側 census 公式・分類定理 CL・線側 K1822 完全解決: σ不変線側 m-被覆 x ∈ {0,1}^{2(q+1)} (線軌道ごと) は線 M-対ごとの変数変換 y_j = x_j + x_{Mj} ∈ {0,1,2}、z_j = x_j − x_{Mj} ∈ {−1,0,1} (カップリング (y,z) ∈ {(0,0),(1,1),(1,−1),(2,0)}、拡散軌道は M-固定で y_s = 2x_s ∈ {0,2}・z_s = 0) により、クラス i ∈ Z_{q+1} ごとの (Sy_i) と (Sz_i) の連立と同値になる (Thm A'、D1 と CC2 により全奇素数 q で証明、K3067 Thm A の線側双対)。census[m] = Σ_{valid y} signcount(y) (Cor 1.1、proved)。y-体系は (Sum) と (Eval_P) S~(t_P) = ρ_P に簡約 (正しい変換は S~(t) = Σ y(t')χ_q(t'−t')、旧表記 S(t) = Σ y(t')χ_q(t−t') は χ(−1) 因子のずれ)。rank F = q−1・rank C = h は Jacobi 和エンジンから全奇素数 q で証明 (F² = χ(−1)(qI−J)、F の真部分行集合はすべて独立: u_a = χ(·−a) の Gram は任意の真部分集合上 qI−J で正定値)。ε_i = χ(2)(−1)^{i+h}・ρ は拡散パターンごとに定数 (Lemma R、proved)。各双璧 t 値 τ と拡散ごとに y(t') = 1 + σχ_q(t'−τ) が m = h の有効 y (Theorem E、proved)。分類定理 CL (proved): 有効 y は自明 4 本と Theorem E 族の q−1 本のみ、m = h 以外に解なし、mixed は双璧対のみ。証明は還元 (CL ⟺ (P23) ∧ (U')) と多項式法による (P23)+(U') の全称証明: W(X) = Σ z(t')(t'−X)^{(q−1)/2} が h = (q+1)/2 個の相異なるペア点 t_P (K3071) で定数値を取ることから W ≡ c、べき率和 S_j の消滅、box 分解 z = 1_{A+} − 1_{A−}、Newton、GF(q)* 上の反対角文字ペアリング、R² = Y^{q−1} の平方剛性から z = ±u_{t_0}、コセット条件が符号と双璧性を確定。よって線側 census は全奇素数 q で無条件に {1,1,2(q−1),1,1} (m = 0,1,h,q,q+1)、**線側半分の K1822 が閉じた** (符号予想不要)。素朴カーネル予想 (K) ({−2..2}^q ∩ ker C = 定数) は q = 5,7,11,13 で反例 (証明が box {−1,0,1} の分解を必要とすることの説明)。q = 23 線側 census セル {1,1,44,1,1} を崩壊系で新規計算 (直接 2^24 列挙は不能、q ≤ 19 では崩壊 = 直接 = 閉形式の三重一致)"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- line-side class collapse (Theorem A-prime, the dual of K3067 Thm A): a sigma-invariant line-side m-cover x in {0,1}^{2(q+1)} (one entry per line orbit, every point orbit on exactly m chosen line orbits) is equivalent, via the per-M-pair change of variables y_j = x_j + x_{Mj} in {0,1,2} and z_j = x_j - x_{Mj} in {-1,0,1} (coupling (y,z) in {(0,0),(1,1),(1,-1),(2,0)}; the two spread orbits are M-fixed with y_s = 2x_s in {0,2}, z_s = 0), to the class-indexed system (Sy_i) sum_j y_j profile_j(i) + y_{s0}[i even] + y_{s1}[i odd] = 2m and (Sz_i) sum_j z_j Delta_j(i) = 0 for every class i in Z_{q+1}; proved for every odd prime q from D1 and CC2
- census formula (Corollary 1.1, proved): census[m] = sum over valid y of signcount(y) with signcount(y) = 2^{#mixed twin pairs} * #{z in {+-1}^{mixed asym pairs} : (Sz) holds}; each admissible (y,z) gives exactly one cover
- character reduction of the y-system (via K3071; convention S~(t) = sum y(t') chi_q(t'-t), the LC section-2 convention differs by the factor chi(-1)): (Sum) plus one evaluation per quadric pair (Eval_P) S~(t_P) = rho_P in {0,+-1}, where C[P,t'] = chi_q(t_P - t') and S~(t_P) = chi(-1)(C y)_P
- rank skeleton (PROVED for every odd prime q via the Jacobi-sum engine): Lemma J sum_x chi(x-a) chi(x-b) = (q-1)[a=b] - (1-[a=b]); hence F^2 = chi(-1)(q I - J), rank F = q-1 with kernel exactly the constants; the shifted characters u_a(t') = chi(t'-a) have Gram q I - J on any subset S with |S| < q (positive definite), so ANY proper row subset of F is independent (a Chebotarev-type statement); in particular rank C = h for C[P,t'] = chi(t_P - t') with the h distinct pair values t_P (K3071)
- Lemma R (closed forms, PROVED): eps_i = chi(2)(-1)^{i+h} for the pair-rep class i, and rho_P is CONSTANT over the h quadric pairs, depending only on the spread pattern: (0,0)/(2,2) give rho = 0, (2,0) gives rho = -chi(2)(-1)^{(q+1)/2}, (0,2) gives +chi(2)(-1)^{(q+1)/2}
- Theorem E (explicit m = h family, PROVED): for every twin t-value tau and sigma = -rho per spread, y(t') = 1 + sigma chi_q(t'-tau) with spread (2,0) resp. (0,2) is a valid y at m = h with exactly one mixed twin pair, y in {0,2} elsewhere, signcount 2; hence census[h] >= 2(q-1) unconditionally
- explicit kernel and coset structure (PROVED): (C u_a)_P = -chi(-1) + q chi(-1) [a = t_P]; ker C = Q 1 + span{u_tau - u_tau' : twins}; z_tau = -rho u_tau is the particular solution of the m = h coset
- reduction theorem (PROVED): CL <=> (P23) {z in {-1,0,1}^q : C z = 0} = {-1,0,1} 1 AND (U') {z in {-1,0,1}^q : C z = chi(-1) rho 1} = {-rho u_tau : tau twin}; y = 1 + z bijects the boxes and the row sums of C vanish; (U') carries no sum condition, covering both the uniqueness of the m = h solutions and the absence of valid y at any other m
- polynomial/character proof of (P23) and (U') (PROVED for every odd prime q, the main result): with n = (q-1)/2 and W(X) = sum_{t'} z(t')(t'-X)^n in GF(q)[X] (chi(x) = x^n in GF(q)), C z = c 1 implies W(t_P) = (-1)^n c at the h = n+1 DISTINCT pair values t_P, so W is the constant c' (h exceeds deg W = n by exactly one); coefficient extraction (Lucas: binom(n,k) nonzero mod q) gives the power-sum conditions S_j = 0 (j <= n-1), S_n = c'; the box decomposition z = 1_{A+} - 1_{A-} plus Newton's identities forces |A+| = |A-| = n with z vanishing at exactly one point t_0; shifting to GF(q)* and the antidiagonal character pairing (sum_{y != 0} y^m = 0 unless (q-1) | m) leaves z~ = R with R(0) = 0, deg R <= n; R = +-1 on GF(q)* gives R^2 - 1 = lambda(Y^{q-1} - 1), lambda = 1, R = +- Y^n, i.e. z = +- u_{t_0}; the integer coset condition pins the sign and forces t_0 to be a twin
- classification theorem CL (PROVED): the valid y are exactly q + 3: the four trivial constant ones (m = 0, 1, q, q+1) and the Theorem E family at m = h (one per (twin, spread) combination, pairwise distinct); mixed values occur on twin pairs only; no valid y at any other m
- line-side K1822 closed (PROVED): for every odd prime q the line-side census is 1, 1, 2(q-1), 1, 1 at m = 0, 1, h, q, q+1 and 0 elsewhere; no sign conjecture needed (mixed values sit on twin pairs only, where z = +-1 is free by CC2); the point-side half of K1822 still needs Conjecture C' (z-kill, K3071)
- naive kernel conjecture (K) is FALSE: {z in {-2..2}^q : C z = 0} is NOT just the constants; counterexamples with the model t_P at q = 5 (7 solutions, e.g. (0,-2,1,-1,2)), q = 7 (11), q = 11 (25), q = 13 (35); the proof of (P23)/(U') explains the criticality: it needs the box {-1,0,1} so that z decomposes as 1_{A+} - 1_{A-}
- verification: cl_explicit.py A/B/C/D/E ALL PASS at q in {3,5,7,11,13,17,19} (C checks the explicit family against the class-level (Sy_i) with no character reduction); cl_verify.py (exact echelon MITM) confirms (P23)+(U') at q in {23,29,31,37,41} (P23: 3 = constants only; U': (q-1)/2 = the explicit family only, all sums 0); cl_close.py validates the proof engines model-free (Lucas, character sums, complete box enumeration at q <= 13, GF(q)-signature MITM at q in {17,19,23}): the mod-q power-sum conditions alone classify the box as {constants} resp. {+-u_tau}
- q=23 line census cell (computed, new): the collapse census at q = 23 is {1,1,44,1,1} = 2(q-1), with 26 = q+3 valid y, z-rank 12 = h; at q <= 19 the collapse census, the direct line-side census and the closed form triple-match
relations:
- type: depends_on
  target: K3052
  note: "線軌道の M-対構造 (2 拡散 + (q+1)/2 非対称 + (q−1)/2 双璧)、点軌道のクラス構造 {i, i+q+1}、拡散列のクラスパリティ分離"
- type: depends_on
  target: K3067
  note: "双対関係にある点側クラス崩壊 Thm A の枠組み、CC2 (双璧 M-対の Δ ≡ 0)、D1 (nmat[MP][j] = nmat[P][Mj])"
- type: depends_on
  target: K3071
  note: "profile 文字公式 (Thm 2.3)、非拡散 M-対 ↔ GF(q) 全単射 (Thm 4.1)、t_P の閉公式と distinctness ((P23)+(U') 証明の Step 1 が h = (q+1)/2 > deg W を使うために必須)、ε_P の定義"
- type: extends
  target: K1822
  note: "線側 census の閉形式 {1,1,2(q−1),1,1} を全奇素数 q で無条件に証明 (線側半分を完全解決)。q = 23 セルの新規計算も一致。点側半分は C' (z-kill) が残る"
artifacts:
- path: research/experiments/oddq-linecensus-1717z-20261223/notes/line-collapse.md
  role: proof
  note: "Thm A' と Cor 1.1 の完全証明 (§1)、文字公式簡約 (§2)、予想 CL と Cor 3.1 (§3)、検証設計 (§4)、status (§5)"
- path: research/experiments/oddq-linecensus-1717z-20261223/notes/cl-explicit.md
  role: proof
  note: "パート2 (主結果): 表記訂正 (§0)、Jacobi 和エンジンと rank skeleton 全称証明 (§1)、Lemma R (§2)、Theorem E (§3)、明示カーネル/コセット構造 (§4)、還元定理 CL ⟺ (P23)+(U') (§5)、(K) 反例 (§6)、(P23)+(U') の多項式/文字全称証明と CL・線側 K1822 完全解決 (§7)、検証 (§8)、status (§9)"
- path: research/experiments/oddq-linecensus-1717z-20261223/scripts/line_collapse.py
  role: verification-script
  note: "崩壊の厳密実装: y-MITM、枝刈り DFS、符号計数、CL1/CL2/CL3 機械検査、q ≤ 19 で直接線側 census と照合、q = 3,5,7,11,13,17,19,23 で実行"
- path: research/experiments/oddq-linecensus-1717z-20261223/scripts/char_rank.py
  role: verification-script
  note: "R1 rank C = h・R2 rank F = q−1・R3 box ∩ ker C = 定数 3 本・R4 t_P distinct・行和 0 (part 2 で R1/R2 は全称証明に格上げ)"
- path: research/experiments/oddq-linecensus-1717z-20261223/scripts/mh_structure.py
  role: verification-script
  note: "m = h 解構造の発見スクリプト (residue-half near-miss から Theorem E 明示族を発見、q = 3,5,7)"
- path: research/experiments/oddq-linecensus-1717z-20261223/scripts/cl_explicit.py
  role: verification-script
  note: "A: ε 閉形式、B: ρ 定数性、C: 明示族がクラスレベル (Sy_i) を文字簡約なしに直接満たす、D: 列挙 m = h 解 = 明示族、E: Jacobi 恒等式、K-info: (K) 反例情報。q = 3,5,7,11,13,17,19 で ALL PASS"
- path: research/experiments/oddq-linecensus-1717z-20261223/scripts/cl_verify.py
  role: verification-script
  note: "(P23)+(U') の echelon MITM 整数検証器 (RREF 分母剰余キー、pivot 条件、全解厳密再検証)。q = 23,29,31,37,41 で ALL PASS (全称証明の機械確認)"
- path: research/experiments/oddq-linecensus-1717z-20261223/scripts/cl_close.py
  role: verification-script
  note: "(P23)+(U') 証明エンジンのモデルフリー検証: Lucas 非ゼロ性、GF(q)* 指数和、必要方向 (定数・±u_τ が条件を満たす)、完全列挙 q ≤ 13 と GF(q) 署名 MITM q = 17,19,23 による分類 ((P23m) 定数のみ、(U'm) ±u_τ のみ)。ALL PASS"
- path: research/experiments/oddq-linecensus-1717z-20261223/outputs/line_collapse.json
  role: output
  note: "q = 3..23 の崩壊 census・CL 判定・z-rank・直接照合 (全素数で閉形式と一致)"
- path: research/experiments/oddq-linecensus-1717z-20261223/outputs/char_rank.json
  role: output
  note: "R1-R4 全チェック結果 (ALL_PASS)"
- path: research/experiments/oddq-linecensus-1717z-20261223/outputs/mh_structure.json
  role: output
  note: "q = 3,5,7 の m = h 解構造スキャン (Theorem E 発見の記録)"
- path: research/experiments/oddq-linecensus-1717z-20261223/outputs/cl_explicit.json
  role: output
  note: "A/B/C/D/E/K-info 全チェック結果、q = 3,5,7,11,13,17,19 (ALL PASS)"
- path: research/experiments/oddq-linecensus-1717z-20261223/outputs/cl_verify.json
  role: output
  note: "(P23)+(U') の整数検証結果 (解数・期待族との完全一致・Σz = 0)、q = 23,29,31,37,41 (ALL PASS)"
- path: research/experiments/oddq-linecensus-1717z-20261223/outputs/cl_close.json
  role: output
  note: "証明エンジンの検証結果 (Lucas・指数和・完全列挙 q ≤ 13・MITM q = 17,19,23,29)、ALL PASS"
---

# 線側クラス崩壊定理・分類定理 CL・線側 K1822 完全解決

## 命題 (Thm A' + Cor 1.1 + rank skeleton + Lemma R + Theorem E + 還元 + (P23)+(U') + CL + 線側 census 閉形式: すべて proved、全奇素数 q)

K3067 Thm A (点側クラス崩壊) の線側双対を確定し、線側 census
の正確な計算式を得て、分類を完全に証明した。骨子:

1. **双対崩壊 (Thm A')**: 線側 m-被覆 x を線 M-対ごとに
   (y_j, z_j) = (x_j + x_{Mj}, x_j − x_{Mj}) に変換すると
   (カップリングは全単射)、被覆条件のクラス内和・差が
   (Sy_i)・(Sz_i) に落ちる (D1・CC2、全奇素数 q で証明)。
2. **census 公式 (Cor 1.1)**: census[m] = Σ_{valid y}
   signcount(y) (厳密)。
3. **文字公式簡約**: (Sy) は (Sum) と (Eval_P) S~(t_P) = ρ_P
   に簡約 (S~(t) = Σ y(t')χ(t'−t)。旧表記は χ(−1) ずれ)。
4. **線形代数骨格 (全称証明)**: Jacobi 和から F² = χ(−1)(qI−J)、
   rank F = q−1 (核 = 定数)、F の任意の真部分行集合は独立
   (u_a の Gram = qI−J が |S| < q で正定値)、特に rank C = h。
5. **Lemma R**: ε_i = χ(2)(−1)^{i+h}、ρ は拡散パターンごとに
   定数 ((2,0) → −χ(2)(−1)^{(q+1)/2}、(0,2) → +、
   (0,0)/(2,2) → 0)。
6. **Theorem E**: 各双璧 t 値 τ と拡散ごとに
   y(t') = 1 + σχ(t'−τ) が m = h の有効 y
   (ちょうど 1 つの mixed 双璧対、signcount 2)。
   census[h] ≥ 2(q−1) が無条件で従う。
7. **明示カーネル/コセット構造**: ker C = Q·1 ⊕
   span{u_τ − u_τ' : 双璧}、z = −ρu_τ が特定解。
8. **還元定理**: y = 1 + z により CL ⟺ (P23) ∧ (U')。
   (U') は Σz 条件なしで m ≠ h の不存在もカバー。
9. **(P23)+(U') の全称証明 (主結果、多項式法)**:
   W(X) = Σ z(t')(t'−X)^{(q−1)/2} ∈ GF(q)[X] は h = (q+1)/2 個の
   相異なるペア点 t_P で定数値を取るため W ≡ c (h が次数を
   ちょうど 1 だけ超えることが本質)。係数抽出 (Lucas) で
   べき力和条件、box 分解 z = 1_{A+} − 1_{A−} と Newton から
   z はちょうど 1 点でのみゼロ、GF(q)* 上の反対角文字
   ペアリングで z~ = R (R(0) = 0、deg ≤ (q−1)/2)、
   R = ±1 on GF(q)* から R² − 1 = λ(Y^{q−1} − 1)、λ = 1、
   R = ±Y^{(q−1)/2}、すなわち z = ±u_{t_0}。整数コセット条件が
   符号を確定し t_0 の双璧性を強制。
10. **分類定理 CL (proved)**: 有効 y は自明 4 本
    (m = 0,1,q,q+1) と Theorem E 族 q−1 本 (m = h) のみ。
    mixed は双璧対のみ (CL3)、組み合わせ相異なる (CL2)、
    他の m に解なし (CL1)。
11. **線側 K1822 完全解決 (proved)**: 全奇素数 q で線側 census
    = {1,1,2(q−1),1,1} (m = 0,1,h,q,q+1)、他は 0。符号予想不要。
12. **(K) は偽 (反例)**: {−2..2}^q ∩ ker C ≠ 定数
    (q = 5,7,11,13 で反例)。証明は box {−1,0,1} の分解を
    必要とし、これが (P23)/(U') と (K) の臨界の説明。
13. **q = 23 線側セル (computed)**: {1,1,44,1,1} = 2(q−1)。
    q ≤ 19 では直接列挙と三重一致。

## 根拠

- 手証明: notes/line-collapse.md (Thm A'・Cor 1.1・§2 簡約)、
  notes/cl-explicit.md (§0 表記訂正、§1 rank skeleton、§2 Lemma R、
  §3 Theorem E、§4 カーネル/コセット構造、§5 還元定理、
  §7 (P23)+(U') の多項式/文字証明。依存は D1/CC2/B2/K3052/
  K3067/K3071 の証明済み命題と古典的補題 (Jacobi 和、Lucas、
  Newton、Vandermonde、GF(q)* 指数和) のみ。新規補題はすべて
  本文内で証明)。
- 機械検証: line_collapse.py を q = 3,5,7,11,13,17,19,23 で
  (q ≤ 19 は直接 census と三重一致)。cl_explicit.py A/B/C/D/E
  を q = 3,5,7,11,13,17,19 で ALL PASS (C は明示族がクラス
  レベル (Sy_i) を文字簡約なしに直接満たす最強チェック、
  D は列挙解との完全一致)。cl_verify.py で (P23)+(U') を
  q = 23,29,31,37,41 で ALL PASS (整数レベルの独立確認、
  全称証明の確認)。cl_close.py で証明エンジンをモデルフリー
  に検証 (Lucas・指数和・必要方向・完全列挙 q ≤ 13・
  GF(q) 署名 MITM q = 17,19,23,29、ALL PASS)。骨格恒等式
  (F²・Gram・Cu_a) は独立スクリプトで q ≤ 31 でも検証。
- キット保全: 2026-12-23 の初回 push で破損したキット
  12 ファイルを前セッションの tool-results キャッシュから
  byte-exact 復元、MANIFEST-sha256 全行一致を確認
  (コミット 86260fa6・562b9f60)。

## 限界・今後 (open)

- **線側は完結** (全奇素数 q で閉形式証明済み)。
- 点側半分の K1822 は引き続き C' (z-kill) 残り (K3071)。
  (Sz) の枝刈り構造は点側・線側で共通。§7 の多項式法
  (「評価点数が次数を超える」構造) が点側 z-体系に転移
  できるかが次の攻撃対象。
