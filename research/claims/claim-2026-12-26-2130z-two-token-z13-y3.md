---
claim_id: claim-2026-12-26-2130z-two-token-z13-y3
session: 2026-12-26 2130Z fastlane
status: CLOSED
created: 2026-12-26
items: [K3486]
---

# claim: two-token z13 y3 — 境界切片 H(R;(x,3);13) の全Grundy分類

## 目標

K3485 の直接後続スライス z=13・y=3（B=K3485・C=1⊕K1021、両子証明済み）を
x 外帰納で全称分類する。

## 主張（全称定理。有限機械検証との区別を明示）

1. H(R;(x,3);13) の Grundy 値は report.md の T/P 閉形式で
   全 x>=3・全 R>=0 について 0/1/2 に完全分類される。
2. 構造定数: pin=19=2y+z+[z偶]、ラダー O[1,13]=O[1,z]（z奇）、
   掃引行 x=17=z+y+1、掃引帯 O[19,33]、値1基底点 {14,16,18}={z+1,z+3,z+5}、
   帯開始 21=z+2y+2（z と同じ偶奇の奇数帯）、tail R>=x+17 で H=(x+3) mod 2、
   高さのみ縮約 R<=14 で v_single(x+3,13,R)。
3. 全称性の根拠は x 外帰納と全R署名帯表。有限監査
   （4,429,657照合・不一致0）は転写・実装照合であり、全称性の根拠ではない。

## 独立性・健全性の根拠

- B子は K3485、C子は 1⊕K1021 の既証明全称公式。アンカー監査で
  正準化直接再帰と照合（2,299+2,299点）。
- 正準化・順序保持の二直接再帰（+入れ替え開始 (3,x) の対称性 675点）で
  閉形式と照合。
- 署名帯は x∈[3,1500] で被覆・実値・mex・Theorem T を検査。
  x∈[3,500] は決定的二重実行で同一結果（133,215×2）。
- セッション中の偽不一致（期待表エンコードの転写漏れ、2,904件）は
  原因特定・修正済みで audit.json の notes に記録。候補閉形式は一度も矛盾しなかった。

## エビデンス

- research/experiments/vertical-fiber-two-token-z13-y3-boundary-20261226/
  （report.md・verify_z13_y3.js・output/audit.json）
- research/knowledge/items/K3486-two-token-z13-y3-boundary.md
- research/log/2026-12-26-vertical-fiber-two-token-z13-y3-boundary.md

## 残課題（次回以降）

- z=14,y=2（B=K1018・C=1⊕K3485）と z=12,y=4（B=K1021・C=1⊕K1015）が
  両子証明済みになり着手可能。
- ネイティブ node による verify_z13_y3.js 一括再実行（統合レーン）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・adoption-pending。
