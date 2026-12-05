# 4×m・q=5 μ表の拡張: μ(4,19) の下界確定（Σ≤13 完全排除）

date: 2026-12-05
lane: 高速レーン（q=5 μ表 m≥12 の決定・m12plus 実験の続き）
status: computed（下界 μ(4,19) ≥ 14。μ(4,19) ∈ {14,15}。上界は K1501 の 15 石）

## 主張

4×m 盤・q=5（禁止配置: 同一円・同一直線上の 5 点）における極大安全配置の
最小サイズ μ(4,m) の m=19 の下界:

**μ(4,19) ≥ 14**。Σ=0..13 の全 610 構成・**11,439,082** 固定行ペアを完全排除
（unknown 0・witness 0）。K1501 の m=19 上界 15 石と併せ
**μ(4,19) ∈ {14,15}**。

| Σ | 構成数 | 掃引ペア数 |
|---|--------|-----------|
| 0..3 | 1+4+10+20 | 1+4+10+92 |
| 4 | 35 | 611 |
| 5 | 52 | 1,924 |
| 6 | 68 | 4,996 |
| 7 | 80 | 21,520 |
| 8 | 85 | 79,293 |
| 9 | 80 | 207,480 |
| 10 | 68 | 459,876 |
| 11 | 52 | 1,285,236 |
| 12 | 35 | 3,339,231 |
| 13 | 20 | 6,038,808 |
| **合計** | **610** | **11,439,082** |

μ(4,m) の既知値は m=11..14 で 12、m=15,16 で 13、m=17,18 で 14
（m12plus 実験）。m=19 は 14 の停滞が継続するか 15 に増えるかで
{14,15} に収まる。

## 手法

m12plus 実験の出版済み探索器 `search_mu5.js`（K1677 系譜のプロファイル別
2 固定行探索の q=5 移植）を**不改変**で m=19 に適用。

- カタログ円数 m=19: **434**（calib モードで m=4..11 公表値と一致・
  Python 独立 census とも一致）。
- 実行はチャンク分割: 重い perm（(3,3,3,4) 型 938,961 ペア等）は
  PAIR_FROM/PAIR_TO で 360,000 ペアずつ、軽い perm は perm レンジ実行。
  2 プロセス並列（2 CPU）。全 chunk 記録を `output/m19/*.jsonl` に保存し
  `output/m19/consolidated/s{Σ}.jsonl` に (perm, pairFrom, pairTo) で
  重複排除して統合。
- 実行中に sandbox リセットが 1 回発生し作業状態を喪失した。
  リセット後に全 chunk を再建し、knowledge mount の kit フォルダ
  （`_fastlane-q5-m19-kit/`）へ chunk 記録を随時退避する運用に切り替えた。
  偶然的な対照: Σ=13 perm 17 はリセット前後の独立 2 プロセスで完全走査
  しており全フィールド（nodes sum 7,671,052 含む）が一致した
  （決定性の追加対照として採録・重複レコードは統合時に排除）。

## 検証

1. **較正（カタログ）**: `calib` モード m=4..20 全一致
   （m=19: 434 円・最大点 incidence 42）。
2. **較正（μ 遷移）**: m=10 で Σ=10 を 38,430 ペア完全排除（rc=3）・
   Σ=11 で witness 2 件（rc=0）= K1641 公表値 μ(4,10)=11 を両方向で再現。
3. **タイリング検証** (`aggregate_check.py`): 全 (Σ, perm) について
   chunk レコードが [0, permPairs) を重複なく正確に敷き詰めていること
   （dedup 後合計が 11,439,082 と一致）を機械確認。verdict PASS。
4. **stage2（独立 Python 再排除）**: Σ=13 perm 5（profile (3,3,3,4)）
   60,000 ペア・Σ=12 perm 14（(3,3,3,3)）60,000 ペアの searched ペアを
   `verify_stage_q5.py`（Node とコード共有なし）で再探索し全件 eliminated。
   両方 PASS（tally: eliminated 60000/60000・unknown 0）。
5. **決定性**: Σ=13 perm 17 の独立 2 実行が byte-identical
   （quickfail/searched/eliminated/unknown/witnesses/nodes_stats 全一致）。

## 範囲と限界

有限機械列挙（q=5・m=19・Σ=0..13）。μ(4,19) の決定には Σ=14 の掃引が残る:

- Σ=14 は 10 構成・**8,284,950 ペア**（(2,4,4,4) 型 662,796×4・
  (3,3,4,4) 型 938,961×6）。
- witness が 1 つでもあれば **μ(4,19)=14**、全排除なら **μ(4,19)=15**。
- m=17,18 の witness は profile (2,4,4,4) だったが、m=19 の同 profile
  （perm 0）は本セッションでは未走査（次回課題）。

check.py / build.py は本 sandbox では実施していない（repo 全体が
sandbox に無いため・慣例的開示）。

## 再現コマンド

```sh
node scripts/search_mu5.js calib                    # census m=4..20
OUT=... node scripts/search_mu5.js run 19 13 5 6    # heavy perm 全走査
PAIR_FROM=0 PAIR_TO=360000 OUT=... node scripts/search_mu5.js run 19 13 5 6
# chunk 実行（run_chunks.sh / run_range.sh が 2 プロセス並列で実行）
python3 scripts/aggregate_check.py output/m19 13    # タイリング検証
DUMP_SEARCHED=... OUT=... PAIR_FROM=0 PAIR_TO=60000 node scripts/search_mu5.js run 19 13 5 6
SEARCHED_PREFIX=... RESULT_FILE=... python3 scripts/verify_stage_q5.py stage2 19 13 5
```

## ファイル

- `scripts/search_mu5.js` — 出版済み探索器（m12plus 実験と同一・不改変）
- `scripts/verify_stage_q5.py` — 独立 Python 検証器（同上）
- `scripts/verify_witness_q5.py` — カタログ不使用幾何検証器（同上・本実験では witness なしのため未使用）
- `scripts/run_chunks.sh`, `scripts/run_range.sh` — 2 プロセス並列チャンク実行
- `scripts/aggregate_check.py` — chunk タイリング検証
- `output/m19/consolidated/s{0..13}.jsonl` — 統合 chunk 記録
- `output/m19/summary_s0_13.json` — Σ別集計
- `output/stage2m19/` — stage2 証拠（searched CSV・result JSON・PASS 出力）

