---
claim_id: claim-2026-12-26-2100z-two-token-z13-y2
session: 2026-12-26 2100Z fastlane
status: CLOSED
created: 2026-12-26
items: [K3485]
---

# claim: two-token z13 y2 — 境界切片 H(R;(x,2);13) の全Grundy分類

## 目標

2026-11-19 の K1017/K1019 以降休止中の縦ファイバー2トークンレーンで、
未開スライス z=13・y=2（K1017 と K1019 の間）を x 外帰納で全称分類する。

## 主張（全称定理。有限機械検証との区別を明示）

1. H(R;(x,2);13) の Grundy 値は report.md の T/P 閉形式で
   全 x>=2・全 R>=0 について 0/1/2 に完全分類される。
2. 構造定数: pin=17=2y+z+[z偶]、ラダー O[1,13]=O[1,z]（z奇）、
   掃引行 x=16=z+y+1、掃引帯 O[17,31]、値1基底点 {14,16}={z+1,z+3}、
   帯開始 19=z+2y+2（z偶奇と同じ奇数帯）、tail R>=x+16 で H=(x+2) mod 2、
   高さのみ縮約 R<=14 で v_single(x+2,13,R)。
3. 全称性の根拠は x 外帰納と全R署名帯表。有限監査
   （4,428,403照合・不一致0）は転写・実装照合であり、全称性の根拠ではない。

## 独立性・健全性の根拠

- B子は K1017、C子は 1⊕K1019 の既証明全称公式。アンカー監査で
  正準化直接再帰と照合（2,340+2,340点）。
- 正準化・順序保持の二直接再帰（+入れ替え開始 (2,x) の対称性 703点）で
  閉形式と照合。
- 署名帯は x∈[2,1500] で被覆・実値・mex・Theorem T を検査。
  x∈[2,500] は決定的二重実行で同一結果（132,734×2）。
- セッション中の偽不一致2件（検証コード側バグ）は原因特定・修正済みで
  audit.json の notes に記録。

## エビデンス

- research/experiments/vertical-fiber-two-token-z13-y2-boundary-20261226/
  （report.md・verify_z13_y2.js・output/audit.json）
- research/knowledge/items/K3485-two-token-z13-y2-boundary.md
- research/log/2026-12-26-vertical-fiber-two-token-z13-y2-boundary.md

## 残課題（次回以降）

- z=13,y=3（B=K3485・C=1⊕K1021）と z=14,y=2（B=K1018・C=1⊕K3485）が
  両子証明済みになり着手可能。
- ネイティブ node による verify_z13_y2.js 一括再実行（統合レーン）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・adoption-pending。
