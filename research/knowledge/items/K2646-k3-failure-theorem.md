---
id: K2646
title: "定理 C3（k=3 failure ⟺ t ∈ (α, β)・全称機械証明）+ k=3 完全 W/D 地図（14 区分・13 無理境界の区分多項式）: failure 上 W = D = 2max(x2, |x3|)・有理ブレークポイント 0・float 地図の 2.414977 境界はアーティファクトと確定"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- THEOREM C3 (universal machine proof, 0110z, proves conjecture C3 of K2645): for every k=3 class (m = p^3*u) with t = A/B > 1, W(t) (min axis-span over the 2002 five-point subsets) and D(t) (45-degree rotated span) are given exactly by a 14-piece polynomial map with 13 irrational boundaries (each certified as the unique root in a Sturm-isolated zone of the adjacent-claims difference, no rational roots, zones disjoint and sorted); failure (D = W) holds iff t in (alpha, beta), alpha = unique root in (1, 1.5) of t^5+6t^4+2t^3-20t^2+t+6 (= 1.342923082...), beta = sqrt(1+2*sqrt(3)/3) (= 1.467889825...); on failure W = D = 2*max(x2, |x3|): = -2*x3_signed on (alpha, mid), = 2*x2 on (mid, beta), mid = sqrt(1+2*sqrt(5)/5); the K2645 integer criterion (2max <= min(H0+H1, x1+x3)) follows for all rational t
- METHOD (complete cell enumeration, 0110z, 8.3 s deterministic): sign-flip invariance (each (x_i, H_i) occurs with all 4 sign combinations, so one signed-polynomial model covers all t > 1 without absolute-value case splits); claims discovered by exact brute force at 3 rational samples per piece (unique candidates on all 14 pieces); 463 check atoms per claim (42 col-diffs + 56 y-diffs + 182 u-diffs + 182 v-diffs minus claim, plus gap) Sturm-isolated into sign-constant cells; zero rational roots among all atoms in all cores; each cell checked against all 2002 subsets (lower bound span >= w via pair-bitmask, winner span = w exists, same for D, gap sign); boundary zones verified one-sided under both adjacent claims with clean pass/fail split (max passed < min failed); tail (22, inf) by Cauchy bound + single check; final certification by gcd(bpoly, boundary polynomial) = nonconstant for alpha/mid/beta
- CORRECTION (to the 0010z float map): the apparent boundary at 2.414977... was a relative-tolerance artifact: x1+x3_signed and the true D-polynomial 4t(t^4+4t^3-6t^2-4t+1) on (1+sqrt(2), 2.850) differ by 4t(t^2-2t-1)^2 which has a DOUBLE root at 1+sqrt(2); the exact piece count is 14 (13 boundaries); the W-side 2.414977 boundary was likewise an artifact (H0 = x2 exactly at 1+sqrt(2), triple tie)
- INDEPENDENT REPROOF + FULL CROSS-VERIFICATION (0040z session, kit c3-indep-reproof-0040z-20261219): the same theorem was re-proved by a fully independent implementation (region menus discovered by dense rational scan; order/clique/gap atoms over pools of 7 x-values / 8 y-values / 14 u-values; 7 regions bounded by alpha/mid/beta/sqrt3/1+sqrt2/2+sqrt3, Sturm-certified; 62 sign-constant cells including internal breakpoints that do not change winners; per-cell exact 2002-subset brute + clique sign-constancy + exhibit + gap sign; R7 tail by Cauchy bound; byte-identical reruns). k3cross.py certifies that the two proofs agree exactly: (X1) all 14 piece claims (w_k, d_k) equal the independent pure-integer brute W/D at 4 rational samples per piece (56 points); (X2) all 13 bpoly_j are atoms of the independent atom set up to a scalar, each with exactly one root in its zone; (X3) all 62 cells' (W, D) equal the piece claims, i.e. the 62-cell decomposition is a certified refinement of the 14-piece map. Additional integer-path verification (k3check.py): element-wise T3a calibration at 185 class units (p <= 400, u in {1,3,7,11,19}) with brute W/D menu match and failure iff region in {R2,R3}; 62-cell value/winner/gap re-check; Farey sweep of 36,511 rationals (b <= 64, t in (1,30])
relations:
- type: proves
  target: K2645
  note: K2645 内の予想 C3（failure ⟺ 2max ≤ min(H0+H1, x1+x3) ⟺ t ∈ (α, β)）を全称機械証明で定理化。T3a 自体は 0010z で別個に証明済み
