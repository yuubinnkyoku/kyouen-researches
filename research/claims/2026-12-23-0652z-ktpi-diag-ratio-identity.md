# Claim: 対角窓厳密ratio恒等式 + 勝者写像完成 + b_0 遷移 O(φ³) 展開 — 0652z 2026-12-23

Status: CLOSED (complete; all outputs and docs published)

高速レーン 0652z セッション。0520z レジューム候補 (b)「偶数k対角窓の厳密
ratio 恒等式化」を完了した。K item: K3039（push 直前に repo スコープ
search_code で空番確認済み）。

## 主張

1. **[PROVED] 定理A（対角窓の厳密構造）**: 偶数kレイで対角候補の位置は
   coset 格子 ⋃_m(β_m+ℤ)、β_m ≡ κ'−n/4−σ_m(2m+1)u (mod 1)、
   σ_m(2m+1)=(1,−3,5,−7)。ソート済み gap は (s*,1−3s*,s*,s*) で任意5連続点の
   span は厳密に 1。μ = min_m |frac̄(β_m+1/2)|（反射不変）とすると最善対角窓は
   min-μ span-1 窓で **W_best_diag = 2N^k sinφ·sin(π/4+2φ|μ|) が厳密**。
   勝者窓の rung は coset 格子から O(1) で読み出せる。
2. **[PROVED] minTT 補題**: minTT = 2N^k sin(4s*φ) が厳密（2番目に小さい|x|は
   rung k−2n、最小は half−n、s*∈(0,1/4)・n∈[0,6] の場合分け）。
   0520z の検証を証明に格上げ。
3. **[PROVED] D_n 恒等式**: D_n={2n, half−3n, half+n, k−4n, k} の折り返し角は
   公差 2s*φ の等差数列（中心 4nφ）、5点は tp リストで連続、
   **W(D_n) = minTT·cos(4nφ) が厳密**（regime (4n+4s*)φ≤π/2・4nφ≤π/4）。
   0520z の 230/230 float 一致を証明に格上げ、236/236 で bit-exact 再確認。
4. **[PROVED] tp 包絡補題と勝者写像の完成**: target-0 対角窓の5点は4族の
   第一象限 top-side 点そのもので tp リストで連続 → **W_shadow ≤ W_diag が
   常時成立**、verdict 句の diag 項は冗長。**band 0 は FAIL-cand ⟺ s* ≤ b_0**
   （勝者: ZS for s*<b_0、min-μ span-1 対角窓 for s*>b_0）。S窓は対角窓に
   支配される（一階比 (1−s*)/(4s*) > √2/(8s*)）。**band 1..6 は常に NOFAIL**
   （D_n < minTT）。0520z winner-map draft の S-crossover 1/5 疑いを否定
   （shadow_beats 反転 bracket [0.176776, 0.176790] は b_0 遷移そのもの）。
5. **[PROVED] 定理B（b_0 遷移展開）**: b_0 = √2/8 + c(κ)φ + C₂(κ)φ² + O(φ³)、
   c=(√2/4)μ₀、C₂=(√2/8)(−1/12−2μ₀²+(√2/2)μ₀μ₁)。
   c 表: κ=0: (8√2−7)/64≈0.0674、κ=2: (7−4√2)/64≈0.0210、κ=4: 1/64、
   κ=6: (4√2−5)/64≈0.0103。**全 c>0 → FAIL 帯は常に √2/8 を超えて広い**
   （0520z heuristic +0.016φ/+0.067φ を証明に格上げ、t=31687 で c·φ=4.93e-7・
   t=64902 で 1.04e-6 と直接整合）。**0250z D4 の φ² 係数を訂正**
   （sinφ の −φ²/6 取り込み忘れ: (√2/8)(8n²+1/12) →
   −1/12−2μ₀²+(√2/2)μ₀μ₁）。
6. **[PROVED] 定理B'（band n≥1 勝者 crossover）**:
   s*_n = √2/8 + c(κ,n mod 4)φ + (√2/8)(8n²−1/12−2μ₀²+(√2/2)μ₀μ₁)φ² + O(φ³)。
   n² 項は正（高バンドほど crossover がわずかに遅い）。μ₀ の16ケース表つき。
7. **[COMPUTED] 604 レコード検証**: P1 model Wdiag 604/604（max rel dev
   1.03e-11、窓同一性 314 exact + 290 reflection-tie + 0 mismatch）、
   P2 定理A構造 564/564、P3 band-0 verdict 128/128・tp 包絡 128/128
   （tight case 0 件、exact recheck 未起動）、P4 band-n winner 439/439・
   D_n 236/236 bit-exact、P5 O(φ) 符号予測 128/128 mism 0・C₂ bracket は
   全 κ で予測値を含む、P6 μ₀ 16ケース表、P7 除外 8+29+3 件は Part 1 のみ適用。
8. **11×11 枝刈り接続メモ**: ZS・D_n・min-μ 対角の3窓のみ厳密評価でよい
   O(1) 候補窓予測（ノート§8 に記録、11×11 本体は長期レーンに委任）。

## エビデンス

- 実験: research/experiments/ktpi-diag-ratio-identity-0652z-20261223/
  （証明ノート 1 + 検証ドライバ 1 + 検証出力 1 + MANIFEST）
- K item: K3039 (kind proposition, status proved, extends K3031/K2859,
  related K2857)
- Log: research/log/2026-12-23-diag-ratio-identity-0652z.md
- 依存データ（6 slim jsonl、計 604 レコード）は 0421z kit
  （ktpi-diag-coset-general-rays-0421z-20261223、226 レコード）と
  0520z kit（ktpi-odd-dip-exact-0520z-20261223、378 レコード）の既刊。
  再出版なし。

## エピステミック注記

定理A・minTT 補題・D_n 恒等式・tp 包絡補題・定理B/B' は閉形式証明
[PROVED]（初等三角のみ・計算に非依存）。定理B/B' は s*=√2/8 近傍の O(φ³)
漸近展開（遷移の一意性は展開近傍で局所的）。P1-P7 は有限検証 [COMPUTED]。
b_n = √2/8 の全称（全 n・全偶数kレイ）は引き続き K3031 由来の [CONJECTURE]。
tiny-s* 710x226 レコードの記録 s の float ノイズ（~1e-8 rel）で minTT/ratio
恒等式の dev が 7.9e-9 まで増えるが説明済み（s*≥1e-3 で ≤~1e-11）。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・adoption-pending scratch 不変。
