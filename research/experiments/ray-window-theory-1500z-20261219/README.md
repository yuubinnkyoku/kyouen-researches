# ray-window-theory kit（1500z, 2026-12-19, fast lane s11）

共鳴レイ family A/B の全メンバーに対する厳密 failure 判定と、
ウィンドウ競合理論（cluster vs 上側窓）による構造的説明。

## 結果の要約

1. **family A (13+11m, 8+7m) は m = 0..52 のみ failure**（53連続・
   すべて CERT-FAIL）。m = 53..272 はすべて CERT-NOFAIL。
2. **family B (10+11m, 6+7m) は m = 0..21 のみ failure**（22連続・
   すべて CERT-FAIL）。m = 22..245 はすべて CERT-NOFAIL。
3. K2672 の [CONJECTURE]（レイ無限 failure 族）は否定され、
   有限 failure 帯と確定。
4. 帯の終端は cluster 位相 x = k − π/(2φ) が 2/3 を通過する点と
   一致（famA m=52→53、famB m=21→22）。
5. crossover 則 Xw/minTT = min(1, W₁/minTT, W₂/minTT) が
   519 メンバー全てで一致（不一致 0）。x ∈ (1,2) では片側窓の
   xspan = minTT·cos(2φ) が厳密恒等式（proof.md §6）。
6. 基準（min-window-W == minTT ⟺ failure）が 981 事例で WD_core
   と完全一致（nbad = 0）。

## 構成

- `scripts/ray_pipeline.py`: 主スクリプト。build（漸進複素累乗・
  BigInt）/ windows（円順序5連続窓の W, D 厳密最小）/ min_tt /
  証明書（CERT-FAIL / CERT-NOFAIL）/ decide。モード:
  `spot K T`、`validate OUT KLO KHI TLO THI ...`、`fam A|B MMAX OUT`
  （resume-safe JSONL）。WD_core は K2670 kit から verbatim。
- `scripts/argmin_extract.py`: 小 (k,t) の C(4k+2,5) 全列挙
  argmin 抽出（(12,7)/(13,8)/(14,8)/(22,14) の窓構成の確認に使用）。
- `outputs/famA-slim.jsonl` / `famB-slim.jsonl`: スキャン結果
  （巨大整数 minTT/Xw/Xd は sha256 ハッシュと桁数に置換）。
  生の整数値は `fam A|B MMAX OUT` の再実行で再現可能
  （決定的・0.1〜0.5 秒/メンバー）。
- `outputs/validation-slim.json`: 981 事例の WD_core 照合。
- `outputs/summary.json`: 帯の境界・crossover 統計・要約。
- `proof.md`: L1/L2/L3、cluster 補題、補題 U（角度列挙）、
  定理 W1/W2（窓競合恒等式）、crossover 則、証明書の健全性。

## 再現手順

```sh
python3 scripts/ray_pipeline.py spot 13 8          # famA m=0 (CERT-FAIL)
python3 scripts/ray_pipeline.py spot 596 379        # famA m=53 (CERT-NOFAIL)
python3 scripts/ray_pipeline.py fam A 52 /tmp/famA.jsonl   # failure 帯
python3 scripts/ray_pipeline.py fam B 21 /tmp/famB.jsonl
python3 scripts/ray_pipeline.py validate /tmp/v.jsonl 2 24 2 40 25 30 2 15
```

検証済み環境: Python 3（標準ライブラリのみ）。sys.set_int_max_str_digits
に注意（k > 2000 で座標が 10⁴ 桁超）。メモリ上限: k ≈ 3000 付近で
build の漸進累乗配列が OOM するため、famA は m ≤ 272、famB は
m ≤ 245 までの結果。

## エピステミック状態

証明書（CERT-FAIL/CERT-NOFAIL）は予想不要の厳密結果。基準
（min-window-W == minTT ⟺ failure）は 981 事例検証の予想として
区別する。crossover 則の W₂ 恒等式は手証明済み（proof.md §6）。
「x ∈ (0, 2/3) ⟹ failure」の一般 (k,t) への全称は未証明。