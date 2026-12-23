# 対角窓厳密ratio恒等式 + 勝者写像の完成 + b_0 遷移の O(φ³) 展開 (0652z, 2026-12-23)

高速レーン 0652z セッション。0520z の次回レジューム候補 (b)「偶数k対角窓の
厳密 ratio 恒等式化（σ 残差を明示式にして O(φ) 補正を証明レベルに）」を完了。
K item: K3039（push 直前に repo スコープ search_code で空番確認済み）。

## 主結果

1. **[PROVED] 定理A（対角窓の厳密構造）**: 偶数kレイ (k,t)、φ=atan(1/t)、
   s=n+s*、u=s*/4、κ'=(k mod 8)/8 のとき、対角候補の位置は coset 格子
   ⋃_m(β_m+ℤ)、β_m ≡ κ'−n/4−σ_m(2m+1)u (mod 1)、σ_m(2m+1)=(1,−3,5,−7)
   （反射 β→−β を除き一意）。ソート済み gap は (s*, 1−3s*, s*, s*) で、
   任意5連続点の span は厳密に 1。μ = min_m |frac̄(β_m+1/2)| は反射不変で、
   最善対角窓 = min-μ span-1 窓、
   **W_best_diag = 2N^k sinφ·sin(π/4+2φ|μ|) が厳密**（一般公式
   W = 2N^k sin(Δα/2)sin(π/4+|ᾱ|) の特別形）。勝者窓の rung は coset 格子から
   O(1) で読み出せる。
2. **[PROVED] minTT 補題**: minTT = 2N^k sin(4s*φ) が厳密（2番目に小さい|x|は
   rung k−2n、最小は half−n。s*∈(0,1/4)・band n∈[0,6] で rung 辞書の
   3ブロック+4族を場合分け）。0520z の検証を証明に格上げ。
3. **[PROVED] D_n 恒等式**: D_n={2n, half−3n, half+n, k−4n, k} の折り返し角は
   公差 2s*φ の等差数列（中心 4nφ）で、5点は tp リストで連続。regime
   (4n+4s*)φ≤π/2・4nφ≤π/4（t≥13 で n≤3、または t≥422）の下で
   **W(D_n) = minTT·cos(4nφ) が厳密**。0520z の 230/230 検証を証明に格上げ、
   本キットでは 236/236 で bit-exact 再確認。
4. **[PROVED] tp 包絡補題**: 標準 regime（t≥13・全族・追加符号点なし）で
   target-0 対角窓の5点は4族の第一象限 top-side 点そのものであり tp リストで
   連続 → **W_shadow ≤ W_diag が常時成立**。ZS 窓（W=minTT）も tp 窓なので、
   verdict 句の diag 項は冗長: **band 0 で FAIL-cand ⟺ Wdiag ≥ minTT ⟺ s* ≤ b_0**。
   S窓は対角窓に支配される（一階比 (1−s*)/(4s*) > √2/(8s*)、0520z「S窓は
   決して勝たない」と整合）。**band 1..6 は常に NOFAIL**（D_n < minTT）で、
   残る問は勝者型のみ（D_n か対角窓か）。
5. **[PROVED] 定理B（b_0 遷移展開）**: b_0 = √2/8 + c(κ)φ + C₂(κ)φ² + O(φ³)、
   c=(√2/4)μ₀、C₂=(√2/8)(−1/12−2μ₀²+(√2/2)μ₀μ₁)。
   c 表: κ=0: (8√2−7)/64≈0.0674、κ=2: (7−4√2)/64≈0.0210、
   κ=4: 1/64=0.015625、κ=6: (4√2−5)/64≈0.0103。
   **全 c>0 → FAIL 帯は常に √2/8 を超えて広い**（0520z heuristic 推定
   +0.016φ/+0.067φ を証明に格上げ。t=31687 で c·φ=4.93e-7、t=64902 で
   1.04e-6 と直接整合）。0250z D4 の φ² 係数 (√2/8)(8n²+1/12) を訂正:
   sinφ の −φ²/6 の取り込み忘れがあり、正しくは −1/12 に μ 依存補正
   −2μ₀²+(√2/2)μ₀μ₁ を加えたもの。
