---
id: K8275
title: "3xM q=4 comp2: mult=19 の不在を 1e23 に拡大（4 パターン {1,18}/{37}/{38}/{2,12} の完全網羅、{2,12} 側は Pell 帰結で ≤1.21e46）"
kind: computation
status: computed
date: 2026-12-31
lanes: [fast-lane]
topics: [three-row-q4, comp2, mult-distribution, hensel-lifting, pell-equation]
aliases: [mult 19 absence 1e23]
relations:
  - {type: depends_on, target: K8269, note: "mult(s)=(D−S)/2 閉形式"}
  - {type: depends_on, target: K8274, note: "{2,12} パターンの不在は Pell 帰結 k ≤ 60 による"}
  - {type: extends, target: K8270, note: "mult=19 の 1e13 不在を 1e23 に拡大"}
artifacts:
  - {path: research/experiments/three-row-q4-mult17-20261231/README.md, role: kit-readme-results}
  - {path: research/experiments/three-row-q4-mult17-20261231/scripts/bigint116.js, role: bigint-superset-engine}
  - {path: research/experiments/three-row-q4-mult17-20261231/output/mult19_scan_1e23.txt, role: scan-log}
---

# K8275: mult=19 不在 ≤ 1e23（0330z fast lane）

## 主張（完全列挙に基づく不在、標本でない）

mult=19 ⟺ (D,S) ∈ {(38,0),(39,1)} ⟺ パターン {37},{1,18},{38},{2,12}。
s ≤ 1e23 について:

- {1,18}/{37}/{38}: 超集合「split p ≤ (1e46+8)^{1/18} = 359 かつ
  p^e | s²+8 (e ∈ {18,37,38})」を完全列挙 → 15 候補
  （17^18 = 1.406e22 ≤ 1e23 のため p=17 の進数列が 15 候補、
  p ≥ 41 は p^18 > 1e23 で基底候補なし、e=37 は 17^37 = 3.4e45 > 1e23
  で基底も 1e23 以下に現れず、e=38 は 17^38 > 1e46 で構成不能）。
  全候補を完全因数分解し mult フィルタ（棄却: D > 39 または inert 奇数）
  → **mult=19 は 0 件**（factored=0、abortedD=2、abortedInert=13）。
- {2,12}: K8274 Pell 帰結。W_k split 部分が {1,6} の k ≤ 60 は 0 個
  → s ≤ 1.21e46 で不在。

よって **mult=19 span は s ≤ 1e23 に存在しない**（1e13 から 10 桁拡大）。

## 限界

- {1,18} 側の到達は 1e23（17^18 進数列の候補数が Smax に比例して増える
  ため、1e24 以上は chunk 実行が必要）。
- 次回候補: 他の不在 mult への同型走査（各 mult のパターン解析に基づく
  p^F 進数列 + Pell 側の W_k signature 検査）。
