---
id: K2535
title: "曲線タイプ別分割計数必要条件: 直線 ≤ n・円 ≤ K_P(n) の別キャップで s_n ≥ LB''(n) ~ 1.109·n^{4/9}（LB' の n^{1/3} から漸近改善・M(n)=n 不使用の無条件版）・up-set 表 N_k 全 29 行改善（N_12: 163→140・N_40: 9137→2962）・k=48 まで拡張"
kind: theorem
status: proved
topics:
- maximal-safe
- minimum-maximal-size
- counting-bound
- curve-size-census
- geometry
- universal-theorem
aliases:
- curve type split counting condition lines n circles K_P(n)
- collinear triple count L <= floor(k(k-1)/6) Steiner tight
- LB double prime 1.109 n^{4/9}
- up-set table N_k improvement all 29 rows
- unconditional s_n lower bound without M(n)=n
relations:
- type: extends
  target: K2478
  note: 充填議論を曲線タイプ別に精密化: K2478 は全曲線を M(n) 一括キャップ（LB' ~ 1.817n^{1/3}・M(n)=n が必要）。本項は直線 ≤ n（自明）・円 ≤ K_P(n)（K2534・全 n ≥ 3）で別キャップし、共線 3 点組 L ≤ ⌊k(k−1)/6⌋（3L ≤ C(k,2)・Steiner tight）の分割で漸近改善。capC = n に置くと K2478 に厳密帰着し、公刊 up-set 表 26 行と完全一致を機械確認
- type: extends
  target: K2534
  note: 円キャップ maxCircle(n) ≤ K_P(n)（Barbier 予算 × 原始方向接頭和・全 n ≥ 3）の計数への初適用。K_P(n) ~ 4.390n^{2/3} と C(k,3) ~ k³/6 の釣り合わせで LB'' ~ 1.109n^{4/9}。K_P の更なる低下は LB'' に直接波及
- type: extends
  target: K2533
  note: up-set 表 N_k（k=12..40）を全 29 行改善（N_12: 163→140・N_20: 967→545・N_32: 4493→1737・N_40: 9137→2962）し k=48 まで拡張（N_48 = 4557）。LB'' ≥ LB' は K_P(n) ≤ n−1 と正確に同期（n ≥ 89 で改善・[17,88] では非改善）
- type: related
  target: K1920
  note: 充填議論（定理C・F3）の構造は K1920 → K2478 と同一。本項の改良はキャップの精度のみ
artifacts:
- path: research/experiments/sn-curvecap-split-1650z-20261216/scripts/sn_curvecap_split.js
  role: verifier
  note: 11 チェック（π≤355/113・B = 204835/46104 = 4.442889987853…・原始ベクトル 2344 本と Möbius 交叉・K_P(n) ≤ n−1 全数 [89,5000] と K2534 交叉（K_P(90)=89・K_P(664)=335）・Lmax 健全性・capC=n 帰着で K2533 表 26 行完全一致・LB''/LB' 順序同期・up-set 表 29 行改善・漸近実測 LB''/n^{4/9}→1.11・変異 2 点 kill）。BigInt 有理数・決定論的・約 40 秒
- path: research/experiments/sn-curvecap-split-1650z-20261216/output/log.json
  role: data
  note: 全検査結果（allPass=true・11 checks・3 回実行で内容一致）
- path: research/experiments/sn-curvecap-split-1650z-20261216/README.md
  role: documentation
  note: 定理と証明全文（K2478 充填議論の精密化・L ≤ ⌊k(k−1)/6⌋ の Steiner タイト性）・改善表・決定行の例（N_12 = 140: R''(140,11) = 19077 < 19589）
scope: 標準 n×n 整数格子盤（n ≥ 3）。定理は全称命題で、有限実験・センサスに依存しない。LB'' は M(n) = n を一切使用しない（直線 ≤ n は自明・円 ≤ K_P(n) は K2534 が全 n で保証）。解析的入力は π ≤ 355/113・√2 ≤ 577/408 のみ
evidence: universal_elementary_proof_with_exact_rational_machine_verification_of_the_curve_type_split_counting_bound_and_upset_table
---

# 曲線タイプ別分割計数必要条件

## 定義

K2478/K2482/K2533 と同一の設定（M(n)・maxCircle(n)・s_n = 極大安全集合の最小サイズ）。
**K_P(n)** := max{k : P_hi(k) ≤ B(n−1)}（K2534・maxCircle(n) ≤ K_P(n) は全 n ≥ 3 で
成立・B = π√2 ≤ 204835/46104・P は K2533 の原始方向接頭和）。
**L** := 極大安全集合 S の共線 3 点組の数（安全性より「石をちょうど 3 個載せる直線」の
本数に等しい）。

## 主定理（全称・証明つき）

**k ≥ 4 の極大安全集合が n×n 盤（n ≥ 3）に存在するなら**

  n² − k ≤ L·(n−3) + (C(k,3) − L)·(maxCircle(n) − 3) ≤ R''(n,k) :=
  ⌊k(k−1)/6⌋·(n−3) + (C(k,3) − ⌊k(k−1)/6⌋)·(K_P(n) − 3)。

**よって n² − k > R''(n,k) なら size-k の極大安全集合は存在せず、
s_n ≥ LB''(n) := min{k ≥ 4 : n² − k ≤ R''(n,k)} が M(n) = n 不使用で成立する。**

