---
id: K8401
title: "CAPS クロス除数問題 t=0 帯の階段構造: Lemma EXP-POLY (d_{a+1−j}(0) = (a+1−j)!·[(v+1)^a·φ_j(a) + v^a·γ_j(a)], deg ≤ 2j) + Lemma TIE-UNIV (連続 4j+2 点一致で全称一致に昇格・線形漸化式論法) + Theorem STAIR-T0 (d_{a+1−j}(0) < 0 ⟺ a ≥ A_j: v=2 j≤26 は A_26=197 まで、v=3 j≤9 は A_9=155 まで per-j 全称) + Corollary BAND-CHARACT (t=0 負帯 = [a+1−j*(a), a+1] を v=2 a≤200・v=3 a≤160 で engine 完全確認・全称包含は無条件) — K8400 T0-KLO pin の全称昇格と v=3 a=32 でのセンサス外挿破れの予言・確認"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, band-structure, staircase-thresholds, exponential-polynomial, stirling-numbers, linear-recurrence-universalization, taylor-basis-certificate, klo-characterization, closed-form, sign-structure, k8400-t0klo-upgrade, v3-extrapolation-break]
relations:
  - extends K8400
  - related K8389
  - related K8399
artifacts:
  - research/experiments/caps-m4row-stair-t0-20270101/README.md
  - research/experiments/caps-m4row-stair-t0-20270101/scripts/stair_pins.py
  - research/experiments/caps-m4row-stair-t0-20270101/scripts/verify_stair_t0.py
  - research/experiments/caps-m4row-stair-t0-20270101/output/stair_t0_verification.json
  - research/experiments/caps-m4row-stair-t0-20270101/MANIFEST.sha256
