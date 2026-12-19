---
id: K2643
title: "10⁷ 全クラスセンサス（(★) 直接検査 0/694,874・修正予想 10⁷ 再確認・nm=4 の発見で (★★) 否定・pos ≤ 2 で (P3) 提起）+ 定理 S6（k=1 閉形式・全称）+ 定理 S10a/S10b（k=2 rung パラメータ化と W 閉形式・全称）+ 定理 D2（k=2 の D・全称機械証明・2240z 確定）+ 定理 S10f（(★) の k=2 全称化）+ 系 S10g（(P3) の k ≤ 2 全称化・2240z 確定）+ k=2 族 (★) 走査 p ≤ 10⁷（m 非有界・0 違反）+ 52,284 個の明示的無限 failure 族 + 定理 F（k=2 failure ⟺ A/B > 2+√5・2330z・K2644）+ エラッタ（k2scan-1e7 走査は A ≤ 2236 で打ち切り・完全列挙は 332,180 ユニット/98,079 failure）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- THEOREM S6 (universal, hand proof + machine check): |B| = 6 iff m = p*u (p = A^2+B^2 prime 1 mod 4, u a 3-mod-4-smooth odd number). Exact closed forms W = u*max(2A^2, 4AB), D = u*(4AB + 2A^2 - 2B^2); gap = 2uB(2A-B) if A >= 2B else 2u(A^2-B^2); w2 iff A odd and A >= 2B; W/2 is NEVER a rung height (the (star) conjecture holds universally for k=1); k=1 classes never fail; k=1 w2 gap >= 32; k=1 gap not in {8,10,12}; nm = 2B^2u for A >= 2B with W/2 equidistant (B^2u) from both rung heights. Machine-verified: 4607 classes at m <= 20000 (independent Python reimplementation) and 2,148,281 classes at m <= 1e7 (0 mismatches)
- THEOREM S10a/S10b (universal, hand proof + machine check): |B| = 10 iff m = p^2*u. Rungs: x = 0 (height M = p^2 u), x1 = 2ABpu (height h1 = (A^2-B^2)pu), x2 = 4AB(A^2-B^2)u (height h2 = |A^4-6A^2B^2+B^4|u). W = min of 8 explicit candidates C1..C9 (proof.md witness table; domination by subset-type case analysis, machine-cross-checked: 241 classes m <= 20000, 50 independent brute at p <= 3.1e5 / m <= 2.8e12, per-subset domination 658 units x 252 subsets, 0 failures)
- THEOREM D2 (universal, machine proof, 2240z): for k=2, D = min(delta1, delta2) with delta1 = max(x1-h1, x2-h2) + max(M, x1+h1, x2+h2) and delta2 = 2*max(M, x2+h2). Proof: univariate reduction to t = A/B (all rotated coordinates = quartic polys x u*B^4), exact Sturm root isolation of all 183 atom polynomials, complete cell enumeration of (1, 1+sqrt2) and (1+sqrt2, inf) (31 + 34 rational samples + exact rational root t=2; boundary 1+sqrt2 separated by gcd root-identity), all 252 5-subset domination + witness upper bounds verified on every cell. Lemma L1 (delta > M on each region) analytic via delta-M = -2(t^2-1)(t^2-2t-1) (Rminus) / 4t(t^2-2t-1) (Rplus), coefficient identities machine-checked. Independent leg: d2xcheck.py, 658 units (p<=5000, u in {1,3}), coordinate identities + domination + witnesses + brute D == min(delta1,delta2), 0 failures. Consequence: the k=2 family 'no gap<=2 threat (p<=1e7, m unbounded)' claim is now unconditional
- THEOREM S10f (universal, machine proof, 2240z): for every k=2 class, W is not in {2M, 2h1, 2h2}, i.e. W/2 is never a rung height ((star) holds universally for k=2, no bound on p, any u). Proof: W != 2M by hand lemma (M-x1=(t^2+1)(t-1)^2, M-x2=(t^2-2t-1)^2, M-h1=2t^2+2, M-h2=2(t^2-1)^2 (Rminus) / 8t^2 (Rplus), coefficient identities machine-checked, C1 < 2M); W != 2h1, 2h2 by expanding the 8 S10b candidates into 26 element expressions and deciding the violation condition as a Boolean combination of signs of atoms D_{e,k} = e - 2h_k (50 atoms per region, 2 identically zero, 19 regular polynomials per region) via exact Sturm root isolation + complete cell enumeration (Rminus 12 samples, Rplus 10 samples; all 19 polynomials have ZERO rational roots in (1, inf) by the rational root theorem, so no violation at rational breakpoints and none on any open cell). Independent legs: starxcheck.py 32,495 integer units 0 failures; starcheck_grid.py 83,334 Farey points 0 dangerous; scan_star.py 456,137 pairs (A<=1500, prime and composite p) 0 dangerous; deterministic byte-identical. Corollary (with Theorem T, K2634): the modified conjecture (w2 implies gap >= 4) is now universal for the k=2 family (m = p^2 u, ALL primes p, all u); combined with S6 (k=1), universal for the m = p*u and m = p^2 u families. S10d-2's finite scan and S10d-1's hand proof are subsumed
- k=2 FAMILY (star) SCAN (finite, decisive, u-unbounded coverage): for all (A,B) with p = A^2+B^2 prime <= 1e7 (217,866 primes, 29,272 w2 units): 0 (star) violations. Since W/2-in-heights and w2 are u-independent (all quantities u-homogeneous), this covers ALL k=2 classes with p <= 1e7 at UNBOUNDED m. Additionally the (star) property is UNIVERSALLY PROVED for k=2 classes whose W-winner is an M+h_i type candidate (C1/C2/C3/C8/C9): 2h_j = M + h_i reduces to 2t^2-5t+1 = 0 or s^2-sr+2r^2 = 0, both with non-square discriminants 17 and -7
- 52,284 EXPLICIT INFINITE FAILURE FAMILIES (new; rigorous, independent of D2): 52,284 (A,B) pairs with p <= 1e7 have gap1 = min(delta1,delta2) - W1 = 0, which forces D = W by the proved delta upper bounds plus R0 (D >= W). By u-scaling, m = p^2*u FAILS (W = D) for every odd 3-mod-4-smooth u. Examples: (6,1,37): m = 37^2*u with W = D = 1680u (m = 1369, 4107 confirmed directly in the census), (10,1,101): 7920u, (13,2,173): 34320u. All have W = 0 mod 8, consistent with K2623's necessary condition. Mechanism: C4 = 2*max(x1,x2) wins W and delta1 drops to the same value
- 1e7 CENSUS (finite, decisive): 3,756,630 classes, 694,874 w2. (star) direct test 0 violations (500x the 1900z range); modified conjecture (w2 => gap >= 4) holds at 1e7 (10x the 1530z range); gap = 8 still only {425, 1105, 15665}; gap = 4 only m = 7125677 (independent reproduction of the known family-A first counterexample from 1330z, NOT a new discovery); nm = 4 EXISTS (m = 1825, 438005, 4750633), refuting the (star-star) guess that nm >= 8: W/2 can come within distance 2 of a rung height; pos = #{heights < W/2} in {0,1,2} for ALL w2 classes (0: 29,598 / 1: 594,718 / 2: 70,558) -> CONJECTURE (P3): W/2 <= h_(2) (third-smallest rung height); failure classes 181,968, ALL with W = 0 mod 8 (K2623 verified at 1e7); gapMod8w2 all even {0:563791, 2:38103, 4:55505, 6:37475}; rung-height avg-collisions in 2,683 w2 classes, never at W/2
- VERIFICATION: independent Python reimplementation (xcheck.py) agrees on all 6762 classes m <= 20000 (W/D/gap/w2/rungs, 0 mismatches); brute C(n,5) third opinion on 4891 classes (n <= 14); spot checks 36 classes incl. all special ones; determinism byte-check on a rerun slice; published-value consistency with 1900z (6762/1207/237) and 1530z (66982 w2, gap8 list) exact
- ERRATUM (confirmed, 2330z): the k2scan-1e7 sweep published numbers (217,866 primes / 52,284 failure families / 29,272 w2 units) were computed under the outer loop bound `while 2*A*A - 1 < Pmax + 2*A` which truncates at A = 2236, so the sweep covered only (A,B) with A <= 2236, NOT all p <= 1e7; the complete p <= 1e7 enumeration is 332,180 units / 98,079 failures. The 52,284 families each remain valid infinite failure families (list complete for p <= 4,999,696). Theorem F (K2644) completes the characterization: k=2 failure iff A^2-4AB-B^2 > 0 (t > 2+sqrt5), then W = D = 2x2 = 8AB(A^2-B^2)u; corollary F1: k=2 failure implies W = 0 mod 16 (hence non-w2)
relations:
- type: depends_on
  target: K2634
  note: 定理 T・系 T'（(★) ⟹ 修正予想の全称含意）を (★) の動機と意味論として引用。R0（D ≥ W）を S10e の failure 確定に使用
