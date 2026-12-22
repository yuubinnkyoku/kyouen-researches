# Claim: memo-power (TT size) sensitivity characterization — 1500z, 2026-12-22

**Kit:** `research/experiments/n11-memo-power-sensitivity-1500z-20261222/`
(7 files + MANIFEST-sha256)

## Epistemic state

- 11x11 空盤の弱解決は **UNKNOWN** のまま。本 kit はいかなる verdict の
  消費・adjudication も行わない。
- 測定対象 4 class (45072 / 309954 / 162806 / k18cal) はすべて既解決 class
  (battery-era WIN children 3つ + k18cal LOSS bracket)。verdict は engine の
  再出力であり、新規確定ではない。

## Claim

`third_impl.js` (published MANIFEST pin と byte-exact) の memo-power を
21 / 23 に変えたとき、pw22 published baseline と比較して:

1. **Verdict 不変 (12/12)**: WIN 3 class・LOSS 1 class の verdict は
   pw ∈ {21, 22, 23} の全組で不変。fail-closed slab TT の soundness に
   つくデータ点。
2. **探索は overwrite-bound ではない**: pw23 で ttOverwrites が
   −36.7%〜−99.6% 激減しても expansion 削減は 0.07%〜9.19%のみ。
   pw21 (TT 半減) でも増加は 3.51%〜9.44%止まり。
3. **大きく深い root ほど pw23 の恩恵が大きい**: 30M cap で解決した
   162806 が −9.19% で最大。小規模 root は ≤2.3%。
4. **運用結論**: 現行の class 規模では pw22 (4M entry TT) のま十分。
   大規模 root 向けに pw23 は最大 ~9% の expansion 削減 option だが、
   soundness 上必須ではない。lineage default の変更は本 kit では
   提案しない。**pw≠22 の row は lineage 互換ではない** (感度測定専用)。

## Verification

- `scripts/run_sensitivity_1500z.sh` は engine sha pin 検証付きで
  8 run を単一コア ~212s で再現。決定的カウンター (verdict / expansion /
  ttHits / ttOverwrites / hash / quads / memoPower) は再実行で byte-exact、
  wall-seconds のみ変動。
- pw22 baseline は `output/baselines-pw22.csv` に kit 内で提示、全行が
  published xcheck kit (xcA=xcB byte-exact ペア、k18cal bracket PASS row)
  に出典付き。delta は summary.csv で再計算可能。
- jsreplay gate は `Math.min(memo, 22)` の 2^22 hard-cap があり測定対象外。

## Honest limitations

- 4 class・2 変更点 (pw21/pw23) の感度測定であり、全 class 外挿ではない。
- 本 kit に check.py 実行は含まれない (性能特性付けであり certificate
  artifact ではない。元 pw22 lineage row は各々の kit で check.py 済み)。
- 11x11 の勝敗には一切寄与しない。優先事項(5)「測定に基づく探索改善」の
  測定基盤が厳密に改善したのみ。