- type: depends_on
  target: K2645
  note: T3a の 14 点パラメータ化（x1..x3・H0..H3・t = A/B）と W/D/gap/failure の定義を引用
- type: related
  target: K2644
  note: 定理 F（k=2・非有界 failure t > 2+√5）と対照的に k=3 の failure は有界区間 (α, β) に集中。failchar 方式（セル完全列挙）の k=3 適用が完結
artifacts:
- path: research/experiments/c3-proof-0110z-20261219/proof.md
  role: proof
  note: 定理の正確な主張・14 区分主張表・13 境界認証表・証明構造 Step 0–8・エピステミック状態
- path: research/experiments/c3-proof-0110z-20261219/scripts/c3core.py
  role: proof
  note: 証明コア（符号つきモデル・2002 部分集合ビットマスク検査・原子 463 本・セル構成・zone dyadic）
- path: research/experiments/c3-proof-0110z-20261219/scripts/c3run.py
  role: proof
  note: ドライバー（主張発見→境界認証→全検証→最終認証・PROOF COMPLETE 判定・決定的）
- path: research/experiments/c3-proof-0110z-20261219/scripts/poly.py
  role: proof
  note: 分数係数多項式機械（Sturm 根分離・k3-prelim kit と同一・無変更）
- path: research/experiments/c3-proof-0110z-20261219/scripts/indep.py
  role: verification
  note: 独立整合（ランダム既約分数 249 点・分母 ≤ 10⁶・主張予測 vs 総当たり brute・0 不一致）
- path: research/experiments/c3-proof-0110z-20261219/outputs/c3run_report.json
  role: data
  note: 実行報告（主張 14 区分・境界 13 zone・違反 0・有理 BP 0・sweep 0 不一致）
- path: research/experiments/c3-proof-0110z-20261219/outputs/run-log.txt
  role: data
  note: 全実行ログ（決定的・末尾 PROOF COMPLETE）
- path: research/experiments/c3-proof-0110z-20261219/outputs/indep_check.json
  role: data
  note: 独立チェック結果（249/249・0 bad）
- path: research/experiments/c3-proof-0110z-20261219/MANIFEST-sha256.txt
  role: data
  note: kit 全 10 ファイルの sha256
- path: research/experiments/c3-indep-reproof-0040z-20261219/proof.md
  role: proof
  note: 独立再証明の主張（7 リージョン閉形式メニュー表）・証明アーキテクチャ（順序/クリーク/ギャップ原子・62 セル）・相互検証・限界
- path: research/experiments/c3-indep-reproof-0040z-20261219/scripts/k3prove.py
  role: proof
  note: 独立本体証明器（7 リージョン 62 セル・決定性確認済み）
- path: research/experiments/c3-indep-reproof-0040z-20261219/scripts/k3cross.py
  role: verification
  note: 2 証明の完全相互検証（X1 区分主張 56 点・X2 13 境界=原子・X3 62 セル=区分の細分）
- path: research/experiments/c3-indep-reproof-0040z-20261219/scripts/k3check.py
  role: verification
  note: 純整数独立検証（partA 実現点キャリブレーション 185 単位・partB 62 セル再検証・partC Farey 36,511 点）
- path: research/experiments/c3-indep-reproof-0040z-20261219/outputs/winner_map.txt
  role: data
  note: 62 セルの W/D 勝者交代の t 順序列（14 区分地図の細分）
- path: research/experiments/c3-indep-reproof-0040z-20261219/outputs/cross_log.txt
  role: data
  note: 相互検証ログ（X1/X2/X3 全 PASS）
