---
id: K3046
title: "対角窓のhiレンジ厳密構造（パリティフリー定理A′）[PROVED]（一般レイ・k偶・band n・s*∈(0,1)・クリーンドメイン）: 共鳴恒等式(k−2s)φ=πが族中心2c_mφ=(2m+1)π/4を厳密に与え、位置pが全族共通の角度座標（対角方向から2φ単位）となり、位置残差はρ_m=frac((−1)^m(A_m−(2m+1)u))、A_m=frac((2m+1)w/4)、w=(κ−n) mod 4、u=s*/4のパリティフリー形式で決定（旧単一band定数形式β_m=κ′/8−n₄/4+q_muはw偶数のみ正当、w奇数はA_m∈{1/4,3/4}交代が必須＝erratum、出版済みK3039定理Bのb0行は一般形式で厳密再現なので既刊不変）+ μ=min_m dist(ρ_m,ℤ+1/2)に対し最善対角窓はm*=argmin dev_mが閉じるspan-1窓でWdiag=2N^k sinφ·sin(π/4+2φμ)が厳密に成立 + span-1補題（4族位置格子の5連続要素のスパンは常に厳密に1・先頭末尾同族・窓再構成rungs完全決定）+ 6位相残差/gap表（残差{3u,7u,1−5u,1−u}のソート6レジーム、境界s*∈{1/3,1/2,4/7,2/3,4/5}=衝突/ラップ点、gap列は恒等的に和1）+ μ(c_i)のQ(√2)厳密表（8定数×k mod 8×n mod 4の128項、各定数4値サイクル）+ σ対称性パリティ定理（μ(c;κ,n)=μ(1−c;κ,n−1)が全cで成立⟺w偶数、ℤ+1/2の鏡映中心の議論、センサス128/128、d-table符号反転は無条件）+ 交差シフト1次法則s_c=c_i+d_iμ(c_i)φ+O(φ²)（d-table=√2/a′: b0:+√2/4, c1:−√2, c2:+√2/2, c3:−√2/3, c4:+√2/3, c5:−√2/2, c6:+√2, c7:−√2/4、b0行はK3039定理B c(κ)=(√2/4)μ₀φを厳密再現）+ 交差シフト2次法則δ₂=[2d_iμμ′−2μ²−1/6+A²/6+B²/2]/(√2a′)（μ′=片側μ傾き、A=1/√2、B=cos引数、B²/2項がn依存、b0族のn²係数√2=定理B′のn²φ²項、2階差分2√2実測確認）+ 交差シフト3次法則d₃=[(1/√2)(2μ′δ₂−4μμ′d₁c−(4/3)μ³−μ/3)+d₁c(a′(B²/2+1/4)+Bb′/√2)]/a′（φ⁴バランス、d₁c=√2μ/a′、b′=dB/ds*はφ⁴項に初めて入る）+ 交差シフト4次法則d₄={A₀[2μ′d₃−4μμ′δ₂−2μ′²d₁c²−4μ²μ′d₁c+(2/3)μ⁴−μ′d₁c/3+μ²/3+1/120]+δ₂[a′(A₀²+B²)/2+A₀Bb′]+d₁c²[A₀(a′²+b′²)/2+Ba′b′]−(A₀⁵+10A₀³B²+5A₀B⁴)/120}/a′（φ⁵バランス、A₀=1/√2、b0族のB⁴係数は厳密に5/(96√2)でμ非依存＝経験的gap/φ≈0.0369·B⁴の正体）+ 96ケース60桁decimal再solve（t∈{31687,64902}×全8交差×12レコード、gap/φがd₄と~1e-4相対で一致・残差=δ₅φ・経験δ₅抽出・σ対称性遵守）+ float64精度床の実証（窓形式がO(φ)のため評価誤差~εφ→交差根~ε→r₃ノイズ~ε/φ³、t≥31687のfloat64行の乖離の正体、60桁再solveで法則はφ=1.5e-5まで一様成立、φ<1e-4のfloat64行は3次以上の残差に使えない）+ 交差シフト5次法則d₅={A₀[2μ′d₄−4μμ′d₃−4μ′²d₁cδ₂−4μ²μ′δ₂−8μμ′²d₁c²−(8/3)μ³μ′d₁c+(4/15)μ⁵−μ′δ₂/3+(2/3)μμ′d₁c+(2/9)μ³+μ/60]+d₃[a′(A₀²+B²)/2+A₀Bb′]+d₁cδ₂[A₀(a′²+b′²)+2Ba′b′]+d₁c³(a′³+3a′b′²)/6−d₁c[a′(A₀⁴+6A₀²B²+B⁴)+4A₀B(A₀²+B²)b′]/24}/a′（φ⁶バランス、Θ⁷/5040項はφ⁷で非入、d₅はdiag側φ⁶には非入、92ケースで経験δ₅と一致: 中央値相対偏差0.09%・p90 0.7%、残差=δ₆φでc3族δ₆≈0.021·B⁶がn=3,4,5で定数）+ 633レコード全数厳密検証（P1: 窓再構成→bigint W→sha256が記録Wdiag.sha256と633/633完全一致・μ-tie 0・fallback 0、P2: span偏差正確に0.0・rung集合633/633、P3: verdict整合633/633、P4: 交差近傍86レコードで厳密閉形式勝者予測86/86 AGREE、P5: 86厳密交差解でresid/φ²がδ₂予測と一致（φ<5e-3で最大0.7%・中央値0.03%・最大φ=4e-2でも4.98%=O(φ³)スケール）、P1 float modelはrf floor 2.488e-15、P0/P6生成器回帰+決定性）+ K3044/0920zシフト観測の定量説明（c_2@t=1012厳密解+6.24e-5・c_6@t=25は+8.12e-3で1次予測+1.71e-3の不足を2次項+6.4e-3が説明しVFAM勝利観測を完全説明・c_5@t=125は−4.46e-4・c_7@t=1076=0.8232075738・c_1@t=1140=0.2927490007・c_3@t=1131=0.4309333691はいずれも既刊ブラケット内）"
kind: proposition
status: proved
topics:
- k-ladder
- resonance-rays
- theorem-tt
- diag-window
- crossover-constants
- eps1
aliases: []
relations:
- type: extends
  target: K3039
  note: 対角窓法則（定理A/B/B′）のhiレンジかつ全wパリティへの一般化。定理A′はパリティフリー残差式でw奇数を含む全ケースを被覆し、1次交差シフト法則のb0行はK3039定理B c(κ)=(√2/4)μ₀φを厳密再現、2次法則のB²/2項は定理B′のn²φ²項（係数√2）を含む。旧作業ノートの単一band定数形式のw偶数限定性をerratumとして明示（未出版主張の修正、K3039の出版済み結果は不変）。
