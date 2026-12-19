---
id: K2650
title: "定理 C4（k=4 failure 判定の全称機械証明: t ∈ (1, β₄] ∪ [γ₄, δ₄]・ℝ版は閉区間で境界は tie・ℚ版は K2649 の整数判定式と厳密同値・W/D 完全地図は 31 ピース・境界 30 個すべて無理数・tie は {β₄, γ₄, σ₄, δ₄} のみ・√3・1+√2・2+√3 が k=3 と共通の構造境界として再出現・K2649 の β₄・σ₄ float を訂正）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- machine-proof
- eps1
aliases:
- THEOREM C4 (universal, machine proof, 0312z): for m = p^4*u (K2649 hypotheses), a k=4 class FAILS (D = W) iff t = A/B lies in (1, beta4] union [gamma4, delta4] as REAL intervals (closed: at the boundary points themselves W = D holds, a "tie"); since all four boundary values beta4, gamma4, sigma4, delta4 are irrational (Sturm-certified, 0 rational roots), for rational t (all actual units) the criterion is t in (1, beta4) union (gamma4, delta4), EXACTLY equivalent to K2649's integer criterion (P > 0 and Q < 0) or (Q > 0 and R < 0) with s = t^2, P = 9s^3-53s^2+59s-7, Q = 5s^2-22s+5, R = s^2-5s+2 (sign-table machine-certified). On failure W = D = 2|x4| on (1, beta4) and on (gamma4, sigma4), W = D = 2x3 on (sigma4, delta4), where sigma4 = 2.0765213965723364... is the |x3| = |x4| switch (unique root in (2,3) of 7t^6-35t^4+21t^2-1; x3+x4 = 2t*(7t^6-35t^4+21t^2-1) certified as a polynomial identity). Winners {0, +-x2, +-x4} (interval 1), {0, +-x3, +-x4} (interval 2), y-coordinates same-sign (brute_winners)
- COMPLETE W/D MAP (k=4, machine): W(t) and D(t) are piecewise polynomial with exactly 31 pieces and 30 boundaries, all irrational (0 rational breakpoints; walk-state.json machine-readable, verify-report.txt human-readable). Boundary polys of b0/b11/b13 match K2649's crossing polynomials C_beta = 2t(9t^6-53t^4+59t^2-7), C_gamma = 4t(t^2-1)(5t^4-22t^2+5), C_delta = -8t(t^2+1)(t^4-5t^2+2) coefficient-exactly up to sign; b12's bpoly = -2(x3+x4)
- STRUCTURAL BOUNDARIES (recurring across k): b9 = sqrt(3) (t^2-3, sign switch of x3), b16 = 1+sqrt(2) (t^2-2t-1, factor of H2's t^4-6t^2+1), b22 = 2+sqrt(3) (t^2-4t+1, factor of H3's t^4-14t^2+1) — the same three values appear as boundaries in BOTH the k=3 map (K2645/K2646: rho5, rho8, rho12) and the k=4 map; rung parameter polynomials supply boundaries k-independently through their factor structure
- TIE CHARACTERIZATION (new vs k=3 kit): ties (W = D exactly at a boundary point) occur at EXACTLY the 4 boundaries {beta4, gamma4, sigma4, delta4} (gcd(wA-dA, zpoly) certification on both sides); the gap = D-W of every non-failure piece has NO root in the piece proper nor in the adjacent claim-side half-zones (Sturm), which upgrades the failure set from "open intervals, boundaries unclassified" to exact closed intervals on R — a methodological strengthening over the c3 kit (explicit no-tie certification)
- CORRECTIONS to K2649: beta4 float is 1.1388902644450947 (K2649's 1.138890264606 is wrong: f_beta(that value) = -1.2e-8 != 0; polynomial definitions unchanged and correct); sigma4 float is 2.0765213965723364 (K2649's approx 2.0768 was coarse)
- VERIFICATION (decisive): calibrate 33/33 (model brute vs integer T4a brute, 8 points inside interval 1); Farey sweep 1074 exact points (B <= 24, A <= 7B): 47 failures, 0 mismatches (triple agreement piece map vs brute vs integer criterion); determinism: 2 fresh runs byte-identical (verify-report.json sha256 69fa0fcb...); OVERLAPS audit empty; bndcheck independent audit of the 7 structural boundaries (factorization + in-zone root by sign change + K2649 crossing-poly coefficient match) BNDCHECK OK
relations:
- type: depends_on
  target: K2649
  note: T4a の 22 点モデル・パラメータ化（スケール uB⁸ で x₁^s = 2t(t²+1)³, x₂^s = 4t(t²−1)(t²+1)², x₃^s = 2t(t²+1)(3t²−1)(t²−3), x₄^s = 8t(t²−1)(t⁴−6t²+1)）と C4 のステートメント・整数判定式・交差多項式を引用。本項目は K2649 の C4 を conjecture から theorem に格上げし、float 2 点を訂正
