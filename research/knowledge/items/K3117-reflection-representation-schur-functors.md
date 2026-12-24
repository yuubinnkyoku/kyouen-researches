---
id: K3117
title: "**true reflection V=χ6 (row3) の Schur functors S_λ(V) (partitions of 2,3,4)**: symmetric group character formula で分解。n=3: **S_(3)=χ6(row3)+χ20(row11)+χ30(row15)** (dim56), **S_(2,1)=χ6(row3)+χ64(row20)** (dim70), **S_(1,1,1)=χ20(row9)** (dim20); n=4: S_(4)=Sym⁴ (dim126), **S_(3,1)=χ15(row6)+χ20(row11)+χ30(row15)+χ64(row20)+χ81(row23)** (dim210), **S_(2,2)=1+χ20(row11)+χ24(row13)+χ60(row17)** (dim105), **S_(2,1,1)=χ15(row6)+χ90(row24)** (dim105), **S_(1,1,1,1)=χ15(row5)** (dim15)。n=2: S_(2)=1+χ20(row11), S_(1,1)=χ15(row6)。dim は hook-content formula と一致。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "Schur functors of the true 6-dimensional reflection representation of W(E6) (row3) for partitions of 2,3,4"
- "S_(2,1)(V) = chi6(row3) + chi64(row20) (dim 70); S_(2,2)(V) = 1+chi20+chi24+chi60 (dim 105)"
- "S_(3,1)(V) = chi15+chi20+chi30+chi64+chi81 (dim 210); S_(2,1,1)(V)=chi15+chi90 (dim105)"
- "hook-content dimensions of Schur functors match decompositions"
- "odd-|lambda| Schur functors for sign-twisted row2 differ by sign twist from row3"
relations:
- type: extends
  target: K3112
  note: "true reflection row3 の Λ^k/Sym^k を一般の Schur functor S_λ に拡張 (n=2,3,4)"
- type: related
  target: K3097
  note: "representation ring / tensor product の枠組み"
- type: related
  target: K3069
  note: "自然集合の char 分解との比較 (χ6,χ20,χ64 等)"
- type: related
  target: K3054
  note: "character table / class power map を使用; reflection_row_index=3"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/reflection_schur_functors.py
  role: solver
  note: "S_n character formula + Adams power sums で n=2,3,4 の全 partition の S_λ(V) (row3) を分解; hook-content dim と照合"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/reflection_schur_functors.json
  role: data
  note: "results (partition, decomposition, dim, hook_content_dim), checks all True (row3)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/reflection_schur_functors.log
  role: log
  note: "実行ログ: 10 partitions の dim/decomp/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "REFSCHUR/* ゲート (row3 に修正済み)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_hecke_verify_report.md
  role: verifier
  note: "hecke-verifier が K3112 の row2/row3 混同を指摘; 本項目も row3 で再計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_row3_k3117_result.json
  role: verifier
  note: "row3-verifier (round46, partial): all 10 Schur decompositions & hook-content dims match; all_json_matches=true"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_row3_verify_NOTE.md
  role: verifier
  note: "row3-verifier partial record: K3117 CONFIRM; report incomplete (subagent failed)"
---

## 設定

True reflection representation V=χ6 (**row3**; reflection_row_index=3) の
Schur functor S_λ(V) を、partition λ of n=2,3,4 について計算。
symmetric group character formula

    ch S_λ(V)(g) = Σ_{μ⊢n} χ_λ(μ)/z_μ · p_μ(g),  p_d(g)=χ6(g^d)

を Adams power sums (classpow) で評価し、25 既約に分解。
dim は hook-content formula `∏_{cells}(6+j−i)/h(i,j)` と照合。

> 訂正記録: 初版は K3112 と同じく誤って row2 を使っていた (row2=sign⊗row3;
> `hecke-verifier` の指摘)。n=3 の odd-|λ| Schur functors が sign twist されて
> いたため、row3 で再計算 (n=2,4 は even なので同じ)。

## 結果 (reflection_schur_functors.py, row3)

| λ | dim | decomposition (rows:mult) |
|---|---:|---|
| (2) | 21 | 1+χ20(row11) |
| (1,1) | 15 | χ15(row6) |
| (3) | 56 | **χ6(row3)+χ20(row11)+χ30(row15)** |
| (2,1) | 70 | **χ6(row3)+χ64(row20)** |
| (1,1,1) | 20 | χ20(row9) (Λ³V) |
| (4) | 126 | 1+χ6(row3)+χ15(row8)+2χ20(row11)+χ64(row20) |
| (3,1) | 210 | χ15(row6)+χ20(row11)+χ30(row15)+χ64(row20)+χ81(row23) |
| (2,2) | 105 | 1+χ20(row11)+χ24(row13)+χ60(row17) |
| (2,1,1) | 105 | χ15(row6)+χ90(row24) |
| (1,1,1,1) | 15 | χ15(row5) (Λ⁴V) |

- **S_(2,1)V = χ6(row3)+χ64(row20)** (dim70),
  **S_(2,2)V = 1+χ20+χ24+χ60** (dim105),
  **S_(3,1)V = χ15+χ20+χ30+χ64+χ81** (dim210),
  **S_(2,1,1)V = χ15+χ90** (dim105)。
- dims n=3 [56,70,20], n=4 [126,210,105,105,15] が hook-content dim と一致。
- 検証: all decompositions expected, all dims hook-content, n3/n4 dims,
  S_(2,1)=row3+row20 — checks all True。
- 独立 DSH subagent `hecke-verifier` が K3112 row2/row3 混同を指摘; 本項目も
  row3 で再計算済み (K3112/K3113/K3116 の検証レポート参照)。
- **row3-verifier (round46, partial)** が row3 の全10 Schur 分解と hook-content
  dim を独立再計算: **K3117 CONFIRM** (`all_json_matches=true`)。その後 subagent は
  slow step で失敗 (PI_AI_ERROR) し、完全 report 未完了。

## 検証

- ゲート `REFSCHUR/*` (run.py)、テスト `ReflectionSchurFunctorsTests` (row3)。

## 限界

- V の n≤4 の Schur functor のみ; n≥5 や他の既約表現は未計算。
- S_n character table は n=2,3,4 を hardcode; 高次は未対応。
- 独立検証: K3112/K3113/K3116 は hecke-verifier 確認済み; K3117 は lead row3 再計算。
