---
id: K8271
title: "3xM q=4 comp2: G(s)=prod_{p=1(8)}(1+p^-s)/(1-p^-s) の閉形式と定数（4-way ζL₄L₈L₄₈ 恒等式、C_G=√(2·asinh1)/π、Mertens 定数 C_M=0.564010…、Selberg–Delange 平均次数）と E[D] 計装 ≤9e7（厳密双対 SDspan−A=2T、μ_ρ≈0.2480）"
kind: proposition
status: proved
date: 2026-12-31
lanes: [fast-lane]
topics: [three-row-q4, comp2, mult-distribution, quadratic-field-zsqrt2, dirichlet-l-functions, mertens-constants, selberg-delange]
aliases: [C_G closed form, mod-8 divisor-sum constant, E[D] instrumentation]
relations:
  - {type: depends_on, target: K8269, note: "mult(s)=(D−S)/2、D=∏_{p=1(8)}(e+1)、span・センサス定義"}
  - {type: extends, target: K8270, note: "0200z 宣言 scope (e) の完了（K8270 kit part 5）"}
artifacts:
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/scripts/cg_closed_form.js, role: constants-verification}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/scripts/census_ed.js, role: instrumented-census}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/output/cg_verify_report.txt, role: verification-record}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/output/cg_mertens_constant.txt, role: mertens-constant}
  - {path: research/experiments/three-row-q4-mult-first-occurrence-20261231/output/ed_instrumentation_report.txt, role: ed-measurements}
---

# K8271: G(s) 閉形式・定数と E[D] 計装（0200z fast lane、宣言 scope (e) 完了）

P₁(s) = ∏_{p≡1(8)}(1−p^{−s})^{−1}、G(s) = P₁(s)²/P₁(2s) = ∏_{p≡1(8)}(1+p^{−s})/(1−p^{−s})、
χ₄=(−4/·), χ₈=(8/·), χ₄χ₈=(−2/·)（いずれも偶、導手 4, 8, 8）。

## 主張（証明済み）

**(1) 4-way 恒等式（Re s > 1）**
ζ(s)L(s,χ₄)L(s,χ₈)L(s,χ₄χ₈) = (1−2^{−s})^{−1}·P₁(s)⁴·[ζ(2s)(1−2^{−2s})]²/P₁(2s)²。
証明: Euler 因子ごと。p=2 は ζ のみ寄与。p≡1(8) では 4 文字すべて 1 → (1−p^{−s})^{−4}。
p≡3,5,7(8) では 4 文字の値は順を除き {1,−1,−1,1} → (1−p^{−2s})^{−2}。
∏_{p odd}(1−p^{−2s})^{−1} = ζ(2s)(1−2^{−2s}) を代入。数値: s=2/1.5/3 で
log 差 1.4e−12 / 2.9e−13 / 4.1e−13（3e7 素数積、両辺同一打ち切り）。

**(2) G 閉形式** G(s) = √[(1−2^{−s})ζ(s)L₄L₈L₄₈] / [ζ(2s)(1−2^{−2s})]。
（(1)から即得。）数値: s=1.5,2,3 で直接積と相対差 ≤ 7e−13。

**(3) C_G（留数）** C_G := lim_{s→1+}√(s−1)·G(s) = √(2·asinh(1))/π
= 0.422615227051542…。古典値 L(1,χ₄)=π/4、L(1,χ₈)=asinh(1)/√2、
L(1,χ₄χ₈)=π/(2√2)（Q(√−2) の類数公式）を使用。3 つの L(1) は
digamma 級数で 4e−13 の精度で独立確認。Euler–Macaulin L 値による
極限の数値確認: s=1.001 で 0.423351 → 目標値へ単調収束。

**(4) Mertens 定数（s→1 の単純代入では出せない）**
∏_{p≤X, p≡1(8)}(1+p^{−1})/(1−p^{−1}) ~ C_M·√(log X)、
log C_M = C₃ + (1/2)[B₁ − 1/2 + log(π²·asinh(1)/16) − K(χ₄) − K(χ₈) − K(χ₄χ₈)]、
C_M = 0.564010293737…。ここで B₁ は Meissel–Mertens 定数、
K(χ) = Σ_p Σ_{k≥2} χ(p)^k/(k p^k)、C₃ = Σ_{p≡1(8)}[log((1+1/p)/(1−1/p))−2/p]。
導出: 1_{p≡1(8)} の文字直交分解と Σ_{p≤X}χ(p)/p → log L(1,χ) − K(χ)。
数値: X=3e7 で部分積/予測 = 1.000024、M(1,8) の直接計算と一致 1.2e−5。
**注意**: セッションノートに残っていた 9√(asinh1)/(8√2π) = (9/16)C_G
= 0.237721… は留数計算の中間値であって Mertens 定数でも C_G でもない
（scratch は未出版のため内部訂正として記録する。同式の小数 0.237798 も
正しくは 0.237721 だった）。

**(5) Selberg–Delange 平均次数（標準定理の適用; 数値確認）**
g(n) = 2^{Ω(n)}·1[n の素因数がすべて 1 mod 8]（G(s) = Σ g(n)n^{−s}）に対し
Σ_{n≤x} g(n) ~ C_G·x/√(π log x)。数値: 比は 0.9769 (x=1e5) → 0.9856 (x=1e7)、
O(1/log x) で 1 に接近。これが C_G の値の独立確認となる。

## E[D] 計装（測定値; 全称主張なし）

`census_ed.js`（K8269 ルート篩センサスの計装版; 1e6 で N=130262,
T=247880 が公表値と一致）を Smax=9e7 で実行（17.6 秒）。

- **厳密な双対（全 checkpoint で検証）**: Σ_{spans}(D − S_flag) = 2T、すなわち
  SDspan − A = 2T（A = 全 split 指数偶数の span 数）。よって
  2μ_ρ = E[D|span]·N(S)/S − A/S。セッションノートの形
  「2μ_ρ = E[D|span]·N(S)/S」には A/S 項が落ちていた（A=7 @9e7、
  いずれも Pell 型 s²+8 = 2w²、例: s=48）。
- μ_ρ = T/S は S=1e4 から 0.2480 で安定（9e7 で 0.24797）。
- E[D](S): 2.077 (1e4) → 2.905 (9e7)。独立性ヒューリスティック
  E[D] ≈ C_M·√(2 log S) は安定して ~15% 上振れ（比 0.8578 → 0.8510、
  ゆっくり低下中）。
- E[D|span](S): 3.059 → 4.423。E[D·1_span](S) ≈ 0.496 = 2μ_ρ（上の恒等式）。
  N(S)/S は LR 型減衰（0.1303 @1e6 → 0.1121 @9e7）。

## 未解決（次の課題）

- E[D]/heur 比 0.851 の漸近的挙動（→1 か、定数か。E[D] の真の平均次数
  の定数決定）。E[D|span] の平均次数と N(S) の LR 定数との積が μ_ρ の
  極限にどう閉じるか。
- A(S)（Pell 型 span）の精密な増大則（対数ペースか）。
- mult=17 の初出（K8270 item 参照）。

## 慣例開示

verdicts 不消費、11×11 空盤 UNKNOWN 不変、check.py/build.py 未実行
（PC 到達不可）、K 番号は仮（統合時再採番）。