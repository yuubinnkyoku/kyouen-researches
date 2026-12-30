---
id: K8129
title: CAPS 対角閾値の切片極限は存在しない — 定理NL (任意の整数値列で lim (t_d − 2(e−1)d) 不存在・osc ≥ 1。K8128 §9 次課題「切片極限 = β」の全称反駁。e 無理性 + Kronecker 稠密性 + 整数値補題の3要素。データ d=601..3000 で v = t_d − αd − β ∈ [−1.20e−4, 0.99966]、単位窓 2400/2400、十分位ほぼ完全一様 (回転軌道)。
kind: theorem
status: proved
topics: [fixed-width, caps-counting, asymptotics, number-theory, verification]
aliases: [caps-nolimit]
relations:
- type: refutes
  target: K8128
  note: K8128 §9 が次課題として掲げた「lim_{d→∞}(t_d(d) − 2(e−1)d) = β (切片極限)」を反駁。命題は整数値列である t_d に対して原理的に偽 (どの証明戦略・K-エスカレーションも成功不能)。さらに案自体の条件 Δα·d₀(ε,K) < ε は d = d₀ でしか drift を制御せず ∀d ≥ d₀ を満たせないという独立の欠陥も指摘 (修正 = K8130 の d 依存ラング)。BETA 型の窓 (⌊⌋/⌈⌉ の ±1 slack) からは幅 2 未満の窓は原理的に取り出せない。
- type: related
  target: K8118
  note: 定理CF (T(d) = αd+β+γ/d+O(d⁻²)) + ⌈T(d)⌉ = t_d (d ≤ 3000) が全 d で成り立てば v(d) ∈ [γ/d, 1+γ/d) で limsup = 1・liminf = 0・osc = ちょうど 1 (定理NL の ≥ 1 はシャープ)。d=1547 の例外 (frac(x) = 1.20e−4 < |γ|/d) は CF 予言閾値と整合 (期待例外数 Σ|γ|/d ≈ 0.69 に対し観測 1)。
- type: related
  target: K8130
  note: 定理NL (osc ≥ 1・上方) と定理EC (E ∈ [−1,1] の両側窓) で E(d) := t_d − αd − β の2次漸近挙動が「幅2の窓に閉じ込め・幅1以上で振動」に確定。残る本命は単位窓 (ceil 恒等式、3次解析必要)。
artifacts:
- path: research/experiments/caps-nolimit-20261230/README.md
  role: proof
  note: 定理NL 完全手証明 (補題E: Fourier による e 無理性、補題D: Kronecker 稠密性、補題I: 整数値補題 — v(d) = k(d) − f(d) が長さ < 1 の区間に最終的に入り続けることは不可能、S(J) の測度 = |J| と稠密性による矛盾)。プログラム修正 (切片の正しい3層定式化)。
- path: research/experiments/caps-nolimit-20261230/scripts/nolimit_verify.py
  role: verifier
  note: X0–X10 fail-closed 機械検証 (stdlib + sympy + mpmath、~1 秒)。X1 Fourier q!*e ∉ ℤ を q=1..300 完全有理数で実装、X4 区間補題 500 例、X5 2クラス検査 (frac ∈ (1/2,5/8) の 298 点すべて dist(x_d,ℤ) > 1/4)、X6 単位窓 2400/2400、X7 gap ≥ 0.999、X8 アンカー回帰、X9 回転密度 (円周最大隙間 7.19e−4)、X10 全候補 L の違反 ≥ 100。
- path: research/experiments/caps-nolimit-20261230/output/nolimit_verification.json
  role: evidence
  note: 14/14 ゲート PASS + 経験値一式 (v min/max/gap、十分位ヒストグラム [241,240,240,239,239,241,241,240,240,239]、例外点 d=1547)。
scope: 定理NLは全称・厳密 (t_d が CAPS 閾値であることは不使用、整数値列 + α = 2(e−1) の無理性のみ)。t_d(d) への適用は t_d が d ≥ 3 で全定義の整数列であることに依存 (d ≥ 28 は K8128、d ≤ 27 は K8118)。単位窓・gap → 1・期待例外数・回転一様性は d = 601..3000 の有限観察。11×11 判定・q=3・Grundy には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 手証明 (キット README §3) + 14 ゲート機械検証 ALL PASS。入力データ td_d601_3000.json は sha256 823fc86a ゲートで既出版値と照合 (caps-slope-20261230 の転写、caps-bt-20261230 原本)。
---
