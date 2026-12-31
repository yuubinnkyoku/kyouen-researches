---
id: K8272
title: "3xM q=4 comp2: search6@1e13 の split 素数上限ギャップの閉包（p ∈ (1e4, 21544] の 299 素数を Hensel p^6 リフトで列挙、追加候補 0 件、既出版 1e13 完全性主張の厳密な復元）"
kind: verification
status: verified
date: 2026-12-31
lanes: [fast-lane]
topics: [three-row-q4, comp2, mult-distribution, hensel-lifting]
aliases: [search6 1e13 gap closure, split prime bound gap]
relations:
  - {type: verifies, target: K8270, note: "search6@1e13 の完全性（split p ≤ 1e4 のみ列挙だったが完全性には p ≤ 21544 が必要）を補完し、51 強制 mult の 1e13 不在等の主張を厳密化"}
artifacts:
  - {path: research/experiments/three-row-q4-mult17-20261231/README.md, role: kit-readme-results}
  - {path: research/experiments/three-row-q4-mult17-20261231/scripts/gap_closure.js, role: gap-closure-engine}
  - {path: research/experiments/three-row-q4-mult17-20261231/output/gap_closure.txt, role: gap-closure-log}
---

# K8272: search6@1e13 split 素数上限ギャップ閉包（0330z fast lane）

## 対象と範囲

K8270 の search6@1e13（p^6 進数列による強制 mult span の完全列挙、
833003 候補・172831 span）は split 素数 p ≤ 1e4 のみを列挙していた。
しかし Smax = 1e13 での網羅性には p ≤ (Smax²+8)^{1/6} = 21544 が必要で、
p ∈ (1e4, 21544] に候補が残る可能性があった（erratum）。

## 実行内容と結果

区間 (1e4, 21544] の split 素数（≡ 1 mod 8）は 299 個。各 p について
Hensel 根 r（r² ≡ −8 mod p^6）をリフトし、s ≡ ±r (mod p^6)、
s ≤ 1e13 を列挙した結果、**候補は 0 件**（期待値と整合: 各素数の
候補期待数 ~2·1e13/p^6 ≪ 1）。

## 結論

- search6@1e13 の完全性が厳密に復元された。「51 強制 mult ≤ 100 の 1e13
  不在」「mult=17 ≤ 1e13 不在（K8273 で初出確定済み）」等の既出版主張は
  この閉包により追加条件なしで有効。
- search6@1e12（p 上限がちょうど 1e4）と search11@1e15（p^10 進数列、
  p ≤ (1e30)^{1/10} = 1e3 < 1e4）には影響なし。

## 限界

- 1e13 での網羅性のみを対象とする。1e14 以上の探索には p 上限
  (Smax²+8)^{1/6} の再計算が必要（次回実行の汎用 search14 は
  p ≤ 24117 を使用する必要がある）。
