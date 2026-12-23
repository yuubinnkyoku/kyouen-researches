# Claim: 対角窓のhiレンジ厳密構造（パリティフリー定理A′）・span-1補題・交差シフト1次/2次法則 — 1015z 2026-12-23

Status: CLOSED (complete; proof note, verifier, outputs and docs published)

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
4. **[PROVED-1] 交差シフト法則**: s_c = c_i + d_i·μ(c_i)·φ + δ₂φ² +
   O(φ³)、d_i = √2/a′（d-table: b0:+√2/4, c1:−√2, c2:+√2/2,
   c3:−√2/3, c4:+√2/3, c5:−√2/2, c6:+√2, c7:−√2/4）、
   δ₂ = [2d_iμμ′ − 2μ² − 1/6 + A²/6 + B²/2]/(√2a′)。
   b0行はK3039定理B c(κ)=(√2/4)μ₀φを厳密再現、b0族のn²係数√2は
   定理B′のn²φ²項（δ₂の2階差分2√2を実測確認）。
5. **[COMPUTED] 検証**: 633レコードでP1 sha 633/633（bigint W完全
   一致）・P2 span 0.0・P3 verdict 633/633・P4 86/86 AGREE・
   P5 86厳密交差解（resid/φ² = δ₂予測、φ<5e-3でmax 0.7%）。
   K3044/0920z観測の定量説明: c_6@t=25 VFAM勝利は厳密解+8.12e-3と
   2次項で完全説明、c_2@t=1012 +6.24e-5・c_5@t=125 −4.46e-4・
   c_7@t=1076・c_1@t=1140・c_3@t=1131 は全て観測/ブラケットと整合。

## エビデンス

- 証明: research/experiments/ktpi-diag-hi-range-exact-1015z-20261223/
  notes/diag-hi-exact-proof.md（§1-10、英語）。
- 検証器: scripts/diag_hi_verify.py（P0-P6+tables、Q(√2)算術・
  bigint W・sha256照合・二分法厳密交差解）。出力は
  outputs/diag-hi-verification.txt・mu-crossover-tables.txt・
  p0-p6-regression.txt。
- MANIFEST-sha256.txt（キット7ファイル）で固定。
  依存データ（slim 7ファイル）は再出版なし
  （0421z/0520z/0952zキット既刊）。ray_sweep_gen.pyは0421z出版版の
  実コピー（sha一致）。

## エピステミック注記

- 定理A′・span-1補題・6位相表・σパリティ定理は明示的クリーンドメイン
  （窓角度弧が単調分岐内）で[PROVED]。交差シフト法則は[PROVED-1]
  （1次法則の証明+2次法則の証明と86厳密解によるO(φ³)残差の裏付け）。
  633レコード検証・86厳密解は[COMPUTED]。
- erratum: 本レーンの旧作業ノートの単一band定数形式
  （β_m = κ′/8 − n₄/4 + q_m u）はw偶数のみ正当。未出版主張の修正
  であり、出版済みK3039定理Bのb0行は一般形式で厳密再現（既刊不変）。
- 残差完全衝突（μ-tie・位相境界）は縮退ケース（コーパス0件）。
  非連続5部分集合は生成器のdiag候補定義の外で主張しない。
- K3039/K3044/K3045の[PROVED]群・[COMPUTED]結果は不変・不消費。
- 11×11接続はper-ray 3窓予測のdiag側厳密化の記録のみ
  （3窓構造変更なし。11×11空盤UNKNOWN不変・verdicts不消費・
  adoption-pending scratch不変）。
