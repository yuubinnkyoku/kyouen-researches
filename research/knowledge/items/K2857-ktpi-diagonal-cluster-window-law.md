id: K2857
title: "ktpi 対角クラスタ窓法則: coset 構造の完全決定（α 位置は 4 coset κ+n/4+σ_m(2m+1)u・鍵恒等式 σ_m(2m+1)n/4 ≡ n/4・cyclic gaps (s*,1−3s*,s*,s*) は n・j 非依存・任意 5 連続点の span = 正確に 1・W = 2N^k sin(π/4+|ᾱ|)sin(span·φ) を relW ~1e-16 で検証）+ 真の b_n = √2/8 (全 n) の証明と n=1..6 bracket（真の break j = 226n+40 系列）+ 公刊スイープ対角族打ち切りの coverage 法則（spread = 3s−F_2−F_3、n=1 常に covered・n=2 は j≢0 mod 4 のみ・n≥3 never、86+5 メンバー 0 mismatches）+ K2856 open item の解決（n=2 最終 break j=497 の勝者は span-1 対角窓、S⁺_2 は ratio 1.00358>1 で minTT にすら勝たない・n=2 に S⁺ 期間は存在せず frac 0.199429≈1/5 は偶然一致）+ 公刊「n≥3 勝者 = S⁺_n・b_n→1/5」は打ち切り候補族の法則で真の点集合には適用されないとの判定（verdict は全メンバー無影響）"
kind: computation
status: computed
topics:
- k-ladder
- integer-failure
- resonance-rays
- theorem-tt
- eps1
relations:
- type: extends
  target: K2856
  note: K2856 の open item（n=2 最終 break j=497 が S⁺ 交点 0.1999998 より早い点）を解決（勝者は span-1 対角窓）。K2856 の条件付き証明の antecedent「終端競合は D_n と S⁺_n のみ」が真の点集合では偽であることを特定: 公刊スイープの対角族打ち切り ((2m+1)k//8 ± 3、真の中心 c_m = (2m+1)ρ/4 から (2m+1)s/4 − F_m ずれる) が n≥3 で span-1 窓を候補から漏らす。b_n → 1/5 は打ち切り候補族の法則として正しいまま。
- type: extends
  target: K2855
  note: K2855 の b_n bracket (b_2 ∈ (0.195003, 0.199429)、b_3..b_6 の 1/5 含む括弧) は打ち切り候補集合の境界であって真の点集合の境界ではないことを特定。真の bracket は全 n で √2/8 を含む (b_2(true) ∈ (0.172872, 0.177298])。n=2 の「再侵入 j=496」も j ≡ 0 mod 4 アーティファクト。
- type: extends
  target: K2675
  note: K2675 の一次交差理論 (対角窓下回り閾値 √2/8) は n=1 だけでなく全 n で正しいことが確定。K2856 が「n≥3 では対角窓スパン ∝ s で競合しない」と説明した点を修正: 真の点集合では span-1 対角窓が常に存在 (補題 D2) し全 n で競合する。
artifacts:
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/notes/diag-window-law-proof.md
  role: proof
  note: 補題 D0（対角点の 45° 回転座標、X(α) = N^k cos(α−π/4)）、D1（coset 法則、鍵恒等式 σ_m(2m+1)n/4 ≡ n/4）、D2（span 法則、任意 5 連続点の span = 正確に 1）、D3（W 公式、積和公式による厳密導出）、命題 D4（真の勝者法則と b_n = √2/8 + (√2/4)μφ + (√2/8)(8n²+1/12)φ²）、命題 D5（coverage 法則 3s−F_2−F_3 と n 分類）、系 D6（n=2 break 解決）の完全な初等証明。計算に依存しない。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/scripts/diag_sweep_dual.py
  role: solver
  note: 公刊 ktpi_sweep_hi.py の dual-mode 版。mode "hi" = C=16・対角族 (2m+1)k//8 ± 3（公刊の完全再現、j=493..497 で float 全桁一致）、mode "true" = C=20・対角族 round((2m+1)ρ/4) ± 3（真の中心）。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/scripts/diag_law_analysis.py
  role: analysis
  note: 検証ドライバ A〜F（A: 真の break と bracket、B: W 公式 relW ~1e-16、C: coset/span 法則 wrap_err ~1e-12・span5dev = 0、D: coverage 法則 86 メンバー 0 mismatches、D2: 打ち切り窓の W 公式（span 1 と 1+s* 両方）、D3: S⁺_2 ratio @ j=497、E: 公刊 hi 再現、F: 公刊 break の S⁺_n 同定と true vs published break 対照表）。公刊 slim は repo 相対で参照 (PUBSLIM 環境変数で上書き可)。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/true-n1-slim.jsonl
  role: data
  note: 真中心スイープ n=1 break 領域 j=265..266。j=266 が真の break（勝者 = span-1 対角窓、ratio 0.99903772）。公刊 break と一致 (n=1 は常に covered)。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/true-n2-slim.jsonl
  role: data
  note: 真中心スイープ n=2 break 領域 j=491..497。真の break は j=492（公刊のプラトーは打ち切りで 492 まで延長）。j=496 も diag 勝ち (ratio 0.90656)、再侵入島なし。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/true-n3-slim.jsonl
  role: data
  note: 真中心スイープ n=3 break 領域 j=717..724。真の break は j=718（公刊の打ち切り break は j=724 = S⁺_3 勝ち、アーティファクト）。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/true-n4-slim.jsonl
  role: data
  note: 真中心スイープ n=4 break 領域 j=943..950。真の break は j=944（公刊 break j=950）。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/true-n5-slim.jsonl
  role: data
  note: 真中心スイープ n=5 break 領域 j=1169..1176。真の break は j=1170（公刊 break j=1175）。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/true-n6-slim.jsonl
  role: data
  note: 真中心スイープ n=6 break 領域 j=1395..1402。真の break は j=1396（公刊 break j=1401）。n=1..6 全て真の break は 226n+40 系列。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/repro-hi-493-497-slim.jsonl
  role: certificate
  note: 公刊 (C=16, k//8 中心) の fresh-cold 再現 j=493..497。公刊 slim と float 全桁一致。j=493,494,495,497 は span-1 diag 勝ち (j ≢ 0 mod 4)、j=496 は D_2 勝ち (span-1 欠損、最善 diag は span 1.195 = 1+s* の 3 coset 窓、ratio 1.083)。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/det-true-492-slim.jsonl
  role: certificate
  note: 決定性検証: true-center sweep j=492 の 2 回実行が byte-identical。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/det-true-718-slim.jsonl
  role: certificate
  note: 決定性検証: true-center sweep j=718 の 2 回実行が byte-identical。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/diag-law-verification.txt
  role: certificate
  note: 全検証出力（A/B/C/D/D2/D3/E/F、真の bracket 6 つ全てが √2/8 を含むことの確認を含む）。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/outputs/MANIFEST-sha256.txt
  role: certificate
  note: 全出力 slim/log/verification の sha256。
- path: research/experiments/ktpi-diag-window-law-0250z-20261223/README.md
  role: source
  note: 結果・エピステミック状態・再現手順。
aliases:
- KTPI DIAGONAL-CLUSTER WINDOW LAW (proved + computed): the diagonal points (rungs with 2r*phi near pi/4 + m*pi/2) of the ktpi ray, in 45-degree rotated coordinates, lie on a circle of radius sqrt(2)*N^k with X(alpha) = N^k*cos(alpha - pi/4), Y(alpha) = N^k*cos(alpha + pi/4), and their alpha/(2*phi) positions form the four cosets kappa + n/4 + sigma_m*(2m+1)*u (u = s*/4), by the KEY IDENTITY sigma_m*(2m+1)*n/4 = n/4 (mod 1) for every integer n. The relative positions {u, 1-3u, 5u, 1-7u} and cyclic gaps (s*, 1-3s*, s*, s*) are INDEPENDENT of n, j, k; hence EVERY 5 consecutive diagonal points span exactly one unit (2*phi in alpha) and W = 2*N^k*sin(pi/4+|alpha_bar|)*sin(span*phi) exactly (verified relW ~1e-16 on 41 records). Span-1 windows exist in the full point set at EVERY n >= 1 and their ratio -> sqrt(2)/(8s*): the TRUE plateau end for every n is the D_n x span-1-diagonal crossing with b_n(true) = sqrt(2)/8 + (sqrt(2)/4)*mu*phi + (sqrt(2)/8)*(8n^2+1/12)*phi^2 + O(phi^3) -> sqrt(2)/8, so the K2675 first-order crossing threshold sqrt(2)/8 is correct for ALL n, not just n=1. TRUE breaks (first diagonal win, true-center C=20 sweep): j = 266, 492, 718, 944, 1170, 1396 for n=1..6 (the 226n+40 family), all six brackets containing sqrt(2)/8 = 0.1767767. TRUNCATION ARTIFACT (proved coverage law): the published sweep centers its diagonal families at (2m+1)k//8 +- 3 instead of the true centers c_m = (2m+1)*rho/4 (off by (2m+1)s/4 - F_m), and span-1 windows survive in the truncated candidate set iff spread = 3s - F_2 - F_3 is below a threshold in (5.68, 6.055): n=1 always covered (spread <= 3.75), n=2 covered iff j is NOT 0 mod 4 (spread = 3s-1 <= 5.75 in the break region; j = 0 mod 4 gives 6.53+), n >= 3 NEVER (spread >= 8); verified with 0 mismatches on 86 published members (s* in (0.15,0.26)) + 5 fresh reproductions. CONSEQUENCE: the published n >= 3 break winners S+_n and the K2856 law b_n -> 1/5 are laws of the TRUNCATED candidate family, not of the true point set (the K2856 antecedent "only D_n and S+_n compete" is false for the true set); verdicts are unaffected (all members NOFAIL in both sweeps; adding candidates is proof-adding only). K2856 OPEN ITEM RESOLVED: the n=2 "final break" j=497 (frac 0.199429) is won by the span-1 diagonal window (ratio 0.88647), NOT by S+_2, whose formula ratio cos((9+3s*)phi)sin((1-s*)phi)/sin(4s*phi) = 1.00358 > 1 does not even beat minTT (its crossing 0.1999998 at j ~ 498 is never a "first win": no S+ era exists at n=2 - j = 0 mod 4 members are D_2 wins, j != 0 mod 4 are diagonal wins); the near-coincidence frac ~ 1/5 is an accident of the coverage arithmetic (j = 1 mod 4) and the j-rate, not a universal constant. The published n=2 "re-entry island" j=496 is also an artifact (in the true set j=496 is a diagonal win, ratio 0.90656, and the true n=2 break is j=492 with b_2(true) in (0.172872, 0.177298] containing sqrt(2)/8). 11x11 open-board UNKNOWN invariant; no verdicts consumed.

# ktpi 対角クラスタ窓法則 (k-ladder)

## 内容

1. **coset 構造の完全決定 [PROVED]**: 対角点 (2rφ ≈ π/4 + mπ/2) は 45°
   回転座標で半径 √2N^k の円上の点で、X(α) = N^k cos(α−π/4)、
   Y(α) = N^k cos(α+π/4)。α/(2φ) 位置は 4 coset
   κ + n/4 + σ_m(2m+1)u (u = s*/4、κ = (j mod 4)/4) で、鍵恒等式
   σ_m(2m+1)n/4 ≡ n/4 (mod 1) により相対位置 {u, 1−3u, 5u, 1−7u}・
   cyclic gaps (s*, 1−3s*, s*, s*) は n・j・k 非依存。
   任意の 5 連続対角点の span は正確に 1 単位、
   W = 2N^k sin(π/4+|ᾱ|)sin(span·φ) が厳密 (41 レコードで
   relW ~1e-16、wrap_err ~1e-12、span5dev = 0.00e+00)。
2. **真の b_n = √2/8 (全 n) [PROVED + COMPUTED]**: 真の点集合では
   span-1 対角窓が全 n ≥ 1 で存在し、s* ∈ (√2/8, 1/4) で必ず勝者
   (S 型は (1−s*)/(4s*) > √2/(8s*)、span>1 対角窓は (1+s*)√2/(8s*)、
   x 軸クラスターは (1+s*)/(4s*) > 1、D_m は交点で一括下回る)。
   b_n = √2/8 + (√2/4)μφ + (√2/8)(8n²+1/12)φ² + O(φ³) → √2/8。
   真の break は n=1..6 で j = 266, 492, 718, 944, 1170, 1396
   (226n+40 系列)、全 bracket が √2/8 を含む。
   K2675 の一次交差理論は n に依らず正しかった。
3. **公刊スイープの打ち切りアーティファクト [PROVED/COMPUTED]**:
   公刊対角族 (2m+1)k//8 ± 3 は真の中心 c_m = (2m+1)ρ/4 から
   (2m+1)s/4 − F_m ずれる。coverage 指標 spread = 3s − F_2 − F_3
   (F_m = frac((2m+1)k/8)) で n=1 常に covered、n=2 は
   j ≢ 0 (mod 4) のみ (break 領域で 3s−1 ≤ 5.68 vs j≡0 は 6.53+)、
   n ≥ 3 は never (spread ≥ 8)。86+5 メンバー 0 mismatches。
   公刊の「n ≥ 3 break 勝者 = S⁺_n」「b_n → 1/5」は打ち切り候補族の
   法則。verdict は全メンバー無影響 (NOFAIL 不変)。
4. **n=2 break の解決 [PROVED/COMPUTED]**: j=497 の勝者は span-1
   対角窓 (ratio 0.88647)。S⁺_2 は ratio 1.00358 > 1 で minTT にすら
   勝てず、n=2 に S⁺ 期間は存在しない (j≡0 は D_2、j≢0 は diag)。
   frac 0.199429 ≈ 1/5 は coverage 算術 (j ≡ 1 mod 4) と j 速率の
   偶然一致。j=496 の再侵入は span-1 欠損アーティファクト
   (真の集合では diag 勝ち 0.90656)。真の n=2 break は j=492。
5. **決定性 [COMPUTED]**: true-center sweep j=492, 718 の 2 回実行が
   byte-identical。公刊 hi (C=16) の fresh-cold 再現 j=493..497 が
   公刊 slim と float 全桁一致。

## エピステミック状態

- 補題 D0〜D3: [PROVED]（初等 trig、計算非依存）
- 命題 D4 (真の b_n = √2/8): 交点構造 [PROVED]（候補列挙の完全性は
  スイープ枠組みの前提）+ bracket [COMPUTED] n=1..6
- 命題 D5 (coverage 法則): spread 法則 [PROVED]、n 分類 [COMPUTED]
  (threshold ∈ (5.68, 6.055) だが break 領域にその区間のメンバーなし)
- K2856 の b_n → 1/5: 打ち切り候補族については条件付き [PROVED] のまま
- 全 j ≥ 41 の no-resumption は引き続き [CONJECTURE]
  (真中心スイープでも全メンバー NOFAIL・verdicts 不消費)
- 11×11 空盤 UNKNOWN 不変