- type: depends_on
  target: K2623
  note: 補題 0（B の点はすべて x ≡ 0 mod 4）= 補題 E4、failure ⟹ W ≡ 0 mod 8 の必要条件を 10⁷ で再検証
- type: depends_on
  target: K2633
  note: rung・Family V・(★)（W/2 rung 非実現）の意味論を引用。m = 7125677 は 1330z 公表の族A 反例の再現
- type: generalizes
  target: K2630
  note: 10⁶ センサス（1530z）を 10⁷ に 10 倍延伸し、(★) 直接検査を 1900z の m ≤ 20000 から 500 倍延伸
- type: related
  target: K2644
  note: 追記 4 のエラッタ（k2scan-1e7 走査範囲）と定理 F による failure 特徴付けの正本は K2644（K2644 が本項目の S10b/D2/S10a に depends_on するため循環回避で related 接続）
artifacts:
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/proof.md
  role: proof
  note: 定理 S6・S10a/S10b・系 S10d/S10e・予想 D2/(★)/(P3)/(★★) の手証明とエピステミック状態表
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/sweep.js
  role: enumeration
  note: 10⁷ センサス本体（SPF 篩+ガウス表+候補二分探索・決定的）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/xcheck.py
  role: verification
  note: 独立 Python 再実装（X1/X3・総当たり第三意見・k=1 公式・(★) 再計算）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/k2scan.py
  role: enumeration
  note: k=2 族 (A,B) 走査（p ≤ 10⁷・(★) 0 違反・failure 族 52,284・勝者型統計）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/k2verify.py
  role: verification
  note: S10b の部分集合支配検証（658 ユニット×252 部分集合・型別対応表）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/k2dverify.py
  role: verification
  note: 追記1: D2 支配側検証（span_rot(S) >= min(delta1,delta2)・658 ユニット×252 型・0 失敗・型別最小マージン表）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/outputs/census-1e7-agg.json
  role: data
  note: 10⁷ 集計（posHist・gapMod8w2・rHist・nmHist 短縮版・スライス別統計）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/outputs/census-1e7-recs.json
  role: data
  note: 特殊クラス記録（violations=7125677・gap8・nm4・nearmiss top200・fail sample）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/outputs/k2scan-1e7.log
  role: data
  note: k=2 走査結果（52,284 failure 族の先頭例・勝者型分布）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/outputs/k2-large-brute.log
  role: data
  note: 大型 p 独立ブルート 50/50（S10b・D2）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/outputs/k2verify-domination.log
  role: data
  note: S10b 部分集合支配 658/658・51 型すべて支配候補付き
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/poly.py
  role: proof
  note: 追記2: D2 全称機械証明の多項式機械（分数係数・Sturm 根分離・gcd・有理根定理）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/d2verify.py
  role: proof
  note: 追記2: D2 全称機械証明本体（原子分解・ゾーン・クラスタリング・セル完全列挙・境界分離）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/d2xcheck.py
  role: verification
  note: 追記2: D2 整数 brute 交差検証（658 ユニット・0 失敗）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/outputs/d2verify-universal.log
  role: data
  note: 追記2: D2 全称証明の実行ログ（両領域 PASS・L1 チェック・交差検証・タイト型 8 確定）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/starverify.py
  role: proof
  note: 追記3: S10f 全称機械証明本体（26 要素式展開・原子 D=e-2h_k・Sturm・セル完全列挙・W<2M 恒等式検証）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/starxcheck.py
  role: verification
  note: 追記3: S10f 整数算術交差検証（32,495 ユニット・0 失敗）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/starcheck_grid.py
  role: verification
  note: 追記3: S10f Farey グリッド直接評価（83,334 点・危険 0）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/scripts/scan_star.py
  role: verification
  note: 追記3: S10f 整数全走査（A<=1500・456,137 組・素数/合成数 p 両方・危険 0）
