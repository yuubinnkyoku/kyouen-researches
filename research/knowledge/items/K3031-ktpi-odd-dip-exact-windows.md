---
id: K3031
title: "ktpi 奇数k dip窓の厳密恒等式 (T1-T6) + 偶数k勝者構造の完成 (ZS補題・D_n・S窓) + b_n bracket 270x細粒化 [PROVED core identities / COMPUTED brackets]: minTT = 2N^k sin(max(4s*,1−2s*)φ)（0421z §4 factor-2 typo 修正）、U_n = {2n+1, m+n+1, k−4n−1, k, m−3n} の W = N^k(sin((4n+2)φ) − sin(νφ))、ratio = cos((4n+1+2s*)φ)（s*<1/6、和積公式の manifest）・<1（s*>1/6、g_n(1/6) = 2sin(2φ/3)(1−cos((4n+4/3)φ)) > 0 と g_n 単調性）で奇数kは全 s* ∈ (0,1/4) で NOFAIL（パリティ二分法の厳密化・183 odd レイ A-F 全 PASS）+ 零対称窓補題: 任意レイで W({μ+,ν+,0,ν−,μ−}) = minTT が厳密（FAIL-cand ⟺ W_best = minTT の knife-edge、0421z §6「ratio > 1」を ratio = 1 に訂正・64/64 bit-exact）+ D_n ratio = cos(4nφ) 厳密（230/230 float 完全一致）+ S窓 W_S = N^k(sin2φ − sin2s*φ)・ratio → (1−s*)/(4s*)・決して勝たない（S-対角 crossover s* = 1−√2/2 > 1/4 が band 外・552/552・K2857 D4 クローズ）+ b_n bracket (0.176776326, 0.176790290]（幅 1.4e-5、√2/8 を含む、n=0..5 全バンド同一、t ≤ 64902、k ≤ 2.04e5、0421z の 4.1e-3 から270倍細粒化・targeted s*(t) = frac(−ρ(t)) equidistribution 走査 → 厳密 sweep）+ O(φ) 補正の heuristic 実測 +0.016φ〜+0.067φ"
kind: computation
status: computed
topics:
- k-ladder
- integer-failure
- resonance-rays
- theorem-tt
- eps1
aliases: []
relations:
- type: extends
  target: K2859
  note: K2859 次回レジューム項目 (1)(2)(3) を一括実行。(1) 奇数k dip窓の厳密恒等式化（T1-T6、0421z §4 typo 修正を含む）、(2) b_n bracket 分解能向上（t-scan 901-1400 + targeted hit で 270x 細粒化、n ≤ 5 で n 非依存性確定）、(3) K2857 D4 の S型窓 ratio (1−s*)/(4s*) の一般レイ確認（552/552 never-wins、crossover 1−√2/2 > 1/4 で一階証明）。
- type: extends
  target: K2857
  note: D4 残留問（S型窓の一般レイでの挙動）をクローズ: S窓は保護しても決して勝たない。加えて零対称窓補題（ZS）で K2859 §6 の FAIL-cand 機構を ratio>1 から knife-edge ratio=1 に厳密化。
artifacts:
- path: research/experiments/ktpi-odd-dip-exact-0520z-20261223/notes/odd-dip-exact-proof.md
  role: proof-note
  note: T1-T6・ZS・D_n・S・winner map・bracket の証明と理論（初等三角のみ、計算非依存の [PROVED] 部分と [COMPUTED]/[CONJECTURE] を §10 で区分）。0421z §4 factor-2 typo・§6 ratio>1 の2件の訂正を明記。
- path: research/experiments/ktpi-odd-dip-exact-0520z-20261223/outputs/odd-dip-verification.txt
  role: certificate
  note: 奇数k 183 レイの検証出力（A tt 183/183、B minTT dev 1.5e-12、C/D/E U_n と ratio 恒等式 dev 1.1e-12、F 0 violations、regime-2 float-exact 8/8）。
