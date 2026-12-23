id: K2859
title: "ktpi 対角coset法則の偶数k一般レイ拡張: 共通基底 κ = 3(k mod 8)/8 (mod 1) が全 even-k で成立 [PROVED]（(−σ_m(2m+1)−3)(k mod 8)/8 の整数性が k 偶で成立する一行確認・k mod 8 = {0,2,4,6} 全ケースを 409 レイで検証・n/4 共通性は鍵恒等式 σ_m(2m+1) ≡ 1 (mod 4)）+ span-1 は任意 4-coset 和集合で自明に成立（偶数k固有の非自明内容は gap 値 (s*, 1−3s*, s*, s*)）+ b_n = √2/8 が n=0,1,2 全バンド同一 bracket (0.176373, 0.180464] で確定（個別レイ t-scan 174 本・family 非依存・(16,5)/(38,12) bracket も包含し 1/5 を排除）+ D_n プラトー ratio = cos(4nφ) は厳密（相対偏差 0）+ 奇数kパリティ二分法: 奇数k n=0 は s* ∈ (0.12,0.24) 全範囲 NOFAIL・FAIL-cand 0（同一 s* の偶数k n=0 は 30 件 FAIL-cand）で、偶数kの FAIL 領域 s* < √2/8 は奇数kでは dip窓 {1,⌊k/2⌋,⌈k/2⌉,k−1,k} が閉じる（4レジーム winner map: 境界 (2−√2)/4, 1/6, (√2−1)/2 が一階理論と完全一致・max rel dev 4.9e-4・当初の「奇数kは (√2/8,1/5) で FAIL-cand」予測は反例で棄却）+ 奇数kの4基底は 2s* 離れた2対 [PROVED]（base_3−base_0 = k−2s ≡ −2s*, base_2−base_1 ≡ 2s* (mod 1)・122/122 で確認）+ W 公式 relW ≤ 1.4e-15（226 窓）+ 公刊 true-center sweep の (k,t) 一般化は公刊 6 レコードと byte 互換（REGRESSION PASS）"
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
  target: K2857
  note: K2857 次回レジューム項目 (3) を実行。補題 D0〜D3 の k=22j 非依存性を前提に、κ の一般化（κ = 3(k mod 8)/8 mod 1、k 偶）を証明し、coset 相対位置・gap 列・span-1・W 公式を (22,7) 系以外の一般 even-k レイ（family 3 種 + 個別レイ t-scan）で検証。b_n = √2/8 の family 非依存性を n=0,1,2 同一 bracket で確定。奇数k負制御は K2857 の予測を修正: パリティ二分法（FAIL 領域は even-k 固有）を発見。
- type: extends
  target: K2858
  note: K2858 の真候補集合意味論 (C=20, 対角族真中心) を (k,t) 一般化したスイープで使用（cutoff = max(0.03, 7.5φ) のみ変更、ktpi 公刊範囲では byte 互換・6 レコード回帰 PASS）。
- type: extends
  target: K2856
  note: (16,5) n=2 bracket (0.0368, 0.1833] と (38,12) n=1 bracket (0.0469, 0.1981] が 1/5 = 0.2 を排除、K2856 打ち切り族の s* = 1/5 が break 値でないことを一般レイ側から支持。
artifacts:
- path: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/outputs/tscan-rays-slim.jsonl
  role: data
  note: 個別レイ t-scan（even k、j-family 非所属）174 本 slim。s*(t) = frac(−ρ(t)) ∈ (0.12,0.24) の t ∈ [400,900] 58 個 × n=0,1,2 バンド。k = 2⌊ρ⌋+2+2n、k mod 8 = {0,2,4,6} 全ケース。b_n bracket (0.176373, 0.180464] は n=0,1,2 で同一。
- path: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/outputs/tscan-odd-n0-slim.jsonl
  role: data
  note: 奇数k n=0 analogue（k = 2⌊ρ⌋+1）61 本 slim。全 NOFAIL。4レジーム winner map（34 dip / 27 span-1）は一階理論の境界 (2−√2)/4 ≈ 0.146449, 1/6, (√2−1)/2 ≈ 0.207107 と完全一致。
- path: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/outputs/tscan-odd-slim.jsonl
  role: data
  note: 奇数k n≥1 analogue（k = 2⌊ρ⌋+3, 2⌊ρ⌋+5）122 本 slim。全 NOFAIL。基底分裂 split03 = 2s* が 122/122（max dev 2.4e-13）。
- path: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/outputs/sweep-16x5-slim.jsonl
  role: data
  note: family (16,5) j=1..20（r_k = 0 固定）。j=1 のみ FAIL-cand（バンド1予測どおり）。
- path: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/outputs/sweep-38x12-slim.jsonl
  role: data
  note: family (38,12) j=1..20（j mod 4 で r_k ∈ {6,4,2,0} を一周）。j=1 のみ FAIL-cand。
- path: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/outputs/sweep-710x226-slim.jsonl
  role: data
  note: family (710,226) j=1..12。slope ≈ 3.0e-5 のため break 帯は j ≈ 5900 以降で検証不適。負 s 側 (s ∈ (−0.0023,+0.0002)) 全 FAIL-cand を確認（s=0 対称性）。
- path: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/scripts/ray_sweep_gen.py
  role: analysis
  note: 公刊 true-center sweep (diag_sweep_dual.py mode "true") の (k,t) 一般化。cutoff = max(0.03, 7.5φ) のみ変更（ktpi 公刊範囲では 0.03 と同一・byte 互換）。
- path: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/scripts/gen_law_analysis.py
  role: analysis
  note: 検証ドライバ A〜E + 奇数k winner map（A: coset base law κ = 3(k mod 8)/8、B: span-1、C: W 公式 relW、D: winner 分類 + b_n bracket（√2/8 包含）、E: 奇数k基底分裂 + 4レジーム一階理論照合）。
- path: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/outputs/gen-law-verification.txt
  role: certificate
  note: 全検証出力（A/B/C/D/E + 奇数k + 公刊回帰 PASS 0 mismatch + 決定性 3 レイ byte 一致）。
- path: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/notes/general-ray-coset-proof.md
  role: proof-note
  note: 証明と理論: §1 κ 一般化 [PROVED]、§2 span-1 自明性の注意 [PROVED]、§4 minTT 構造 [PROVED]、§5 奇数k基底分裂 [PROVED]、§6 winner map と パリティ二分法、§8 エピステミック状態（[PROVED]/[COMPUTED]/[CONJECTURE] 区分、no-resumption 全称は [CONJECTURE]、11×11 空盤 UNKNOWN 不変・verdicts 不消費）。
