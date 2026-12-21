---
id: K2750
title: "定理 F_j 窓の θ 単調性 (MONO) と edge-sign 判定の全称化・順序・MIRROR [PROVED]: (1) **補題 M−** [PROVED・全称] — ep− 窓で全 member r ≤ k−1 について h′(θ) ≥ 2k−2j−4 ≥ 2 > 0（j ≥ 0・k ≥ j+3・初等不等式のみ: 2kθ = π/2+x′, x′ ∈ (0, w] で f(2kθ) = g(x′) ≥ 1・fiθ ∈ (0, π/2) で g(fiθ) ≥ 1・2θ ∈ (0, π/2) で f(2θ) ≥ −1・2rθ ∈ (0, π/2] で f(2rθ) ≤ 1）。h は窓内厳密単調増加。(2) **補題 M+** [PROVED・covered class] — ep+ 窓で caseA (r ≤ k−j−3・右腕を含む) は h^+′ > 2+4k/(k−1) > 0（鍵: 2k(f−g) = 4k·sin x′ と Jordan sin x′ > 1/(k−1)）、caseB (2rθ_hi ≤ π/4) は h^+′ > fi+4k/(k−1) > 0。残る band (r = k−c・c ≤ j+2・caseB 外) は単調でない（min h^+′ = −19.07）— 単調性の主張なし・条件付き实例は拡張センサス (j=0..8・k ≤ 600) で退化 (j=0,r=2,k=3) の1件のみ [OPEN → K2752 で全称クローズ: band は例外 (j,k,c)=(0,3,1)（= 退化 (j=0,r=2,k=3)）のみ条件付き・他は開窓内終始負]。(3) **系 E−** [PROVED・全称] — ep− 窓で「内部根存在 ⟺ h_lo < 0 < h_hi」（M− + IVT）。K2749 追補⑦の edge-sign 観測 70716/70716 を昇格。root-scan との不一致 82 件はすべて j=0, r=1 (s=1 member・共有境界値 ≡ 0 の退化境界) で内部根ではなく境界接触、j ≥ 1 は 0 件。ep+ 側は covered class で同値。(4) **系 O** [PROVED・s=2・j ≥ 1] — k*_off < k*_death が全称（M− の点別 h_lo(k) < h_hi(k) + 追補⑥の両端単一交叉 [PROVED] + 連続性。k*_death ≤ k*_off を仮定すると中間 k で h_lo > 0 > h_hi が点別順序に矛盾）。K2749 未解決 (a) クローズ。bisection 30/30 (j=1..30)。(5) **floor 構造** [COMPUTED 12/12] — 実測整数寿命 = floor(実数交叉 k*)（k_off・k_death 両側で完全一致）。(6) **補題 MIRROR** [PROVED] — 共有境界 π/(4k−4) で h_shared(k−c) = h_shared(c−1)（2(k−c)θ = π/2−(c−1)w の g(π/2−x) = g(x) 交換・f(fiθ) と box は r 非依存）。K2749 追補⑧の c=j+3 恒等式の一般化・機械 8.88e-16。"
kind: proposition
status: proved
aliases: []
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2749
  note: 追補⑥の単一交叉補題（PROVED）を前提に順序系 O を導出し、追補⑦の edge-sign 観測 70716/70716 を ep− 側全称・ep+ 側 covered class に昇格。追補⑧の共有境界恒等式を MIRROR に一般化。未解決 (a) をクローズ
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j = {+g_{2r}+f_{2k−4−2j}}・ep± 窓と box の定義・famdrift.js 規約）
- type: related
  target: K2748
  note: ep+ 側の単調性は covered class（caseA/caseB）まで。K2748 の永久 linger (s=1) は caseA/B の外の境界 member だが追補⑥の傾きゼロ場合として既に処理済み
artifacts:
- path: research/experiments/mono-edgesign-2245z-20261220/README.md
  role: writeup
  note: MONO 補題・系 E−/O・MIRROR の結果概要と epistemic status
- path: research/experiments/mono-edgesign-2245z-20261220/PROOF.md
  role: proof
  note: M−/M+ caseA/caseB/E−/O/MIRROR の手証明（初等不等式のみ・各ステップの機械検証指示つき）