- path: research/experiments/c3-indep-reproof-0040z-20261219/outputs/check_log.txt
  role: data
  note: 独立検証ログ（partA/B/C 全 PASS）
- path: research/experiments/c3-indep-reproof-0040z-20261219/MANIFEST-sha256
  role: data
  note: kit 全ファイルの sha256（0040z push 時点 25 ファイル→K2647 追加分を含め 28）
- path: research/log/2026-12-19-c3-indep-reproof-0040z.md
  role: log
  note: 0040z セッション記録（並走 0110z との衝突と解決・独立再証明・相互検証・次回レジューム）
- path: research/log/2026-12-19-c3-proof-0110z.md
  role: log
  note: セッション記録（C3 機械証明完成・出版・次回レジューム）
---

## 命題

**定理 C3（全称・機械証明）**: k=3 クラス（m = p³u・記号は K2645）の
任意のユニットについて t = A/B > 1 とおくと:

1. W(t)・D(t) は 14 区分の区分多項式（スケール uB⁶・表は kit proof.md）。
   境界は 13 個の無理数で、各々は隣接主張差多項式の唯一根として
   Sturm 認証（有理根なし・zone 幅 < 10⁻⁹・整列）。
2. D = W ⟺ t ∈ (α, β)。α = t⁵+6t⁴+2t³−20t²+t+6 の (1, 1.5) 唯一根、
   β = √(1+2√3/3)。failure 上 W = D = 2max(x₂, |x₃|)
   （(α, mid) で −2x₃^s、(mid, β) で 2x₂・mid = √(1+2√5/5)）。
3. K2645 の整数判定 2max(x₂,x₃) ≤ min(H₀+H₁, x₁+x₃) ⟺ failure が
   全称で従う。

## 対象範囲

すべての k=3 クラス（m = p³u・p・u 上限なし・全有理 t > 1）。
証明は構成的（セル完全列挙・Sturm 根分離）で、有限実験による
経験則ではない。決定的・byte-identical 再実行可能（8.3 秒）。

## 現在の根拠

- セル完全列挙機械証明（kit c3-proof-0110z）: 各セルで 2002 部分集合
  すべての下界・達成・gap を厳密検査。全コア・全 zone 片側・tail で
  違反 0。有理ブレークポイント 0。failure 主張は区分 1, 2 のみ。
- 境界認証: bpoly₁ = 2t·quintic（gcd = quintic）、bpoly₂ = −4t(5t⁴−10t²+1)、
  bpoly₃ = 4t(3t⁴−6t²−1)。α・mid・β がそれぞれ正しい多項式の根である
  ことを gcd 非自明性で認証。
- 独立整合: B ≤ 24 全既約分数（約 1300 点）+ ランダム 249 点
  （分母 ≤ 10⁶）で主張予測と総当たり brute が完全一致、
  gap 挙動も完全一致。前段の 2549 ユニット検証とも整合。

- 独立再証明・相互検証（kit c3-indep-reproof-0040z）: 異なるアーキテクチャ
  （領域メニュー+クリーク/ギャップ原子・7 リージョン 62 セル）による
  再証明が同じ結論に到達し、k3cross.py が 2 証明の完全一致を認証
  （14 区分主張 56 点全一致・13 境界=本 kit 原子・62 セル=14 区分の細分）。
  k3check.py は 185 実現単位の T3a 要素ごとキャリブレーションと
  Farey 36,511 点でも全一致を確認。
## 限界

- W/D のゲーム意味論（軸 span・45° 対角 span・failure = D = W）は
  K2643/K2644/K2645 の枠組みを継承（本項目では再証明しない）。
- Lean 形式化は未実施。check.py/build.py 未実施（repo checkout なし・
  慣例開示）。verdicts 不消費・11×11 空盤 UNKNOWN 不変。
- k ≥ 4・PQ 族（m = pq）への同方式の拡張は未実施（点数増加で
  原子数が増えるが方式はそのまま適用可能）。