- type: depends_on
  target: K2643
  note: 記号（W/D/gap/failure・(★)・(P3)）と R0（gap ≥ 0・拡張パス検証の健全性）を引用
- type: related
  target: K2645
  note: C3 機械証明との対照。方式は同一（セル完全列挙・拡張パス）だが gap 根排除による明示的 no-tie 認証を追加し、ℝ 上の failure 集合を閉区間として確定。k=3 の 14 区分に対し k=4 は 31 ピース・failure 領域は非連結 2 区間
- type: related
  target: K2647
  note: 次の課題 (★)(P3) の k=4 全称化は C4 の機械証明を前提とする（K2647/K2648 の k=3 枠組みを k=4 に適用する道が開けた）
artifacts:
- path: research/experiments/c4-proof-0312z-20261219/proof.md
  role: proof
  note: 定理の主張（ℝ 版・ℚ 版・整数判定式）・前提・方法（gap 根排除の強化）・境界表 30 個・tie 特徴づけ・検証・エピステミック状態
- path: research/experiments/c4-proof-0312z-20261219/scripts/c4core.py
  role: proof
  note: 証明コア（符号つき 14 点モデル・5 点部分集合全列挙・原子・拡張パス）
- path: research/experiments/c4-proof-0312z-20261219/scripts/c4run.py
  role: enumeration
  note: ウォークドライバー（31 ピース・30 境界の主張発見・決定的）
- path: research/experiments/c4-proof-0312z-20261219/scripts/c4verify.py
  role: proof
  note: 拡張パス検証（全 assertion PASS・gap 根排除・境界 gcd 認証・決定的・fresh 2 回 byte 一致）
- path: research/experiments/c4-proof-0312z-20261219/scripts/calibrate.py
  role: verification
  note: モデル brute vs 整数 T4a brute の calibration（33/33・区間 1 の 8 点を含む）
- path: research/experiments/c4-proof-0312z-20261219/scripts/k4map_shim.py
  role: enumeration
  note: K2649 k4map の isfail/WD 再利用 shim
- path: research/experiments/c4-proof-0312z-20261219/scripts/bndcheck.py
  role: verification
  note: 境界同定の独立監査（7 構造境界の因子分解・zone 内根・K2649 交差多項式の係数一致・BNDCHECK OK）
- path: research/experiments/c4-proof-0312z-20261219/scripts/poly.py
  role: proof
  note: 分数係数多項式機械（Sturm 根分離・c3 キットと同一・無変更）
- path: research/experiments/c4-proof-0312z-20261219/outputs/walk-state.json
  role: evidence
  note: 31 ピース・30 境界の機械可読主張（w/d 多項式・failure フラグ・zone）
- path: research/experiments/c4-proof-0312z-20261219/outputs/walk-log.txt
  role: evidence
  note: ウォークログ
- path: research/experiments/c4-proof-0312z-20261219/outputs/verify-report.json
  role: evidence
  note: 検証報告（全 assertion PASS・sha256 69fa0fcb…・決定性確認済み）
- path: research/experiments/c4-proof-0312z-20261219/outputs/verify-report.txt
  role: evidence
  note: 人間可読検証報告
