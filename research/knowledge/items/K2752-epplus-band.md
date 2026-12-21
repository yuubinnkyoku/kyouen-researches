---
id: K2752
title: "定理 ep+ band の全称負号と edge-sign 判定の両窓全称化・j=0 flicker の完全クローズ [PROVED]: (1) **補題 DECOMP** [PROVED・全称・機械 1.11e-15] — ep+ 窓で h^+_c(θ) = 2[T1(c;θ) − T2(θ)]・T1(c;θ) = sin(cθ)·g(x′−cθ)・T2(θ) = sin((j+2)θ)·g((j+2)θ−x′)・x′ = 2kθ−π/2（原子変換: g(2rθ) = g(2cθ−x′)・f(fiθ) = g(x′−2(j+2)θ)・box = 2cos x′・積和公式 2 sin A g(B) = f(A+B)+g(A−B)）。g は偶関数でないため「T2 = T1(j+2)・除外メンバーで h ≡ 0」は誤り（訂正: 除外メンバーは 2 sin(fiθ) − 2 sin(2kθ) に退化するのみ）。(2) **定理 BAND-NEG** [PROVED・全称] — 全 j ≥ 0, k ≥ j+3, 1 ≤ c ≤ j+1 で h^+_c < 0 が ep+ 開窓内で成立（band は決して条件付きにならない）・例外 (j,k,c) = (0,3,1) のみ条件付き（h_lo = 1−√2 < 0・h_hi ∈ (0.0429, 0.0431) > 0・BigInt 有理数認証・IVT）。場合分け: γ = x′−cθ, β = (j+2)θ−x′ で c ≥ 3 は g(γ) < 1 < g(β)・sin(cθ) < sin((j+2)θ)、c = 2 と c = 1 (j ≥ 2) は γ < β ∈ (0, π/4)、c = 1 j = 1 は sin 3θ = sin θ(3−4sin²θ) > sin θ·√2（131/49 > √2・θ < π/11 < 2/7）、c = 1 j = 0 は h < 0 ⟺ tan δ < R(θ) := (cos θ−sin θ)/(3cos θ−sin θ) で R′ = −2/(3cos θ−sin θ)² < 0・tan δ < tan(π/22) < 14/97 < 1/4 < R(θ)（π < 22/7・全定数有理数認証）。(3) **系 E+** [PROVED・全称] — 有効メンバーは caseA (c ≥ j+3) ∪ band (c ≤ j+1) で被覆（c = j+2 は除外・caseB は被覆に不要）⟹ edge-sign 判定（内部根 ⟺ h_lo < 0 < h_hi）が ep+ 側も全メンバーで全称成立（caseA は K2750 M+・band は BAND-NEG・例外は両側真）。K2749 追補⑦の 70716/70716 観測は両窓とも全称定理に昇格。census 48974+48974 member・不一致 0・端点マージン ≥ 5.46e-6。(4) **系 FLICKER-CLOSE** [PROVED・全称] — (j,r) = (0,1)（s=1 member）は両窓で決して条件付きにならない（ep−: h_lo < 0 かつ h_hi ≡ 0 + M- ⟹ 開窓内 h < 0・ep+: h_lo ≡ 0（member = 2cos w = box・閉形式照合）+ caseA M+ ⟹ 開窓内 h > 0・k=3 は 2r = fi で除外）。共有境界値 2cos((j+r)w)−2cos w = 0 ⟺ (j,r) = (0,1)（退化の一意性）。j=0 flicker の完全パターン =「どの k でも条件付きにならない」・散発ヒットは境界接触アーティファクト確定。"
kind: proposition
status: proved
aliases:
- epplus-band
- band-neg
- eplus-universal
- flicker-close
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2750
  note: OPEN 項目「ep+ band（c ≤ j+2・caseB 外）の条件付き不在の全称化」を BAND-NEG でクローズ。系 E+ は同 item の系 E− の ep+ 側対応で、caseA/caseB の M+ 単調性を前提に edge-sign 判定を両窓全称に昇格。j=0 flicker の OPEN 項目も FLICKER-CLOSE でクローズ