- type: related
  target: K3044
  note: 交差定数c_1..c_7（A(s)=1/√2の解）と軸族積形式を借用し、O(φ)シフトを1次・2次法則で定量説明。c_6@t=25のVFAM勝利観測(+2.05e-5)は厳密交差解+8.12e-3と2次項で完全説明、c_2@t=1012・c_5@t=125の観測も整合。
- type: related
  target: K3045
  note: 軸族のa_2位相表・積形式（F/E/G/J/H/H'/I/Em）を交差モデルの対抗側として使用。本項目は対角格子側（4族位置格子・6位相残差表）であり、頂点クラスタ位置格子Λとは別格子。P4近傍監査86/86は両キットの交差ブラケット設計レイで相互整合。
artifacts:
- path: research/experiments/ktpi-diag-hi-range-exact-1015z-20261223/notes/diag-hi-exact-proof.md
  role: proof
  note: 定理A′の証明ノート（§1-10、[PROVED]/[PROVED-1]/[COMPUTED]区分、英語）。位置-角度写像・パリティフリー残差式とerratum・span-1補題・6位相表・σパリティ定理・1次/2次交差シフト法則・検証要約・限界を含む。
- path: research/experiments/ktpi-diag-hi-range-exact-1015z-20261223/scripts/diag_hi_verify.py
  role: verifier
  note: 検証ドライバP0-P6+tables（Q(√2)算術・bigint W・sha256照合・二分法厳密交差解・3次法則d₃列）。
