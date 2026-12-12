---
id: K2217
title: "3×m・q=5 相関和 c_h の経験的閉形式の Estermann 同定 — K2049 の「完全経験的特異級数」c_h = κ(v₂(h))·σ₋₁^odd(h)（κ(0)=1/2・κ(v)=1−3/2^{v+1}）は **Estermann 1932 の定理（PLMS (2) 34, 280–292）の正確な再発見**だった: S(x,m) = Σ_{n≤x} r₂(n)r₂(n+m) ~ 8·[(2^{k+1}−3)/2^k]·σ₋₁(m/2^k)·x（引用形は Chamizo arXiv:2009.01667・原著未開示のため引用依拠と明示）・f = r₂/4 で割ると全 v₂ で κσ₋₁^old に一致・x=10⁷ 全 h≤128 で worst 0.0005。**系: q5 供給線形則 S_V(x) ~ (5/8)x が無条件で定理に昇格**（K2049 測定 0.6252・K2051 の Θ(N) を定数付きに精密化・還元式 S_V = T₁+T₂+O(log x) は K2049 紙証明済み）。K2049 の2つの未解決構造を完全解決: ①「T₂ の定数は素朴 CRT のちょうど2倍」= Estermann 2 部分係数 (2^{k+1}−3)/2^k + 厳密パリティ漸化式の帰結・②「L₂(v) = 2κ(v) = 2−3/2^v（未解決）」= 2-adic 整数恒等式として独立検証（R_k(s) の明示公式: v₂(s)≤k−2 かつ奇数部≡1(4) で 2^{k+1}・v₂≥k−1 で 2^k・他0。A_k(h)/2^{3k} = {1, 1/2, 2−3/2^v}・B_k(h)/2^{3k} = {1/2, 0, 1}・**B_k(4m) = A_k(奇h) = 2^{3k} が k≤12 全 h で違反ゼロ** — 「n odd」制約は 2-adic レベルでコスト0、これが2×の正体）。新規初等補題: ナイーブ CRT 定数 S = Σ_{gcd(a,b)=1}χ₄(a)χ₄(b)/(ab) = L(1,χ₄)²·(8/π²) = **1/2 が厳密成立**（奇素数でナイーブが正しいことの説明・χ₄ 部分和の一様有界性で項別極限正当化）。2× の普遍性を h=4m≤256 の64値で確認（K2049 は4値）。残る開放部分は幾何フィルタ G（表現角等分布・A(m)/m → (5/8)G = c*）のみ"
kind: proposition
date: 2026-12-12
experiment: research/experiments/three-row-q5-estermann-2adic-1735z-20261212/
topics: [rectangles, number-theory, asymptotics, verification, q5, integer-theory, algebraic-number-theory]
aliases: [Estermann identification, q5 singular series theorem, 2-adic local factor L2, T2 doubling resolution, S identity, supply linear law 5/8, Gaussian additive divisor, R_k explicit formula]
relations:
- type: resolves
  target: K2049
  note: "同 item の次課題2つの未解決構造を完全解決: ①T₂ の定数が素朴 CRT のちょうど2倍（未解決構造）→ Estermann 2 部分係数 + パリティ漸化式の帰結と確定。②2-adic 局所因子 L₂(v) = 2κ(v) = 2−3/2^v（未解決構造）→ R_k(s) の明示公式から導かれる整数恒等式 A_k(h)/2^{3k} = 2−3/2^v として独立検証。また同 item の主表 c_h = κ(v₂(h))σ₋₁^odd(h)（64/64 経験的一致）が Estermann 1932 の既知定理と厳密一致すると同定。測定値はすべて不変"
- type: extends
  target: K2051
  note: "K2051 の無条件結果 S(N) = Θ(N)（Ikehara–Wiener）を供給側で定数付きに精密化: S_V(x) ~ (5/8)x（Estermann m=1,4 + K2049 の還元式）。等分布予想 A(m)/m → c* は幾何フィルタ G に依存し未解決のまま"
