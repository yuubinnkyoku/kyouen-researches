---
id: K3094
title: "**k-subset schemes of the 10 natural W(E6)-sets**: F_{S,k}(C)=[t^k]∏_{cycles L}(1+t^L) (k=1..12) は固定点数だけでは見えない長さ>1 の cycle を読む。k=1 は basic π_S (24 distinct, C12=C13 のみ衝突)。全 k の union は S の cycle-type 分離能に一致 (20,24,24,25,23,23,20,23,20,20; **sixers72 のみ 25**)。単一 F_{S,k} の max distinct ≤22。**basic fingerprint + F_{S,k} が 25 類を分離 ⟺ F_{S,k}(C12)≠F_{S,k}(C13)**; 最小 k は lines6, ds3, tri2, sixers6, int3, skew6, pairs3, flags3, sixerline6, dsline6 (例 tri k=2: 4 vs0; sixers k=6: 12 vs0; int k=3: 5 vs1)。power-set scheme (固定点数 2^{#cycles}) は distinct 9..23・C12/C13 分離。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "k-subset fixed counts [t^k] prod(1+t^L) of the 10 natural W(E6)-sets; k=1 reproduces basic fingerprint (24 values)"
- "all subset-size fixed counts for one base set give exactly its cycle-type separation power (20,24,24,25,23,23,20,23,20,20)"
- "minimal k separating C12/C13 by k-subset counts: tri 2, ds/int/pairs/flags 3, lines/sixers/skew/sixerline/dsline 6"
- "basic fingerprint + F_{S,k} separates all 25 classes exactly when F_{S,k}(C12) != F_{S,k}(C13)"
relations:
- type: extends
  target: K3093
  note: "C12/C13 fixed-count gap を k-subset fixed counts が埋める; 最小 k と具体値"
- type: extends
  target: K3092
  note: "fixed-count fingerprint (k=1) vs cycle-type separation の差を subset family で橋渡し"
- type: related
  target: K3069
  note: "全 k の subset 族の分離能 = その set の cycle-type 分離能 (distinct_counts と一致)"
- type: related
  target: K3089
  note: "basic fingerprint は 24 rows; 追加 k-subset fixed count で 25 へ"
- type: related
  target: K3070
  note: "π_S の基本統計との接続 (k=1 は π_S)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/subset_scheme_separation.py
  role: solver
  note: "F_{S,k}(C) を k=1..12 について全 10×25 で計算; distinct counts、C12/C13 を分ける最小 k、basic+最小 k の全分離、全 k union、power set を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subset_scheme_separation.json
  role: data
  note: "per_scheme (distinct_Fk, max_distinct, min_k_C12_ne_C13, F_k_C12_C13_at_min, min_k_basic_plus_Fk, all_k_union_distinct, power_set...), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subset_scheme_separation.log
  role: log
  note: "実行ログ: min_k 表、all_k、power_set、checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "SUBSET/* ゲート (追加予定)"
---

## 設定

W-set S 上の g の cycle 長を L_1,...,L_r とする。g-不変な k-element subset の数は

    F_{S,k}(C) = [t^k] ∏_{i=1}^r (1+t^{L_i}).

k=1 では F_{S,1}(C)=π_S(C)=#1-cycles (通常の fixed count)。
k≥2 は長さ>1 の cycle も見るため、fixed-count では分離できない C12/C13
(K3092/K3093) を分離しうる。10 schemes・k=1..12 (max cycle length=12) で計算。

## 結果 (subset_scheme_separation.py)

- **k=1** は basic fingerprint (distinct **24**; 唯一の衝突 C12=C13)。
- **単一 k の F_{S,k}** の distinct 数は全 scheme で **≤22** (max: tri k=5 と
  int/flags k=9 で22; lines max18, etc.)。basic 24 を超えない。
- **basic fingerprint + F_{S,k} が 25 類分離** ⟺ F_{S,k}(C12)≠F_{S,k}(C13)
  (basic は C12/C13 だけ衝突しているため)。最小 k と値 (F_k(C12),F_k(C13)):

| S | min k | F_k(C12),F_k(C13) | all-k union distinct |
|---|---:|---|---:|
| lines27 | 6 | 4, 0 | 20 |
| ds36 | 3 | 4, 0 | 24 |
| tri45 | **2** | 4, 0 | 24 |
| sixers72 | 6 | 12, 0 | **25** |
| int135 | 3 | 5, 1 | 23 |
| skew216 | 6 | 36, 0 | 23 |
| pairs351 | 3 | 5, 1 | 20 |
| flags135 | 3 | 5, 1 | 23 |
| sixerline432 | 6 | 72, 0 | 20 |
| dsline432 | 6 | 72, 0 | 20 |

- **全 k=1..12 の union** の distinct 数は、その S の **cycle-type 分離能**
  (K3069 の distinct_counts: 20,24,24,25,23,23,20,23,20,20) と完全一致。
  理由: ∏(1+t^L) の全係数は cycle 長の多重集合を決定するため。
  **sixers72 のみが all-k union で 25** (K3069 の sixers 25/25 と整合)。
- **power set scheme** (固定点数 = 2^{#cycles}): distinct 9..23 (sixers21,
  int/flags/skew23, etc.); C12/C13 は全 scheme で異なる値 (lines 32 vs8 等) →
  C12/C13 を分離。
- 検証: basic24, min_k expected, min_k combined=min_k, all-k union =
  cycle-type distinct, only sixers25, power_set separates C12/C13,
  single Fk ≤22 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3069/K3093 データと整合)。

## 検証

- ゲート `SUBSET/*` (run.py)、テスト `SubsetSchemeSeparationTests`。
- F_{S,k} は exact integer DP (∏(1+t^L))。

## 限界

- k=1..12; max cycle length=12 なので全係数で完全 (それ以上は0)。
- 10 自然集合の subset scheme のみ; 他の W(E6)-集合 (e.g. multi-subsets) は未計算。
- power set の分離能評価は fixed count 2^{#cycles} のみ。
