# ktpi-diag-coset-general-rays-0421z (2026-12-23)

K2857 (0250z, ktpi 対角coset法則) の偶数k一般レイへの拡張。
ktpi (k,t) = (22j,7j) を任意 (k,t) へ一般化した true-center sweep
(ray_sweep_gen.py、公刊 0333z kit 6レコードと byte 互換、REGRESSION PASS)で
409 本のレイを厳密整数計算し、coset 法則・span-1・W 公式・winner map を
検証した。証明と理論は notes/general-ray-coset-proof.md 参照。

## 主結果

1. **[PROVED] coset base 法則の一般化**: k 偶のとき全ファミリー共通
   κ = 3(k mod 8)/8 (mod 1)。証明は (−σ_m(2m+1)−3)r/8 の整数性が r 偶で
   成立することの一行確認 (§1)。k mod 8 = {0,2,4,6} 全ケースで検証。
2. **[PROVED] span-1 の自明性の確認**: 任意4-coset和集合で 5連続 span = 1。
   偶数k固有の内容は gap 値 (s*, 1−3s*, s*, s*)。
3. **[COMPUTED] b_n = √2/8 (全 n 共通)**: t-scan 174 レイで n = 0,1,2 すべて
   同一 bracket (0.176373, 0.180464]、√2/8 = 0.1767767 を含む。
   D_n プラトー ratio = cos(4nφ) は厳密 (相対偏差 0)。
4. **[PROVED+COMPUTED] パリティ二分法**: 奇数k n=0 は走査全範囲で
   NOFAIL (FAIL-cand 0件、同一 s* の偶数k n=0 は30件 FAIL)。4レジーム
   winner map が一階理論と完全一致 (§6)。当初の奇数k FAIL 予測は反例で棄却。
5. **[PROVED] 奇数k基底分裂**: 4基底は 2s* 離れた2対 (§5)、122/122 で確認。

## 構成

- scripts/ray_sweep_gen.py — 公刊 true-center sweep の (k,t) 一般化
  (cutoff = max(0.03, 7.5φ) のみ変更、ktpi では byte 互換)。
- scripts/tscan_rays.py — 個別レイ t-scan (even k、n = 0,1,2 バンド)。
- scripts/tscan_odd.py — 奇数k n≥1 analogue 負制御。
- scripts/gen_law_analysis.py — 検証ドライバ A–E + 奇数k winner map。
- scripts/regression_check.py — 公刊 slim 6レコードとの全フィールド回帰。
- scripts/slim_jsonl.py — big-int → sha256 slim 化。
- outputs/slim/*.jsonl — 409 レイ (slim)。生値は sha256 + 桁数で検証可能。
- outputs/gen-law-verification.txt — 全検証出力 (A/B/C/D/E + 奇数k + 回帰)。
- outputs/MANIFEST-sha256.txt — slim 出力の sha256。
- notes/general-ray-coset-proof.md — 証明・理論・エピステミック状態。

## 再現

```
python3 scripts/ray_sweep_gen.py fam 16 5 1 20 outputs/sweep-16x5.jsonl
python3 scripts/tscan_rays.py 400 900 0.12 0.24 0 2 outputs/tscan-rays.jsonl
python3 scripts/tscan_odd.py 400 900 0.62 0.74 outputs/tscan-odd.jsonl
# odd n=0: k = 2*floor(rho)+1 (tscan-odd-n0.jsonl、READMEの手順どおり)
python3 scripts/gen_law_analysis.py > outputs/gen-law-verification.txt
python3 scripts/regression_check.py
```

t-scan 選択: s*(t) = frac(−ρ(t)) ∈ (0.12, 0.24) の t ∈ [400,900] 58本
(even)、s*even ∈ (0.62, 0.74) の 61本 (odd、s*odd = s*even − 0.5)。
決定性: 3レイ再実行で非時間フィールド byte 一致。
