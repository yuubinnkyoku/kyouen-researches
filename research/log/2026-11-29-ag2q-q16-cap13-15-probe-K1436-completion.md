# 2026-11-29 AG(2,q) q=16 cap 13/14/15 hyperoval probe 完了 (K1436)

- 宣言: 4c900179 (HEAD pin d69f47e5・事前登録表)。kit: a41bd9ea + run2 fixup 1e9f5832 (fetch-back 8/8 byte-exact)。
- 実験: research/experiments/ag2q-q16-cap13-15-hyperoval-probe-20261129/ (Node probe 2 走 byte-identical + 独立 Python verifier 16 checks ALL=PASS)。

## 結果

1. [WITNESS-VERIFIED] PG(2,16) 完全 13-arc (seed 949・S=[78,241,248,25,45,27,51,0,184,42,1,131,154]・u=0・拡張 DFS nodes=1 即枯渇・hyperoval 非包含)。サイズ 13 = q−√q+1 は Ball–Lavrauw expository Thm 50 (K1423 T3 と同一引用・原典照合未実施) の上界ちょうど。q=8 の完全 6-arc (K1429/K1435 escape 層) と同型。
2. [HEURISTIC] t=14/15 は 400/400 hyperoval 包含・t=13 は 199/200 (唯一の非包含 = 完全 arc)。境界層はちょうど t=q−√q+1。greedy の hyperoval-bias は宣言・PROOF で開示済みで包含率は全数主張でない。
3. u-スペクトラム: u∈{0,2} 600/600・witness 無限遠点数 == u(S) 599/599 (K1435 T2 の q=16 再現)。
4. [EXHAUSTIVE-bonus] 正則 hyperoval アフィン 16 点の全 120 14-部分集合は H 外のアフィン点を一切追加できない。

## 検証

- probe (Node) 2 走 byte-identical・独立 Python verifier 16 checks ALL=PASS。
- 宣言偏差ゼロ。開発バグ 5 件 (const 再代入・`0xffffffff` 恒偽比較・垂直線退化等) は宣言で事前開示済み。

## 残務 (resume 候補)

- (a) Ball–Lavrauw expository Thm 50 原典照合 → 「偶数 q で t ≥ q−√q+2 の cap は hyperoval 包含」の文献確定。
- (b) 完全 13-arc の構造解析と u=0 escape 層の一般偶数 q 証明 (K1435 中間層ゼロとの統合)。
- (c) q=32/64 escape 層 probe。
- (d) 在庫: 中間層ゼロ・u=|H∩ℓ∞| の一般偶数 q 証明、K1432 resume (d) NC_t(q) t≠6 奇数 q。

標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
