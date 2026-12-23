---
id: K3079
title: "線側クラス崩壊定理・線側 census 公式・分類予想 CL: σ不変線側 m-被覆 x ∈ {0,1}^{2(q+1)} (線軌道ごと) は線 M-対ごとの変数変換 y_j = x_j + x_{Mj} ∈ {0,1,2}、z_j = x_j − x_{Mj} ∈ {−1,0,1} (カップリング (y,z) ∈ {(0,0),(1,1),(1,−1),(2,0)}、拡散軌道は M-固定で y_s = 2x_s ∈ {0,2}・z_s = 0) により、クラス i ∈ Z_{q+1} ごとの (Sy_i) Σ_j y_j·profile_j(i) + y_{s0}[i 偶] + y_{s1}[i 奇] = 2m と (Sz_i) Σ_j z_j·Δ_j(i) = 0 の連立と同値になる (Thm A'、D1 nmat[MP][j] = nmat[P][Mj] (B2 の列 swap から) と CC2 (双璧 Δ ≡ 0) により全奇素数 q で証明、K3067 Thm A の線側双対で同じ Δ が転置で現れる)。よって census[m] = Σ_{valid y} signcount(y)、signcount(y) = 2^{mixed 双璧対数}·#{z ∈ {±1}^{mixed 非対称対}: (Sz) 成立} (Cor 1.1、proved: 非混合対は z = 0 強制、mixed 双璧対は CC2 で自由 (各 2 倍)、mixed 非対称対は整数線形系 (Sz) で制限、各 (y,z) がちょうど 1 つの被覆を定める)。K3071 文字公式で y-体系は (Sum) Σ y(t') + (y_{s0}+y_{s1})/2 = 2m と (Eval_P) S(t_P) = ρ_P ∈ {0,±1} (quadric ペアごと、S = Fy、F[t,t'] = χ_q(t−t')) に簡約され、rank F = q−1 (核 = 定数ベクトル)・rank C = h (C[P,t'] = χ_q(t_P−t')) (Prop 2.1/2.2、q ≤ 31 で厳密検証)、{y ∈ {0,1,2}^q : Cy = 0} = 定数 3 本 (Prop 2.3、q ≤ 23 で完全 MITM)、t_P は h 個の相異なる値 (R4)。予想 CL (CL1: 有効 y は m = 0,1,q,q+1 の自明 4 本と m = h の q−1 本の計 q+3 本のみ、CL2: m = h 解はちょうど 1 つの mixed 双璧対と y = 2 の拡散軌道 1 つを持ち (mixed 双璧, 拡散) 組み合わせは対ごとに相異なる、CL3: mixed (y = 1) は非対称 M-対には決して現れない; q ≤ 23 で機械検証) が成り立てば線側 census は {1,1,2(q−1),1,1} (m = 0,1,h,q,q+1) が無条件で閉じる (Cor 3.1: 符号予想不要 — mixed は双璧対のみで z は自由)。q = 23 線側 census セル {1,1,44,1,1} = 2(q−1) を崩壊系で新規計算 (直接 2^24 列挙は不能、q ≤ 19 では崩壊 = 直接 = 閉形式の三重一致)"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- line-side class collapse (Theorem A-prime, the dual of K3067 Thm A): a sigma-invariant line-side m-cover x in {0,1}^{2(q+1)} (one entry per line orbit, every point orbit on exactly m chosen line orbits) is equivalent, via the per-M-pair change of variables y_j = x_j + x_{Mj} in {0,1,2} and z_j = x_j - x_{Mj} in {-1,0,1} (coupling (y,z) in {(0,0),(1,1),(1,-1),(2,0)}; the two spread orbits are M-fixed with y_s = 2x_s in {0,2}, z_s = 0), to the class-indexed system (Sy_i) sum_j y_j profile_j(i) + y_{s0}[i even] + y_{s1}[i odd] = 2m and (Sz_i) sum_j z_j Delta_j(i) = 0 for every class i in Z_{q+1}, where profile_j(i) = nmat[a_i][j] + nmat[a_{i+q+1}][j] is the class-summed column and Delta_j(i) = nmat[a_i][j] - nmat[a_i][Mj] is the same Delta as the point-side collapse, transposed; proved for every odd prime q from D1 (nmat[MP][j] = nmat[P][Mj], from the B2 column swap) and CC2 (twin Delta identically 0)
- census formula (Corollary 1.1, proved): census[m] = sum over valid y of signcount(y) with signcount(y) = 2^{#mixed twin pairs} * #{z in {+-1}^{mixed asym pairs} : (Sz) holds}; non-mixed pairs force z = 0 by the coupling, mixed twin pairs are free by CC2, mixed asymmetric pairs are constrained by the integer linear system (Sz); each admissible (y,z) gives exactly one cover, so the formula is exact
- character reduction of the y-system (section 2, via K3071): grouping the classes into quadric pairs, the profile character formula (K3071 Thm 2.3) turns (Sy) into the total condition (Sum) sum_{t' in GF(q)} y(t') + (y_{s0}+y_{s1})/2 = 2m plus one evaluation per quadric pair (Eval_P) S(t_P) = rho_P in {0,+-1}, where S = F y is the character transform F[t,t'] = chi_q(t - t') and the non-spread M-pairs are bijected with GF(q) via t (K3071 Thm 4.1); spread (0,0)/(2,2) gives rho = 0 identically, spread (2,0)/(0,2) gives a definite +-1 pattern fixed by the model
- linear-algebra skeleton (Prop 2.1/2.2/2.3, verified): rank F = q - 1 with kernel exactly the constant vectors, and rank C = h for the h x q evaluation matrix C[P,t'] = chi_q(t_P - t') (exact Fraction Gaussian elimination, q <= 31); the box-kernel intersection {y in {0,1,2}^q : Cy = 0} is exactly the three constant vectors (exact meet-in-the-middle over 3^q with signature hashing, q <= 23); the t_P set has h distinct values and all rows of C and F sum to 0 (R4)
- classification conjecture CL (verified q in {3,5,7,11,13,17,19,23}): the valid y are exactly q + 3: the four trivial constant ones (y = 0 with spread (0,0)/(2,2) at m = 0/1, y = 2 likewise at m = q/q+1) and q - 1 solutions at m = h, each with exactly one mixed twin pair (y = 1 at a t-value outside {t_P}), y = 2 on exactly one spread orbit, y in {0,2} on every other non-spread pair, with pairwise distinct (mixed twin, spread) combos (CL2); mixed values never occur on asymmetric M-pairs (CL3); no valid y at any other m (CL1)
- Corollary 3.1 (CL implies the line-side closed form, unconditional on signs): if CL holds for an odd prime q then the line-side census is 1, 1, 2(q-1), 1, 1 at m = 0, 1, h, q, q+1 and 0 elsewhere; no sign conjecture (a C-prime analog) is needed on the line side because mixed values sit on twin pairs only (CL3), where z = +-1 is free by CC2, so each m = h solution contributes signcount 2
- q=23 line census cell (computed, new): the collapse census at q = 23 is {1,1,44,1,1} = 2(q-1) as conjectured by K1822, with 26 = q+3 valid y (22 at m = h, each with exactly one mixed twin pair, 44 sign patterns), z-rank 12 = h, CL1/CL2/CL3 all true; the direct 2^24-subset enumeration is out of reach of the 1537z enumerator; at q <= 19 the collapse census, the direct line-side census and the closed form triple-match
relations:
- type: depends_on
  target: K3052
  note: "線軌道の M-対構造 (2 拡散 + (q+1)/2 非対称 + (q−1)/2 双璧)、点軌道のクラス構造 {i, i+q+1} (B1: M は点軌道を固定しない)、拡散列のクラスパリティ分離 (クラス和列 2[i = par(s)])"
- type: depends_on
  target: K3067
  note: "双対関係にある点側クラス崩壊 Thm A の枠組み、CC2 (双璧 M-対の Δ ≡ 0)、D1 (nmat[MP][j] = nmat[P][Mj]、B2 の列 swap と swap がクラスの 2 軌道を交換することから)"
- type: depends_on
  target: K3071
  note: "§2 の文字公式簡約に必要な profile 文字公式 (Thm 2.3)、非拡散 M-対 ↔ GF(q) 全単射 (Thm 4.1)、t_P の閉公式と distinctness、ε_P の定義"
- type: extends
  target: K1822
  note: "線側 census の q = 23 セルを新規計算して閉形式 {1,1,2(q−1),1,1} と一致 (K3071 が未計算として残した隙間を埋める)。Cor 3.1 により CL が成り立つ限り線側半分の K1822 が符号予想なしで閉じる"
artifacts:
- path: research/experiments/oddq-linecensus-1717z-20261223/notes/line-collapse.md
  role: proof
  note: "Thm A' と Cor 1.1 の完全証明 (§1)、文字公式簡約 (§2)、予想 CL と Cor 3.1 (§3)、検証設計 (§4)、status と次の攻撃対象 (§5)"
- path: research/experiments/oddq-linecensus-1717z-20261223/scripts/line_collapse.py
  role: verification-script
  note: "崩壊の厳密実装: 8bit packed クラス行による y-MITM、suffix 枝刈り DFS による有効 y 復元、符号計数 (双璧自由因子 + mixed 非対称の整数列挙/MITM)、CL1/CL2/CL3 機械検査、q ≤ 19 で直接線側 census と照合、q = 3,5,7,11,13,17,19,23 で実行"
- path: research/experiments/oddq-linecensus-1717z-20261223/outputs/line_collapse.json
  role: output
  note: "q = 3..23 の崩壊 census・per-m 有効 y 計数・mixed 分布・CL 判定・z-rank・直接照合結果 (全素数で閉形式と一致、CL 全真)"
- path: research/experiments/oddq-linecensus-1717z-20261223/scripts/char_rank.py
  role: verification-script
  note: "R1 rank C = h・R2 rank F = q−1 (核 = 定数)・R3 box ∩ ker C = 定数 3 本 (完全 MITM)・R4 t_P distinct・行和 0 を q ≤ 31 (R3 は q ≤ 23) で検証"
- path: research/experiments/oddq-linecensus-1717z-20261223/outputs/char_rank.json
  role: output
  note: "R1-R4 全チェック結果 (ALL_PASS)"
---

# 線側クラス崩壊定理・線側 census 公式・分類予想 CL

## 命題 (Thm A' + Cor 1.1: proved、全奇素数 q / CL: conjecture、q ≤ 23 検証)

K3067 Thm A (点側クラス崩壊) の線側双対を確定し、線側 census
の正確な計算式を得た。骨子:

1. **双対崩壊 (Thm A')**: 線側 m-被覆 x を線 M-対ごとに
   (y_j, z_j) = (x_j + x_{Mj}, x_j − x_{Mj}) に変換すると
   (カップリングは全単射)、被覆条件 (Cov_P) のクラス内
   和・差が (Sy_i)・(Sz_i) に落ちる。和側で z が D1
   (nmat[a_{i+q+1}][j] = nmat[a_i][Mj]) で相消し、差側で
   y が同じ恒等式で相消す。拡散軌道はクラスパリティに
   寄与 y_s [i = par(s)]。点側と同じ Δ が転置で現れる
   (正確な双対)。
2. **census 公式 (Cor 1.1)**: census[m] = Σ_{valid y}
   signcount(y)。非混合対は z = 0、mixed 双璧対は CC2 で
   z = ±1 自由 (2 倍)、mixed 非対称対は (Sz) の整数解の
   個数。各 (y, z) がちょうど 1 つの被覆を定めるので厳密。
3. **文字公式簡約 (§2)**: K3071 Thm 2.3 により (Sy) は
   (Sum) と (Eval_P) S(t_P) = ρ_P ∈ {0,±1} に簡約。
   ρ = 0 ⟺ 拡散 (0,0)/(2,2)、ρ = ±1 ⟺ 拡散 (2,0)/(0,2)
   (符号は ε_P とクラスパリティで確定)。
4. **線形代数骨格 (Prop 2.1-2.3)**: rank F = q−1 (核 =
   定数)・rank C = h (q ≤ 31 で厳密検証)、
   box ∩ ker C = 定数 3 本 (q ≤ 23 で完全 MITM)。
   ρ = 0 の骨格は「自明解しかない」が検証済み。
5. **予想 CL と Cor 3.1**: 有効 y は自明 4 本 + m = h の
   q−1 本 (各 1 つの mixed 双璧対) のみ、という分類。
   CL が成り立てば線側 census は {1,1,2(q−1),1,1} が
   無条件で閉じる。符号予想は不要: mixed は双璧対のみ
   (CL3) で、そこでは z が CC2 で自由。
6. **q = 23 線側セル (computed)**: 崩壊系で {1,1,44,1,1}
   = 2(q−1)。有効 y = 26 = q+3 (m = h に 22 本、各 1 つの
   mixed 双璧対、44 符号パターン)、z-rank 12、CL 全真。
   q ≤ 19 では直接列挙 census と三重一致。

## 根拠

- 手証明: notes/line-collapse.md (依存は D1/CC2/B2/K3052/
  K3067/K3071 の証明済み命題のみ、新規補題はすべて本文内
  で証明)。
- 機械検証: line_collapse.py を q = 3,5,7,11,13,17,19,23 で
  実行 (q ≤ 19 は直接線側 census との三重一致、q = 23 は
  崩壊系のみだが CL 判定・z-rank・符号計数の完全実施)。
  char_rank.py R1-R4 を q ≤ 31 で ALL PASS。
- キット保全: 2026-12-23 の初回 push で破損したキット
  12 ファイルを前セッションの tool-results キャッシュ
  (base64 payload) から byte-exact 復元し、MANIFEST-sha256
  全行一致を確認 (コミット 86260fa6・562b9f60、main 上で
  再検証済み)。

## 限界・今後 (open)

- **予想 CL は open** (q ≤ 23 で verified)。残る全称命題:
  (i) box ∩ ker C = 定数 (Prop 2.3 の全称化。文字平行移動の
  符号付き部分和が h 個のペア点で消えることの不確定性型
  命題)、(ii) ρ = ±1 のとき双璧対ごと (twin, spread) 組み
  わせにつきちょうど 1 つの box 解 (Prop 2.2 のアフィン空間
  (次元 (q−1)/2) と box の交わりの 1 点性)、(iii) rank 等式
  (Prop 2.1/2.2) の全称化 (ペア行の Chebotarev 型独立性)。
- CL3 (mixed が非対称対に現れない) が Cor 3.1 の符号自由性
  の鍵。CL2 の「組み合わせ相異なる」は m = h の解の数が
  ちょうど q−1 であることの構造的理由。
- 点側半分の K1822 は引き続き C' (z-kill) 残り (K3071)。
  (Sz) の枝刈り構造は点側・線側で共通なので、C' 攻撃は
  両側に効く。