### 証明

K2478 の充填議論の精密化。安全性より任意のリッチ曲線の石数 ≤ 3。極大性（K1920 F3）より
各非石点は「ちょうど 3 石を載せるリッチ曲線」上にある。C(k,3) 個の 3 点組はそれぞれ
相異なる曲線を定め（2 つの 3 点組が同一曲線を定めれば和集合の 4 石で不安全）、各曲線の
石数はちょうど 3。**共線 3 点組は直線**（3 共線点を通る円は存在しない・格子点数 ≤ n）を
定め、**非共線 3 点組は円**（格子点数 ≤ maxCircle(n) ≤ K_P(n)）を定める。各曲線の
非石被覆数は |C ∩ grid| − 3。合計して第 1 不等式。
L の上界: 石をちょうど 3 個載せる各直線は 3 つの石対を含み、各石対は恰好一つの直線上に
あるので 3L ≤ C(k,2)、すなわち L ≤ ⌊k(k−1)/6⌋（Steiner triple system で達成可能・
タイト）。maxCircle(n) ≤ K_P(n)（K2534）で第 2 不等式。∎

**漸近**: K_P(n) ~ 4.390·n^{2/3}（K2534）と C(k,3) ~ k³/6 の釣り合わせで
**LB''(n) ~ 1.109·n^{4/9}**（直線項 (k²/6)n ~ n^{17/9} は低次）。K2478 の
LB'(n) ~ (6n)^{1/3} = 1.817·n^{1/3} からの冪の改善。実測: LB''/n^{4/9} → 1.11
（n = 5000: 1.1136・n = 10000: 1.1166）・LB''/LB' 比は 1.19 (n=500) → 1.63 (n=10000) と単調増大。

## 系: up-set 表の改善（全 29 行・k = 12..40）

N_k* := min{n ≥ 17 : max(LB'(n), LB''(n)) ≥ k}（走査 n ∈ [17, 10000]）:

12→**140**（旧 163）・13→**175**（218）・14→**215**（284）・15→**258**（362）・
16→**307**（453）・17→**359**（558）・18→**416**（678）・19→**478**（814）・
20→**545**（967）・21→**615**（1138）・22→**692**（1328）・23→**774**（1538）・
24→**860**（1769）・25→**952**（2022）・26→**1049**（2298）・27→**1151**（2598）・
28→**1257**（2923）・29→**1369**（3274）・30→**1486**（3652）・31→**1609**（4058）・
32→**1737**（4493）・33→**1870**（4958）・34→**2009**（5454）・35→**2153**（5982）・
36→**2304**（6543）・37→**2459**（7138）・38→**2621**（7768）・39→**2788**（8434）・
40→**2962**（9137）。k = 41..48 にも拡張: 41→3140・42→3325・43→3516・44→3711・
45→3915・46→4123・47→4337・48→4557。

決定行の例（N_12 = 140）: K_P(140) = 119・R''(140, 11) = 18·137 + 147·116 = 19077 <
19589 = 140²−11（size-11 排除）・R''(140, 12) = 22·137 + 198·116 = 25718 ≥ 19588
（size-12 は排除されず）。

## 検証（11 チェック・allPass・3 回内容一致）

- capC = n への帰着で LB' を再構成し K2533 公刊 up-set 表 26 行と完全一致（CHK-K2478-CROSS）。
- LB'' ≥ LB'（n ∈ [89, 5000] 全数）・LB'' ≤ LB'（[17,88]）— K_P(n) ≤ n−1 と正確に同期。
- K_P(n) ≤ n−1 を n ∈ [89, 5000] で全数・K_P(90) = 89・K_P(664) = 335 は K2534 キットと交叉一致。
- 原始ベクトル 2344 本（|v| ≤ 35・両向き）と Möbius 交叉・Lmax 健全性（k = 4..400）。
- 変異: K_P(140)+5 破壊で LB''(140) = 12 → 11・N_12 が 140 → 141 に動く（kill）・
  Lmax+1 水増しで排除が弱まる（最悪方向確認）。

## 位置づけ・限界

- 定理・系は**全称命題**。LB'' は M(n) = n を使わない（直線 ≤ n は自明・円 ≤ K_P(n) は
  K2534 が全 n ≥ 3 で保証）— K2482/K2520/K2533 の行転送・M(n) プログラムから独立した
  s_n 下界の供給源。n ≤ 33 では K2478 のセンサス値 maxCircle(n) の方が鋭い円キャップ
  になるが、up-set 表の決定領域は n ≥ 140 なので影響しない。
- L ≤ ⌊k(k−1)/6⌋ は Steiner triple system で組合せ的にタイト。被覆重複度・3 石直線の
  幾何構造を使った更なる精密化は将来課題。
- K_P(n) の更なる低下（K2534 の次課題）は LB'' を通じて s_n 下界に直接波及する。
- s_n の上界には触れない。11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。

## 検証キット

research/experiments/sn-curvecap-split-1650z-20261216/
（scripts 1 点・output 1 点・README・MANIFEST-sha256・計 4 ファイル）。
実行 `node scripts/sn_curvecap_split.js`（依存なし・決定論的・約 40 秒）。