- type: related
  target: K2052
  note: "N₅/m² → 3c*+κ* の c* に供給側の無条件定数 5/8 が代入可能に（幾何因子 G の等分布は別途必要）"
- type: related
  target: K2216
  note: "同日 q6 レーンの hist[U] 閉形式（Z[√2]・Pell 軌道類数・K2216）と本項の q5 相関閉形式（Z[i]・Estermann）は 3×m 供給算術の類数 1 UFD 2つ（実二次・虚二次）として対をなす。q6 側の対応する既知定理の有無は次課題"
artifacts:
- {path: research/experiments/three-row-q5-estermann-2adic-1735z-20261212/README.md, role: proof-and-analysis}
- {path: research/experiments/three-row-q5-estermann-2adic-1735z-20261212/scripts/q5_corr.js, role: global-correlation-verification}
- {path: research/experiments/three-row-q5-estermann-2adic-1735z-20261212/output/q5_corr.json, role: primary-output}
- {path: research/experiments/three-row-q5-estermann-2adic-1735z-20261212/scripts/q5_2adic.js, role: 2adic-identity-verification}
- {path: research/experiments/three-row-q5-estermann-2adic-1735z-20261212/output/q5_2adic.json, role: 2adic-output}
---

## 何をやったか

K2049（2026-12-10 出版）は q5 供給の相関和 c_h = (1/x)Σ_{n≤x} f(n)f(n+h)
（f = r₂/4 = χ₄∗1 = Z[i] のイデアル数）について、h = 1..64 の gap スキャンで
**経験的**閉形式 c_h = κ(v₂(h))·σ₋₁^odd(h)（κ(0) = 1/2・κ(v) = 1−3/2^{v+1}）
を 64/64 で確認し、「T₂ の定数は素朴 CRT 予測のちょうど 2 倍」「2-adic 局所因子
L₂(v) = 2κ(v) = 2−3/2^v」を**未解決構造**として残した。

本項は3段階でこれを解決した:

1. **文献同定**: この閉形式は Estermann 1932 の漸近定理の正確な再発見。
2. **2-adic 独立検証**: L₂(v) と T₂ の 2× が 2^k を法とする**整数恒等式**として
   純有限計算で従うことを示した（Estermann の 2 部分係数の独立検証）。
3. **初等補題**: ナイーブ CRT の定数 S = 1/2 が厳密に成立（奇素数側の説明）。

## Estermann 同定

**定理 (Estermann 1932)**. m 固定・x → ∞ で
S(x,m) = Σ_{n≤x} r₂(n)r₂(n+m) ~ 8σ₋₁(m)x（m 奇）・
S(x,m) ~ 8·[(2^{k+1}−3)/2^k]·σ₋₁(m/2^k)·x（m = 2^k·m′・k ≥ 1）。
（引用形: Chamizo arXiv:2009.01667 式 (2)・同 §2 の三場合展開。
原著 T. Estermann, "An Asymptotic Formula in the Theory of Numbers",
Proc. London Math. Soc. (2) 34 (1932), 280–292 は未開示のため引用に依拠。）

f = r₂/4 で割ると c_m = S/(16x) は v₂(m) = 0, 1, ≥2 の各場合で
(1/2)σ₋₁(m)・(1/4)σ₋₁^odd(m)・(1−3/2^{v+1})σ₋₁^odd(m) = **κ(v₂(m))σ₋₁^odd(m)**
（K2049 の閉形式）に厳密一致。

**機械照合**: x = 10⁷ で全 h ≤ 128（R4・worst 偏差 0.0005・3スケール単調収束）。

## 系: 供給線形則の無条件化

K2049 の還元（紙証明済み）S_V(x) = T₁(⌊(x−2)/4⌋) + T₂(x−2) + O(log x) に
Estermann (m=1): T₁(y) ~ y/2 と、Estermann (m=4) + 厳密パリティ漸化式
（f(2u) = f(u)）: T₂(y) = (5/8)y − (1/8)y = y/2 を代入して

  **S_V(x) ~ (5/8)x（無条件）**。