- path: research/experiments/rung-census-1e7-k1k2-closedform-2100z-20261218/outputs/starverify-universal.log
  role: data
  note: 追記3: S10f 全称証明の実行ログ（両領域 PASS・有理根 0・3 交差検証）
- path: research/log/2026-12-18-1e7-census-k1k2-closedform-2100z.md
  role: log
  note: セッション記録（s11 高速レーン・検証プロトコル・次回レジューム・2240z・2330z 追記）
- path: research/experiments/k2-failure-characterization-2330z-20261218/proof.md
  role: proof
  note: 追記4: 定理 F の主張・証明構造・系 F1〜F4・エラッタ詳細（正本は K2644）
- path: research/experiments/k2-failure-characterization-2330z-20261218/scripts/failcount2.py
  role: verification
  note: 追記4: k2scan ループ複製によるエラッタ診断（217,866/52,284・max A = 2236 再現）
---

## 命題

1. **定理 S6**（全称・手証明）: |B| = 6 ⟺ m = p·u（p ≡ 1 mod 4 素数、
   u は 3 mod 4 素数のみからなる奇数）。このとき
   W = u·max(2A², 4AB)、D = u·(4AB+2A²−2B²)、
   gap = 2uB(2A−B)（A ≥ 2B）または 2u(A²−B²)、w2 ⟺ A 奇 ∧ A ≥ 2B、
   W/2 は決して rung 高さでない、k=1 は決して failure、
   w2 なら gap ≥ 32、gap ∉ {8,10,12}、A ≥ 2B で nm = 2B²u。
