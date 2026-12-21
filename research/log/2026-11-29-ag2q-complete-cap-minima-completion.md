# 完了ログ: AG(2,q) 完全cap最小サイズの厳密決定 + PG(2,q) 完全arc対応 (高速レーン)

- 宣言: c33071e5 (publish-then-execute, HEAD pin 12f732fd, 事前登録 sha 済み)
- kit: c998ea33 → amendment ed0a4ee5 (MANIFEST 修正・.pyc 混入削除, 28 エントリ, 自己 sha 1ef440b7)
- kit: research/experiments/ag2q-complete-cap-minima-20261129/ (README / PROOF / scripts 8本 / out 18 / MANIFEST-sha256.txt)
- fetch-back 検証 (本完了時点, GitHub API から直接取得して純JS SHA-256 で再計算): 13/13 byte-identical
  (README a10f7c68 / PROOF ebc9ae73 / bounds_table 296ef6fc / witnesses_small 5f78ae6c /
   bb_k8_exhaust 841e6c99 / bb_k9_found c76a5089 / bb16.js c17cb127 / capmin2.py f5529243 /
   search.js 9c0d151e / census_q16 91d16ba3 / verify_q16 b204841b / q5_k6_scan 2a7ea824 /
   MANIFEST self 1ef440b7)

## 結果

1. 全称補題 A/B/C (証明は PROOF.md):
   - A (セカント容量): cap S (|S|=k) の全セカント方向の容量評価 C(k,2)(q-2) >= q^2 - k。
   - B (方向クラスはマッチング): 各方向 (傾きクラス) 内のセカントは点対をマッチングとして使い、
     容量 C(k,2) <= (q+1)⌊k/2⌋。
   - C (共点ペア下界): 共点ペア数の下界 (M(q-2)-(q^2-k))·h >= 2·P2min を導き、
     小 k の完全性排除に使う。
2. AG(2,q) 完全cap最小サイズ (厳密): q=4: 4, q=5: 5, q=8: 6, q=9: 6, q=16: 9。
   - q16 k=8 不存在は三角形正規化 + must-join counting 枝刈り付き網羅バックトラック
     (EXHAUSTED, 15,902,266 nodes, 決定論的 2回実行で node 数一致)。
   - k<=7 は補題で排除。k=9 witness 2個 (B&B [0,1,16,17,36,40,70,133,138],
     SA [29,76,99,106,128,135,148,204,206], 両方 17/17 方向被覆, 独立検証 PASS)。
3. PG(2,q) 完全arc最小サイズ (厳密): q=4/5/8/9: 6, q=16: 9。
   外部直線の存在から AG 還元で導出 (D1-D5, K1411)。
4. AG(2,32): 10 <= min <= 15 (k=15 witness
   [253,280,287,304,318,343,454,533,537,545,563,760,777,799,949])。
   k<=14 の不存在は主張しない (SA evidence のみ)。q16 の網羅手法は q32 には未適用。
5. q5 構造: 6-cap 1,000個は全て完全・全方向被覆。7-cap は存在しない。
   完全 5-cap 600個は全て 5/6 方向 (6方向被覆は不可)。
6. 検証体制: 3 独立実装 (capmin2.py / verify_independent.py log-table GF + 行列式 /
   search.js + bb16.js 増分)。run_all.py 鮮度再実行 byte-identical。
   bb 較正連鎖: K6 EXHAUSTED 18,230 / K7 EXHAUSTED 768,616 / K8 EXHAUSTED 15,902,266 /
   K9 FOUND 5,272 — 補題と整合。
7. 標準盤 (11x11 等) は全時点 UNKNOWN・verdict 不消費 (本 log も bookkeeping のみ)。

## knowledge 昇格

- K1410-complete-cap-lower-bounds-and-minima.md (kind: proposition, status: proved)
- K1411-pg2q-complete-arc-correspondence.md (depends_on K1410)
