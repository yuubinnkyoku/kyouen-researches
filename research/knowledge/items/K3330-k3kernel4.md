---
id: K3330
title: "K42c-DEATH（全称）: 5 kernel 形のうち (−1,2,1)@q0=4 を全称排除。KEY-EQ + z + D_y=1 + q ラベルのみから (3−d)(t²−1) = 2dt（d ≥ 3, t ≥ 5）で矛盾（k=3・剰余条件・q0 不使用・任意の 3 点円配置で死）。系: EQ-LOW のオープンコアは 5 形 → 4 形。加えて Dx = h 構造理論: INERT-FREE（q0=2h・k=3・D_x=h ⟹ M は分割素のみ・q0=4 は c|8、q0=6 は c|18 と M≡1 (mod 3)）、FORM-REDUCTION（q0=4・k=3・D_x=2 ⟹ M ∈ {p⁵, p⁶, p·q²}）、p⁵/p⁶ は same-type・(f1,f2) gap-8 ペアが全滅（cross-type 12 本の Thue 型方程式のみ残存・p ≤ 50000 で 0 件）、pq² は (B,C)-Re |s|=2 族（|2m−rN|=2・q=r²+4）の族内完全分類: q 点不等式 2N(−r²+4r+4)±4(r−2) > 0 により実現は q=13（両分岐・z=−(3N−1) ≤ −11 / −3N−6 ≤ −30）と q=29（N=4・z=−57）のみ、r ≥ 7 は q 点が P_A に退化し死、r=1 (q=5) は標準パターン不可。族内 z ≤ −11 ⟹ kernel 不可。機械: p ≤ 50000/q ≤ 200 の 608 Dx=2 類と p ≤ 20000/q ≤ 1500 の 416 類がすべて族内・z 閉形式と厳密一致・kernel hit 0・q=5 は 0 件"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- parity
aliases:
- K42c-DEATH (proved, universal): no 3-point configuration on a circle centered at (w0x/q0, 0) realizes the shape (z, D_x, D_y) = (-1, 2, 1). Proof: with the 3 points in x-order A, B, C (x-gaps (2, g), mirror-normalized), y-values (a, b, c), p = C, q = B (q = B iff b >= a+2), the constraints are g = b+c-1 (from z = -1), a = min(b,c)+1 (from D_y = 1), hence min(b,c) = c and a = c+1 with d := b-c >= 3, t := b+c = 2c+d >= 5; the cocircularity (KEY-EQ) g(a^2-b^2) + 2(c^2-b^2) + 2g(g+2) = 0 reduces to (3-d)(t^2-1) = 2dt, LHS <= 0 < RHS. Contradiction. Uses only KEY-EQ + z + D_y + q-labeling: universal over all 3-point configurations, not only k=3 classes. Machine: fast search BMAX=5000, 0 survivors (the other 4 kernel shapes have survivors, all k >= 4).
- INERT-FREE (proved, universal): a k=3 class at q0 = 2h with D_x = h has M with NO prime factor q = 3 (mod 4). The class points are Gaussian integers z_i = A_i + S_i*i with N(z_i) = M; each inert prime q | M has even valuation 2h_q (M is a sum of two squares) and q^h_q | z_i; D_x = h forces an A-gap of q0*h, so the odd inert part c = prod q^h_q divides q0*h. q0=4 (h=2): c | 8, c odd, c = 1. q0=6 (h=3): c | 18 and M = A^2+S^2 = 1 (mod 3) (A = +-1 mod 6, S = 0 mod 6), so 3 does not divide M, c = 1. Machine: all 56 existing Dx=2/3 classes at M <= 2e6 are allSplit.
- FORM-REDUCTION (proved, universal): q0 = 4, k = 3, D_x = 2 implies M in {p^5, p^6, p*q^2} (p, q = 1 mod 4 primes). By INERT-FREE, M is a product of split primes only; M = 1 or 9 (mod 16) forces every non-axis pair {o, e} to be good (e = 0 mod 4, exactly one class point per pair), so k = [prod(e_p+1) - sq]/2 = 3 gives prod(e_p+1) in {6, 7}. Machine: form scan p, q <= 1500 (203,768 classes) all k = 3 (badk = 0); all 18 existing k=3 Dx=2 classes at M <= 2e6 are p*q^2.
- P56-PARTIAL (proved part): for M = p^5 (reps pi-bar^5, p*pi-bar^3, p^2*pi-bar) and p^6 (pi-bar^6, p*pi-bar^4, p^2*pi-bar^2), all same-type gap-8 pair differences factor explicitly (e.g. 8mn^2(m^2-n^2), 2n(m^4-6m^2n^2+n^4), 4pmn^2, 2pn(m^2-n^2), 4mn^2(3m^2-n^2), 4m^2n(m^2-3n^2) for p^5; 2n^2(5m^4-10m^2n^2+n^4), 2mn(m^4-10m^2n^2+5n^4), 16m^2n^2(m^2-n^2), 4mn(m^4-6m^2n^2+n^4), 2pn^2(3m^2-n^2), 2pmn(3n^2-m^2) for p^6) and none equals +-8 in integers (exhaustive |m|,|n| <= 4, only p=2 degeneracies); all (f1,f2) pair differences are divisible by p >= 5, killing gap-8. REMAINING: 12 cross-type (linear)*(quartic) = +-8 Thue-type equations, e.g. (m+n)(m^4-4m^3n-6m^2n^2+4mn^3+n^4) = +-8. Machine: 0 dx2 classes of p^5/p^6 form for p <= 50000 (coordinate arithmetic exact below 2^53).
- PQ2-FAMILY (proved within the family): for M = p*q^2 with reps w_A = pi-bar*rho-bar^2, w_B = q*pi-bar, w_C = pi-bar*rho^2, the 24 gap-8 equations all factor; the only family producing Dx=2 classes (empirically exhaustive to p <= 50000, q <= 1500) is s = -2, r odd, q = r^2+4, |2m - rN| = 2 (N = |n|), with the standard point pattern P_A = (-Re w_A, Im w_A), P_B = (-qm, qN), P_C = (-Re w_C, -Im w_C) (forced residues m = 1 mod 4, N = 0 mod 4, w0x = 1). Within this family: the q-point (argmin A-S) is P_B resp. P_C iff 2N(-r^2+4r+4) + 4(r-2) > 0 (minus branch 2m = rN-2) resp. 2N(-r^2+4r+4) > 0 (plus branch), giving: r = 3 (q=13) both branches, z = -(r-2)(rN-1) <= -11 resp. z = -r(r-2)N - 2r <= -30; r = 5 (q=29) only the minus branch with N = 4, z = -57; r >= 7 dead (q-point degenerates to P_A, D_x = X); r = 1 (q=5) dead (standard pattern impossible: 4m > 3N resp. N < 4 fail). All family z <= -11, so no kernel shape (z in {-1,-2,-3}) arises in this family. Machine: all 608 (p <= 50000, q <= 200) and 416 (p <= 20000, q <= 1500) Dx=2 classes lie in this family with exact z-formula match (0 mismatches), 0 kernel hits; q=5 gives 0 Dx=2 classes for p <= 50000; the 9 known dump values (M = 6929, 39377, 73177, 81577, 148889, 230009, 304369, 444977, 858689) all match the closed forms. CLOSED (K3395): PQ2-AC-DEATH kills the (A,C) pair; PQ2-FORM (m-odd frame flavor uniformity: all three reps have odd Re, so gap-8 reduces to the 6 equations |Re_f +- Re_g| = 8) forces the family {|r|,|s|} = {2,t}, q = t^2+4, |2m +- tn| = 2 for ANY gap-8 and ALL point patterns; FAM-KILL proves z <= -11 and D_y = 0 for every family Dx=2 class at every t >= 3 (t = 1 never gives Dx = 2), so the kernel exclusion is universal.
- E-K3330 (finite/deterministic machine verification): k3kernel4.js search (B <= 300, K42c 0 survivors), validate (56 existing Dx=2/3 classes at M <= 2e6 pass the parametrization, positive control M=12325), census (M <= 2e6: D <= 5 only M=425 endpoint and M=12325 kernel (-4,3,0)), k3kernel4b.js fast (BMAX=5000: K42a 4 survivors k in {4,8,12,16}, K42b 2 (k=4), K42d 4 (k=4,12,16), K63 3 (k=4,8,12), K42c 0 - all survivors k >= 4), dx2dump (56 classes allSplit, 18 k=3 classes all p*q^2), k3form5.js scans (456/17,696/203,768 classes at p,q <= 60/400/1500 all k=3 with badk=0; 874,896 classes at p <= 50000, q <= 200 with 608 Dx=2; 2,075,560 classes at p <= 20000, q <= 1500 with 416 Dx=2; 70,672 classes at p <= 50000, q <= 5 with 0 Dx=2).
relations:
- type: depends_on
  target: K3328
  note: EQ-LOW-SPACE の 13 形オープンコア・EQ-CONF（D_x=2 ⟹ q0=4）・KEY-EQ・鏡映正規化を継承。本項目で kernel 形 (−1,2,1) を排除し、コアは 5 形 → 4 形
