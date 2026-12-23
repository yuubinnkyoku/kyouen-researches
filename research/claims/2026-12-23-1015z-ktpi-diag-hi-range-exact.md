# Claim: 対角窓のhiレンジ厳密構造（パリティフリー定理A′）・span-1補題・交差シフト1次〜5次法則 — 1015z 2026-12-23

Status: CLOSED (complete; proof note, verifier, outputs and docs published; p2 adds the third/fourth-order laws, 60-digit big-t re-solves, and the float64 noise-floor finding; p3 adds the fifth-order law - all to the same K item)

K item: K3046（push直前にsearch_code+直接パス照会で空番確認）。
依存データ・交差定数・軸族積形式は既刊（0421z/0520z/0952z K3044/
0920z K3045）。本claimは既刊を消費せず、対角格子側の新規厳密構造を
出版する。

## 主張

1. **[PROVED] 定理A′（クリーンドメイン・残差distinct）**: 共鳴恒等式
   (k−2s)φ = π により族中心 2c_mφ = (2m+1)π/4 が厳密に成立し、
   位置pは全族共通の角度座標。位置残差はパリティフリー形式
   ρ_m = frac((−1)^m(A_m − (2m+1)u))、A_m = frac((2m+1)w/4)、
   w = (κ−n) mod 4、u = s*/4。μ = min_m dist(ρ_m, ℤ+1/2) に対し
   最善対角窓は m* = argmin dev_m が閉じる span-1 窓で
   **Wdiag = 2N^k sinφ·sin(π/4 + 2φμ)** が厳密に成立。
2. **[PROVED] span-1補題・6位相表**: 4族位置格子の5連続要素のスパンは
   常に厳密に1・先頭末尾同族。窓のrungsを完全再構成。残差
   {3u, 7u, 1−5u, 1−u} のソートは6レジーム（境界 s* ∈ {1/3, 1/2,
   4/7, 2/3, 4/5}）、gap列は恒等的に和1。
3. **[PROVED] Q(√2) μ表・σパリティ定理**: μ(c_i; k mod 8, n mod 4) の
   128項厳密表。μ(c;κ,n) = μ(1−c;κ,n−1) ⟺ w偶数（センサス128/128）。
   d-table符号反転（σペア）は無条件。
4. **[PROVED-1] 交差シフト法則（1次〜5次）**: s_c = c_i + d₁cφ +
   δ₂φ² + d₃φ³ + d₄φ⁴ + d₅φ⁵ + O(φ⁶)、d₁c = d_iμ = √2μ/a′
   （d-table: b0:+√2/4, c1:−√2, c2:+√2/2, c3:−√2/3, c4:+√2/3,
   c5:−√2/2, c6:+√2, c7:−√2/4）、
   δ₂ = [2d_iμμ′ − 2μ² − 1/6 + A²/6 + B²/2]/(√2a′)、
   d₃ = [(1/√2)(2μ′δ₂ − 4μμ′d₁c − (4/3)μ³ − μ/3)
   + d₁c(a′(B²/2+1/4) + Bb′/√2)]/a′（φ⁴バランス、b′はφ⁴で初めて
   入る）、d₄ = {A₀[2μ′d₃ − 4μμ′δ₂ − 2μ′²d₁c² − 4μ²μ′d₁c +
   (2/3)μ⁴ − μ′d₁c/3 + μ²/3 + 1/120] + δ₂[a′(A₀²+B²)/2 + A₀Bb′] +
   d₁c²[A₀(a′²+b′²)/2 + Ba′b′] − (A₀⁵+10A₀³B²+5A₀B⁴)/120}/a′
   （φ⁵バランス、A₀ = 1/√2）、
   d₅ = {A₀[2μ′d₄−4μμ′d₃−4μ′²d₁cδ₂−4μ²μ′δ₂−8μμ′²d₁c²−(8/3)μ³μ′d₁c
   +(4/15)μ⁵−μ′δ₂/3+(2/3)μμ′d₁c+(2/9)μ³+μ/60]+d₃[a′(A₀²+B²)/2+A₀Bb′]
   +d₁cδ₂[A₀(a′²+b′²)+2Ba′b′]+d₁c³(a′³+3a′b′²)/6−d₁c[a′(A₀⁴+6A₀²B²+B⁴)
   +4A₀B(A₀²+B²)b′]/24}/a′（φ⁶バランス）。
   b0行はK3039定理B c(κ)=(√2/4)μ₀φを厳密
   再現、b0族のn²係数√2は定理B′のn²φ²項、b0族のB⁴係数は厳密に
   5/(96√2)（μ非依存）。
