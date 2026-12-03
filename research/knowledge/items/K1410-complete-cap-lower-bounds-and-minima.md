---
id: K1410
title: "AG(2,q) s=2 完全cap最小サイズの厳密決定 (q=4:4, q=5:5, q=8:6, q=9:6, q=16:9) と全称下界補題 A/B/C"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- exact minimum sizes of complete caps in AG(2,q) for q in {4,5,8,9,16}
- AG(2,16) has no complete cap of size 8 (exhaustive backtracking, 15,902,266 nodes)
- secant-capacity lemma A: C(k,2)(q-2) >= q^2-k for complete caps
- direction-class matching lemma B: per-direction capacity C(k,2) <= (q+1)floor(k/2)
- concurrence-pair lower bound lemma C: (M(q-2)-(q^2-k))*h >= 2*P2min
- AG(2,32) complete cap minimum is between 10 and 15 (bounds only)
relations:
- type: extends
  target: K1300
  note: 板全体極大 cap センサスの最小サイズを AG(2,q) 有限幾何盤で厳密決定。
- type: extends
  target: K1408
  note: K1408/K1409 の完全 cap 語彙の上に、最小サイズという新たな不変量を確定。
- type: extends
  target: K1409
  note: K1409 の奇数完全 cap (q16 k=9) がここでの最小サイズ 9 と一致 (較正)。
- type: related
  target: K1400
  note: greedy 完結の終端分布との整合 (q5 6-cap 1,000個全て完全)。
- type: related
  target: K1407
  note: q5 構造 (7-cap 不存在, 完全 5-cap 600個は全て 5/6 方向) は K1407 の小 q 盤語彙を拡張。
artifacts:
- path: research/experiments/ag2q-complete-cap-minima-20261129/DECLARATION.md
  role: certificate
  note: 事前登録宣言 (publish-then-execute, 宣言 c33071e5, HEAD pin 12f732fd)
- path: research/experiments/ag2q-complete-cap-minima-20261129/PROOF.md
  role: proof
  note: 補題 A/B/C の全称証明と AG/PG 最小値表 (sha ebc9ae73)
- path: research/experiments/ag2q-complete-cap-minima-20261129/scripts/capmin2.py
  role: source
  note: impl A (GF 乗法表・網羅バックトラック・決定論的)
- path: research/experiments/ag2q-complete-cap-minima-20261129/scripts/verify_independent.py
  role: source
  note: impl B (log-table GF + 行列式による独立検証)
- path: research/experiments/ag2q-complete-cap-minima-20261129/scripts/bb16.js
  role: source
  note: impl C (三角形正規化 + must-join counting 枝刈り B&B, K8 EXHAUSTED 15,902,266 nodes)
- path: research/experiments/ag2q-complete-cap-minima-20261129/out/bounds_table.json
  role: data
  note: AG/PG 最小値・境界の完全表 (sha 296ef6fc)
- path: research/experiments/ag2q-complete-cap-minima-20261129/out/witnesses_small.json
  role: data
  note: 各 q の最小 witness (sha 5f78ae6c)
- path: research/experiments/ag2q-complete-cap-minima-20261129/out/bb_k8_exhaust.log
  role: data
  note: q16 k=8 網羅 EXHAUSTED の生ログ (決定論的 2 回一致)
- path: research/experiments/ag2q-complete-cap-minima-20261129/MANIFEST-sha256.txt
  role: certificate
  note: 28 エントリ + 自己 sha 1ef440b7 (fetch-back 13/13 byte-identical)
scope: AG(2,q) (q=4,5,8,9,16 厳密, q=32 は境界のみ)。点 id = y*q+x。完全 cap = 極大 cap。
---
補題 A/B/C は全 q に適用できる形で証明。q16 k=8 の不存在は有限網羅 (q16 に限定)。
evidence: publish-then-execute (宣言 c33071e5, kit c998ea33→amendment ed0a4ee5)。
3 独立実装が全 witness の cap 性・完全性・方向被覆で完全一致。bb 較正連鎖
(K6 18,230 / K7 768,616 / K8 15,902,266 EXHAUSTED, K9 5,272 FOUND) は補題と整合。
q32 は 10<=min<=15 (k=15 witness [253,280,287,304,318,343,454,533,537,545,563,760,777,799,949])、
k<=14 の不存在は主張しない。
---

# AG(2,q) 完全cap最小サイズの厳密決定と下界補題

## 主張

1. **補題 A (セカント容量, 全称)**: サイズ k の cap S が完全なら、全セカント方向を
   数え上げた容量評価 C(k,2)(q-2) >= q^2 - k が成り立つ (証明: PROOF.md)。
2. **補題 B (方向クラスはマッチング, 全称)**: 各方向クラス内のセカントは
   点のマッチングをなすため、クラス容量は C(k,2) <= (q+1)⌊k/2⌋ を満たす。
3. **補題 C (共点ペア下界, 全称)**: 共点セカントペアの下界
   (M(q-2)-(q^2-k))*h >= 2*P2min により、小 k の完全性を排除できる。
4. **AG 最小サイズ (厳密)**: min = 4 (q=4), 5 (q=5), 6 (q=8), 6 (q=9), 9 (q=16)。
   - q16 k=8 の不存在: 三角形正規化 + must-join counting 枝刈り付き網羅
     バックトラック EXHAUSTED (15,902,266 nodes, 決定論的 2 回実行一致)。
   - k<=7 は補題 A/B/C で排除。k=9 witness は B&B と SA の 2 手法で独立に発見。
5. **AG(2,32) 境界**: 10 <= min <= 15。k=15 witness で上界、下界 10 は補題。
   k<=14 の不存在は主張しない (網羅未適用)。
6. **q5 構造 (有限確定)**: 6-cap 1,000 個は全て完全・全方向被覆。7-cap は存在しない。
   完全 5-cap 600 個は全て 5/6 方向 (6 方向被覆は不可)。

## 注意

- 標準盤 (11x11 等) は全時点 UNKNOWN・verdict 不消費。
- 実験→予想→全称証明または反例→独立検証→knowledge 昇格 の規約に従い、
  有限実験 (q16 網羅) と全称補題 (A/B/C) を明確に区別している。