2. **定理 S10a/S10b**（全称・手証明）: |B| = 10 ⟺ m = p²·u。rung は
   x = 0, x₁ = 2ABpu, x₂ = 4AB(A²−B²)u の 3 本（高さ M, h₁, h₂ は
   proof.md の明示式）で、W = min(C1,C2,C3,C4,C5a,C5c,C8,C9)
   （8 候補・witness 表つき）。
3. **系 S10d**（全称部分 + 有限部分）: k=2 で W の勝者が M+h_i 型なら
   (★) は全称成立（判別式 17/−7）。勝者が C5 型の危険型は p ≤ 10⁷ で 0 件
   （u 非依存ゆえ m 非有界の有限結果）。
4. **系 S10e**（全称・厳密）: gap₁ = 0 となる 52,284 個の (A,B)（p ≤ 10⁷）に
   対し m = p²·u はすべての u で failure（D = W）。明示的無限 failure 族。
5. **10⁷ センサス**（有限・決定的）: (★) 直接検査 0/694,874、修正予想成立、
   gap = 8 は {425,1105,15665} のみ、gap = 4 は 7125677 のみ（既知反例の再現）、
   nm = 4 が存在（(★★) 否定）、pos ≤ 2（(P3) 提起）、
   failure 181,968 すべて W ≡ 0 mod 8。
