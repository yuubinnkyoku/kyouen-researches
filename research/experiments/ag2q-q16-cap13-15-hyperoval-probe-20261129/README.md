# K1436: AG(2,16) cap 13/14/15 probe — hyperoval containment, u spectrum, complete 13-arc witness (2026-11-29)

**主結果**: (1) [WITNESS-VERIFIED] PG(2,16) の完全 13-arc (hyperoval 非包含・u=0) を発見 —
サイズ 13 = q−√q+1 は Ball–Lavrauw 上界 (K1423 T3 と同一引用) のちょうどの値。
(2) [HEURISTIC] 14/15-cap は 400/400 が hyperoval 包含 (constructive witness)・
u∈{0,2} は 600/600・witness 無限遠数==u は 599/599。(3) [EXHAUSTIVE-bonus] 正則
hyperoval アフィン部分の全 120 14-点部分集合は H 外のアフィン点を一切追加できない。

## 構成

- `src/probe_q16_final.js` — Node probe (greedy-restart, 拡張 DFS, witness 記録)
- `src/verify_k1436.py` — Python 独立検証 (16 checks ALL=PASS)
- `out/probe_q16.json` — 全 600 record (S, u, witness, nodes) + summary (2走 byte-identical)
- `out/verify.json`, `out/expected_sha256.txt`
- `fresh_run.sh` — 全出力を src から再生成 (~10s)

宣言: `research/log/2026-11-29-ag2q-q16-cap13-15-probe-K1436-declaration.md`
標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
