---
id: K1656
title: "4×m・q=8 盤の極大安全配置の最小サイズ μ(4,m) の全 m≥1 決定 — 閉形式 μ(4,m)=min(4m,3m+3,m+17,28)。μ(4,4)..μ(4,10)=15,18,21,24,25,26,27(新規決定)、m≥11 は K0077 の系で 28"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q8-mu-minimal-maximal-20261204/
topics: [rectangles, maximal-safe]
aliases: [mu four-row q8, 極大安全配置最小サイズ, 単射上界]
relations:
- type: extends
  target: K0077
  note: "4×m・q=8 盤の μ レーン。8点円カタログ(局所形)と m≥11 tail を継承し、μ(4,m) を全 m で決定"
- type: depends_on
  target: K0077
  note: "m≥11 の μ=28 は M_{4,8}=11(全極大が28石)の系。m=10 の 27石 witness は正の対照として 6400 個の中に再発見"
- type: related
  target: K1641
  note: "同日の 4×m・q=5 版 μ(4,m) と対をなす結果"
- type: related
  target: K1654
  note: "3行版 μ(3,m) との対比(4行版は m≥11 で 28 石に安定化)"
artifacts:
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/README.md
  role: proof
  note: "主張・補題 L1/L2/L3/L-A/L-B・手法・多系統検証・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/output/mu4m_q8_results_slim.json
  role: data
  note: "各 m の μ・ヒストグラム・witness 数(witness 配列は md5 記録で再現可能)"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/scripts/enum_mu4m_q8.js
  role: verifier
  note: "主系: 枝刈りなし行部分集合直積列挙(m=8..10)+ 和集合全列挙(m=4..7)"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/scripts/brute_mu4m_q8.py
  role: verifier
  note: "独立系: from-scratch カタログ構築・m=1..7 独立全列挙・composition 列 DFS(L-B フィルタなし)"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/scripts/verify_witness_q8.py
  role: verifier
  note: "幾何検証器(カタログ不使用): 全 8564 witness の安全性・極大性・サイズを検査"
- path: research/experiments/four-row-q8-mu-minimal-maximal-20261204/scripts/check_lemma_q8.py
  role: verifier
  note: "補題構成要素(exact-8・行のみ直線・円数 m−3・L-B 除外完全性・閉形式)の機械検査"
status: computed
---

# 4×m・q=8 極大安全配置の最小サイズ μ(4,m) = min(4m, 3m+3, m+17, 28) (全 m≥1)

## 主張

4×m 盤・q=8(禁止: 同一円・直線上の 8 点)における極大安全配置の最小サイズは

$$\mu(4,m) = \min(4m,\; 3m+3,\; m+17,\; 28) \qquad (m \ge 1)$$

| m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | ≥11 |
|---|---|---|---|---|---|---|---|---|---|----|----|
| μ(4,m) | 4 | 8 | 12 | 15 | 18 | 21 | 24 | 25 | 26 | 27 | 28 |
| 最小 witness 数 | 1 | 1 | 1 | 8 | 36 | 144 | 256 | 400 | 1720 | 6400 | — |

特に:

1. **μ(4,8)=25, μ(4,9)=26, μ(4,10)=27 は新規決定**(完全有限列挙)。
   欠陥極大の完全ヒストグラム: m=8 {5:3740, 6:2700, 7:400}、
   m=9 {9:38476, 10:1720}、m=10 {13:6400}。
2. **μ(4,4)..μ(4,7) = 15,18,21,24 = 3m+3 は証明付き**(単射補題 L-A:
   全ての空セルは円証人を要し証人円への写像は単射、|E| ≤ m−3 = 円数)。
   μ(4,1)..μ(4,3) = 4m も自明(危険対象なし)。
3. **m≥11 の μ=28 は K0077(M_{4,8}=11)の系**(全極大が28石)。
4. **閉形式 min(4m, 3m+3, m+17, 28)**: 分枝は m≤3 / 4..7 / 8..11 / ≥12
   (m=11 は m+17=28 で一致)。m=8..10 は 1 石ずつ増加(m+17)で
   28 石への到達前夜、m≥11 で 28 に安定化する構造が閉形式で確定。

## 根拠

- **L3(E-全単射)**: 極大安全 S ↔ 空セル集合 E の条件
  (a) |E∩行| ≥ m−7、(b) |E∩C_t| ≥ 1、(c) 各 e∈E は行遮断または円証人。
  手証明(双方向)。鍵は L2: 8点円は K0077 局所形のみで各円ちょうど 8 点
  (m≤12 は from-scratch 再導出で確認)、8点直線は行のみ。
- **L-A(m≤7)**: 行は遮断に使えない ⇒ |E| ≤ m−3。達成 witness あり。
- **L-B(m≥8)**: 欠陥行の全セルは円証人を要し単射 ⇒ 欠陥行サイズの和 ≤ m−3
  ⇒ |E| ≤ 4m−24。これが探索合計範囲 [4(m−7)+1, 4m−24] の完全性を保証
  (m=8: 5..8、m=9: 9..12、m=10: 13..16)。
- **列挙**: 主系は枝刈りなし行部分集合直積(L-B 除外のみ)。
  m=8..10 の全欠陥 composition を走査し最大合計 7/10/13、μ=25/26/27。
- **検証**: (i) 独立 composition DFS(Python・L-B フィルタなし)と全
  ヒストグラム完全一致(m=10 合計13 は行分割 608+2592+2592+608=6400、
  上界超の 17..40 も空で L-B を経験的に二重確認)、
  (ii) 幾何検証器(カタログ不使用・三点円/二点直線 from-scratch)で
  全 8564 witness の安全性・極大性・サイズが 0 失敗、
  (iii) K0077 の m=10 27石 witness が幾何 PASS かつ 6400 個に含まれる(正の対照)、
  (iv) カタログ from-scratch 再導出(m≤12)が局所形と完全一致、
  (v) 決定性(全再実行 md5 一致)。

## 範囲と限界

m=8..10 の値は機械の完全列挙による(status: computed)。
m=1..7 は補題による証明、m≥11 は K0077 の系(証明)。
行フル配置(28石)の個数は m=8..10 で計上していない(μ には無関係)。
m=7 の小盤列挙は |E|≤8 キャップ付き(L-A により |E|≤4)。
一般則(なぜ最大欠陥合計が 11−m なのか)は未証明の観察で、
3-chain 障害などの構造説明は今後課題。