- type: extends
  target: K2749
  note: 未解決リストの「j=0 flicker の完全パターン特徴化」をクローズ（どの k でも条件付きにならない・両窓の境界接触アーティファクト）。追補⑦の edge-sign 観測 70716/70716 が両窓とも全称定理に昇格
- type: related
  target: K2748
  note: s=1 member (r = j+1) の永久性の j = 0 境界ケース: F_0 の linger は両窓で非条件付き（共有境界値 ≡ 0 の唯一の退化メンバー）で、K2748 の永久 linger 定理の j ≥ 1 量化と整合
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j = {+g_{2r}+f_{2k−4−2j}}・ep± 窓と box の定義・famdrift.js 規約）
artifacts:
- path: research/experiments/epplus-band-2350z-20261220/README.md
  role: writeup
  note: DECOMP/BAND-NEG/E+/FLICKER の結果概要とエピステミック状態
- path: research/experiments/epplus-band-2350z-20261220/PROOF.md
  role: proof
  note: DECOMP・BAND-NEG（5 場合分け）・E+・FLICKER の手証明（初等不等式のみ・各ステップの機械検証指示つき・j=0 端点の鋭い評価 1−sin w−cos w < 0 を含む）
- path: research/experiments/epplus-band-2350z-20261220/bandneg.js
  role: verification-script
  note: モード [0]〜[6]: DECOMP 恒等式・band census・edge-sign vs root-scan 全メンバー census（端点符号変化込み）・例外の BigInt 有理数認証・証明構成不等式の全点検査・FLICKER 両窓認証・large-k spot check
- path: research/experiments/epplus-band-2350z-20261220/outputs/bandneg-results.txt
  role: verification-output
  note: 最終実行の出力（20 OK・違反 0・2 回実行で byte 一致・決定的）
---

## 概要

K2750 の残る OPEN「ep+ band の条件付き不在の全称化」と K2749/K2750 の
「j=0 flicker パターンの特徴化」を、DECOMP 恒等式を軸にした初等証明で
クローズした。両窓の edge-sign 判定（内部根 ⟺ h_lo < 0 < h_hi）が
全メンバーで全称成立し、F_j ladder の条件付き判定は窓端の評価だけで
完全に決定される（ep− 側は K2750 系 E−・ep+ 側は本 item の系 E+）。

## 補題 DECOMP [PROVED・全称]

ep+ 窓で x′ = 2kθ−π/2 とおくと、3 つの原子変換
（g(2rθ) = g(2cθ−x′)・f(fiθ) = g(x′−2(j+2)θ)・box = 2cos x′）と
積和公式 2 sin A·g(B) = f(A+B) + g(A−B) により、全メンバーで

    h^+_c(θ) = 2[sin(cθ)·g(x′−cθ) − sin((j+2)θ)·g((j+2)θ−x′)]

が純代数的に成立（機械 1.11e-15・41048 点）。**訂正**: 主張の核だった
「T2 = T1(j+2)」は誤り（g は偶関数でない: g(−z) = cos z − sin z ≠ g(z)）。
除外メンバー c = j+2 は h ≡ 0 ではなく 2 sin(fiθ) − 2 sin(2kθ)
（member = 2 sin(fiθ) への退化）で、DECOMP 恒等式自体は全 r で成立。

## 定理 BAND-NEG [PROVED・全称]

窓の幾何（x′/θ ∈ (2, 2.5)・δ = x′−2θ ∈ (0, v/2)・2δ < θ・
γ = x′−cθ・β = (j+2)θ−x′）の上で 5 場合分け:

- **c ≥ 3**: γ ∈ (−π/4, 0) ⟹ g(γ) < 1、β ∈ (0, π/4) ⟹ g(β) > 1、
  sin(cθ) < sin((j+2)θ)（(j+2)θ < π/2）⟹ h^+ < 0。
- **c = 2**: γ = δ・β = jθ−δ・γ−β = 2δ−jθ < 0 ⟹ γ < β ∈ (0, π/4)・
  sin(2θ) < sin((j+2)θ) ⟹ h^+ < 0。
- **c = 1, j ≥ 2**: γ = θ+δ・β = (j+1)θ−δ・γ−β = 2δ+(1−j)θ < 0 ⟹
  同様に h^+ < 0。
