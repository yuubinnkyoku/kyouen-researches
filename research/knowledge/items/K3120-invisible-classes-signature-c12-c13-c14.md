---
id: K3120
title: "**C12,C13,C14 が ordered-tuple characters に不可視な理由**: 10-set fixed-count signature row (π_S(C))_S について、**C14 は唯一の all-zero row** のクラス、**C12,C13 は唯一の重複 row** のペア (row=tri45のみ1) である。ordered-tuple character π_S^k/(π_S)_k はこの row のみの関数なので、C14 を無視し C12/C13 を区別できない → K3118/K3119 の直交補空間 support が C12,C13,C14 になる。一方 subset/multiset は cycle 長を見るので分離可能: **tri45 k=2 で C12=4 vs C13=0; tri45 k=3 で C14=3** (最小 k witnesses)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "C14 is the unique class with zero fixed-count row on all 10 natural schemes; C12/C13 are the unique duplicate row pair (tri45=1 only)"
- "ordered-tuple characters are functions of the 10-vector (pi_S(C))_S, hence cannot see C14 and cannot distinguish C12 from C13"
- "subset schemes separate C12/C13 (tri45 k=2: 4 vs 0) and detect C14 (tri45 k=3: 3)"
relations:
- type: extends
  target: K3119
  note: "K3118/K3119 の support {C12,C13,C14} の理由を fixed-count signature row の一意性で説明"
- type: related
  target: K3092
  note: "C12=C13 の fixed-count 一致、C14 の π=0"
- type: related
  target: K3094
  note: "subset schemes の最小分離 k (tri45 k=2: 4 vs0; C14 k=3: 3)"
- type: related
  target: K3103
  note: "ordered-tuple lattice の rank23/直交補空間"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/invisible_classes_signature.py
  role: solver
  note: "zero row/duplicate row の一意性, C14 の tri45 k3 witness, C12/C13 の tri45 k2 witness を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/invisible_classes_signature.json
  role: data
  note: "zero_rows, duplicate_row_groups, rows, minimal subset witnesses, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/invisible_classes_signature.log
  role: log
  note: "実行ログ: zero rows/dups/witnesses/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "INVCLASS/* ゲート (追加予定)"
---

## 設定

各類 C の **10-set fixed-count signature** を `r(C)=(π_S(C))_{S=10 schemes}` とする。
ordered-tuple character `π_S(C)^k` と `(π_S(C))_k` は r(C) のみの関数。
一方 subset/multiset fixed count は cycle 長に依存する。

## 結果 (invisible_classes_signature.py)

- **C14 は唯一の all-zero row** (10 schemes 全て π_S=0)。
- **C12,C13 は唯一の重複 row ペア**:
  `r(C12)=r(C13)=(0,0,1,0,0,0,0,0,0,0)` (tri45 のみ1)。
- したがって ordered-tuple character は C14 で常に0、C12 と C13 で常に同じ値。
  これが K3118/K3119 の直交補空間 support {C12,C13,C14} の理由。
- 一方 subset/multiset schemes は cycle 長を見るので分離:
  - **C12 vs C13**: tri45 k=2 で 4 vs 0 (最小 k; K3094)。
  - **C14**: tri45 k=3 で 3 (C14 の cycle type 9³ を反映; 最小 k)。
- 検証: unique zero row, unique duplicate pair, tri45-only row, witnesses —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3092/K3094/K3119 と整合)。

## 検証

- ゲート `INVCLASS/*` (run.py)、テスト `InvisibleClassesSignatureTests`。

## 限界

- C14 の class が order9 (9³ 型) であることの幾何的意味は未解明。
- ordered -> subset 分離の一般論は K3094。
- 独立検証は未依頼。