- type: depends_on
  target: K3329
  note: 8 端点形排除後の 5 kernel 形の定義を継承。本項目がその最初の 1 形を全称排除
- type: depends_on
  target: K3326
  note: 偶 q0 レジーム・census 列挙ロジック・10 違反類の構造観測を継承
- type: depends_on
  target: K3320
  note: D・z・D_x・D_y・U_full・L-CONC・Q3-C の定義と補題を継承
- type: related
  target: K3327
  note: EQ-LOW プログラム（kernel 側構造理論）の第 2 段階（K3329 が第 1 段階）
- type: related
  target: K3395
  note: 本項目が OPEN として残した pq² の非標準パターン・|s| ∈ {1,4} 族・(A,B)/(A,C) ペア型を K3395 が閉鎖し、族内 z ≤ −11 を全称化。EQ-LOW が合成証明確定
artifacts:
- path: research/experiments/k3kernel4-0358z-20261226/README.md
  role: experiment-report
  note: K42c-DEATH・INERT-FREE・FORM-REDUCTION・P56-PARTIAL・PQ2-FAMILY の全文書（q 点不等式・z 閉形式・r ≥ 7/r=1 死の導出・検証体制表）
- path: research/experiments/k3kernel4-0358z-20261226/scripts/k3kernel4.js
  role: computation
  note: 3 モード検証器（search: 幾何系探索・validate: 実在類パラメータ化検証・census: D ≤ 5 掃引）