- path: research/experiments/ktpi-odd-dip-exact-0520z-20261223/outputs/bracket-analysis.txt
  role: certificate
  note: 偶数k 552 レイの解析出力（G 分類 other 0、H ZS 64/64 bit-exact、I D_n 230/230 float-exact、J bracket n=0..5 同一 (0.176776326, 0.176790290]、K S 552/552 never-wins、L bigint 3/3、M big-hit O(φ) 推定）。
- path: research/experiments/ktpi-odd-dip-exact-0520z-20261223/outputs/tscan-901-1400-slim.jsonl
  role: data
  note: t ∈ [901,1400]・s* ∈ (0.12,0.24)・n=0..5 の 366 レイ slim（公刊 tscan_rays.py を不改変使用）。
- path: research/experiments/ktpi-odd-dip-exact-0520z-20261223/outputs/tscan-big-hits-slim.jsonl
  role: data
  note: targeted hit 12 レイ slim。t=31687（s* = √2/8 − 3.69e-7、band 0 FAIL-cand・bands 1-5 D_n）と t=64902（s* = √2/8 + 1.36e-5、全バンド同一対角窓）。監査フィールドは hex（sha256 は保存 hex 文字列対象、"encoding": "hex"）。
- path: research/experiments/ktpi-odd-dip-exact-0520z-20261223/scripts/sweep_big.py
  role: analysis
  note: 巨大レイ（k ~ 1e5-1e6）用 sweep。公刊 true-center 意味論と同一（C=20・CD=3・cutoff = max(0.03, 7.5φ)）、監査シリアライズのみ hex（decimal str が二次コストになるサイズのため）。小レイで公刊 sweep と byte 互換（回帰 PASS）。
- path: research/experiments/ktpi-odd-dip-exact-0520z-20261223/scripts/odd_dip_exact_analysis.py
  role: analysis
  note: 奇数k T1-T6 検証ドライバ A-F（0421z kit の slim 出力を参照）。
- path: research/experiments/ktpi-odd-dip-exact-0520z-20261223/scripts/analyze_branchn.py
  role: analysis
  note: 偶数k解析ドライバ G-M（分類・ZS bit-exact・D_n・bracket・S窓・bigint S 構成・big-hit 要約）。
- path: research/experiments/ktpi-odd-dip-exact-0520z-20261223/scripts/slim_jsonl_hex.py
  role: analysis
  note: slim 化スクリプト（0421z slim_jsonl.py 慣行 + hex 対応）。
---

K2859 レジューム項目 (1)(2)(3) の完了成果。命題・根拠・限界の詳細は
artifacts の証明ノート §10 のエピステミック区分に従う:

- [PROVED]（初等三角・和積公式のみ、計算非依存）: T1 minTT 厳密式、T2 U_n と
  W 式、T3 両レジームの ratio 恒等式（s*<1/6 は manifest、s*>1/6 は g_n 単調性）、
  ZS 補題（W = minTT 厳密・FAIL-cand ⟺ knife-edge）、D_n ratio = cos(4nφ)、
  S 窓 W 式と never-wins（一階）、winner map のレジーム境界（一階）。
  U_n・D_n・S の5点が折り返し点集合中で実際に5連続窓をなすこと（介在なし）は
  一階議論 + per-ray の winner 同定で確認（[COMPUTED] 併記）。
- [COMPUTED]: 奇数k 183 レイ（A-F 全 PASS）、偶数k 552 レイ（G-M 全 PASS）、
  bracket (0.176776326, 0.176790290]（n=0..5 同一、√2/8 包含）、
  sweep_big.py の byte 互換回帰。
- [CONJECTURE]: b_n = √2/8 の全称（全 n・全 even-k レイ）・no-resumption 全称。
  bracket は有限根拠（t ≤ 64902）。O(φ) 補正の b_est は一階傾き仮定の
  heuristic であり、[COMPUTED] 未満の目安として扱う。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。ZS 補題と各窓の W 公式は
  11×11 長期レーンの枝刈り（候補窓 W の事前予測）に接続可能（記録のみ）。
