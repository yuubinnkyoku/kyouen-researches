---
id: K2049
title: "3×m・q=5 解供給の乗法公式と相関和還元 — 2V²=U²+W²+8 の per-V 解数は偶数族 f(a)f(a+1)−𝕀[平方三角数]・奇数族 f(V−2)f(V+2) ちょうど（f = χ₄∗1 = r₂/4・パリティ分割 V≡0 mod 4 不可能・紙証明+V≤20000 全列挙 0 不一致）、供給 S_V(x) = T₁(⌊(x−2)/4⌋)+T₂(x−2)+O(log x)（gap-1/gap-4 相関和）で N₅=Θ(m²) ⟺ T₁+T₂=Θ(x)、測定 T₁/x→1/2・T₂/x→1/2・S_V/x→5/8（10⁷・4桁安定）、gap スキャン h=1..64 で完全経験的特異級数 c_h = κ(v₂(h))·σ₋₁(odd(h))（κ(v)=1−3/2^{v+1}・64/64 一致）、上界 N₅=O(m²log m)・δ=O(log m/m³)（K2044 の log² を 1つ改善）"
kind: proposition
date: 2026-12-10
experiment: research/experiments/three-row-q5-supply-arithmetic-20261210/
topics: [rectangles, number-theory, asymptotics, maximal-safe, verification]
aliases: [q5 supply multiplicative formula, q5 parity split theorem, 供給算術, f-correlation singular series]
relations:
- type: depends_on
  target: K2043
  note: "円構造定理（≥5点円 = 2V²=U²+W²+8 テンプレート+平行移動）の解供給 S_V を計数対象とする。K2043 の「N₅=Θ(m²) ⟺ 供給 Θ(m)」還元を相関和レベルに精密化"
- type: related
  target: K2044
  note: "K2044 の S(N)=O(N log²N)・δ=O(log²m/m³) を、f² のディリクレ級数の極次数 2（Selberg–Delange）+ Cauchy–Schwarz で O(N log N)・O(log m/m³) に改善（K2044 Lemma 2 備考が予見した改善の別経路による実行）。K2044 の実測 S(N)/N ≈ 0.49–0.50 安定観察の理論的裏付けを供給側から与える"
- type: related
  target: K2047
  note: "K2047 の無条件下界 N₅=Ω(m²/log m)（prime-s 族）と本項の上界 O(m² log m) で log 2つ分の挟撃。本項の測定（S_V/x→5/8・A(m)/m→0.49）は残問題の定数レベル（K2048 が指摘）の予想値を与える"
- type: related
  target: K2048
  note: "K2048 が「3×m・q=5 漸近プログラムは log 因子を除いて完成、残るは定数レベル Θ(1/m³)」と総括。本項はその定数レベル問題を表現関数相関和（Estermann 型加法的約数問題）に帰着させ、c_h 特異級数の完全な経験的決定を与える"
- type: related
  target: K2051
  note: "K2051 は本項の還元『N₅=Θ(m²) ⟺ T₁+T₂=Θ(x)』を窓計数+Ikehara–Wiener で無条件解決（S(N)=Θ(N)）。本項アメンド2 は幾何フィルタ因子 G の閉形式 (2√2/π)asinh(1) を部分積分で証明し、(5/8)G = c*（K2051 の等分布予想定数）と恒等的一致を確認: 2 つの独立な等分布ヒューリスティック（表現角 vs 剰余類窓）が同一の定数を導き、c* = (5/8)·G と分解される"
- type: related
  target: K2052
  note: "K2052 のクリップ定数 κ* = (5/(2π))(I₁+I₂) と本項の G は同じ等分布予想ファミリーの構成要素。N₅/m² → 3c*+κ*（K2052）の c* に本項の分解 c* = (5/8)G を代入可能"
- type: related
  target: K1671
  note: "δ_q = O(1/m^{q−3})（q=5 で O(1/m²)）からの改善系譜: K2044 が O(log²m/m³)、本項が O(log m/m³)、K2048 が両側 m^{−3±o(1)}、K2051 が定数付き Θ（無条件）"
- type: related
  target: K2217
  note: "本項の経験的特異級数 c_h = κ(v₂)σ₋₁^odd が Estermann 1932 の定理と同定され、未解決構造2件（T₂ の 2×・L₂(v)）が解決。S_V(x) ~ (5/8)x が無条件定理に昇格"
