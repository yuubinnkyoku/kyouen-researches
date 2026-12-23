# ktpi odd-dip exact identities + even-k winner structure + b_n bracket 270x refinement (0520z, 2026-12-23)

高速レーン 0520z セッション。K2859 次回レジューム項目 (1)(2)(3) を一括完了。
stake: research/claims/2026-12-23-0520z-ktpi-odd-dip-exact-stake.md
（stake は K3028 を予定していたが、cubic chi レーンに取得されたため K3031 に変更）

## 主結果

1. **[PROVED] 奇数kの厳密窓理論 (T1-T6)**: minTT = 2N^k sin(max(4s*,1−2s*)φ)
   （0421z §4 factor-2 typo 修正）、最善 cluster 窓
   U_n = {2n+1, m+n+1, k−4n−1, k, m−3n}、厳密 ratio 恒等式
   ratio = cos((4n+1+2s*)φ)（s*<1/6、manifest）/<1（s*>1/6、g_n 単調性）。
   奇数kは全 s* ∈ (0,1/4) で NOFAIL（パリティ二分法の厳密化）。
   183 odd レイで A-F 全 PASS。
2. **[PROVED] 零対称窓補題 (ZS)**: 任意レイで窓 {μ+, ν+, 0, ν−, μ−} は
   W = minTT が厳密。FAIL-cand ⟺ W_best = minTT（knife-edge、ratio 1 ちょうど）。
   0421z §6「cluster ratio > 1」を訂正。64/64 bit-exact。
3. **[PROVED] D_n ratio = cos(4nφ) 厳密**（230/230 float 完全一致）、
   **S窓 W_S = N^k(sin2φ − sin2s*φ)、ratio → (1−s*)/(4s*)、決して勝たない**
   （S-対角 crossover は s* = 1−√2/2 > 1/4 で band 外。552/552、K2857 D4 クローズ）。
4. **[COMPUTED] b_n bracket 270x 細粒化**: s*(t) = frac(−ρ(t)) の equidistribution
   を純算術走査（t ≤ 4×10⁵）して targeted hit を厳密掃引:
   **(0.176776326, 0.176790290]**（幅 1.4×10⁻⁵、√2/8 = 0.176776695 を含む、
   n=0..5 全バンド同一、t ≤ 64902、k ≤ 2.04×10⁵）。
   O(φ) 補正は heuristic 推定で +0.016φ〜+0.067φ。

## ファイル

- `notes/odd-dip-exact-proof.md` — 証明ノート（T1-T6、ZS、D_n、S、winner map、
  bracket、0421z 訂正、エピステミック状態、再現手順）
- `scripts/odd_dip_exact_analysis.py` — 奇数k検証ドライバ A-F
- `scripts/analyze_branchn.py` — 偶数k解析ドライバ G-M
- `scripts/sweep_big.py` — 巨大レイ（k ~ 10⁵-10⁶）用 sweep。公刊意味論と同一、
  監査シリアライズのみ hex（decimal str は 10⁶桁台で二次コストのため）。
  小レイで公刊 sweep と byte 互換（回帰 PASS）。
- `scripts/slim_jsonl_hex.py` — slim 化（0421z 慣行に従い sha256 は保存文字列
  そのもの対象。big ray は hex なので "encoding": "hex" を付記）
- `outputs/tscan-901-1400-slim.jsonl` — t ∈ [901,1400]、s* ∈ (0.12,0.24)、
  n=0..5、366 レイ slim（公刊 tscan_rays.py をそのまま使用・0.1-0.3s/レイ）
- `outputs/tscan-big-hits-slim.jsonl` — targeted hit 12 レイ slim
  （t=31687: s* = √2/8 − 3.69e-7、t=64902: s* = √2/8 + 1.36e-5、各 n=0..5）
- `outputs/odd-dip-verification.txt` — A-F 出力（183 odd レイ）
- `outputs/bracket-analysis.txt` — G-M 出力（552 even-k レイ）
- `outputs/MANIFEST-sha256.txt` — 収録ファイルの sha256

## 依存

- 0421z kit `research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/`
  （ray_sweep_gen.py、tscan_rays.py、既刊 slim データ 174+61+122 レイ）。
  本キットのスクリプトは相対パスで同 kit を参照する。

## エピステミック注記

b_n = √2/8 の全称（全 n・全 even-k レイ）は [CONJECTURE]（bracket は有限根拠）。
b_est（O(φ) 補正の推定値）は一階傾き仮定の heuristic であり [COMPUTED] 未満。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 adoption-pending scratch 不変。
