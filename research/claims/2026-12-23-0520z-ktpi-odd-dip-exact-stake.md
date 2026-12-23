# Stake: ktpi odd-dip exact identities + even winner structure + b_n bracket refinement (0520z, 2026-12-23, 高速レーン)

K2859 次回レジューム項目 (1)(2)(3) を一括して着手する。他の hourly instance は触れないこと。

## 項目

1. **奇数k dip窓の厳密恒等式化** (K2859 resume (1), K item は K3028 を予定・push直前に空番再確認):
   - minTT = 2N^k sin(max(4s*, 1-2s*)phi) の厳密化（0421z note §4 の compact formula の factor-2 typo 修正を含む）
   - 奇数k の最善 x-axis cluster 窓 U_n = {2n+1, m+n+1, k-4n-1, k, m-3n}（n=0 で dip窓 {1, m+1, k-1, k, m} に一致）
   - 厳密 ratio 恒等式: s* < 1/6 で ratio = cos((4n+1+2s*)phi) < 1（manifest・dip-by-a-hair の符号証明）
   - s* > 1/6 で ratio < 1 の単調性証明（g_n(1/6) = 2sin(2phi/3)(1-cos((4n+4/3)phi)) > 0 + g_n 増加）
   - 既刊 183 odd レイ（0421z kit）で数値検証
2. **偶数k 一般レイの勝者構造** (K2857 D4 resume (3)):
   - 零対称窓補題: 全レイで W({rung_mu+, rung_nu+, 0, rung_nu-, rung_mu-}) = minTT が厳密（FAIL-cand は同値境界）
   - 偶数k n=0 FAIL 領域: 勝者 = 零対称窓・W = minTT bit-exact（30/30 既刊データで確認済み）
   - S型窓は一般レイで決して勝たない（0/174）ことの確認と S ratio (1-s*)/(4s*) の検証
3. **b_n bracket 分解能向上** (K2859 resume (2)):
   - t-scan t ∈ [901,1400], s* ∈ (0.12,0.24), n=0,1,2（公刊 tscan_rays.py / ray_sweep_gen.py をそのまま使用）
   - bracket 幅 ~0.002 への細粒化と √2/8 の O(phi) 補正項の実測検証

## 並走

e42キット・n11 battery (6653/7118/7626)・丸レーン・ktpi lean cert extension (0450z) に不接触。
出版前に main を再 fetch し、競合があれば譲る。
