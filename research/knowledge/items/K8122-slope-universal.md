---
id: K8122
title: 対角閾値の傾き全称定理 — 定理SLOPE (lim t_d(d)/d = 2(e−1) の全称・構成的証明: ∀ε∈(Δα,1], ∀d ≥ d₀(ε) = max(28, ⌊Cℓ/(ε−Δα)⌋+1) で ⌊(α−ε)d⌋ < t_d(d) ≤ ⌈(α+ε)d⌉、α = 2(e−1)、d₀(ε) 表 {1→28, 0.5→28, 0.2→43, 0.1→86, 0.05→172, 0.02→428, 0.01→856, 0.005→1712, 0.003→2854}、定数 λu = 66078997/89019225・Ku = 1275505573/1210661460・Kℓ = 1/20・H₂₈ = 4.361616・Cu = −1.511511 (上側無条件負)・Cℓ = 8.559179、補題A/B は Sturm 連鎖で全称証明 (次数 13/9、28 超の実根 0 個)、eps ≤ 1 は C(n,5) 経由で全称証明 (マージン 1.4×10¹⁹))
kind: theorem
status: proved
topics: [fixed-width, caps-counting, asymptotics, number-theory, verification]
aliases: [caps-slope]
relations:
- type: extends
  target: K8118
  note: 次課題 1「lim t_d(d)/d = 2e−2 の全称証明」を解決。定理CF が漸近展開の係数導出 (剰余項の完全定数追跡なし・T(d) の存在と形式級数一致の仮定つき) だったのに対し、定理SLOPE は傾きそのものを全称・構成的に証明: 明示的 d₀(ε) で有限 d から無限大への外挿を不要にする。K8118 の正規化 f_d・系T・eps の再利用と td 表 (d=601..3000) の窓チェック 18368 点で相互接続。定理SLOPE の包囲は 3 項閉形式シード (K8118) の d* テーブル構築の正当化 (シード誤差が窓内に収まることの全称保証) に使える
- type: extends
  target: K8098
  note: 系T (I_d(t,w)<0 ⟹ I_d(t+1,w)<0) の上で f_d の符号制御を t_d の位置制御に変換。上側は t₁ = ⌈(α+ε)d⌉ で f_d < 0 (d ≥ 28 無条件、Cu < 0)、下側は t₀ = ⌊(α−ε)d⌋ で f_d ≥ 0 (d > Cℓ/(ε−Δα))、両側から t_d ∈ (t₀, t₁] を得る
- type: related
  target: K8092
  note: 定理U (I_d の d 単調性・単一境界) の上で t_d(d) の傾きを全称に確定。K8092 が保証する単一境界の存在が t_d の well-defined 性の基盤