5. **[COMPUTED] 検証**: 633レコードでP1 sha 633/633（bigint W完全
   一致）・P2 span 0.0・P3 verdict 633/633・P4 86/86 AGREE・
   P5 86厳密交差解（resid/φ² = δ₂、resid3/φ³ = d₃、残差gapは正確に
   φ比例: gap/φはグループ内<0.1%定数 = δ₄φ⁴）。
   **60桁decimal再solve 96ケース**（t ∈ {31687, 64902}×全8交差×
   12レコード、diag_hi_hp_check.py）でgap/φがd₄と~1e-4相対で一致
   （残差 = δ₅φ、σ対称性遵守）、**経験δ₅がd₅閉形式と一致**
   （|d₅|≥0.5の92ケースで中央値相対偏差0.09%・p90 0.7%、
   残差 = δ₆φ、c3族のδ₆≈0.021·B⁶がn=3,4,5で定数）。
   **float64精度床**: t ≥ 31687のfloat64行の乖離（gap/φ 104.6 vs
   151.4）は窓形式O(φ)の評価誤差~εφ→根~ε→r₃ノイズ~ε/φ³（3e-3〜3e-2）
   が正体（60桁で法則はφ=1.5e-5まで一様成立）。φ<1e-4のfloat64行は
   3次以上の残差検証に使えない。
   K3044/0920z観測の定量説明: c_6@t=25 VFAM勝利は厳密解+8.12e-3と
   2次項で完全説明、c_2@t=1012 +6.24e-5・c_5@t=125 −4.46e-4・
   c_7@t=1076・c_1@t=1140・c_3@t=1131 は全て観測/ブラケットと整合。

## エビデンス

- 証明: research/experiments/ktpi-diag-hi-range-exact-1015z-20261223/
  notes/diag-hi-exact-proof.md（§1-10、英語。§8に1次〜4次法則と検証
  (i)(ii)(iii)・精度床）。
- 検証器: scripts/diag_hi_verify.py（P0-P6+tables、Q(√2)算術・
  bigint W・sha256照合・二分法厳密交差解・3次法則列）+
  scripts/diag_hi_hp_check.py（60桁decimal再solve・4次/5次法則・
  経験δ₅/δ₆・精度床実証）。出力は
  outputs/diag-hi-verification.txt・diag-hi-hp-bigt.txt・
  mu-crossover-tables.txt・p0-p6-regression.txt。
- MANIFEST-sha256.txt（キット9ファイル）で固定。
  依存データ（slim 7ファイル）は再出版なし
  （0421z/0520z/0952zキット既刊）。ray_sweep_gen.pyは0421z出版版の
  実コピー（sha一致）。

## エピステミック注記

- 定理A′・span-1補題・6位相表・σパリティ定理は明示的クリーンドメイン
  （窓角度弧が単調分岐内）で[PROVED]。交差シフト法則は[PROVED-1]
  （1次法則の証明+2次〜5次法則のorder-by-order導出と86 float64解+
  96六十桁解による裏付け、O(φ⁶)残差は有限φのみ）。
- erratum: 本レーンの旧作業ノートの単一band定数形式
  （β_m = κ′/8 − n₄/4 + q_m u）はw偶数のみ正当。未出版主張の修正
  であり、出版済みK3039定理Bのb0行は一般形式で厳密再現（既刊不変）。
- 残差完全衝突（μ-tie・位相境界）は縮退ケース（コーパス0件）。
  非連続5部分集合は生成器のdiag候補定義の外で主張しない。
- K3039/K3044/K3045の[PROVED]群・[COMPUTED]結果は不変・不消費。
- 11×11接続はper-ray 3窓予測のdiag側厳密化の記録のみ
  （3窓構造変更なし。11×11空盤UNKNOWN不変・verdicts不消費・
  adoption-pending scratch不変）。
