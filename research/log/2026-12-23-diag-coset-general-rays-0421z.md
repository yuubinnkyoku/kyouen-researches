# 対角coset法則の一般レイ拡張 — 0421z 2026-12-23 (高速レーン)

K2857 次回レジューム項目 (3)（0250z セッション残課題）を完了。
claim: research/claims/2026-12-23-0421z-ktpi-diag-coset-general-rays.md (CLOSED)。
K item: K2859。

## やったこと

1. **一般化スイープ**: 公刊 true-center sweep (diag_sweep_dual.py mode "true")
   を (k,t) = (22j,7j) から任意レイへ一般化 (ray_sweep_gen.py)。
   変更は対角窓 angle cutoff = max(0.03, 7.5φ) のみ（ktpi 公刊範囲では
   0.03 と同一）。公刊 0333z kit 6 レコード (j=41,147,226,266,452,492) と
   全フィールド（巨大整数 sha256 含む）で回帰 PASS (0 mismatch)。
2. **family スイープ 3 種**: (16,5) j=1..20（r_k=0 固定）、(38,12) j=1..20
   （r_k が {6,4,2,0} を一周）、(710,226) j=1..12。coset base law・span-1・
   W 公式は全 52 レイで PASS。(16,5)(38,12) とも j=1 のみ FAIL-cand
   （バンド1予測どおり）。(710,226) は slope ≈ 3.0e-5 のため break 帯が
   j ≈ 5900 以降で検証不適と判明（355/113 の収束が良すぎた）。
   代わりに負 s 側バンド1（s ∈ (−0.0023,+0.0002) 全 FAIL-cand）を確認。
3. **個別レイ t-scan（主成果）**: j-family に属さない個別レイで s* を
   細粒度サンプル。s*(t) = frac(−ρ(t)) ∈ (0.12,0.24) の t ∈ [400,900]
   58 個、各 n=0,1,2 バンド（k = 2⌊ρ⌋+2+2n）の 174 本。
   - A: coset base law κ = 3(k mod 8)/8 mod 1 が 174/174（k mod 8 全ケース、
     max dev 2.2e-13）。
   - B: span-1 174/174（|span−1| ≤ 1.1e-16）。
   - C: W 公式 174/174（relW ≤ 1.4e-15）。
   - D: **b_n bracket が n=0,1,2 すべてで同一の (0.176373, 0.180464]**、
     √2/8 = 0.1767767 を含む。D_n プラトー ratio = cos(4nφ) は相対偏差 0。
     n=0 の FAIL-cluster ratio と diag ratio = √2/(8s*) は break 両側で
     桁一致。
4. **奇数k負制御（予測が修正された）**: 当初予測「奇数kは s* ∈ (√2/8,1/5)
   で FAIL-cand（span-1 破綻・2-class 分裂）」に対し:
   - span-1 は**任意 4-coset 和集合で自明に成立**（gap 列の周期性）。
     予測 (b) は棄却。
   - 基底は 1/2 分裂ではなく **2s* 離れた2対**（base_3−base_0 ≡ −2s*,
     base_2−base_1 ≡ 2s* (mod 1)、一行証明）。122/122 で確認。
   - n≥1 analogue 122 本は全 NOFAIL（D_n 型保護で汚染された比較）。
   - **clean な n=0 analogue（k = 2⌊ρ⌋+1）61 本: 全範囲 NOFAIL・
     FAIL-cand 0**（同一 s* 範囲の偶数k n=0 は 30 件 FAIL-cand）。
     4レジーム winner map（span-1 → dip-by-a-hair → dip → span-1、
     境界 (2−√2)/4 ≈ 0.146449, 1/6, (√2−1)/2 ≈ 0.207107）が一階
     理論と完全一致（max rel dev 4.9e-4 = O(φ) 補正）。
   - **パリティ二分法**: FAIL 領域 s* < √2/8 は偶数k固有。奇数kでは
     k/2 ゼロ接近点に rung が存在しないため dip窓
     {1,⌊k/2⌋,⌈k/2⌉,k−1,k} が機能し、偶数kの FAIL ギャップを閉じる。
     偶数kでは |x_{k/2}| ≈ 2s*φN^k の小ささが dip窓の xspan を
     (2−2s*)φN^k に広げ ratio (2−2s*)/(8s*) > 1 となり保護しない。
5. **決定性**: 3 レイ再実行で非時間フィールド byte 一致。

## エピステミック状態

- [PROVED] κ 一般化・gap 列・span-1 自明性・minTT 構造・奇数k基底分裂・
  一階 ratio 式とレジーム境界（初等合同式・三角、計算非依存）。
- [COMPUTED] 409 レイ（174 even t-scan + 61 odd n=0 + 122 odd n≥1 + 52 family）
  の厳密整数 sweep、bracket、winner 分類、回帰、決定性。
- [CONJECTURE] 全 even-k レイで b_n = √2/8（no-resumption 全称と同格）。
  11×11 空盤 UNKNOWN 不変、verdicts 不消費。
- 11×11 長期レーンへの接続: §1–§4 により任意 even-k レイの対角窓幾何が
  coset 計算に帰着するため、対角窓列挙の枝刈りに使える可能性を記録。

## 並走

e42 キット (2250z stake)・n11 battery (6653/6126/4933)・丸レーン (K2977–K3018)・
ktpi lean cert extension (0450z stake) に不接触。出版前に最新 main を
再取得（HEAD 4c46a6b052 → ck1 b359556ffa）。
