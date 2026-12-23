# Stake: ktpi odd-dip exact identities + even winner structure + b_n bracket refinement (0520z, 2026-12-23, 高速レーン)

Status: CLOSED (complete; results published in claim 2026-12-23-0520z-ktpi-odd-dip-exact.md, K3031, experiment ktpi-odd-dip-exact-0520z-20261223; K3028 was taken by the cubic-chi lane, renumbered to K3031 after an emptiness check)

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

## 結果 (CLOSED 時点)

(1)(2)(3) とも完了。 (1): T1-T6 が初等三角で [PROVED]（183 odd レイ A-F 全 PASS、
0421z §4 factor-2 typo を訂正）。奇数kは全 s* ∈ (0,1/4) で NOFAIL（パリティ二分法の厳密化）。
(2): ZS 補題 [PROVED]（64/64 bit-exact、0421z §6「ratio>1」を knife-edge ratio=1 に訂正）、
D_n ratio = cos(4nφ) 厳密（230/230 float 完全一致）、S窓は 552/552 で決して勝たない
（crossover 1−√2/2 > 1/4 が band 外、K2857 D4 クローズ）。
(3): t-scan 366 レイ追加で grid 限界 ~0.0044（11 − 7π/2 共鳴）を特定した上で、
s*(t) = frac(−ρ(t)) の equidistribution targeted hit（t = 31687 / 64902）により
bracket を (0.176776326, 0.176790290]（幅 1.4e-5、270x 細粒化、n=0..5 全バンド同一）へ。
O(φ) 補正は heuristic 推定 +0.016φ〜+0.067φ。詳細は CLOSED claim と K3031 参照。