scope: |
  K8400 で t=0 列の帯上端 (LEAD-T0: k_hi = a+1・c_a(v) 閉形式) を確定し、
  postscript T0-KLO で v=2 の下端 k_lo の階段遷移を有限 pin
  (a=19,27,35,43,50,58) として残した。本項目はこの階段を閉形式による
  per-j 全称定理として理論化し、v=2 を j ≤ 26 (A_26 = 197)、v=3 を j ≤ 9
  (A_9 = 155) まで確定する。t=0 負の帯の下端はこれで「どの j まで下がるか」
  の完全な符号表になった。

  **Lemma EXP-POLY (全称・hand proof)**: 固定 v ≥ 2, j ≥ 0 に対し
  d_{a+1−j}(0)|(a,v) = (a+1−j)!·[(v+1)^a·φ_j(a) + v^a·γ_j(a)] と書け、
  φ_j, γ_j ∈ Q(v)[a] は a について次数 ≤ 2j。
  証明: d_k(0) = Σ_m p_m·k!·S(m,k) (Newton 差分×Stirling 恒等式)、
  k = a+1−j では m = k+ℓ' (ℓ' = 0..j) のみ。S(n+ℓ',n) は n の 2ℓ' 次多項式、
  p_{a+1−ℓ} は b^a × (a の ≤ 2ℓ 次有理関数) (等差数列の初等対称関数
  e_r(1..n) は n の 2r 次多項式)。次数 2(j−ℓ') + 2ℓ' = 2j。

  **Lemma TIE-UNIV (全称・hand proof)**: h(a) = b1^a·φ(a) + b2^a·γ(a)
  (deg ≤ D) は特性 (x−b1)^{D+1}(x−b2)^{D+1}・階数 2D+2 = 4j+2 の
  線形漸化式を満たすので、連続 4j+2 点で 0 なら以降全整数で 0。
  よって EXP-POLY のもと、閉形式と engine の一致が連続 4j+2 点
  (kit では [max(6,j), 139]) で確認できれば全 a ≥ max(6,j) で一致。

  **Theorem STAIR-T0 (per (v,j)・全称)**: v=2 j∈[1,26] / v=3 j∈[1,9]。
  整数多項式 F_j, G_j (deg = 2j), 分母 K_j が存在し
  d_{a+1−j}(0)·K_j = (a+1−j)!·(b1^a·F_j(a) + b2^a·G_j(a)) が全
  a ≥ max(6,j) で成立、かつ d_{a+1−j}(0) < 0 ⟺ a ≥ A_j。
  証明: (1) EXP-POLY + TIE-UNIV + 機械格子一致で閉形式全称成立、
  (2) a ≥ A'_j は −F_j・−G_j の A'_j 基底 Taylor 展開全係数非負・定数項正
  (両項負)、(3) 窓 [max(6,j), A'_j) は完全整数列挙。
  A'_j = A_j は 33/35 ペア、例外 (v=2,j=2): A'=11、(v=3,j=1): A'=14。
  A_j (v=2, j=1..26): 6, 6, 19, 27, 35, 43, 50, 58, 66, 73, 81, 89, 97,
  104, 112, 120, 128, 135, 143, 151, 158, 166, 174, 182, 189, 197。
  A_j (v=3, j=1..9): 6, 32, 50, 67, 85, 102, 120, 137, 155。

  **Corollary BAND-CHARACT**: j*(a) = max{j ≤ jmax: A_j ≤ a} として
  (全称, a ≥ 6): t=0 負帯 ⊇ [a+1−j*(a), a+1] (c_a(v) < 0 + STAIR-T0)。
  (engine 完全確認, 有限): v=2 a∈[6,200] / v=3 a∈[6,160] の全盤面で
  帯はちょうど [a+1−j*(a), a+1]・連続・k_hi = a+1。
  等号の全称化は未 pin の j > jmax に依存 (A_j の j 単調性は j ≤ jmax で確認)。

  **K8400 からの昇格・新規**: T0-KLO pin (19,27,35,43,50,58) は全称定理に
  昇格。T0-LO-V2 (d_{a−1}(0)<0 on (a,2), a≤20) → 全 a ≥ 6。
  T0-LO-V3 (新規): d_{a−1}(0)<0 on (a,3) ⟺ a ≥ 32。K8400 センサス
  「v=3: k_lo=a (a≤30)」の外挿は a=32 で破れる (予言→engine 確認)。
  d_a(0)<0 on (a,2),(a,3) は全 a ≥ 6 (j=1)。

  **観測 (STAIR-GAPS・有限)**: v=2 ギャップはほぼ周期 8・7 が散発
  (j=7,10,14,17,21,25、初回 13 at j=3、j=2 は 0)。v=3 は初回 26 のあと
  18/17 交互。A_j/j は緩やかに増加 (v=2: 7.58@j=26 / v=3: 17.2@j=9)。
  ギャップの周期性は観測としてのみ主張 (定理化は未解決)。

evidence: |
  検証 kit research/experiments/caps-m4row-stair-t0-20270101/
  (README.md + scripts/stair_pins.py (pin 済み F_j/G_j/K_j/A_j/A'_j 35
  ペア・完全整数係数) + scripts/verify_stair_t0.py +
  output/stair_t0_verification.json + MANIFEST.sha256):
  6ゲート 12,345チェック ALL PASS (~92秒)・決定論的 (byte-identical 再実行
  md5 一致確認)・stdlib のみ・完全数・fail-closed。
  G1-REG 685 (engine 回帰: LEAD-T0 恒等式・c_a(2)/c_a(3) 閉形式 a≤200・
  d_k≡0 (k≥a+2)・盤面恒等式) / G2-FORMTIE 5034 (35ペア全てで恒等式を
  連続格子 [max(6,j),139] ≥ 4j+2 点 + sparse a≤200 で完全一致・
  deg=2j) / G3-CERT 1759 (Taylor 基底証明書) / G4-DIRECT 2985 (窓の
  完全列挙) / G5-BAND 1849 (v=2 a≤200・v=3 a≤160 の engine 全数で
  k_lo = a+1−j*(a)・帯頂点負・a≤60 は帯内連続性) / G6-MONO 33。
  捏造テスト: A_26 を 197→196 に改変した pins で G4-DIRECT が即 FAIL・
  exit 1・出力 JSON が FAIL ステータス (fail-closed 確認済み)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Lemma EXP-POLY と Lemma TIE-UNIV は hand proof 付き全称 (標準的事実:
  Stirling 恒等式・S(n+ℓ,n) の多項式性・等差数列の初等対称関数の次数・
  線形漸化式の初期値一意性)。Theorem STAIR-T0 はこの 2 補題の上に
  機械検証 (格子一致・証明書・完全列挙) を載せた per-j 全称定理。
  Corollary BAND-CHARACT は包含方向が全称・等号は engine 窓
  (v=2 a≤200, v=3 a≤160) の有限完全確認であり、全称等号は主張しない
  (未 pin の j > jmax 依存を明示)。STAIR-GAPS は観測。
  verdicts は不消費。全行 adoption-pending scratch。
  WIN/LOSS 判定は chain owner 専権。

## 2027-01-01 1155z ステータス更新 (K8443/K8444 による)

1. **STAIR-GAPS 観測は解決**: Proposition FRONTIER-STAIR (K8443) と
   K8442 の v=2 剰余則により、v=2 階段ギャップの散発 7 は剰余クラス構造
   と確定した: 7-ギャップは (i−1) ≡ 2, 6 (mod 7) に正確に位置し
   (各 7 ブロックに 2 個)、バンプ窓 i ∈ [17,52] では ≡2 クラスが
   +1 シフトして (i−1) ≡ 3 に現れる。i ≤ 26 の位置は 7, 10, 14, 18,
   21, 25 — 本文観測の「j=17」は j=18 の誤記 (pin 済み A_17 − A_16 =
   128 − 120 = 8 が 7-ギャップでないことから確定)。剰余クラス則自体は
   有限センサス (K8442 j≤150・K8444 j≤75) であり、全称昇格は
   K8442 法則の証明待ち。
2. **A_j(2) の有限拡張**: K8444 の独立センサスで j ≤ 75 まで直接確認、
   K8442 法則の階段変換 (K8443 系 3: A_i(2) = (54(i−1)+e_{(i−1) mod 7})/7)
   で j ≤ 151 まで有限確定。LAW-COLA (A_{7m−1} = 54m−11・
   A_{7m} = 54m−4、m ≤ 10) は e 表の系。v=1 階段 A_j(1) も初抽出
   (K8444: j ≤ 65・閉形式 ⌈13(j−1)/3⌉+j は j ∈ [6,65] で 60/60)。
3. **BAND-CHARACT 等号の拡張**: K8444 の全盤面センサスで v=1 (a ≤ 345)・
   v=2 (a ≤ 575)・v=3 (a ≤ 405)・v=4 (a ≤ 450) の全 1,755 盤面で
   等号 (帯 = ちょうど [a+1−j*(a), a+1]・連続) を確認。v=4 は
   負セルが a ∈ [6,17] のみで j* ≤ 1 (A_1(4) = 6)。