6. **定理 D2**（全称・機械証明・2026-12-18 2240z 追記）: すべての k=2 クラスで
   D = min(δ1, δ2)。t = A/B 一変数還元 + 全 183 原子多項式の厳密 Sturm 根分離 +
   セル完全列挙（R⁻ 31 点・R⁺ 34 点・有理根 t = 2・境界 1+√2 は gcd 分離）で
   252 部分集合支配・witness 上界を全セル検証。独立 658 ユニット整數交差検証 0 失敗。
7. **定理 S10f**（全称・機械証明・2026-12-18 2240z 追記 3）: すべての k=2 クラスで
   W ∉ {2M, 2h₁, 2h₂}（(★) の k=2 全称化・p 上限なし）。手補題（W < 2M・
   4 恒等式機械検証）+ 26 要素式展開の原子 D_{e,k} = e − 2h_k の符号決定
   （Sturm + セル完全列挙・R⁻ 12 点・R⁺ 10 点・全 19 多項式は (1,∞) に有理根 0）。
   独立検証 3 本（32,495 整数ユニット・Farey 83,334 点・456,137 組）0 失敗。
   系: 定理 T（K2634）と合成し修正予想「w2 ⟹ gap ≥ 4」が k=2 族で全称成立
   （S6 と合わせ m = p·u・m = p²u 族で全称確定・p ≤ 10⁷ 上限消滅）。

## 対象範囲

1–4 はすべての奇数 m の type c コセット B について全称（量化に上限なし。
4 の 52,284 という数は p ≤ 10⁷ の走査範囲の話で、族それぞれは u 無限）。
3 の危険型 0 件は p ≤ 10⁷・m 非有界の有限決定的計算。
5 は m ≤ 10⁷ の有限決定的計算。

## 現在の根拠

1–2、3 の全称部、4 は proof.md の手証明（witness 構成 + 場合分け +
Diophantine 判別式論証）。機械検証（すべて決定的）:
S6: 4607 クラス（m ≤ 20000・独立 Python）+ 2,148,281 クラス（m ≤ 10⁷）。
S10: 241 クラス（m ≤ 20000）+ 50 例の独立ブルート（p ≤ 3.1e5・m ≤ 2.8e12）+
部分集合支配 658 ユニット×252 部分集合 0 失敗。
D2: 全称機械証明（d2verify.py・Sturm セル完全列挙・追記 2）+ 658 ユニット
整數交差検証（d2xcheck.py・0 失敗）。
5 は決定的 Node 実装（決定性バイト検証済み）+ 独立 Python 再実装
（m ≤ 20000 全クラス一致）+ 総当たり第三意見（4891 クラス）+ スポット 36 クラス。

## 限界

- 【2026-12-18 2240z 更新】D2 は全称機械証明で確定（追記 2）。それにより
  k=2 の「gap ≤ 2 脅威 0 件（p ≤ 10⁷・m 非有界）」の非発見主張は
  非条件付きになった。S10e の failure 確定は引き続き D2 非依存
  （δ 上界 + R0 で十分）。D2 の機械証明は決定的厳密有理数演算だが
  Lean 等での形式化は未実施（セル被覆の健全性条件は d2verify.py 内で
  全件チェック実装済み）。
- 【2026-12-18 2240z 追記 3】S10f で (★) の k=2 部分が全称確定し、
  修正予想は m = p·u・m = p²u 族で全称成立（定理 T との合成・p 上限なし）。
  (★) の残りは k ≥ 3 のみ。S10f の機械証明も
  Lean 形式化未実施（W ≠ 2h_k は有理 t に対する主張・実数 t では
  無理点で W = 2h_k となり得る）。