- path: research/experiments/k3kernel4-0358z-20261226/scripts/k3kernel4b.js
  role: computation
  note: fast search（O(B²)・KEY-EQ を a² について解く）+ dx2dump（M ≤ 2e6 実在類の形式解析・Pollard rho 因数分解）
- path: research/experiments/k3kernel4-0358z-20261226/scripts/k3form5.js
  role: computation
  note: 形式直接列挙（p⁵/p⁶/pq² を rep 構造から M 掃引なしで全クラス構成・Dx/形状解析）
- path: research/experiments/k3kernel4-0358z-20261226/scripts/k3type.js
  role: computation
  note: gap-8 ペア型分類（conj フラグの参照比較バグあり・rep 特定自体は正しい・README 備考）
- path: research/experiments/k3kernel4-0358z-20261226/outputs/form-scan-summary.json
  role: data
  note: 7 スキャンの集計（クラス数・Dx=2 類の by-q・族一致・z 閉形式不一致 0・kernel hit 0）
- path: research/experiments/k3kernel4-0358z-20261226/outputs/dx2-unique-1500.json
  role: data
  note: p, q ≤ 1500 の Dx=2 類 12 件（6 M 値 × w0x 鏡像）の全明細
- path: research/experiments/k3kernel4-0358z-20261226/outputs/k3kernel4b-fast-5000.json
  role: data
  note: 5 kernel 形の幾何生存者（K42c のみ 0・他はすべて k ≥ 4）
- path: research/experiments/k3kernel4-0358z-20261226/outputs/k3kernel4b-dx2dump-2000000.json
  role: data
  note: M ≤ 2e6 の Dx=2/3 類 56 件（allSplit・k=3 は 18 類すべて pq²）