- path: research/experiments/c4-proof-0312z-20261219/outputs/calibrate-log.txt
  role: evidence
  note: calibration ログ（33/33）
- path: research/experiments/c4-proof-0312z-20261219/outputs/bndcheck-log.txt
  role: evidence
  note: 独立監査ログ（BNDCHECK OK）
- path: research/experiments/c4-proof-0312z-20261219/README.md
  role: doc
  note: キット概要・再現手順・エピステミックな位置づけ
- path: research/experiments/c4-proof-0312z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全ファイルの sha256（poly.py は c3 キットと同一 3f846651…）
---

## 定理 C4（k=4 プログラム・K2649 の C4 を昇格）

### 背景

K2649（高速レーン 0130z）で予想 C4 として提示された k=4 failure 判定
「t ∈ (1, β₄) ∪ (γ₄, δ₄)」を、C3 と同一の方式（セル完全列挙・
拡張パス検証）で全称機械証明した（高速レーン 0312z）。機械証明は
ℝ 上の failure 集合を閉区間 (1, β₄] ∪ [γ₄, δ₄] として正確に確定し、
ℚ（= 実際のユニット）では K2649 の整数判定式と厳密同値であることを
示した。k=4 は failure 領域が非連結になる最初のケース（K2649 で
有限検証により予想・本証明で全称確定）。

### 方法（c3 キットからの強化）

- 31 ピース・30 境界・有理ブレークポイント 0。各ピースの主張を
  拡張パス（piece proper + 隣接 zone の主張側半開区間）で検証。
- **gap 根排除**: 非 failure ピースの gap = D − W の根を Sturm で
  piece proper と隣接 zone 側別に排除。これにより tie が境界点以外で
  発生しないことが明示的に認証され、failure 集合の開閉が確定
  （c3 キットにはない強化）。
- **境界 gcd 認証**: tie はちょうど {β₄, γ₄, σ₄, δ₄} の 4 境界でのみ
  発生（両側 claim の gcd(wA−dA, zpoly) で認証）。
- 決定性: verify-report.json は fresh 実行 2 回で byte 一致。

### 構造の発見

- σ₄（|x₃| = |x₄| 交代点）は failure 区間 2 の内部境界で、
  両側とも failure だが値が 2|x₄| から 2x₃ に交代。
- √3・1+√2・2+√3 が k=3 の W/D 地図と共通の境界として再出現。
  rung パラメータ多項式の因子（x₃ ∝ t²−3・H₂ の t⁴−6t²+1・
  H₃ の t⁴−14t²+1）に由来し、k によらず境界を供給する構造。
- K2649 の交差多項式 C_beta/C_gamma/C_delta は本証明の境界 b₀/b₁₁/b₁₃
  の bpoly と符号を除き係数一致（bndcheck.py で認証）。

### K2649 への訂正

β₄ float 1.138890264606 → 1.1388902644450947（f_β(旧値) = −1.2×10⁻⁸）、
σ₄ float ≈2.0768 → 2.0765213965723364。多項式定義は不変・正しい。

### 検証

calibrate 33/33（区間 1 の 8 点を含む）・Farey sweep 1074 厳密点
（B ≤ 24, A ≤ 7B）47 failure 0 不一致（三重一致）・OVERLAPS 監査空・
bndcheck 独立監査 OK・決定性 byte 一致。

### 開示

- C4 は全称機械証明により定理となった。ただし T4a（モデルの正しさ）は
  前提として引用（K2649 で手証明+機械検証済み）。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
  verdicts 不消費・11×11 空盤 UNKNOWN 不変・Lean 形式化未実施。

### 次の課題

- (★)(P3) の k=4 全称化（K2647/K2648 の k=3 枠組みを適用）。
- C5（k=5・22 点・rung 6 本）の failure 領域導出。k=2 非有界 →
  k=3 有界 1 区間 → k=4 有界 2 区間の trend が k=5 でどう続くか
  （3 区間? 領域個数の一般則?）。
- PQ 族（m = pq）の 2 変数パラメータ化。