- path: research/experiments/mono-edgesign-2245z-20261220/mono.js
  role: verification-script
  note: モード [0]〜[10]: 導関数 FD 照合・M−/M+ 数値センサス・bound 違反チェック・edge-sign vs root-scan 全 (j,k,r) census・bisection 順序・band 拡張センサス・MIRROR 照合
- path: research/experiments/mono-edgesign-2245z-20261220/outputs/mono-results.txt
  role: verification-output
  note: 最終実行の出力（2 回実行で byte 一致・決定的）
- path: research/experiments/epplus-band-2350z-20261220/README.md
  role: writeup
  note: 追補: ep+ band の全称決定（BAND-NEG）・系 E+・FLICKER-CLOSE（証明は同 kit PROOF.md・詳細は K2752）
---

## 概要

K2749 の未解決 (a)「k_off < k_death の順序の全称証明」と、追補⑦の
edge-sign 観測（70716/70716・有限）を、窓の θ 単調性（MONO 補題）から
全称証明に昇格した。すべて初等不等式のみの証明で、各構成不等式は
機械検証（違反 0）されている。

## 補題 M−（ep− 窓の単調性）[PROVED・全称]

h = g(2rθ)+f(fiθ)−g(2θ)−g(2kθ) の導関数は

    h′ = −2r·f(2rθ) + fi·g(fiθ) + 2·f(2θ) + 2k·f(2kθ)

で、ep− 窓 (π/(4k−3), π/(4k−4)) 上の各項は

- 2kθ = π/2+x′, x′ ∈ (0, w], w = π/(2k−2) ≤ π/4 ⟹ f(2kθ) = g(x′) ≥ 1
- fiθ ∈ (0, π/2) ⟹ g(fiθ) ≥ 1
- 2θ ∈ (0, π/2) ⟹ f(2θ) ≥ −1
- 2rθ ∈ (0, π/2] (r ≤ k−1) ⟹ f(2rθ) ≤ 1

より h′ ≥ 2k+fi−2−2r = 4k−2j−6−2r ≥ 2k−2j−4 ≥ 2 > 0
（全 j ≥ 0・k ≥ j+3・1 ≤ r ≤ k−1）。数値: センサス grid で
min h′ = 5.5971（bound slack ≥ 3.5971）・構成不等式違反 0。

## 補題 M+（ep+ 窓・covered class）[PROVED]

ep+ 窓 (π/(4k−4), π/(4k−5)) では 2kθ = π/2+x′, x′ ∈ (w, π/2) で

    2k(f(2kθ)−g(2kθ)) = 4k·sin x′ > 4k/(k−1)  （Jordan・x′ > w）

- caseA (r ≤ k−j−3・右腕 r = k−(j+3) を含む): 2rθ < π/2 で
  f(2rθ) < 1 ⟹ h^+′ > 4k/(k−1)+fi−2r ≥ 2+4k/(k−1) > 0
- caseB (2rθ_hi ≤ π/4): f(2rθ) < 0 ⟹ h^+′ > fi+4k/(k−1) > 0

数値: min caseA = 13.21・min caseB = 10.82。残る band
（r = k−c・1 ≤ c ≤ j+2・caseB 外）は単調でない（min h^+′ = −19.07
at j=12,k=15,r=14）ので主張しない。band の条件付き实例は拡張
センサス（j=0..8・k ≤ 600）で退化 (j=0,r=2,k=3) の1件のみ [→ K2752 で全称クローズ: 例外 (j,k,c)=(0,3,1) のみ条件付き・他は開窓内終始負]。

## 系 E−（edge-sign 判定の全称化）[PROVED]

M− より h は連続かつ窓内厳密単調増加 ⟹ **内部根存在 ⟺
h_lo < 0 < h_hi**（IVT + 単調性）。全称（j ≥ 0・k ≥ j+3・全 r）。
census（j=0..6・k ≤ 120・全 r・両窓・48 点 root-scan）での不一致
82 件はすべて j=0, r=1: s=1 member の共有境界値 ≡ 0（K2749 追補⑥）
の境界接触で内部根ではなく、j ≥ 1 は 0 件。よって K2749 追補⑦の
70716/70716 観測は ep− 側は全称定理・ep+ 側は covered class として
説明完了。ep+ band は K2752（BAND-NEG）で全称決定: 例外 (j,k,c) = (0,3,1) のみ条件付き・他は開窓内終始負（観測上空の正体）。

## 系 O（順序 k*_off < k*_death）[PROVED・s=2・j ≥ 1]