- **c = 1, j = 1**: γ = θ+δ > β = θ−δ で前の議論が効かない。
  sin 3θ = sin θ(3−4sin²θ) > sin θ·131/49 > sin θ·√2 ≥ sin θ·g(γ)
  （θ < π/11 < 2/7・(131/49)² = 17161/2401 > 2）かつ g(β) > 1 ⟹ h^+ < 0。
- **c = 1, j = 0**: h^+ < 0 ⟺ tan δ < R(θ) := (cos θ−sin θ)/(3cos θ−sin θ)。
  R′ = −2/(3cos θ−sin θ)² < 0（分子分母微分の直接計算）で R は狭義減少、
  tan δ < tan(π/22) < 14/97 < 1/4 < R(θ)（π < 22/7・tan(π/11) < 1/3
  ⟹ R > 1/4・全定数有理数認証）⟹ h^+ < 0（k ≥ 4）。

例外 (j,k,c) = (0,3,1)（k = 3 では θ_hi = π/7 で定数評価が壊れる）:
h_lo = 1−√2 < 0（√2 > 1414/1000）かつ h_hi = f(2π/7)+f(3π/7)−2sin(π/7)
∈ (0.0429, 0.0431) > 0（BigInt 有理数区間・交代級数の剰余評価）。
IVT で開窓内に根 ⟹ band 唯一の条件付き。

band 端点: h_lo < 0 も全称（j ≥ 1 は 2cos((j+1)w)−2cos w < 0 上界・
j = 0 は上界が退化するので鋭い評価 1−sin w−cos w < 0
（(sin w+cos w)² = 1+sin 2w > 1）で置換）。

## 系 E+ [PROVED・全称]

有効 c ∈ {1..k−1}\{j+2} は caseA（c ≥ j+3）∪ band（1 ≤ c ≤ j+1）で
被覆（caseB は不要）。caseA は K2750 補題 M+ で窓内狭義単調増加 ⟹
単調性 + IVT で「内部根 ⟺ h_lo < 0 < h_hi」。band 非例外は h < 0
（BAND-NEG）⟹ 内部根なし・h_hi ≤ 0 で右辺も偽。例外は両側真。
よって **edge-sign 判定は ep+ 側も全メンバー全称成立**。
census（j=0..6・k ≤ 120・全 r・両窓・200 点 root-scan・端点符号変化込み）:
48974+48974 member・不一致 0・端点マージン ≥ 5.46e-6（退化 (0,1) は
別扱い・下記）。K2749 追補⑦の 70716/70716 観測は両窓とも全称定理。

## 系 FLICKER-CLOSE [PROVED・全称]

(j,r) = (0,1) は唯一の退化メンバー（共有境界値 2cos((j+r)w)−2cos w = 0
⟺ j+r = 1）で、k ≥ 4 で:

- ep− 窓: h_lo = f(3u/2)−f(5u/2) < 0（f 狭義増加）・h_hi ≡ 0
  （共有境界恒等式）+ K2750 補題 M− ⟹ 開窓内 h < 0。
- ep+ 窓: h_lo ≡ 0（θ_lo = w/2 で member = g(w)+f((k−2)w) = 2cos w
  （(k−2)w = π/2−w）・box = 2 sin(kw) = 2cos w（kw = π/2+w）・
  閉形式照合）+ caseA M+ ⟹ 開窓内 h > 0。

どちらの窓でも内部根なし ⟹ **j=0 flicker の完全パターンは
「どの k でも条件付きにならない」**。散発ヒットは ep− では θ_hi 側・
ep+ では θ_lo 側の境界接触アーティファクト。機械: ep− h_lo max =
−3.93e-4・|h_hi| ≤ 8.9e-16・ep+ |h_lo| ≤ 4.4e-16・開窓内走査
（k=4..600）で max h = −1.35e-5 / min h = +6.8e-6。

## エピステミック状態

- DECOMP・BAND-NEG・E+・FLICKER-CLOSE は全称 PROVED（初等不等式のみ。
  機械検証は数値の補助確認で、証明の本体は kit PROOF.md の手証明）。
- 例外 (0,3,1) の端点は BigInt 有理数認証 [CERTIFIED]。
- census・large-k spot check（k ≤ 10⁶・max h^+ = −1.57e-6）は
  有限計算 [COMPUTED]。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