- 【2026-12-18 2240z 系 S10g】(P3) の k ≤ 2 部分も全称確定（kit
  proof.md 系 S10g）。k=1 は高さ 2 つで自明。k=2 は S10f と同じ
  Addendum 3 の手補題から即時: M は常に最大 rung 高さ（M − h₁ = 2t²+2、
  M − h₂ = 2(t²−1)²/8t² > 0）で W < 2M より W/2 < M = h₍₂₎。
  (P3) の残りは k ≥ 3 のみ（非軸高さの ≥ W/2 保証が本質的部分）。
- (★) 全体・(P3) は予想（10⁷ 直接 + k=1 全称 + k=2 部分全称の支持）。
- センサスの nmHist は公開ファイルで nm/4 ≤ 64 + テール統計に短縮
  （完全版は merged-summary.json から再生成可）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## 追記 1（2100z 同セッション末尾・2026-12-18）

D2 の**支配側**を機械検証した: `scripts/k2dverify.py` が回転 10 点の全
C(10,5)=252 部分集合について span_rot(S) ≥ min(δ1,δ2) を p ≤ 5000・
658 ユニット（× u ∈ {1,3}）で検証し **0 失敗**。型別最小マージン表を
同梱（margin 0 のタイト型は 8 型のみ・すべて第 2 ペア 2a/2b を 2 個以上
含む・残り 244 型は margin ≥ 8）。これで D2 は両方向とも有限機械検証済み
（上界: witness 241+50、下界: 658 ユニット × 252 型）。
【2026-12-18 2240z 訂正】初出は「7 型（残り 245 型）」と記載したが
k2dverify.py 5000 再実行（出版ログと byte-identical）で 8 型が正しいと確定
（outputs/d2verify-universal.log に記録）。構造主張（タイト型はすべて
第 2 ペアを 2 個以上含む）は不変。当時の「全称証明は 7 タイト型の順序確認に
帰着する見通し（resume ①）」は、実際には型の場合分けを経由しない
セル完全列挙で 2240z に解決された（追記 2）。

## 追記 2（2026-12-18 高速レーン 2240z）: D2 の全称機械証明

**D2 を全称定理として確定**（命題 6・kit proof.md Addendum 2）。

- **方法**: 回転 10 点の全座標は t = A/B の 4 次以下多項式 × u·B⁴ で書ける
  （M = (t²+1)²、α = (t²+1)(−t²+2t+1)、β = (t²+1)(t²+2t−1)、x₂ = 4t³−4t、
  s = t⁴−6t²+1、領域 R⁻/R⁺ で (γ,δ) = (x₂±s, x₂∓s)）。支配主張は
  1440 個の原子不等式（90 対 × 2 軸 × 8 X-variant）の Boolean 組み合わせに
  分解され、その真理値は t のみで決まる。全 183 個の既約原子多項式の根を
  厳密 Sturm 列で分離し、gcd 根同一性判定でクラスタ化して互いに疎な
  ゾーン（各 1 根）を構成、(1, 1+√2) と (1+√2, ∞) の全セルを有理サンプル
  （R⁻ 31 点・R⁺ 34 点）+ 有理根 t = 2 の厳密評価で完全被覆
  （有効 t は有理数なので無理数ブレークポイントは両側 1 点ずつで代表可。
  境界 1+√2 は原子多項式の根であり gcd(t²−2t−1) で同定・分離）。
  全セルで 252 部分集合の支配と witness 上界が成立。
- **補題 L1**: R⁻ で δ−M = −2(t²−1)(t²−2t−1) > 0、R⁺ で δ−M = 4t(t²−2t−1) > 0
  （因数分解の係数恒等式は機械検証・符号は解析）。
- **独立検証**: d2xcheck.py が p ≤ 5000 全 329 ユニット × u ∈ {1,3} = 658 で
  (a) t-多項式評価と repo 整数公式の座標恒等式 (b) 252 部分集合支配
  (c) witness 上界 (d) brute D = min(δ1,δ2) を 0 失敗で確認。
  k2dverify.py 5000 再実行は出版ログと byte-identical。