- path: research/experiments/ktpi-diag-hi-range-exact-1015z-20261223/scripts/diag_hi_hp_check.py
  role: verifier
  note: 60桁decimal再solve（big-t 12レコード×8交差=96ケース、4次法則d₄予測・経験δ₅抽出・float64精度床実証。p2追加）。
- path: research/experiments/ktpi-diag-hi-range-exact-1015z-20261223/outputs/diag-hi-verification.txt
  role: certificate
  note: P1-P5出力（633/633 sha一致・span 0.0・verdict 633/633・86/86 AGREE・86厳密交差解・P5は3次列付き）。
- path: research/experiments/ktpi-diag-hi-range-exact-1015z-20261223/outputs/diag-hi-hp-bigt.txt
  role: certificate
  note: 60桁再solve出力（96ケース+小t交叉参照、d₄予測・経験δ₅。p2追加）。
- path: research/experiments/ktpi-diag-hi-range-exact-1015z-20261223/outputs/mu-crossover-tables.txt
  role: certificate
  note: 128項Q(√2)μ表+σセンサス128/128+d-table+6位相残差/gap表。
- path: research/experiments/ktpi-diag-hi-range-exact-1015z-20261223/outputs/p0-p6-regression.txt
  role: certificate
  note: P0回帰18項目+P6決定性。
- path: research/experiments/ktpi-diag-hi-range-exact-1015z-20261223/outputs/MANIFEST-sha256.txt
  role: manifest
  note: 収録9ファイルのsha256（ray_sweep_gen.pyは0421z出版版の実コピー）。
---

# 対角窓のhiレンジ厳密構造: パリティフリー定理A′・span-1補題・交差シフト法則（1015z 2026-12-23）

## 概要

1015zセッションで、一般レイ（k偶・band n・s*∈(0,1)）の対角窓の
厳密構造をパリティフリー形式で証明した。共鳴恒等式 (k−2s)φ = π により
族中心が厳密に対角方向に乗り、位置が全族共通の角度座標になることから、
最善対角窓は「4族位置残差の半整数距離の最小値 μ を持つ族が閉じる
span-1窓」に完全に決定され、値は W = 2N^k sinφ·sin(π/4+2φμ) と
閉じる。旧作業ノートの単一band定数形式はw偶数限定だった（erratum）。
さらに交差シフトの1次法則（d-table = √2/a′）と2次法則（δ₂閉形式）を
導出し、86厳密解で検証、K3044/0920zのO(φ)シフト観測を定量説明した。
p2では3次法則（d₃閉形式、φ⁴バランス）と4次法則（d₄閉形式、φ⁵
バランス）を、p3では5次法則（d₅閉形式、φ⁶バランス）を同じ
order-by-order展開で導出し、86 float64解に加えて
t ∈ {31687, 64902} の96ケースを60桁decimalで再solveして検証した。
float64のbig-t行での乖離は評価精度床（r₃ノイズ ~ ε/φ³）が正体である
ことを実証し、経験δ₅値を抽出した。

## 主結果

1. **[PROVED] 定理A′**: 位置残差は ρ_m = frac((−1)^m(A_m−(2m+1)u))、
   A_m = frac((2m+1)w/4)、w = (κ−n) mod 4、u = s*/4。
   μ = min_m dist(ρ_m, ℤ+1/2) に対し
   Wdiag = 2N^k sinφ·sin(π/4+2φμ) が厳密に成立（クリーンドメイン・
   残差distinct）。最善窓は m* = argmin dev_m が閉じる。
2. **[PROVED] span-1補題**: 5連続位置要素のスパンは常に厳密に1、
   先頭末尾同族。rungs = c_m − p（m偶）/ c_m + p（m奇）、
   c_m = (2m+1)(k/8−(n+s*)/4) で窓を完全再構成。
3. **[PROVED] 6位相残差/gap表**: 境界 s* ∈ {1/3, 1/2, 4/7, 2/3, 4/5}。
   gap列は恒等的に和1。
4. **[PROVED] Q(√2) μ表・σパリティ定理**: μ(c;κ,n) = μ(1−c;κ,n−1)
   ⟺ w偶数。センサス128/128。d-table符号反転は無条件。