scope: K42c-DEATH・INERT-FREE・FORM-REDUCTION・P56-PARTIAL（same-type/(f1,f2) キル）・PQ2-FAMILY（族内分類）は手証明（全称・族内は明示）。cross-type 12 本は K3331 で閉鎖済み。pq² の非標準パターン・|s| ∈ {1,4} 族・(A,B)/(A,C) ペア型は K3395 で閉鎖済み。(−3,3,0)@q0=6 は K3341+K3344 で排除済み。よって EQ-LOW（偶 q0 帯で D ≥ 4）は K3395 により合成証明確定（残り kernel 形なし）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（K42c: (3−d)(t²−1) = 2dt の矛盾・INERT-FREE: c | q0·h の素性論証・FORM-REDUCTION: ∏(e+1) ∈ {6,7} の場合分け・P56: 12 公式の因数分解と |m|,|n| ≤ 4 全数・PQ2: q 点不等式 2N(−r²+4r+4)±4(r−2) の場合分けと z 閉形式）+ 数値相互検証（12 公式が m=2,n=1 の rep 差と一致・z 閉形式が既知 9 M 値と厳密一致）+ 決定的機械検証（fast BMAX=5000: K42c 生存 0・form scan 3.3M クラス超: Dx=2 類 1,024 件すべて族内・z 公式一致 1,024/1,024・kernel hit 0・badk 0）・決定的
---

# K3330: K42c の全称死と Dx = h 構造理論

## 問い

K3329 で EQ-LOW のオープンコアは 5 kernel 形に純化された。本項目は
その最初の 1 形 K42c (−1,2,1)@q0=4 を全称排除し、残る 4 形に対して
M の乗法構造（不活性素数・形式帰着・pq² 族）の理論を築く。

## K42c-DEATH〔全称〕

x 順 3 点 A, B, C（gap (2, g)・鏡映正規化）・y 値 (a, b, c)・
p = C・q = B。z = −1 ⟹ g = b+c−1。D_y = 1 ⟹ a = min(b,c)+1 で、
min = b は q = B の条件（b ≥ a+2）と矛盾 ⟹ a = c+1・d = b−c ≥ 3・
t = b+c ≥ 5。KEY-EQ に代入すると **(3−d)(t²−1) = 2dt**。
d ≥ 3 ⟹ 左辺 ≤ 0 < 右辺。矛盾。∎

k = 3・剰余条件を使わないため、死は任意の 3 点円配置に全称。

## 構造理論〔全称〕

- **INERT-FREE**: D_x = h の A-gap q0·h に不活性部分 c が割り切り、
  q0=4 では c | 8、q0=6 では c | 18 かつ 3 ∤ M（M ≡ 1 (mod 3)）で c = 1。
- **FORM-REDUCTION**: 全ペア good ⟹ k = [∏(e+1) − sq]/2 = 3 ⟹
  M ∈ {p⁵, p⁶, p·q²}。
- **P56-PARTIAL**: same-type 12 公式 = ±8 は全滅（p = 2 退化のみ）・
  (f1,f2) は p | 8 で死。cross-type 12 本の Thue 方程式は OPEN。
- **PQ2-FAMILY**: (B,C)-Re・s = −2・|2m−rN| = 2 族の族内完全分類。
  q 点不等式により実現は q=13（z = −(3N−1) ≤ −11・−3N−6 ≤ −30）と
  q=29（z = −57）のみ。r ≥ 7 は q 点が P_A に退化（D_x = X）・
  r = 1 は標準パターン不可。**族内 z ≤ −11 ⟹ kernel 不可**。

## 機器検証（決定的）

form scan 計 3.3M クラス超（p ≤ 50000・q ≤ 200、p ≤ 20000・q ≤ 1500、
p ≤ 50000・q ≤ 5、p,q ≤ 1500/400/60）: badk 0・Dx=2 類は
q ∈ {13, 29} の族のみ（1,024 件）・z 閉形式一致 1,024/1,024・
kernel hit 0・q=5 は 0 件。fast search BMAX=5000: K42c 生存 0
（K42a/b/d/K63 は生存者あり・すべて k ≥ 4）。

## エピステミック状態

K42c-DEATH・INERT-FREE・FORM-REDUCTION・P56-PARTIAL・PQ2-FAMILY
（族内）は手証明。Thue 12 本は K3331 で・pq² の他パターンは K3395 で閉鎖済み。
(−3,3,0)@q0=6 は K3341+K3344 で排除済み。
**EQ-LOW は K3395 により合成証明確定**（13 形オープンコア空）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