artifacts:
- {path: research/experiments/three-row-q5-supply-arithmetic-20261210/scripts/supply_arithmetic.py, role: verification-script}
- {path: research/experiments/three-row-q5-supply-arithmetic-20261210/output/supply_arithmetic.json, role: primary-output}
- {path: research/experiments/three-row-q5-supply-arithmetic-20261210/output/supply_arithmetic.log, role: run-log}
- {path: research/experiments/three-row-q5-supply-arithmetic-20261210/scripts/theoremA_extended_verification.py, role: extended-verification-script}
- {path: research/experiments/three-row-q5-supply-arithmetic-20261210/output/theoremA_extended_verification.json, role: extended-verification-output}
- {path: research/experiments/three-row-q5-supply-arithmetic-20261210/scripts/filter_factor.py, role: filter-factor-script}
- {path: research/experiments/three-row-q5-supply-arithmetic-20261210/output/filter_factor.txt, role: filter-factor-output}
- {path: research/experiments/three-row-q5-supply-arithmetic-20261210/scripts/gap_scan_extension.py, role: gap-scan-extension-script}
- {path: research/experiments/three-row-q5-supply-arithmetic-20261210/output/gap_scan_extension.log, role: gap-scan-extension-output}
---

## 定理 A（パリティ分割・紙証明つき・機械検証済み）

2V² = U² + W² + 8（U, V, W ≥ 1）の解は **V ≡ 0 (mod 4) を満たさず**、
次の 2 族に分割される（f(n) = Σ_{d|n} χ₄(d) = r₂(n)/4 とする）:

1. **偶数族** V = 4a+2（a ≥ 1）: U = 4s, W = 4t で s²+t² = 2a(a+1)。
   順序対の個数は **P(a) = f(a)·f(a+1) − 𝕀[a(a+1)/2 が平方数]**。
   平方三角数 a = 1, 8, 49, 288, 1681, … がちょうど K2043 の接線型
   Pell 族（(8k, 4a+2, 0) テンプレート）に対応。
2. **奇数族** V 奇数（V ≥ 3）: U, W は奇数で U²+W² = 2(V−2)(V+2)
   （3 因子は互いに素）。順序対の個数は **f(V−2)·f(V+2) ちょうど**
   （補正項なし。零 rep 不可・U = W 不可は mod 4 と因数分解で排除）。

**機械検証**: ブルートフォース全列挙（V ≤ 20000・12,424 解）と per-V
公式が全 V で不一致 0・パリティ違反 0。K2043 公表値
7 点（m=45..2000 → 18,48,92,198,392,738,984）と全部一致（独立実装）。

## 還元定理（供給 = 2つの相関和）

V-supply S_V(x) = #{解: V ≤ x} は
**S_V(x) = T₁(⌊(x−2)/4⌋) + T₂(x−2) + O(log x)**
（T₁(x) = Σ_{a≤x} f(a)f(a+1) 連続整数相関・
T₂(y) = Σ_{n 奇≤y} f(n)f(n+4) 奇数上 gap-4 相関・平方三角数補正 O(log x)）。
真の供給 A(m) = #{解: max ≤ m−1} は
S_V(⌊(m−1)/√2⌋) ≤ A(m) ≤ S_V(m−1)。よって
**N₅ = Θ(m²) ⟺ T₁ + T₂ = Θ(x)**（K2043 還元の精密化:
「2V²−8 の二平方和分解の個数」という問題が、χ₄-twist 表現関数の
加法的約数型相関和に帰着した）。

## 測定（10⁷ まで・4桁安定・経験的）

- **T₁(x)/x → 0.5000・T₂(x)/x → 0.5002・S_V(x)/x → 0.6252（≈5/8）**。
- A(m)/m ≈ 0.49（m ≤ 5000・K2043 の 2000 を延長）。
  較正 Σf/x → π/4 = 0.78540（10⁷ で完全一致）。
- T₁ の定数 1/2 は CRT 主項 C₁ = Σ_{gcd(d,e)=1}χ(d)χ(e)/(de) = 1/2 と一致。
  **T₂ の定数は素朴 CRT 予測のちょうど 2倍**（未解決構造）。
  **（2026-12-12 amend・K2217 で解決）**: 2× の正体は 2-adic 局所因子。Estermann 1932 の
  2 部分係数 (2^{k+1}−3)/2^k と厳密パリティ漸化式（f(2u)=f(u)）から T₂(y) ~ y/2 が
  無条件で従う。

## 完全経験的特異級数（gap スキャン h=1..64・x=10⁶）

c_h = (1/x)Σ_{n≤x} f(n)f(n+h) は
**c_h = κ(v₂(h))·σ₋₁(odd(h))**（σ₋₁^odd = 奇約数調和和）:

- 奇数 h: κ(0) = 1/2、すなわち c_h = (1/2)σ₋₁(h)
  （特異級数 Σ_{g|h}χ(g)²/(2g) と厳密に一致）。
- 偶数 h: 厳密漸化式 c_{2h} = (1/2)c_h + (1/2)σ₋₁^odd(h)·𝟙[h 偶数]
  （n 偶数項は f(2u)=f(u) で帰着〔証明つき〕、n 奇数項は h≡2 mod 4 で
  恒等的 0〔証明つき〕、h≡0 mod 4 で (1/2)σ₋₁^odd(h)〔測定〕）。
  閉形式 **κ(v) = 1 − 3/2^{v+1}**（v ≥ 1）。
