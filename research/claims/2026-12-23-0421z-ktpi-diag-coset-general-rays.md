# Claim: ktpi 対角 coset 法則の一般レイ拡張 — 0421z 2026-12-23

Status: CLOSED (complete; all outputs and docs published)

高速レーン 0421z セッション。K2857 次回レジューム項目 (3) を完了した。
stake: research/claims/2026-12-23-0421z-ktpi-diag-coset-general-rays-stake.md

## 主張

1. **[PROVED] coset base 法則の一般化**: k 偶の全レイで 4 対角ファミリーの
   基底は共通 κ = 3(k mod 8)/8 (mod 1) をもち、相対位置は
   {u, 1−3u, 5u, 1−7u} + κ + n/4 (u = s*/4)、cyclic gaps (s*, 1−3s*, s*, s*)。
   証明は (−σ_m(2m+1)−3)(k mod 8)/8 の整数性が k 偶で成立することの
   一行確認（ktpi の k = 22j は特別なケースでない）。
   409 レイ（k mod 8 = {0,2,4,6} 全ケース）で検証、max dev 2.2e-13。
2. **[PROVED] span-1 の自明性**: 任意 4-coset 和集合で 5 連続点の span = 1。
   偶数k固有の非自明な内容は gap の値であり、窓の内部構造 (D・ᾱ) を決める。
3. **[COMPUTED] b_n = √2/8 (全 n 共通)**: 個別レイ t-scan（j-family 非所属、
   s* ∈ (0.12,0.24) を 58 グリッド）で n=0,1,2 すべて同一 bracket
   (0.176373, 0.180464]（√2/8 = 0.1767767 を含む）。family (16,5)/(38,12)
   の bracket も全て包含し 1/5 = 0.2 を排除。D_n プラトー ratio = cos(4nφ)
   は相対偏差 0（厳密）。
4. **[COMPUTED+一階PROVED] 奇数kパリティ二分法**: 奇数k n=0 analogue
   (k = 2⌊ρ⌋+1) は s* ∈ (0.12,0.24) 全範囲で NOFAIL（FAIL-cand 0、
   同一 s* の偶数k n=0 は 30 件 FAIL-cand）。4レジーム winner map
   （境界 (2−√2)/4, 1/6, (√2−1)/2）が一階理論と完全一致
   （max rel dev 4.9e-4）。奇数kの4基底は 2s* 離れた2対 [PROVED]。
   **当初の「奇数kは (√2/8,1/5) で FAIL-cand」予測は反例で棄却**
   （負制御の成果: span-1 破綻予測・1/2 分裂予測とも誤り）。
5. **[COMPUTED] 回帰・決定性**: (k,t) 一般化スイープは公刊 true-center
   6 レコードと byte 互換（REGRESSION PASS 0 mismatch）。
   3 レイ再実行で非時間フィールド byte 一致。

## エビデンス

- 実験: research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/
  （scripts 6 本 + slim 出力 6 + gen-law-verification.txt + MANIFEST-sha256 +
  証明ノート notes/general-ray-coset-proof.md）
- K item: K2859 (kind computation, status computed, extends K2857/K2858/K2856)
- Log: research/log/2026-12-23-diag-coset-general-rays-0421z.md

## エピステミック注記

no-resumption 全称・「全 even-k レイで b_n = √2/8」は [CONJECTURE]
（ktpi と同格の有限根拠 + 構造証明）。11×11 空盤 UNKNOWN 不変・
verdicts 不消費。11×11 長期レーンへの接続（対角窓列挙の coset 帰着による
枝刈り可能性）は記録のみ。