M− の固定 k での単調性より h_lo(k) < h_hi(k) が点別成立（θ_lo < θ_hi）。
追補⑥（K2749・PROVED）より h_lo(k)・h_hi(k) はそれぞれ k について
ただ1度の上向き交叉を持つ。k*_death ≤ k*_off と仮定すると、
中間の k（または等号時の連続性）で h_lo > 0 > h_hi が点別順序に矛盾。
故に k*_off < k*_death。bisection 30/30（j=1..30）。
**K2749 未解決 (a) クローズ。**

## floor 構造 [COMPUTED 12/12]

実測の整数寿命は実数交叉の床関数: floor(k*_off) = k_off・
floor(k*_death) = k_death が j=1..12 で 12/12 完全一致
（k*_off = 10.291, 19.717, 32.284, 47.992, 66.842, 88.833, 113.966,
142.241, 173.657, 208.214, 245.913, 286.754 / k*_death = 20.912,
40.545, 66.463, 98.664, 137.148, 181.916, 232.966, 290.300, 353.918,
423.818, 500.002, 582.468）。整数階段の正体は floor。

## 補題 MIRROR [PROVED]

共有境界 θ = π/(4k−4) で 2(k−c)θ = π/2−(c−1)w であり
g(π/2−x) = g(x) ⟹ g(2(k−c)θ) = g(2(c−1)θ)。f(fiθ)・box は r 非依存
なので h_shared(k−c) = h_shared(c−1)（機械 8.88e-16）。
c = j+3 で K2749 追補⑧の h_shared(k−j−3) = h_shared(j+2) を再現。
右腕と linger が共有境界を同時横切る機構の一般形。

## エピステミック状態

- M−・M+ caseA/caseB・E−・O・MIRROR は全称 PROVED（初等不等式のみ。
  機械検証は数値の補助確認で、証明の本体は PROOF.md の手証明）。
- ~~ep+ band（r = k−c・c ≤ j+2・caseB 外）は OPEN~~ [2350z・K2752 で
  クローズ: BAND-NEG 全称証明 — band（実効的に 1 ≤ c ≤ j+1・c = j+2 は
  2r = fi で常に除外）は開窓内終始負・例外 (j,k,c) = (0,3,1) のみ条件付き。
  edge-sign 判定は ep+ 側も全メンバー全称成立（系 E+）・flicker (j,r)=(0,1)
  も両窓非条件付き（FLICKER-CLOSE）]。
- floor 構造・bisection は有限計算 [COMPUTED]。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## 追補（2350z・epplus-band kit・K2752）

**ep+ band の全称決定（BAND-NEG）と edge-sign 判定の両窓全称化（系 E+）・
j=0 flicker のクローズ（FLICKER-CLOSE）** [PROVED・全称・K2752]:

band（r = k−c・1 ≤ c ≤ j+1・c = j+2 は 2r = fi で常に除外メンバー）は
DECOMP 恒等式 h^+_c(θ) = 2[sin(cθ)·g(x′−cθ) − sin((j+2)θ)·g((j+2)θ−x′)]
（x′ = 2kθ−π/2・機械 1.11e-15・全メンバーで純代数的に成立）から
5 場合分け（c ≥ 3 / c = 2 / c = 1 j ≥ 2 / c = 1 j = 1 / c = 1 j = 0）で
開窓内終始負。例外 (j,k,c) = (0,3,1) のみ h_lo = 1−√2 < 0 <
h_hi ∈ (0.0429, 0.0431) で条件付き（BigInt 有理数認証・IVT）。
有効メンバーは caseA (c ≥ j+3) ∪ band (c ≤ j+1) で被覆（caseB は被覆に
不要）⟹ **edge-sign 判定（内部根 ⟺ h_lo < 0 < h_hi）は ep+ 側も
全メンバーで全称成立**（caseA は本 item 補題 M+・band は BAND-NEG・
例外は両側真）。census 48974+48974 member・root-scan（端点符号変化込み）
との不一致 0・端点マージン ≥ 5.46e-6・large-k spot check（k ≤ 10⁶）でも
負。退化 (j,r) = (0,1) は両窓で非条件付き（FLICKER-CLOSE・共有境界値
2cos((j+r)w)−2cos w = 0 ⟺ j+r = 1 の一意性含む）。
本 item (2) の band [OPEN] と K2749 の flicker OPEN はクローズ。