5. **[PROVED-1] 交差シフト1次・2次法則**:
   s_c = c_i + d_iμφ + δ₂φ² + O(φ³)、d_i = √2/a′、
   δ₂ = [2d_iμμ′−2μ²−1/6+A²/6+B²/2]/(√2a′)。
   b0行はK3039定理Bを厳密再現、b0族のn²係数は√2（定理B′）。
6. **[PROVED-1] 交差シフト3次・4次・5次法則（p2/p3追加）**:
   d₃ = [(1/√2)(2μ′δ₂−4μμ′d₁c−(4/3)μ³−μ/3)+d₁c(a′(B²/2+1/4)+Bb′/√2)]/a′
   （φ⁴バランス、b′はφ⁴項に初めて入る）、
   d₄ = {A₀[2μ′d₃−4μμ′δ₂−2μ′²d₁c²−4μ²μ′d₁c+(2/3)μ⁴−μ′d₁c/3+μ²/3+1/120]
   +δ₂[a′(A₀²+B²)/2+A₀Bb′]+d₁c²[A₀(a′²+b′²)/2+Ba′b′]
   −(A₀⁵+10A₀³B²+5A₀B⁴)/120}/a′（φ⁵バランス、A₀=1/√2）。
   b0族のB⁴係数は厳密に5/(96√2)（μ非依存）。
   d₅ = {A₀[2μ′d₄−4μμ′d₃−4μ′²d₁cδ₂−4μ²μ′δ₂−8μμ′²d₁c²−(8/3)μ³μ′d₁c
   +(4/15)μ⁵−μ′δ₂/3+(2/3)μμ′d₁c+(2/9)μ³+μ/60]+d₃[a′(A₀²+B²)/2+A₀Bb′]
   +d₁cδ₂[A₀(a′²+b′²)+2Ba′b′]+d₁c³(a′³+3a′b′²)/6−d₁c[a′(A₀⁴+6A₀²B²
   +B⁴)+4A₀B(A₀²+B²)b′]/24}/a′（φ⁶バランス）。
7. **[COMPUTED] 検証**: 633レコードでP1 sha 633/633・P2 span 0.0・
   P3 verdict 633/633・P4 86/86 AGREE・P5 86厳密解（resid/φ²=δ₂、
   resid3/φ³=d₃、残差gapは正確にφ比例でgap/φ=δ₄）。
   60桁再solve 96ケース（t∈{31687,64902}×8交差）でgap/φ=d₄が~1e-4
   相対で一致（残差=δ₅φ）、経験δ₅がd₅と一致（92ケース中央値0.09%、
   残差=δ₆φ）。float64精度床（ε/φ³）を実証。K3044観測（c_6@t=25 VFAM勝利+2.05e-5など）を定量説明。

## 現在の根拠

- 証明: notes/diag-hi-exact-proof.md（§1-10、§8に3次/4次法則と
  精度床のセクション）。
- 検証: outputs/diag-hi-verification.txt（P1-P5、P5は3次列付き）、
  outputs/diag-hi-hp-bigt.txt（60桁再solve 96ケース+小t交叉参照）、
  outputs/mu-crossover-tables.txt（μ表+センサス）、
  outputs/p0-p6-regression.txt（P0/P6）。
- 依存データは再出版なし（0421z/0520z/0952zキット既刊slim 7ファイル）。

## 限界

- クリーンドメイン（窓角度弧が単調分岐内）・残差distinctを仮定。
  完全衝突（μ-tie・位相境界）は縮退ケース（コーパスでは0件）。
  非連続5部分集合は生成器のdiag候補定義の外で、主張しない。
- 交差シフト法則は[PROVED-1]（1次はO(φ²)残差制御付き証明、2次〜5次は
  同じorder-by-orderバランス導出+86 float64解+96六十桁解による検証、
  O(φ⁶)残差は有限φのみ。φ<1e-4のfloat64行は3次以上の残差に使えない
  =精度床）。
- erratumは本レーンの未出版作業ノートのみに遡る。K3039/K3044/K3045の
  [PROVED]群・[COMPUTED]結果は不変・不消費。
- 11×11接続: per-ray 3窓予測のdiag側が全wパリティで厳密になった
  （記録のみ。空盤UNKNOWN不変・verdicts不消費・scratch不変）。
