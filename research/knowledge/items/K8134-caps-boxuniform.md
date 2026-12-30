---
id: K8134
title: CAPS 対角閾値の真の定数による全称 O(1) 両側窓 — 定理EU (t_d(d) − 2(e−1)d − β(e) ∈ (−1−ε, 1+ε] for ALL d ≥ d₀(ε)、D(ε) レンジ制限なし。核心は inner の定数部と δ 係数をボックス変数 v = e−1 そのものにする設計と、恒等式 lim d·δ = (2v+1)/(4v) (ゲート G1c/G7b でシンボリック機械証明) による R⁺(∞) = R⁻(∞) = 0 の正確なキャンセル。サイズ定数は BETA と完全同一 (K=18/25, κ=126/341, C_u=187/100, C_l=393/100) で 34/34 ゲート + V1–V8 検証 PASS)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, asymptotics, number-theory, verification]
aliases: [caps-boxuniform, theorem-eu]
relations:
- type: extends
  target: K8130
  note: 定理EC のレンジ制限 d ≤ D(ε) ~ ε·10^869 を完全に除去し全称化。EC の失敗原因は inner の固定有理 e_hi と真の e の差 2d(e_hi−e) ~ 10^-160·d の drift。EU は inner を v + (1+v)(1+κ/d)δ (v はボックス変数そのもの) とし、e = 1+v_true が正確にキャンセル。緩め (1+VHI) や v(1+μ) はいずれも drift を残し失敗 (README §3 に失敗設計の記録)。
- type: extends
  target: K8128
  note: 定理BETA の 29 ゲート機構を (d,v) 双変数に昇格し 34 ゲートに拡張。ピース構成・窓幅 convention・(N)(T) 前提は不変。y-展開の各係数をボックス上で magnitude/Taylor/Sturm の3段階で厳密判定。サイズ定数 (K, κ, C_u, C_l, C, d₀表) は BETA と完全同一。
- type: related
  target: K8129
  note: 定理NL (切片極限なし, osc E ≥ 1) と合わせ E(d) := t_d − 2(e−1)d − β(e) の2次漸近の全体像が確定: E ∈ (−1−ε, 1+ε] for ALL d ≥ d₀(ε) (EU) かつ幅 1 以上で稠密振動 (NL)。残る問いは E の値域の正確な幅 (予想: 幅 1 ちょうど、ceil 恒等式 + CF)。
- type: related
  target: K8118
  note: 対角軸 t_d(d) := min{t≥3: I_d(t)<0} と正規化恒等式 (N)・系T (T) を前提として使用。対角閾値 t_d(d) の d ≤ 3000 完全決定の漸近版として、真の超越定数で全 d に対する O(1) 窓を与える。
artifact:
  path: research/experiments/caps-boxuniform-20261230/
  kind: experiment-kit
  entry: README.md
  contents:
  - scripts/boxuniform_derive.py
  - scripts/boxuniform_verify.py
  - scripts/asymp_check.py
  - output/constants_box.json
  - output/derive_run.log
  - output/verify_results.json
  - MANIFEST.sha256
---

# 定理EU (box-uniform exact-coefficient window)

## 主張

e を真のオイラー数、v := e−1、β(v) := (1+3v−6v²)/(2v)、x(d,v) := 2vd + β(v)。
有理ボックス [VLO, VHI] = [S₁₀₀−1, S₁₀₀+102/(101·101!)−1] は v を含む
(機械証明: e ∈ (S₄₀₀, S₄₀₀+402/(401·401!)) ⊂ (S₁₀₀, S₁₀₀+102/(101·100!))、検証 V2)。
このとき ∀ε ∈ (0,1], ∀整数 d ≥ d₀(ε) = max(28, ⌊C/ε⌋+1):

```
⌊x(d,v) − ε⌋ < t_d(d) ≤ ⌈x(d,v) + ε⌉
```

C = max(C_u, C_l + 2·KE/28⁷) = 3.930000000482… (厳密有理数は constants_box.json)。
d の上限制限なし — K8130 定理EC の D(ε) ~ ε·10⁸⁶⁹ が消えた。

## 証明の核心 (K8128 との差分のみ、全体は kit README)

1. **双変数化**: BETA の全ゲート多項式を d 単変量 → (d,v) 双変数に昇格。
   定義域 {d ≥ 28} × [VLO, VHI]。d = 28+y の y-展開の各 v-係数を
   magnitude → Taylor → Sturm で厳密判定 (float はサイジングのみ)。
2. **inner の正確化** (本定理の鍵):
   上側 inner = v + (1+v)(1+κ/d)δ、下側 inner_l = v + (1+v)(L̲−1)。
   v = v_true では e = 1+v が恒等式なので、e^δ ≤ 1+(1+κ/d)δ (κ = 14K/(28−K)、G2k) と
   e^x ≥ 1+x (無条件) から両リンクが**緩めなしで**成立する。
3. **恒等式 G1c/G7b**: lim_{d→∞} d·δ(d,v) = (2v+1)/(4v) — log R の 1/d 係数
   1/(2t)+1/(2c) (t ~ 2vd) と全ピーススラック O(1/d²) 以下から導かれ、
   多項式恒等式 4v·c₃₂ = (2v+1)·c₃₃ (cᵢ は L̄ の分子/分母の d-係数) として
   sympy 完全展開で機械証明。これにより R⁺(∞,v) = R⁻(∞,v) = 0 が全 v で正確に成立し、
   d·R⁺, d·R⁻ が有界 → G3/G4 が全 d ≥ 28 で証明可能。
4. **失敗設計の記録** (再発防止): δ係数を (1+VHI) に緩めると R⁺(∞,v) ∝ (VHI−v) > 0
   で G3 が巨大 d で偽 (EC の drift の再現)。定数部 v(1+μ), μ>0 は 2vdμ の線形ドリフト。
   「正確な (1+v)」であることが本質。

## 定数 (BETA と完全同一)

K = 18/25、κ = 126/341、C_u = 187/100、C_l = 393/100、KE = 120(2+2VHI)(567/566)⁶(28/27)⁵/3⁵、
d₀表 {1: 28, 1/2: 28, 1/5: 28, 1/10: 40, 1/20: 79, 1/50: 197, 1/100: 394}。
sup d·δ = 0.69492661@28、sup d·R⁺ = 1.84204245@28、sup −d·R⁻ = 3.90633835@28
(975 d-点 × 5 v-点 float サイジング + 厳密ゲートで再証明)。

## 検証 (8/8 PASS)

V1 定数回帰 / V2 e-サンドイッチ (厳密分数) / V3 配管回帰 (独立スクラッチ実装と 18 点完全一致) /
V4 意味論サンドイッチ (真の e で log R(t⁺) ≤ L̄ 等を 288 チェック、窓幅 convention を直接検証) /
V5 インスタンス検査 (7ε × 3d の厳密整数 f_d) / V6 eps 項 / V7 ゲート多項式 135 点直接評価 /
V8 d₀ 表。導出 34/34 ゲート (7 秒)、検証 49 秒。

## 限界と次課題

- 主張は t_d(d) := min{t≥3: I_d<0} (K8118 対角軸) のみ。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- E(d) の値域の正確な幅 (幅 1 か、NL の osc ≥ 1 との突き合わせ) が次の未解決。
  単位窓 (ceil 恒等式) の3次解析、(y,u,v) 3変数一括ゲートが候補。