- **系**: k=2 族「gap ≤ 2 脅威 0 件（p ≤ 10⁷・m 非有界）」が非条件付きに。
  （追記 3 の S10f で危険型の Diophantine 不可能性も閉鎖され、
  (★) の k=2 全称化が完成・p 上限消滅。）
- アーティファクト: `scripts/poly.py`・`scripts/d2verify.py`・
  `scripts/d2xcheck.py`・`outputs/d2verify-universal.log`（kit に追加）。
- 開示: check.py/build.py 未実施（repo checkout なし・慣例開示）・
  verdicts 不消費・11×11 空盤 UNKNOWN 不変。

## 追記 3（2026-12-18 高速レーン 2240z）: 定理 S10f（(★) の k=2 全称化）

**すべての k=2 クラスで W ∉ {2M, 2h₁, 2h₂}**（(★) の k=2 全称確定・
機械証明・kit proof.md Addendum 3・scripts/starverify.py）。

- **W ≠ 2M（手補題）**: M − x₁ = (t²+1)(t−1)²、M − x₂ = (t²−2t−1)²、
  M − h₁ = 2t²+2、M − h₂ = 2(t²−1)²（R⁻）/ 8t²（R⁺）（係数恒等式は
  機械検証）⟹ C1 < 2M ⟹ W < 2M（すべての実数 t > 1）。
- **W ≠ 2h₁, 2h₂（セル完全列挙）**: S10b の 8 候補を 26 要素式へ展開し、
  違反条件を原子 D_{e,k} = e − 2h_k の符号の Boolean 組み合わせとして決定。
  各領域 50 原子（恒等的にゼロ 2 個・正則 19 多項式）を厳密 Sturm 根分離 +
  gcd クラスタリング + 境界 1+√2 分離 + セル完全列挙（R⁻ 12 点・R⁺ 10 点）
  で全セル不成立。**全 19 多項式は (1, ∞) に有理根を 1 つも持たない**
  （有理根定理・完全列挙）ため有理ブレークポイントでも違反なし。
  D2 と同一機械（poly.py/d2verify.py）を流用。
- **独立検証 3 本**: starxcheck.py（A ≤ 400・32,495 整数ユニット・
  p 素性不要・座標恒等式/候補 max/W/違反式 0 失敗）・starcheck_grid.py
  （Farey 83,334 点・直接厳密評価・危険 0）・scan_star.py（A ≤ 1500・
  456,137 組・素数 p と合成数 p の両方・危険 0）。決定性 byte-identical。
- **系（定理 T（K2634）との合成）**: 修正予想「w2 ⟹ gap ≥ 4」が k=2 族
  （m = p²u・すべての p・u）で全称成立。S6 と合わせ m = p·u 族・
  m = p²u 族で全称確定。S10d-2（p ≤ 10⁷ 走査）と S10d-1（手証明）は
  本定理に帰着され、k=2 の (★) 全称化が完成。
- アーティファクト: `scripts/starverify.py`・`scripts/starxcheck.py`・
  `scripts/starcheck_grid.py`・`scripts/scan_star.py`・
  `outputs/starverify-universal.log`（kit に追加）。
- 開示: check.py/build.py 未実施（repo checkout なし・慣例開示）・
  verdicts 不消費・11×11 空盤 UNKNOWN 不変。

## 系 S10g（2026-12-18 高速レーン 2240z）: (P3) の k ≤ 2 全称化

