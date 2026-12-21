---
id: K2652
title: "定理 C5（k=5 failure 判定の全称機械証明: t ∈ [a₁,b₁] ∪ [a₂,b₂]・ℝ版は両区間とも閉区間で tie は 6 境界 {a₁,σ₁,b₁,a₂,σ₂,b₂} のみ・ℚ版は開区間・領域個数は 2 のまま（k=4 で増加停止を全称確定）・区間 1 は t=1 に非接続（k=3 型回帰）・W/D 完全地図は 52 ピース・境界 51 すべて無理数・K2651 の予想 C5 を昇格・mod 8 が無条件定理化）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- machine-proof
- eps1
aliases:
- THEOREM C5 (universal, machine proof, 0415z): for m = p^5*u (K2651 hypotheses), a k=5 class FAILS (D = W) iff t = A/B lies in [a1,b1] union [a2,b2] as REAL intervals (both closed: at all 4 endpoints and both interior alternation points W = D holds, a "tie"); since all 6 boundary values are irrational (Sturm, 0 rational roots of f_a1..f_b2 and both alternation polys have the single rational root t=0), for rational t (all actual units) the criterion is t in (a1,b1) union (a2,b2), STRICT. Boundaries = the walk-zone roots of the K2651 crossing polynomials f_a1 = [-2,12,72,-16,-252,-56,168,-16,-18,12] (a1 ~ 1.464136777666), f_b1 = [2,20,-40,-240,28,504,56,-240,-14,20] (b1 ~ 1.518197553632), f_a2 = [2,-20,-30,240,28,-504,28,240,-30,-20,2] (a2 ~ 2.690453407248), f_b2 = [0,-16,42,96,-224,0,196,-96,-48,16,2] (b2 ~ 2.792852486766); (1,30) root counts 1/2/3/1 match K5ROOTS (extra roots non-binding: 3.3728 in piece (3.2966,3.7321), 10.3374 in (7.5958,inf), 1.4827 inside failure interval 1 = the K5ROOTS "C2R non-winner" observation now universal), no roots beyond 30 up to the Cauchy bound
- REGION-COUNT RULE (now theorem for k<=5): the failure region keeps exactly 2 intervals at k=5 (k=2 unbounded, k=3 one interval, k=4 two, k=5 two) and interval 1 detaches from t=1 (k=3-type return; the c->0 degenerate failure end occurs ONLY at k=4); both intervals closed (k=4's interval 1 was (1,beta4] with the degenerate open end)
- FAILURE VALUES (universal): W=D=2*x3 on (a1,sig1) (x3>x5>0), 2*x5 on (sig1,b1) and (a2,sig2) (x5>0, x4<0, x5>-x4 on the first, x3<x5 on the second), -2*x4 on (sig2,b2) (-x4>x5>0); sig1 = root in (1.4966...) of O8 = t^8-28t^6+70t^4-28t^2+1 (x5-x3 = -4t*O8, polynomial identity certified; O8 = k=4's H4, factor inheritance), sig2 = root of 9t^8-84t^6+126t^4-36t^2+1 (x5+x4 = -2t*(...), identity certified); winner subsets {0, +-(x3,-H3), +-(x5,+H5)} resp. {0, +-(x4,-H4), +-(x5,-H5)}, y same-sign (brute_winners) — exactly K2651's S1/S2
- COMPLETE W/D MAP (k=5, machine, new): W(t), D(t) piecewise polynomial with exactly 52 pieces and 51 boundaries, ALL irrational (0 rational breakpoints), 0 OVERLAPS; ties at exactly {12,13,14,30,31,32} = {a1,sig1,b1,a2,sig2,b2} (gcd(wA-dA, zpoly) both sides; non-failure gap roots excluded piece-proper and claim-side half-zones by Sturm — the c4-style explicit no-tie certification)
- STRUCTURAL BOUNDARY CENSUS (factor inheritance, new; CERTIFIED gcd-level by the same-session k5factor addendum): b17 = sqrt(3), b27 = 1+sqrt(2), b40 = 2+sqrt(3) recur from the k=3/k=4 maps (rho5/rho8/rho12-type), b24 = sigma4(k=4) = root of 7t^6-35t^4+21t^2-1 (the k=4 interior switch appears as a k=5 boundary), b42 = 2+sqrt(7) (t^2-4t-3, new face), b13 = sig1 and b43 (~5.0273) are BOTH roots of O8
- O8 FACTORIZATION + CLOSED FORMS + TWIN BOUNDARIES (same-session addendum 2, K5FACTOR OK, all exact): O8 = qp*qm with qp = t^4+4t^3-6t^2-4t+1, qm = t^4-4t^3-6t^2+4t+1 (both irreducible over Z, qm(t) = qp(-t); w = t-1/t gives qp/t^2 = w^2+4w-4, qm/t^2 = w^2-4w-4); each has exactly ONE root in (1,inf) and they have CLOSED FORMS: sig1 = (sqrt2-1)+sqrt(4-2*sqrt2) ~ 1.496605762665489 (minimal polynomial qp, degree 4 — NOT the full octic; K2651/K2652's "sig1 is a root of O8" was correct but degree-coarse) and tau = (1+sqrt2)+sqrt(4+2*sqrt2) ~ 5.027339492125848 (minimal polynomial qm; = b43), both verified exactly by evaluation in the biquadratic field Q(sqrt2, sqrt(4-+2sqrt2)) plus float agreement < 1e-12 with Sturm-refined roots. INHERITANCE MECHANISM: z43 = qm*(4t^5-8t^4-8t^2-4t) EXACTLY (the b43 crossing factors through qm), z13 carries the full O8 factor; on the k=4 side boundary 7's crossing polynomial IS -2*O8 verbatim and boundary 27 carries the qm root. TWIN BOUNDARIES: the two O8 roots in (1,inf) are boundaries of BOTH the k=4 and k=5 W/D maps (k=4: b7 [z=-2*O8, W-side crossing] / b27; k=5: b13 [failure-value alternation] / b43), with byte-identical zones across kits. CENSUS UPGRADE: all 51x8 (boundary, structural poly) pairs certified (gcd share with root in zone = hit; no root in zone otherwise — completeness); certified census = {13: qp+O8, 17: sqrt3, 24: sigma4_k4, 27: 1+sqrt2, 40: 2+sqrt3, 42: 2+sqrt7, 43: qm+O8}; the k=4 map's 31 boundaries carry qp/qm/O8 roots ONLY at b7/b27 (O8 has 2 roots in (1,inf) and both are k=5 map boundaries)
- MOD 8 UNCONDITIONAL (deduction, was conditional in K2651 appendix 2): k=5 failure => W = 2max(x3,x5) or 2max(x5,-x4), each argument == 0 mod 4 or == 0 mod 8 by the T5a closed forms (2AB factor, odd cofactor), so W = 0 mod 8 for the m = p^5*u family is now an unconditional theorem; mod 16 remains non-strengthenable
- INTEGER SIGN CRITERION (same-session addendum, K5INTCRIT OK, corollary of the machine proof): for rational t = A/B (A > B >= 1, gcd 1) the class FAILS iff the sign vector (sgn F_a1, sgn F_b1, sgn F_a2, sgn F_b2) of the four HOMOGENIZED INTEGER forms (F_nm(A,B) = sum_i c_i A^i B^(deg-i), deg 9/9/10/10, coefficients = the crossing polys, low->high) equals one of exactly 3 vectors: (+,+,-,-) on (a1,e1), (+,+,+,-) on (e1,b1), (+,-,-,-) on (a2,b2), where e1 ~ 1.4827 is the non-binding f_a2 extra root inside failure interval 1. Proof: the 7 roots of f_a1..f_b2 in (1,inf) (K5ROOTS counts 1/2/3/1 in (1,30), none beyond, pairwise pgcd = 1) partition (1,inf) into 8 intervals; the 8 sign vectors are certified PAIRWISE DISTINCT by exact Fraction evaluation at interval samples, so vector equality characterizes interval membership; sgn f(A/B) = sgn F(A,B) since B^deg > 0. Unlike k=4's factored 3-form criterion (P>0 & Q<0)|(Q>0 & R<0) the k=5 forms do not factor through t; ALL FOUR polys are necessary (any 3-subset's failure vectors collide with non-failure intervals). Verified: sweep B <= 2000 (7,299,528 points, 190,336 failures) vs zone test 0 mismatches; B <= 24 sub-sweep reproduces V7 (1074/27); DIRECT brute cross-check (k5core2, no zone intermediary): all 186 points B <= 10 and all 27 criterion-positive points B <= 24 brute-verified; near-boundary and large-t edge cases exact; deterministic byte-identical x2
- VERIFICATION (decisive): calibrate 8/8 (model 22 points x uB^10 = integer T5a points, u=1 W/D brute match; p=13 u=1 at t=3/2 in (a1,b1) reproduces W=D); Farey sweep 1074 exact points (B<=24, A<=7B): 27 failures, 0 mismatches (TRIPLE: exact brute vs piece-map claims vs K5BOUNDS zone interval test; failure count matches K2651's K5FAREY 2272-point sweep); determinism: walk state byte-identical over 2 fresh runs, verify-report.json byte-identical over 2 fresh runs (md5 16a8deac...); OVERLAPS audit empty; K5BOUNDS/K5ROOTS zone JSONs cross-checked (4 BINDING root-zone overlaps)
relations:
- type: depends_on
  target: K2651
  note: T5a の 22 点モデル・t 正規化因数表・交差多項式 f_a1..f_b2・σ₁/σ₂ 交代の恒等式・S1/S2 勝者構造・K5BOUNDS/K5ROOTS zone を引用。本項目は K2651 の予想 C5 を conjecture から theorem に格上げし、付録 2 の mod 8 を無条件化
- type: depends_on
  target: K2643
  note: 記号（W/D/gap/failure）と R0（gap ≥ 0・拡張パス検証の健全性）を引用
- type: related
  target: K2650
  note: C4 機械証明との対照。方式は同一（セル完全列挙・拡張パス・gap 根排除・境界 gcd 認証）で k=5 に移植。k=4 の 31 ピースに対し k=5 は 52 ピース・failure 領域はどちらも 2 区間（領域個数増加は k=4 で停止・全称確定）。k=4 の σ₄ と O8 が k=5 地図の境界として再出現（因子継承）
- type: related
  target: K2623
  note: failure ⟹ W ≡ 0 mod 8 の必要条件は m = p^k u 族（k ≤ 5）で構造的に従う（k=3/4 は K2646/K2650 経由・k=5 は本項目で無条件化）
artifacts:
- path: research/experiments/c5-proof-0415z-20261219/proof.md
  role: proof
  note: 定理の主張（ℝ 版・ℚ 版）・前提・方法（k4verify の k=5 移植）・52 ピース地図の特徴・境界センサス・検証・エピステミック状態
- path: research/experiments/c5-proof-0415z-20261219/scripts/k5core2.py
  role: proof
  note: 証明コア（符号つき 22 点モデル・26,334 部分集合・原子 1,167 本・セル検査・拡張パス・calibration）
- path: research/experiments/c5-proof-0415z-20261219/scripts/k5run.py
  role: enumeration
  note: ウォークドライバー（52 ピース・51 境界の主張発見・checkpoint・予算停止つき・決定性確認済み）
- path: research/experiments/c5-proof-0415z-20261219/scripts/k5verify.py
  role: proof
  note: 認証パス V1-V8（拡張フルパス・gap 根排除・境界 gcd 認証・K5ROOTS 照合・構造センサス・Farey 三重検査・決定的）
- path: research/experiments/c5-proof-0415z-20261219/scripts/k5table.py
  role: doc
  note: 名称つき 52 ピース表生成
- path: research/experiments/c5-proof-0415z-20261219/scripts/k5prelim_core.py
  role: verification
  note: K2651 キット k5core.py の無変更転載（calibration の整数側）
- path: research/experiments/c5-proof-0415z-20261219/scripts/poly.py
  role: proof
  note: 分数係数多項式機械（c3/c4 キットと同一 sha 3f846651…）
- path: research/experiments/c5-proof-0415z-20261219/outputs/k5walk-state.json
  role: evidence
  note: 52 ピース・51 zone の機械可読主張（w/d 多項式・Fraction 端点・failure フラグ）
- path: research/experiments/c5-proof-0415z-20261219/outputs/k5verify-report.json
  role: evidence
  note: 検証報告（全 assertion PASS・tie・根 zone・構造センサス・掃引・決定性）
- path: research/experiments/c5-proof-0415z-20261219/outputs/k5table.json
  role: evidence
  note: 名称つき 52 ピース W/D 表
- path: research/experiments/c5-proof-0415z-20261219/outputs/k5calibrate-log.txt
  role: evidence
  note: calibration 8/8
- path: research/experiments/c5-proof-0415z-20261219/scripts/k5factor.py
  role: proof
  note: O8 因数分解・閉形式の体上厳密検証・双子境界・センサス gcd 認証（追補 2・K5FACTOR OK）
- path: research/experiments/c5-proof-0415z-20261219/outputs/k5factor-report.json
  role: evidence
  note: O8 分解・閉形式・z43 分解・認証済みセンサスの機械可読形
- path: research/experiments/c5-proof-0415z-20261219/scripts/c4walk-state.json
  role: verification
  note: c4 キットからの無変更転載（sha256 5e64eb7b… は c4 MANIFEST と一致）・k5factor の k=4 相互検査入力
- path: research/experiments/c5-proof-0415z-20261219/scripts/k5intcrit.py
  role: proof
  note: 整数符号判定式（追補）: 斉次化形式・8 区間符号ベクトルの pairwise distinctness 認証・掃引・決定性
- path: research/experiments/c5-proof-0415z-20261219/outputs/k5intcrit-criterion.json
  role: evidence
  note: 判定式の機械可読形（斉次化形式の係数表・3 failure ベクトル・8 区間全ベクトル・掃引統計）
- path: research/experiments/c5-proof-0415z-20261219/outputs/k5intcrit-log.txt
  role: evidence
  note: K5INTCRIT OK ログ（B ≤ 2000 掃引）
- path: research/experiments/c5-proof-0415z-20261219/README.md
  role: doc
  note: キット概要・再現手順
- path: research/experiments/c5-proof-0415z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全ファイル sha256（poly.py は c3/c4 キットと同一）
---

## 定理 C5（k=5 プログラム・K2651 の C5 を昇格）

### 背景

K2651（高速レーン 0312z）で予想 C5 として提示された k=5 failure 判定
「t ∈ (a₁,b₁) ∪ (a₂,b₂)」を、C4（K2650）と同一の方式（セル完全列挙・
拡張パス検証・gap 根排除・境界 gcd 認証）で全称機械証明した
（高速レーン 0415z）。機械証明は ℝ 上の failure 集合を
**[a₁, b₁] ∪ [a₂, b₂]**（両区間とも閉）として正確に確定した。
k=4 の (1, β₄] ∪ [γ₄, δ₄] と対照して、区間 1 の t = 1 端（c → 0 退化）
が消え（k=3 型への回帰）、領域個数は 2 のまま（増加停止）。

### 完全 W/D 地図（新規）

52 ピース・51 境界・有理ブレークポイント 0（k=4 は 31/30）。
tie はちょうと 6 境界 {a₁, σ₁, b₁, a₂, σ₂, b₂}。構造境界センサス
（同セッション追補 K5FACTOR により gcd レベルで認証済み・
51 境界 × 8 構造多項式の全ペアを gcd 共有根で完全判定）:
√3・1+√2・2+√3 は k=3/k=4 地図から再出現、σ₄(k=4) と O8 の 2 根
も境界として出現（因子継承の実証）、2+√7 は新顔。
O8 の 2 根には閉形式がある（O8 = q₊·q₋ と既約分解される）:
σ₁ = (√2−1)+√(4−2√2) ≈ 1.496605762665489（最小多項式は q₊・
b13 = k=4 の b7 と一致）、τ = (1+√2)+√(4+2√2) ≈ 5.027339492125848
（最小多項式は q₋・b43 = k=4 の b27 と一致）。この 2 根は
**双子境界**: k=4 と k=5 の両方の W/D 地図の境界である
（k=4 側では境界 7 の交差多項式が −2·O8 そのもの・境界 27 が q₋ の根を担持）。
認証済みセンサス = {13: q₊+O8, 17: √3, 24: σ₄(k=4), 27: 1+√2,
40: 2+√3, 42: 2+√7, 43: q₋+O8}、その他の全ペアは完全性 OK。

### 検証

calibration 8/8・Farey 1074 厳密点 27 failure 0 不一致（三重一致・
K2651 の K5FAREY の 27 failure と一致）・OVERLAPS 空・決定性
（walk state・verify report とも fresh 2 回 byte 一致）・
K5BOUNDS/K5ROOTS zone JSON との交差検証（BINDING 4 根）。

### 帰結

- **mod 8 無条件定理化**: m = p⁵u 族の failure ⟹ W ≡ 0 mod 8
  （K2651 付録 2 の条件つき導出の無条件化・mod 16 は不可のまま）。
- **整数符号判定式（同セッション追補・K5INTCRIT OK）**: 有理
  t = A/B の failure ⟺ 斉次化整数形式 F_a1/F_b1/F_a2/F_b2 の
  符号ベクトルが 3 値 {(+,+,−,−), (+,+,+,−), (+,−,−,−)} の
  いずれかと一致（8 区間の符号ベクトル pairwise distinctness で
  全称・掃引 B ≤ 2000 で 0 不一致・直接 brute 交差検査済み）。
  k=4 型の因数分解形は存在しない（f_a1..f_b2 は t で因数分解不可）
  が、4 形式の符号条件としての整数判定は成立。
- K5ROOTS の extra 根 3 本の所在が全称確定（3.3728 は p40 内・
  10.3374 は p50 内・1.4827 は failure 区間 1 内部で C2R 非勝者）。

### 開示

- C5 は全称機械証明により定理。T5a（モデル）は前提として引用
  （K2651 で手証明+3 重機械検証済み）。
- **整数符号判定式は付録 3 で導出済み**（K2652 の系・4 斉次化形式
  の符号条件・k=4 型の因数分解形ではない）。有理 t の判定は
  K5BOUNDS zone（Fraction 端点）との比較でも同じく厳密。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
  verdicts 不消費・11×11 空盤 UNKNOWN 不変・Lean 形式化未実施。

### 次の課題

- (★)(P3) の k=4/k=5 全称化（K2647/K2648 の k=3 枠組み・52 ピース
  地図確定で道が開いた）。
- 領域個数の一般則: k=6（m = p⁶u・|B| = 26・rung 7 本・系 Tka）で
  2 区間のままか。c → 0 退化端の failure が k=4 のみで起こる理由の
  一般化。
- PQ 族（m = pq）の 2 変数パラメータ化。