K2049 の測定 0.6252（4桁安定）と一致。K2051 の S(N) = Θ(N) が定数付きに。
残る開放部分は幾何フィルタ G のみ: A(m)/m → (5/8)G = c*（未解決）。

## 2-adic 局所密度の完全決定（未解決構造の解決）

R_k(s) := #{(a,b) mod 2^k: a²+b² ≡ s} の**明示公式**（k ≤ 12 全数機械検証）:
j = v₂(s) として j ≤ k−2 なら R_k(s) = 2^{k+1}·𝕀[奇数部 ≡ 1 (mod 4)]・
j ≥ k−1（s = 0 含む）なら 2^k・他は 0。

これから A_k(h) := #{(a,b,c,d) mod 2^k: c²+d² ≡ a²+b²+h} と
B_k(h)（a²+b² 奇制約）について**整数恒等式**（k ≤ 12・全 h・違反ゼロ）:

- A_k(h)/2^{3k} = 1（h 奇）・1/2（h ≡ 2 mod 4）・**2−3/2^v**（v = v₂(h) ≥ 2・
  k ≥ v+2）・A_k(0)/2^{3k} = 2−2^{1−k}。
- B_k(h)/2^{3k} = 1/2（h 奇）・**0**（h ≡ 2 mod 4・消滅の局所版）・**1**
  （h ≡ 0 mod 4・k ≥ 2）。

読み方:
- A 側 v ≥ 2 の係数 2−3/2^v = 2κ(v) = **L₂(v) が Estermann の 2 部分係数
  (2^{k+1}−3)/2^k に厳密一致**（K2049 予想の独立有限検証）。
- **B_k(4m) = A_k(奇 h) = 2^{3k}**: 「n odd」制約は 2-adic レベルでコスト 0
  （素朴予想は 1/2）。これが T₂ の 2× の正体。普遍性を h = 4m ≤ 256 の
  64 個（K2049 は h = 4,8,12,16 の4個）で大域測定確認（worst 0.0005）。
- ナイーブ CRT は 2 進素数を見ないため暗黙 2-adic 因子は 1/1/2 であり、
  真値 {1, 1/2, 2−3/2^v}/{1/2, 0, 1} との差が K2049「未解決構造」の全内容。

## 補題 S = 1/2（新規・初等）

Ingham 展開のナイーブ主項は c_h^{naive} = σ₋₁^odd(h)·S・
S = Σ_{gcd(a,b)=1} χ₄(a)χ₄(b)/(ab)。μ 展開と χ₄ 部分和の一様有界性
（|Σ_{a≤m}χ₄(a)/a| ≤ 1・Leibniz 型）で項別極限が正当化され

  **S = L(1,χ₄)²·Σ_{k 奇} μ(k)/k² = (π/4)²·(8/π²) = 1/2**。

奇数 h でナイーブ = (1/2)σ₋₁(h) = Estermann 真値 — 奇素数の局所構造は
ナイーブ CRT が正しく、破れは純粋に 2-adic。数値検証: μ和 ≤ 10⁶ で
0.5000000001。

## エピステミック状態

- c_h 閉形式・T₁/T₂/S_V 定数: **定理**（Estermann 1932。ただし引用形
  （Chamizo 経由）に依拠し原著細部は未確認と明記。定数は (a) x = 10⁷ 全数測定
  (b) 2-adic 整数恒等式 (c) S = 1/2 の3独立経路で検証済み）。
- S = 1/2・パリティ漸化式・h ≡ 2 (mod 4) 消滅・R_k 明示公式・A/B 恒等式:
  紙証明（初等）+ 機械全数検証（k ≤ 12）。
- 2× の普遍性・収束率: 有限測定（Estermann から定理として従う）。
- 幾何因子 G・表現角等分布・A(m)/m → c*: **未解決のまま**。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は chain owner
  専限・check.py/build.py 未実行（repo checkout なし・慣例開示）。
- K2217 は仮番号（main 反映時に空きを確認して付番）。
