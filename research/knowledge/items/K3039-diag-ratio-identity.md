---
id: K3039
title: "対角窓の厳密ratio恒等式と勝者写像の完成 [PROVED]: 定理A（対角候補位置は coset 格子 ⋃_m(β_m+ℤ)、β_m ≡ κ'−n/4−σ_m(2m+1)u (mod 1)、σ_m(2m+1)=(1,−3,5,−7)、ソート済みgap (s*,1−3s*,s*,s*) で任意5連続点のspanは厳密に1、μ = min_m |frac̄(β_m+1/2)| は反射不変、最善対角窓 = min-μ span-1 窓で W_best_diag = 2N^k sinφ·sin(π/4+2φ|μ|) が厳密）+ minTT = 2N^k sin(4s*φ) を証明に格上げ（2番目に小さい|x|はrung k−2n・最小はhalf−n、s*∈(0,1/4)・n∈[0,6]の場合分け）+ D_n恒等式 W(D_n) = minTT·cos(4nφ) を証明に格上げ（D_n={2n,half−3n,half+n,k−4n,k} の折り返し角は公差2s*φの等差数列、0520z 230/230 → 本キット 236/236 bit-exact、regime (4n+4s*)φ≤π/2・4nφ≤π/4）+ tp包絡補題（target-0対角窓の5点はtpリストの5連続項 → W_shadow ≤ W_diag が常時、verdict句のdiag項は冗長、band 0 は FAIL-cand ⟺ s* ≤ b_0、S窓は対角窓に支配され一階比 (1−s*)/(4s*) > √2/(8s*)、band 1..6 は D_n < minTT で常に NOFAIL）+ 定理B: b_0 = √2/8 + c(κ)φ + C₂(κ)φ² + O(φ³)、c=(√2/4)μ₀ で κ=0: (8√2−7)/64、κ=2: (7−4√2)/64、κ=4: 1/64、κ=6: (4√2−5)/64 と全c>0 → FAIL帯は常に√2/8を超えて広い（0520z b_est heuristic を証明に格上げ、0250z D4 のφ²係数 (√2/8)(8n²+1/12) を −1/12−2μ₀²+(√2/2)μ₀μ₁ に訂正: sinφ の−φ²/6取り込み忘れ）+ 定理B': band n≥1 の勝者crossover s*_n = √2/8 + c(κ,n mod 4)φ + (√2/8)(8n²−1/12−2μ₀²+(√2/2)μ₀μ₁)φ² + O(φ³)（n²項は正、μ₀の16ケース表つき）+ 604レコード検証（P1 model Wdiag 604/604 max rel dev 1.03e-11・窓同一性 314 exact + 290 reflection-tie + 0 mismatch、P2 構造 564/564、P3 band-0 verdict 128/128・tp包絡 128/128・shadow_beats反転bracket [0.176776,0.176790] がb_0遷移と正確に一致・tight case 0件、P4 band-n winner 439/439・D_n 236/236 bit-exact、P5 O(φ)符号予測 128/128 mism 0、P6 μ₀ 16ケース表、P7 除外8+29+3件）+ 11×11 枝刈り接続メモ（ZS・D_n・min-μ対角の3窓のみ厳密評価でよい O(1) 候補窓予測）"
kind: proposition
status: proved
topics:
- k-ladder
- integer-failure
- resonance-rays
- theorem-tt
- eps1
aliases: []
relations:
- type: extends
  target: K3031
  note: 0520z レジューム候補 (b)「偶数k対角窓の厳密ratio恒等式化」を実行。0520z の minTT 恒等式（検証済み）と D_n ratio = cos(4nφ)（230/230 float 一致）を閉形式証明に格上げし、b_est heuristic (+0.016φ〜+0.067φ) を定理Bの c(κ)φ に格上げ。0520z winner-map draft が疑った S-crossover 1/5 を否定し、遷移は b_0 そのものと確定（tp包絡補題）。
- type: extends
  target: K2859
  note: 0421z の coset 則・s=0 対称性・710x226 検証除外性を土台に、coset 残差を明示式 β_m ≡ κ'−n/4−σ_m(2m+1)u に落として定理Aを証明。検証データ 604 レコードのうち 226 レコード（tscan-rays 174 + sweep-16x5 20 + sweep-38x12 20 + sweep-710x226 12）は 0421z kit、378 レコード（tscan-901-1400 366 + tscan-big-hits 12）は 0520z kit から読み込み。
- type: related
  target: K2857
  note: D4 系譜の勝者写像を完成: S窓は対角窓に支配され（一階比比較）、band 0 の勝者は ZS（s* < b_0）か min-μ span-1 対角窓（s* > b_0）の二値、band 1..6 は常に NOFAIL で勝者型のみ問いが残る（定理B'）。
artifacts:
- path: research/experiments/ktpi-diag-ratio-identity-0652z-20261223/notes/diag-ratio-identity-proof.md
  role: proof
  note: 定理A（A1-A4）、minTT 補題、D_n 恒等式、tp 包絡補題、定理B/B' の閉形式証明と 11×11 枝刈りメモ・系譜。初等三角のみ、計算に非依存の [PROVED] と [COMPUTED] を区分。
- path: research/experiments/ktpi-diag-ratio-identity-0652z-20261223/scripts/diag_ratio_verify.py
  role: verifier
  note: 検証ドライバ P1-P7。sweep の対角論理の float replica + 閉形式チェック。tight case 用 exact recheck hook 付き（本実行では tight case 0 件で未起動、ray_sweep_gen.py は 0421z kit からコピーして使用）。