6. **[PROVED] 定理B'（band n≥1 の勝者 crossover）**: s*_n = √2/8 +
   c(κ, n mod 4)φ + (√2/8)(8n²−1/12−2μ₀²+(√2/2)μ₀μ₁)φ² + O(φ³)。
   n² 項は正（高バンドほど crossover がわずかに遅い）。μ₀ の16ケース表
   （κ × n mod 4）は検証出力 Part 6。
7. **[COMPUTED] 604 レコード検証**（6 slim データ、依存キットから読み込み）:
   - P1: model Wdiag vs recorded 604/604（max rel dev 1.03e-11）。窓同一性
     314 exact + 290 reflection-tie + 0 real mismatch。
   - P2: 定理A 構造 564/564（span==1 max dev 1.3e-11、|ᾱ|==2φμ max dev
     9.4e-16、family==m*）。
   - P3: band-0 verdict 128/128、tp 包絡（shadow_beats ⟺ NOFAIL）128/128。
     minTT/ratio 恒等式は ~1e-11（tiny-s* 710x226 は記録 s の float ノイズで
     7.9e-9 まで増えるが説明済み、s*≥1e-3 で ≤~1e-11）。
     shadow_beats 反転 bracket [0.176776, 0.176790] は b_0 遷移と正確に一致
     （0520z が疑った S-crossover 1/5 ではない）。tight case 0 件
     （|ratio−1|<1e-6 の band-0 なし、exact recheck 未使用）。
   - P4: band-n winner 439/439、D_n rungs 236/236、cos(4nφ) ratio 236/236
     bit-exact。
   - P5: O(φ) 符号で verdict 予測 128/128 mism 0。C₂ bracket per κ は全て
     予測値を含む（緩い、誠実に記録）。
   - P6: μ₀ 16ケース表。P7: 除外 s<0 8件・s*∈[1/4,1) 29件・t<13 3件は
     Part 1 のみ適用。
8. **11×11 枝刈り接続メモ**: 定理A/B/B' により各レイ (k,t) の候補窓が O(1)
   で予測でき、厳密評価は ZS・D_n・min-μ 対角の3窓だけでよい。遷移から
   |s*−s*_n|≫φ² 離れたレイは予測 verdict 付き、近傍レイのみ完全掃引。
   ノート§8 に記録（11×11 本体は長期レーンに委任）。

## ファイル

- `notes/diag-ratio-identity-proof.md` — 証明ノート（§1-9: setup、定理A、
  minTT 補題、D_n 恒等式、tp 包絡、定理B/B'、検証要約、11×11 メモ、系譜）。
  数学的正確性優先で英語。
- `scripts/diag_ratio_verify.py` — 検証ドライバ P1-P7（sweep の対角論理の
  float replica + 閉形式チェック）。tight case 用 exact recheck hook は
  0421z kit の ray_sweep_gen.py を同ディレクトリにコピーして使用
  （本実行では tight case 0 件で未起動）。
- `outputs/diag-ratio-verification.txt` — 検証出力（604 レコード、Part 1-7）。
- `outputs/MANIFEST-sha256.txt` — 収録ファイルの sha256。

## 依存

- 0421z kit `research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/`
  （ray_sweep_gen.py、slim データ: tscan-rays 174 + sweep-16x5 20 +
  sweep-38x12 20 + sweep-710x226 12 レコード）。
- 0520z kit `research/experiments/ktpi-odd-dip-exact-0520z-20261223/`
  （slim データ: tscan-901-1400 366 + tscan-big-hits 12 レコード）。
- 検証の再実行は、上記 6 slim jsonl を同一ディレクトリに置いて
  `diag_ratio_verify.py --data DIR --out FILE` を実行（計 604 レコード）。

## エピステミック注記

定理A・minTT 補題・D_n 恒等式・tp 包絡補題・定理B/B' は閉形式証明
[PROVED]（初等三角のみ、計算に非依存）。定理B/B' は s*=√2/8 近傍の
O(φ³) 漸近展開として証明済み（遷移の一意性は展開近傍で局所的）。
P1-P7 は有限検証 [COMPUTED]。b_n の n 非依存性など全般は 0520z の
[CONJECTURE] 状態を引き継ぐ。11×11 空盤 UNKNOWN 不変・verdicts 不消費・
adoption-pending scratch 不変。
