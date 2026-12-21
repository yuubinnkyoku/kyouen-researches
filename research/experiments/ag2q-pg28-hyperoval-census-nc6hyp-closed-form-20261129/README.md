# K1433 kit: PG(2,8) hyperoval全数census + NC_6^hyp(8) 閉形式 (2026-11-29)

高速レーン (AG(2,q) 有限幾何 bookkeeping・11×11 verdict 不消費)。
宣言: `research/log/2026-11-29-ag2q-pg28-hyperoval-census-nc6hyp-closed-form-K1433-declaration.md` (commit `0a40ab98`, HEAD pin `2a99c0bd`)。

## 主成果

1. **[EXHAUSTIVE] PG(2,8) の hyperoval は 32,704 個・すべて正則** (conic∪nucleus)。hyperoval↔conic 全単射。
2. **[EXHAUSTIVE] 単一 PGL(3,8) 軌道** (size 32,704・安定化群 504 = |PGL(2,8)|)。
3. **[EXHAUSTIVE+組成] 閉形式**: NC_6^hyp(8) = 12,544·C(9,5) + 16,128·C(7,5) = **1,919,232**
   (= K1421/K1429 出版値・零逸脱)。nucleus型6点集合の一意性 (多重度全数1) を含む。
4. **[EXHAUSTIVE] AG(2,8) 6-cap partition 再導出**: 4,158,336 = 1,279,488 (conic) + 1,919,232 (nucleus型)
   + 959,616 (完全・u=0) + 0 (中間層)。完全アフィンhyperoval 12,544 = 完全サイズ10 cap (K1421/K1424)。
5. **[EXHAUSTIVE] q=4 対照**: 168 hyperoval・表現多重度6・48 = #AG6(4)。一意性は q=8 で初めて成立。
6. 補題L1 (標数2・一般q): nucleus を通る直線はすべて接線・N∈ℓ∞ ⟺ ℓ∞ 接線。
7. 条件つき一般偶数q式 (q≥16 は不正則hyperoval存在のため適用外と明記)。

## ファイル

- `PROOF.md` — 証明・開示。
- `src/common.hpp`, `src/census.cpp`, `src/classify.cpp` — 主実装 (C++)。
- `src/verify_indep.py` — 独立検証器 (pure Python・V1..V4)。V4 は p0 chunk 実行。
- `src/merge_chunks.py`, `src/claims.py`, `src/q4_contrast.py` — chunk合算・主張JSON化・q=4対照。
- `fresh_run.sh` — 全再生成 (zig 0.13.0 を自動取得・sha検証)。約2〜3分。
- `out/hyperovals.bin` (sha pinのみ・再生成物), `out/hyperovals.txt` — census 32,704行。
- `out/census_counts.txt`, `out/classify_summary.txt` — 主実装出力 (計時行除外)。
- `out/verify_indep.json`, `out/ag6_chunks_merged.json` — 独立検証結果。
- `out/nc6hyp_closed_form.json`, `out/q4_contrast.json` — 主張の構造化データ。
- `expected_sha256.txt` — 決定的出力の pin。
- `MANIFEST.json` — 出版ファイルの sha256 (MANIFEST 自身を除く)。

## fresh run

```sh
./fresh_run.sh   # FRESH-RUN OK + sha256 一覧。expected_sha256.txt と突き合わせ
```

byte再現性: 2連続実行で全 pin 対象が byte-identical 確認済み。計時 (wall_s) 行は pin から除外。

## 11×11

AG(2,11) は奇数標数で hyperoval 非存在。直接適用なし・bookkeepingのみ。
標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict 不消費。

## Addendum (2026-11-29, L1 q=16 全数確認)

- `src/l1_q16.cpp` + `out/l1_q16.txt`: 補題L1のq=16全数機械確認 (PG(2,16) conic 1,048,320個 = q²(q−1)(q²+q+1)。
  N₀/N₁/N₂ = 460,800/65,280/522,240 (|C∩AG|=17/16/15) がK1429出版q16値と完全一致。
  nucleus∈ℓ∞ ⟺ |C∩ℓ∞|=1 が全conicで成立 (kinf=1の65,280個すべて nucleus ∈ ℓ∞・他の983,040個すべてアフィン)。
  開示: 初版はGF(16)のmodulusを誤って0x25 (GF(32)用・正しくは0x13=x⁴+x+1) とし、fail-close (conic 13,056個・計数不一致) で検出。
