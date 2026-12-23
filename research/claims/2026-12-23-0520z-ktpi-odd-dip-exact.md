# Claim: ktpi 奇数k dip窓厳密恒等式 + 偶数k勝者構造完成 + b_n bracket 270x細粒化 — 0520z 2026-12-23

Status: CLOSED (complete; all outputs and docs published)

高速レーン 0520z セッション。K2859 次回レジューム項目 (1)(2)(3) を完了した。
stake: research/claims/2026-12-23-0520z-ktpi-odd-dip-exact-stake.md
（stake は K3028 を予定していたが、cubic chi レーンに取得されたため K3031 に再採番）

## 主張

1. **[PROVED] 奇数kの厳密窓理論 (T1-T6)**: minTT = 2N^k sin(max(4s*,1−2s*)φ)
   （0421z note §4 compact formula の factor-2 typo を訂正）、最善 cluster 窓
   U_n = {2n+1, m+n+1, k−4n−1, k, m−3n}（n=0 で dip窓に一致）、
   W(U_n) = N^k(sin((4n+2)φ) − sin(νφ))、厳密 ratio 恒等式
   ratio = cos((4n+1+2s*)φ) < 1（s* < 1/6、和積公式の manifest・n=0 で 8/8 float
   最下位ビット一致）と ratio < 1（s* > 1/6、g_n(1/6) = 2sin(2φ/3)(1−cos((4n+4/3)φ)) > 0
   と g_n の s* 単調性）。**奇数kは全 s* ∈ (0,1/4)・全 n ≥ 0 で NOFAIL**
   = パリティ二分法の厳密化（FAIL 領域は偶数k n=0 に固有）。
   183 odd レイで A-F 全 PASS（tt 183/183、dev ≤ 1.5e-12、F 0 violations）。
2. **[PROVED] 零対称窓補題 (ZS)**: 任意のレイで |x| 最小・2番の rung を ν, μ とすると
   窓 {μ+, ν+, 0, ν−, μ−} の W = minTT が厳密（xspan = 2|x_μ| = minTT、
   yspan < xspan）。よって W_best(shadow) ≤ minTT が常に成立し
   **FAIL-cand ⟺ W_best = minTT（knife-edge、ratio ちょうど 1）**。
   0421z §6「cluster ratio > 1」を「ratio = 1（ZS が同値境界の勝者）」に訂正。
   64/64 で Wshadow と minTT の sha256 完全一致（勝者 rungs = {0, k/2, k}）。
3. **[PROVED] D_n プラトーと S窓**: D_n ratio = cos(4nφ) が厳密
   （sin((4n+4s*)φ) − sin((4n−4s*)φ) = 2cos(4nφ)sin(4s*φ)、230/230 float 完全一致）。
   S窓 W_S = N^k(sin2φ − sin2s*φ)（bigint 厳密、n 非依存）、ratio → (1−s*)/(4s*)。
   **S窓は決して勝たない**: S-対角 crossover は s* = 1−√2/2 ≈ 0.2929 > 1/4 で
   基本帯の外。552/552（最小 margin 5.7e-2）。**K2857 D4 の残留問をクローズ**。
4. **[COMPUTED] b_n bracket 270x 細粒化**: 公刊 tscan_rays.py で t ∈ [901,1400]・
   n=0..5 を 366 レイ追加（t-scan の s* grid 限界 ~0.0044 = 11 − 7π/2 共鳴を特定）。
   その上で s*(t) = frac(−ρ(t)) の equidistribution 走査（t ≤ 4×10⁵、純算術）から
   targeted hit を厳密掃引: **bracket = (0.176776326, 0.176790290]**（幅 1.4e-5、
   √2/8 = 0.176776695 を含む、下側接近 3.7e-7、n=0..5 全バンド同一、t ≤ 64902、
   k ≤ 2.04e5）。0421z の (0.176373, 0.180464]（幅 4.1e-3）から270倍。
   t=31687（√2/8 − 3.69e-7）: band 0 FAIL-cand・bands 1-5 D_n 勝ち。
   t=64902（√2/8 + 1.36e-5）: 全バンド同一対角窓。**b_n の n 非依存性が n ≤ 5 で確定**。
   O(φ) 補正の heuristic 推定 +0.016φ〜+0.067φ（直接 verdict は
   |b_0 − √2/8| < 0.88φ を保証）。
5. **[COMPUTED] 巨大レインフラの整備**: sweep_big.py（k ~ 1e5-1e6 対応、監査
   シリアライズのみ hex に変更、意味論は公刊 true-center sweep と同一、小レイで
   byte 互換回帰 PASS）+ slim_jsonl_hex.py（hex 監査対応）。

## エビデンス

- 実験: research/experiments/ktpi-odd-dip-exact-0520z-20261223/
  （scripts 4 + slim 出力 2 + 検証出力 2 + MANIFEST + 証明ノート
  notes/odd-dip-exact-proof.md）
- K item: K3031 (kind computation, status computed, extends K2859/K2857)
- Log: research/log/2026-12-23-odd-dip-exact-0520z.md

## エピステミック注記

b_n = √2/8 の全称（全 n・全 even-k レイ）は [CONJECTURE]（bracket は有限根拠、
n ≤ 5・t ≤ 64902）。b_est の O(φ) 補正推定は一階傾き仮定の heuristic。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・adoption-pending scratch 不変。
ZS 補題・各窓の W 公式の 11×11 長期レーンへの枝刈り接続は記録のみ。