(P3)（W/2 ≤ h₍₂₎・3 番目に小さい rung 高さ）は k ≤ 2 の全クラスで
全称成立（kit proof.md 系 S10g）。k=1 は rung 高さ 2 つで pos ≤ 2 自明。
k=2 は S10f と同じ Addendum 3 の手補題から即時: M − h₁ = 2t²+2 > 0・
M − h₂ = 2(t²−1)²（R⁻）/ 8t²（R⁺）> 0 より M は常に最大高さ
（h₍₂₎ = M）で、W < 2M（C1 < 2M）より W/2 < M = h₍₂₎。
両恒等式は Addendum 3 で機械検証済み（新規計算不要）。
(P3) の残りは k ≥ 3 のみ。resume の (P3) は k ≤ 2 部分が完了。

## 追記 4（2026-12-18 高速レーン 2330z）: 定理 F による failure 特徴付け完了 + k2scan-1e7 走査範囲エラッタ

**定理 F（全称・機械証明・正本 K2644）**: すべての k=2 クラスで
failure ⟺ A²−4AB−B² > 0（⟺ t = A/B > 2+√5）。このとき
W = D = 2x₂ = 8AB(A²−B²)u。resume ⑤「failure 族 52,284 の (A,B) 条件の
特徴付け」が完了し、系 S10e の failure 族はこの単一の二次不等式で
完全に説明される。系 F1（failure ⟹ W ≡ 0 mod 16・k=2 failure は
すべて非 w2）・F2（S6 と合わせ k ≤ 2 の failure 完全決定）・
F3（閾値直下セルで gap = 2u(A²−B²)|A²−4AB−B²|・負 Pell 方程式
(A−2B)²−5B² = −1 の構造・最小例 (A,B) = (4,1)・p = 17・gap = 30u）・
F4（p ≤ 10⁷ で 98,079/332,180 ≈ 29.5%）も K2644 に確定。

**エラッタ（確定）**: 公表の k2scan-1e7 走査（217,866 素数・
52,284 failure 族・29,272 w2 ユニット）は外側ループ
`while 2*A*A - 1 < Pmax + 2*A` により **A ≤ 2236 で打ち切り**であり、
p ≤ 10⁷ の完全列挙ではなかった。failcount2.py が k2scan のループ構造を
正確に複製して 217,866/52,284・max A = 2236 を再現し、failcount.py の
完全列挙（332,180 ユニット = p ≤ 10⁷ の 1 mod 4 素数全部・98,079
failure・gap₁ = 0 ⟺ A²−4AB−B² > 0 は 332,180 全ユニットで 0 不一致）
が対をなすことで診断確定。訂正事項:

1. **52,284 族の各々は正当な無限 failure 族のまま**（gap₁ = 0 + R0 の
   論法は不変・D2 非依存）。リストは p ≤ 2236² = 4,999,696 で完全
   （failure は t > 2+√5 なので A > 2236 ⟹ p > A² > 5×10⁶）。
2. 完全な p ≤ 10⁷ failure 総数は **98,079**。系 S10e の「52,284」は
   A ≤ 2236 範囲の計数であり「p ≤ 10⁷ の全 failure 族」ではない。
3. 系 S10d-2 の「危険型 0 件（p ≤ 10⁷）」の走査も同一の A ≤ 2236 に
   基づくが、結論は S10f（全称機械証明）が代替済みで不変
   （走査範囲の記載のみ訂正対象）。w2 ユニット 29,272 も A ≤ 2236 の値。
4. 10⁷ センサス（m ≤ 10⁷・sweep.js・m ベース）は影響なし。
   failure 181,968 は m 上限付きの正しい有限値。

検証は 4 レッグ（failchar.py 機械証明 ALL CHECKS PASSED・failcount.py・
failcount2.py・brutefail.py m ≤ 3×10⁵ 全 2902 クラスの C(10,5) = 252
総当たり独立ブルート・failure 78/78 一致）すべて決定性 byte-identical。
アーティファクト: research/experiments/k2-failure-characterization-2330z-20261218/。
開示: check.py/build.py 未実施（repo checkout なし・慣例開示）・
verdicts 不消費・11×11 空盤 UNKNOWN 不変。