artifacts:
- path: research/experiments/caps-slope-20261230/README.md
  role: proof
  note: 定理SLOPE の完全証明メモ。正規化恒等式から上側 (B ≤ d−2、L ≤ Su_max ≤ 1+λu/d+Ku/d²、e^δ ≤ 1/(1−δ)、2B(R−1) ≤ A_HI·d−2A_HI+H₂₈、f_d(t₁) ≤ −(ε−Δα)d+Cu、Cu < 0 無条件) と下側 (B ≥ (d−2)(1−1/t)、L ≥ Sl_min ≥ 1−Kℓ/d、e^x ≥ 1+x、(d−2)/(C1L·d−1) ≤ 1/C1L、f_d(t₀) ≥ (ε−Δα)d−Cℓ、d > Cℓ/(ε−Δα)) の組立、一行証明 (log(1+u) ≤ u−u²/2+u³/3 は h'(u) = u³/(1+u) ≥ 0、log(1+u) ≥ u−u²/2、中点則 1/x 凸、単調減少則 Σf ≥ ∫_a^{b+1}f、diff(t) 単調減少 ⟺ 1/4 < (d−1)(d−2)q(q+2))、eps ≤ 1 の C(n,5) 経由全称証明 (n₀ = 27(C1L·28−2)、Xn = 27·C1L·(1651/1701)·(27/28)、28⁹ ≥ 120(2+C2L)(n₀/(n₀−4))⁵/Xn⁵、マージン 1.4×10¹⁹)、ε ≤ 1 の窓 (A_LO−ε ≥ C1L、A_HI+ε ≤ C2U−1)、d₀(ε) タイト表、有限クロスチェック (18368 + 17981 点、12 点厳密 I_d サンプル、アンカー t_d(10)=31・t_d(1000)=3434・t_d(3000)=10307) を記載
- path: research/experiments/caps-slope-20261230/scripts/derive_slope.py
  role: proof
  note: 導出 + 補題A/B 証明 (sympy real_roots、正乗数 M_A/M_B で多項式化) + 有限クロスチェック (mpmath dps 60、td 表、厳密整数 I_d)。18 ゲート ALL PASS (2.4 秒)。constants.json (整数ペア格納) を生成
- path: research/experiments/caps-slope-20261230/scripts/slope_universal.py
  role: verifier
  note: stdlib オンリー独立検証器 (32 ゲート ALL PASS、0.8 秒)。derive との 5 重独立: (1) e テール境界 1/(K·K!) (verifier) vs (K+2)/((K+1)(K+1)!) (derive)、verifier 側が弱い=保守的、(2) 自作 Sturm 連鎖 (Fraction 多項式除算・gcd、原始部正規化で係数爆発抑制、正スケーリングは符号保存) vs sympy real_roots、(3) 手書き有理関数演算 vs sp.cancel、(4) 窓掃引 17981 点が完全 Fraction で α ∈ [A_LO,A_HI] を真に包囲 vs mpmath float α、(5) L/f_d クロスチェック math.log1p vs mpmath loggamma。emb-consistency ゲートで derive 生成の Cu/Cl/H₂₈ を verifier 自身の定数から厳密再構成
- path: research/experiments/caps-slope-20261230/output/constants.json
  role: data
  note: λu, Ku, Kℓ, e_lo, e_hi, H₂₈, Cu, Cℓ, d₀ 表 (すべて整数ペア (num, den)、float 丸めなし)
- path: research/experiments/caps-slope-20261230/output/slope_verification.json
  role: evidence
  note: 32 ゲートの結果 (all_pass: true、runtime 0.8 秒) + 検証器自身の定数
- path: research/experiments/caps-slope-20261230/output/td_d601_3000.json
  role: data
  note: t_d(d) d = 601..3000 (2400 点)。caps-bt-20261230 からのコピー (K8118 で整数厳密計算 + X1/X2 検証済み)。本実験では 12 点サンプルを厳密 I_d で再検証
- path: research/experiments/caps-slope-20261230/MANIFEST.sha256
  role: manifest
scope: 対角閾値 t_d(d) := min{t : I_d(t,d) < 0} の傾き lim t_d(d)/d (w = d 固定軸、K8118 と同一 scope)。定理SLOPE は全称・構成的: ∀ε ∈ (Δα, 1] (Δα ≈ 2.14×10⁻¹⁶⁰ は e の有理上下界の幅)、∀d ≥ d₀(ε) = max(28, ⌊Cℓ/(ε−Δα)⌋+1) で ⌊(α−ε)d⌋ < t_d(d) ≤ ⌈(α+ε)d⌉。証明チェーン (正規化恒等式 → 補題A/B (Sturm) → 上側 Cu < 0 無条件・下側 d > Cℓ/(ε−Δα) → 系T で t_d 位置制御) は全リンク機械検証 (derive 18 ゲート + verifier 32 ゲート、ALL PASS、相互独立)。eps ≤ 1 は d ≥ 28 の下側窓で全称 (C(n,5) 経由)。18368/17981 (d,ε) 点の窓チェック・12 点厳密 I_d サンプル・アンカーは有限確認であり証明の一部ではない。t_d の d > 3000 の値・W(t,d) 閉形式・11×11 判定・ゲーム勝敗・d₀(ε) の最適性には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 定理SLOPE は手証明 (README 完全記述) + 二重独立機械検証。derive_slope.py (sympy): 18 ゲート ALL PASS (2.4 秒) — e-bounds (Δα < 10⁻¹⁵⁰)、窓定数 4 ゲート、補題A (M_A·(1+λu/d+Ku/d²−Su_max) の分子多項式、次数 13、P(28) = 92873658827794350699265182834418688 > 0、sympy real_roots で 28 超の実根 0 個)、補題B (次数 9、P(28) = 4671785768233722903744 > 0、実根 0 個)、M-factors-positive (d ≥ 28 で各因子正かつ導関数正)、zl≤1-guard (q(28) = 1650)、diff-monotone (1971462402/625 > 1/4)、eps≤1-lower-window (マージン 1.4×10¹⁹)、δ₂₈ < 1、W > 0 (1.713428)、Cu < 0 (−1.511511)、Cℓ > 0 (8.559179)、アンカー 2 点 (厳密 I_d)、Fraction ミラー一致、補題スキャン d = 28..3000 (worst A margin 6.67×10⁻⁶ @3000、B 2.12×10⁻⁴ @3000)、L ∈ [Sl,Su] 3 点 (mpmath 直接和)、窓 18368 (d,ε) 点 (mpmath dps 60 + td 表)。slope_universal.py (stdlib オンリー): 32 ゲート ALL PASS (0.8 秒) — 同じ主張を完全独立に再証明 (自作 Sturm、異なる e テール境界 (e-hi-valid: verifier 境界が derive 境界より弱い=保守的、Δα_v 同値)、完全 Fraction 窓掃引 17981 (d,ε) 点 (α を [A_LO, A_HI] で真に包囲、floor/ceil を Fraction で直接評価)、12 点 td 表厳密 I_d サンプル、5 点 f_d 符号 (math.log1p)、d₀ 表の published ≥ verifier-proven の全 ε で一致、emb-consistency (derive の Cu/Cl/H₂₈ を verifier 定数から厳密再構成して一致))。両者の d₀ 表は全 ε で一致 (2854 vs 2854 @ ε=0.003 まで)。定数の整数ペア格納により float 丸めはゼロ。
---

# K8122: 対角閾値の傾き全称定理

K8118 が残した次課題 1「lim t_d(d)/d = 2e−2 の全称証明」を、
明示的 d₀(ε) つきの全称・構成的定理として解決した。

## 定理SLOPE (全称・構成的)

e の有理下界 e_lo = Σ_{k≤100} 1/k!、上界 e_hi = e_lo + (K+2)/((K+1)(K+1)!)
(K = 100) に対し A_LO = 2e_lo−2、A_HI = 2e_hi−2、
Δα = A_HI−A_LO < 10⁻¹⁵⁰ とする。このとき

∀ε ∈ (Δα, 1]、∀d ≥ d₀(ε) = max(28, ⌊Cℓ/(ε−Δα)⌋+1):
⌊(α−ε)d⌋ < t_d(d) ≤ ⌈(α+ε)d⌉、α = 2(e−1)。

d₀(ε) 表: ε = 1 → 28、0.5 → 28、0.2 → 43、0.1 → 86、0.05 → 172、
0.02 → 428、0.01 → 856、0.005 → 1712、0.003 → 2854。
よって lim_{d→∞} t_d(d)/d = 2(e−1) (全称)。

## 証明の構造

正規化 I_d(t,d) = C(n,t−1)·f_d(t)、f_d = 2B(R−1)−(t−1)−eps
(K8118 と同一の恒等式、sign(f_d) = sign(I_d))の上で:

- **上側** (t₁ = ⌈(α+ε)d⌉、d ≥ 28 無条件): B ≤ d−2、
  L ≤ Su_max(d) ≤ 1+λu/d+Ku/d² (補題A、Sturm)、
  e^δ ≤ 1/(1−δ) と δ(d) ≤ (λu+Ku/28)/d から
  2B(R−1) ≤ A_HI·d−2A_HI+H₂₈、よって
  f_d(t₁) ≤ −(ε−Δα)d+Cu、Cu = 1−2A_HI+H₂₈ = −1.511511 < 0。
  ε に依存しない無条件の負。
- **下側** (t₀ = ⌊(α−ε)d⌋、d > Cℓ/(ε−Δα)): B ≥ (d−2)(1−1/t)、
  L ≥ Sl_min(d) ≥ 1−Kℓ/d (補題B、Sturm)、e^x ≥ 1+x、
  (d−2)/(C1L·d−1) ≤ 1/C1L から 2B(R−1) ≥ A_LO·d−2A_LO−A_HI/C1L−2e_hi·Kℓ、
  eps ≤ 1 (d ≥ 28 の下側窓で全称、C(n,5) 経由、マージン 1.4×10¹⁹)、
  よって f_d(t₀) ≥ (ε−Δα)d−Cℓ、Cℓ = 2A_LO+A_HI/C1L+2e_hi·Kℓ = 8.559179。
- **系T** (K8098) で {t : I_d < 0} の上方閉性から t_d ∈ (t₀, t₁]。

補題A/B は有理関数の不等式を正乗数で多項式化し Sturm 連鎖で全称証明
(次数 13/9、P(28) > 0、28 超の実根 0 個)。derive (sympy real_roots) と
verifier (自作 Sturm、stdlib のみ) が完全独立に同じ結論に到達。
verifier の窓掃引 17981 点は完全 Fraction で α ∈ [A_LO, A_HI] を
真に包囲し、float 丸めへの依存を排除している。

## K8118 との関係

定理CF (K8118) は T(d) = αd+β+γ/d+… の係数導出であり、
「T(d) がこの形の展開を持つと仮定したとき」の結果だった。
定理SLOPE は仮定なしの傾きの全称確定であり、K8118 の 3 項閉形式
シード ⌈(2e−2)d+β+γ/d⌉ の誤差が ε 窓内に収まることの全称保証
(d* テーブル構築の正当化) に接続できる。ただし β・γ の全称保証は
本項目の scope 外 (定理CF の剰余項追跡が次課題)。

## 有限クロスチェック (主張の区別)

18368 (d,ε) 点 (derive、mpmath+td 表) と 17981 点 (verifier、完全
Fraction) の窓チェック、12 点 td 表厳密 I_d サンプル、アンカー
t_d(10)=31・t_d(1000)=3434・t_d(3000)=10307 は有限確認であり、
定理SLOPE の証明の一部ではない (証明は README のチェーン + 検証器)。

## 次課題

1. d₀(ε) のタイト化 (λu, Ku, Kℓ の Sturm 探索、C1L と eps≤1 の再証明の組合せ)。
2. 傾きの次の桁: β の全称保証 (定理CF の剰余項の完全定数追跡)。
3. 11×11 長期レーンへの接続 (3 項シードの d* テーブル正当化)。