- **機械検証: h=1..32 は 32/32 値が閉形式と worst |diff| = 0.00065 で一致**
  （奇数 n 制限版も 32/32・worst 0.00053）。**拡張 h=33..64 も 32/32 一致**
  （worst 0.0006・計 64/64。h=48 で c = 29/24 > 1.2・h=60 でちょうど 1.0・
  h=64 で v=6 の κ(6) = 125/128・h=49 = 7² まで確認）。
- h ≡ 0 mod 4 の奇数 n 制限相関は素朴 CRT の 2倍（h=4,8,12,16 全て）。
  2-adic 局所因子 L₂(v) = 2κ(v) = 2 − 3/2^v は加法的表現関数相関
  （Estermann/Gaussian 整数型）の未解決構造。
  **（2026-12-12 amend・K2217 で解決）**: L₂(v) = 2−3/2^v は Estermann 1932 の
  2 部分係数そのもの。R_k(s) の明示公式から導かれる 2-adic 整数恒等式
  A_k(h)/2^{3k} = 2−3/2^v（k ≤ 12・全 h・違反ゼロ）として独立検証された。
  また c_h = κ(v₂)σ₋₁^odd 閉形式自体が Estermann 1932 の定理の正確な再発見と
  同定された（f = r₂/4 で割ると全 v₂ で一致）。

## 上界の改良（紙証明つき）

f² のディリクレ級数は s=1 に極次数 2 を持ち
**Σ_{n≤x} f(n)² = O(x log x)**（Selberg–Delange）。
Cauchy–Schwarz で T₁, T₂ = O(x log x) ⟹ S_V = O(x log x) ⟹
A(m) = O(m log m) ⟹ **N₅(m) = O(m² log m)**・
**δ(m) ≤ O(log m/m³)**（K2044 の O(log²m/m³) から log 1つ分改善。

## 予想（経験的・全称主張ではない）

- T₁(x) ~ x/2・T₂(x) ~ x/2・S_V(x) ~ 5x/8・A(m) ~ 0.496m。
  **（2026-12-12 amend・K2217）**: T₁・T₂・S_V の 3 定数は Estermann 1932 により
  **無条件の定理**に昇格（本項の還元式 S_V = T₁+T₂+O(log x) + Estermann (m=1,4) +
  パリティ漸化式。引用形は Chamizo arXiv:2009.01667 経由）。A(m) の定数 (5/8)G は
  幾何フィルタ G に依存し予想のまま。
  **A(m)/m の定数は (5/8)·G と導出される**
  （G = ∫₀¹g は幾何 max-filter 因子・表現角 θ の
  Kubota 型一様分布の仮定のもと。経験検証: A/S_V = 0.789–0.797
  （V ≤ 20000 全解・m−1 = 1000..19999）で G と 0.5% 以内で一致。
  K2043/K2044 観察の「供給/m ≈ 0.49 台地」の初等的説明）。
  **G の閉形式（紙証明）: G = (2√2/π)·asinh(1) = 0.7935150210**
  （w = 1/(√2u) 代換 + 部分積分・数値積分と 2.9e-12 一致）。
  **(5/8)·G = (5√2/(4π))·asinh(1) = c*** — K2051/K2052 の等分布予想
  定数 c* と恒等的に一致（差 0）。本項の経路（相関和定数 5/8 ×
  幾何因子 G・表現角等分布を仮定）と K2051 の経路（(Y,d) 窓計数・
  剰余類等分布を仮定）は独立な仮定から同一の閉形式定数を導き、
  **c* = (5/8)·G と分解される**（5/8 = 算術供給定数・G = 幾何因子）。
  2 経路の一致は A(m)/m → c* ≈ 0.49595 予想の証拠を強化する
  （両経路とも未証明）。
  したがって供給 Θ(m)〔K2051 で無条件証明済み〕・N₅ = Θ(m²)
  〔K2051〕・δ = Θ(1/m³)〔K2051〕の定数レベル: N₅/m² → 3c*+κ*
  〔K2052〕。残る主要問題は T₂ の 2× 構造の解析的説明と
  等分布予想の証明（Hooley 型）。

## 範囲と限界

- 定理 A・還元・サンドイッチ・上界改良は紙証明つき（有限検証は
  V ≤ 20000・m ≤ 5000）。c_h 特異級数と T₁/T₂/S_V 定数は
  x ≤ 10⁷（相関和）・m ≤ 5000（A）の経験的測定だったが、**2026-12-12 に c_h 閉形式と T₁/T₂/S_V
  定数は Estermann 1932 の定理と同定され無条件に昇格（K2217）**。A(m) の定数
  （幾何因子 G）は引き続き経験的。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・check.py/build.py
  未実行（repo checkout なし・慣例開示）。