- path: research/experiments/ktpi-diag-ratio-identity-0652z-20261223/outputs/diag-ratio-verification.txt
  role: certificate
  note: 604 レコードの検証出力（Part 1-7、μ₀ 16ケース表を含む）。依存 slim データは 0421z/0520z kit に既刊。
- path: research/experiments/ktpi-diag-ratio-identity-0652z-20261223/outputs/MANIFEST-sha256.txt
  role: manifest
  note: 収録ファイルの sha256。
---

# 対角窓の厳密ratio恒等式と勝者写像の完成（0652z 2026-12-23）

## 命題

偶数kレイ (k,t)（k 偶数、t≥1、N=t²+1、φ=atan(1/t)、s=n+s*、s*∈(0,1/4)、
κ=k mod 8）について:

1. **定理A [PROVED]**: 対角候補の位置は coset 格子 ⋃_m(β_m+ℤ)、
   β_m ≡ κ'−n/4−σ_m(2m+1)u (mod 1)（u=s*/4、σ_m(2m+1)=(1,−3,5,−7)、
   反射 β→−β を除き一意）。ソート済み gap は (s*, 1−3s*, s*, s*) で任意
   5連続点の span は厳密に 1。μ = min_m |frac̄(β_m+1/2)|（反射不変）とすると
   最善対角窓は min-μ span-1 窓で
   W_best_diag = 2N^k sinφ·sin(π/4+2φ|μ|) が厳密。
2. **minTT 補題 [PROVED]**: minTT = 2N^k sin(4s*φ)（2番目に小さい|x|は
   rung k−2n、最小は half−n）。
3. **D_n 恒等式 [PROVED]**: W(D_n) = minTT·cos(4nφ)（regime
   (4n+4s*)φ≤π/2・4nφ≤π/4）。
4. **tp 包絡補題 [PROVED]**: W_shadow ≤ W_diag が常時成立し、verdict 句の
   diag 項は冗長。band 0 は FAIL-cand ⟺ s* ≤ b_0、band 1..6 は常に NOFAIL。
5. **定理B [PROVED]**: b_0 = √2/8 + c(κ)φ + C₂(κ)φ² + O(φ³)、
   c=(√2/4)μ₀、C₂=(√2/8)(−1/12−2μ₀²+(√2/2)μ₀μ₁)。全 κ で c>0。
6. **定理B' [PROVED]**: band n≥1 の勝者 crossover
   s*_n = √2/8 + c(κ,n mod 4)φ + (√2/8)(8n²−1/12−2μ₀²+(√2/2)μ₀μ₁)φ² + O(φ³)。

## 対象範囲

s*∈(0,1/4)・band n∈[0,6]・偶数k（κ∈{0,2,4,6}）。D_n 恒等式の regime は
(4n+4s*)φ≤π/2・4nφ≤π/4（t≥13 で n≤3、または t≥422）。tp 包絡補題は
標準 regime（t≥13・全族・追加符号点なし）。定理B/B' は s*=√2/8 近傍の
O(φ³) 漸近展開（遷移の一意性は展開近傍で局所的）。

## 現在の根拠

- 証明: notes/diag-ratio-identity-proof.md（§2 定理A、§3 minTT、§4 D_n、
  §5 tp 包絡、§6 定理B/B'。初等三角のみ・計算に非依存）。
- 検証 [COMPUTED]: outputs/diag-ratio-verification.txt。604 レコード
  （0421z kit 226 + 0520z kit 378、既刊 slim データから読み込み）。
  P1 model Wdiag 604/604（max rel dev 1.03e-11）、P2 構造 564/564、
  P3 band-0 verdict 128/128・tp 包絡 128/128（shadow_beats 反転 bracket
  [0.176776, 0.176790] が b_0 遷移と正確に一致、tight case 0 件）、
  P4 band-n winner 439/439・D_n 236/236 bit-exact、P5 O(φ) 符号予測
  128/128 mism 0、P6 μ₀ 16ケース表、P7 除外 8+29+3 件は Part 1 のみ適用。
- 0520z の minTT・D_n 検証と b_est heuristic、0250z D0-D4 の coset/gap
  解析を証明に格上げ。0250z D4 の φ² 係数を訂正。

## 限界

- 定理B/B' は O(φ³) までの漸近展開。C₂ の経験的 bracket（Part 5）は
  遷移の O(φ²) 近傍にレコードが無いため緩い（予測値を含むが tight でない）。
- s*∈[1/4,1)（29レコード）と s<0（8レコード）は理論範囲外で model のみ
  適用（構造検証から除外）。t<13（3レコード）は追加符号点の可能性で除外。
- tiny-s* 710x226 レコードは記録 s の float ノイズ（~1e-8 rel）により
  minTT/ratio 恒等式の dev が 7.9e-9 まで増える（s*≥1e-3 で ≤~1e-11）。
  s の高精度再計算で解消可能だが未実施。
- b_n = √2/8 の全称（全 n・全偶数kレイ）は引き続き K3031 由来の
  [CONJECTURE]（本項目の定理B は各 κ の漸近展開として証明済み）。
- 11×11 接続は枝刈り補題の記録のみ（11×11 空盤 UNKNOWN 不変・verdicts
  不消費・adoption-pending scratch 不変）。
