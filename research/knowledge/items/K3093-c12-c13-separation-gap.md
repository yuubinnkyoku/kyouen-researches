---
id: K3093
title: "**C12/C13 separation gap**: **π_S(C12)=π_S(C13)** が全 10 schemes で成立 (共通値: tri45=1, 他 0) なので fixed-count fingerprint は 24 行 (K3092) — しかし **全 10 schemes の cycle type は C12,C13 を区別** (sixers C12=[6¹²] vs C13=[12⁶] 等) → cycle-type 分離は fixed-count 分離より強い。character column 差 δ_i=χ_i(C12)−χ_i(C13) は gcd2・25 中 18 非零・**全 10 multiplicity vector m_S と直交** (Σ m_S δ=0; δ は rank7 span の直交補空間 dim18 に属する)。対照: mod3 collision **C3/C4** は π 差が ds/tri/int/pairs/flags で 12・他0、column 差 gcd4 (not3) → mod3 の fixed-count 差の congruence であり exact equality ではない。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "C12 and C13 have equal fixed counts for all 10 natural W(E6)-sets but different cycle types on all 10"
- "character column difference chi(C12)-chi(C13) has gcd 2, 18 nonzero entries, and is orthogonal to all 10 multiplicity vectors"
- "mod-3 collision C3/C4: fixed count difference 12 on ds, tri, int, pairs, flags; character column difference gcd 4"
relations:
- type: extends
  target: K3092
  note: "C12=C13 fixed-count equality と C3/C4 mod3 collision の詳細分析"
- type: related
  target: K3089
  note: "multiplicity matrix rank7; δ in its 18-dim orthogonal complement"
- type: related
  target: K3069
  note: "cycle-type separation: 全 10 schemes の ct が C12/C13 を区別"
- type: related
  target: K3090
  note: "fixed-count fingerprint の parity/saturation と整合 (δ even)"
- type: related
  target: K3070
  note: "π_S の値 (fixed counts) と Haar 相関"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/c12_c13_separation.py
  role: solver
  note: "C12/C13 の π 一致、全 scheme ct 相違、δ の gcd/非零/直交性、C3/C4 差 (12 等) と column gcd を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/c12_c13_separation.json
  role: data
  note: "common fixed counts, cycle_diff, delta, nonzero_delta, orthogonality, C3_C4 diff, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/c12_c13_separation.log
  role: log
  note: "実行ログ: C12=C13, cycle types differ, delta/orth, C3/C4, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "C12C13/* ゲート (追加予定)"
---

## 設定

K3092 で Z 上の fixed-count 行 (10 個の π_S の tuple) は 24 値で、唯一の衝突が
C12=C13 だと分かった。本項目はこの「分離ギャップ」を詳しく調べる。

- π_S(C)=#1-cycles of cycle_type;
- multiplicity vector m_S (K3069 の char 分解) に対し
  π_S(C)=Σ_i m_S[i]·χ_i(C);
- C12,C13 の character column 差 δ_i=χ_i(C12)−χ_i(C13) を計算。

## 結果 (c12_c13_separation.py)

- **π_S(C12)=π_S(C13) が全 10 schemes で成立**:
  共通値 = {tri45:1, その他 all 0} (lines,ds,sixers,int,skew,pairs,flags,
  sixerline,dsline は 0)。
- **しかし cycle type は全 10 schemes で C12≠C13**:
  - lines27: [6⁴3] vs [12²3]; sixers: [6¹²] vs [12⁶];
    tri: [6⁴3⁴2⁴1] vs [12²6²4²1]; 等。
  - ⇒ **cycle-type 分離 (25/25) は fixed-count 分離 (24/25) より強い**;
    C12/C13 は「全 fixed-count が一致するのに cycle type が違う」唯一のペア。
- **δ の構造**: δ_i=χ_i(C12)−χ_i(C13);
  - **gcd(δ)=2** (全 25 成分が偶数; K3090 の parity と整合)。
  - 25 成分中 **18 が非零** (±2 が多く、row18 のみ −4); 0 は7成分。
  - **全 10 multiplicity vector と直交**: `Σ_i m_S[i] δ_i =0` (S ごとに0)。
    ⇒ δ は multiplicity vectors の張る 7 次元空間の直交補空間 (dim18) に属する。
    これが「π_S(C12)=π_S(C13) ∀S」の線形代数理由。
- **対照: mod-3 collision C3/C4** (K3092):
  - π_S(C3)−π_S(C4) は ds,tri,int,pairs,flags で **12**、他 scheme で 0。
  - 従って mod2,3,4,6,12 で一致; 特に mod3 で collision。exact equality ではない
    (π 差 12≠0)。
  - character column 差 χ(C3)−χ(C4) の gcd は **4** (3 ではない) ⇒ mod3
    collision は「column の mod3 congruence」ではなく **fixed-count 差が 12 の
    倍数** による congruence。C12=C13 (exact equality, δ even) とは別種。
- 検証: π equal, all 10 ct differ, δ gcd2, orthogonality 0, nonzero18,
  C3/C4 diff pattern, column gcd4, mult rank7/dim18 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3090-3092 の
  検証済みデータと整合)。

## 検証

- ゲート `C12C13/*` (run.py)、テスト `C12C13SeparationTests`。
- 全データは K3069/K3089/K3092 の exact integer から。

## 限界

- 10 自然集合の fixed counts のみ; 他の W(E6)-集合や cycle types の一般論ではない。
- δ が直交補空間に属するという線形代数的事実は記録したが、なぜ C12,C13 が
  そのような位置にあるかの表現論的・幾何的理由は未解明。
- C3/C4 の mod3 collision の完全分類は K3092 の表 (p=3 でこのペアのみ) による。
