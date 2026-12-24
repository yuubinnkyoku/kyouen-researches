---
id: K3112
title: "**true reflection representation V=χ6 (row3) の exterior / symmetric powers**: Adams power sums p_d(g)=χ6(g^d) と Newton identities で **Λ^k V (k=1..6) はすべて既約**: rows [3,6,9,5,2,0], degrees [6,15,20,15,6,1] = χ6, χ15, χ20, χ15', χ6'(other), sign。**Sym^k V (k=1..6)** は k=1:χ6(row3); k=2:1+χ20(row11); k=3:χ6(row3)+χ20(row11)+χ30(row15); k=4:1+χ6(row3)+χ15(row8)+2χ20(row11)+χ64(row20); k=5:1+2χ6(row3)+χ15(row6)+2χ20(row11)+2χ30(row15)+χ60(row17)+χ64(row20); k=6:2·1+2χ6(row3)+χ15(row6)+2χ15(row8)+4χ20(row11)+χ24(row13)+χ30(row15)+χ60(row17)+2χ64(row20)+χ81(row23)。**27 lines = 1+χ6(row3)+χ20(row11) = V + Sym²V**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "exterior powers of the true 6-dimensional reflection representation chi6 (row3) of W(E6) are all irreducible: rows 3,6,9,5,2,0"
- "symmetric powers Sym^k chi6(row3) decomposition for k=1..6; Sym^2 = 1 + chi20, Sym^3 = chi6 + chi20 + chi30"
- "27 lines = V + Sym^2 V for the true reflection representation V=row3 (not 1+Lambda^5+Sym^2)"
- "row2 is sign tensor row3; odd exterior/symmetric powers for row2 are sign-twisted versions"
relations:
- type: related
  target: K3097
  note: "representation ring の tensor/Sym²/Λ² データ; reflection V の λ-ring 計算"
- type: related
  target: K3104
  note: "exterior/symmetric power schemes の characters との関係 (λ-ring)"
- type: related
  target: K3069
  note: "π_lines27 = 1+χ6(row3)+χ20(row11) の char 分解"
- type: related
  target: K3054
  note: "25 既約指標 character table / class power map を使用; reflection_row_index=3"
- type: related
  target: K3072
  note: "同様に Adams power sums / trace_word による classpow"
- type: related
  target: K3117
  note: "同じ true reflection row3 の Schur functors"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/reflection_lambda_ring.py
  role: solver
  note: "p_d(g)=χ6(g^d) (row3) から Newton identities で Λ^k/Sym^k (k=1..6) の character を計算、25 既約に分解; dimension check, π_lines=V+Sym²V の同定"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/reflection_lambda_ring.json
  role: data
  note: "lambda_powers (row3), symmetric_powers, dims, pi_lines27, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/reflection_lambda_ring.log
  role: log
  note: "実行ログ: Lambda/Sym decompositions, dims, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "REFLAM/* ゲート (row3 に修正済み)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_hecke_items.py
  role: verifier
  note: "hecke-verifier の独立再計算 script (W(E6) を Cartan matrix から構成; 2方法で Λ/Sym 計算)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_hecke_verify_report.md
  role: verifier
  note: "hecke-verifier レポート: K3112 初版 (row2) を REFUTE (row2=sign⊗row3); row3 修正後 PASS; K3113/K3116 CONFIRM"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_hecke_verify_results.json
  role: verifier
  note: "43 checks: 41 pass; 2 failures were the initial row2-based 27-lines equalities (now fixed)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_row3_k3112_result.json
  role: verifier
  note: "row3-verifier (round46, partial): independent group from Cartan lattice + Lambda/Sym recompute -> json matches row3, old row2 = sign twist"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_row3_verify_NOTE.md
  role: verifier
  note: "row3-verifier partial record: K3112/K3117 CONFIRM; then stuck/failed before K3118-K3124"
---

## 設定

W(E6) の **true 6 次元 reflection representation** は **row3** である
(`zeta_weil_polynomials.json` の `reflection_row_index=3`; K3054 と整合)。
row2 は `sign ⊗ row3` の sign-twist された 6 次元既約である。

V=χ6(row3) について、Adams power sums `p_d(g)=χ6(g^d)` (g^d は classpow) から
Newton identities で exterior power Λ^k V と symmetric power Sym^k V の character を
計算し (k=1..6)、25 既約に分解した。

> 訂正記録: 初版は誤って row2 を reflection として計算していた
> (`hecke-verifier` が independent に検出; row2=sign⊗row3)。本項目は true row3 に
> 修正済み。row2 の偶数 power は同じ、奇数 power は sign twist になる。

## 結果 (reflection_lambda_ring.py, true reflection V=row3)

- **Λ^k V (k=1..6) はすべて既約**:
  | k | row | degree | irrep |
  |---:|---:|---:|---|
  | 1 | 3 | 6 | χ6 |
  | 2 | 6 | 15 | χ15 |
  | 3 | 9 | 20 | χ20 |
  | 4 | 5 | 15 | χ15' |
  | 5 | 2 | 6 | χ6' (other; sign twist) |
  | 6 | 0 | 1 | sign |
  - dims: [6,15,20,15,6,1] = C(6,k) と一致; Λ⁶V = sign。
- **Sym^k V (k=1..6)** (rows→multiplicity):
  - k=1: {3:1} (χ6)
  - k=2: {1:1, 11:1} = **1+χ20(row11)**
  - k=3: {3:1, 11:1, 15:1} = χ6(row3)+χ20(row11)+χ30(row15)
  - k=4: {1:1, 3:1, 8:1, 11:2, 20:1}
    = 1+χ6(row3)+χ15(row8)+2χ20(row11)+χ64(row20)
  - k=5: {1:1, 3:2, 6:1, 11:2, 15:2, 17:1, 20:1}
    = 1+2χ6(row3)+χ15(row6)+2χ20(row11)+2χ30(row15)+χ60(row17)+χ64(row20)
  - k=6: {1:2, 3:2, 6:1, 8:2, 11:4, 13:1, 15:1, 17:1, 20:2, 23:1}
    = 2·1+2χ6(row3)+χ15(row6)+2χ15(row8)+4χ20(row11)+χ24(row13)
    +χ30(row15)+χ60(row17)+2χ64(row20)+χ81(row23)
  - dims: [6,21,56,126,252,462] = C(6+k−1,k)。
- **27 lines = 1+χ6(row3)+χ20(row11) = V + Sym²V**。
  (Λ⁵ V = row2 は sign twist なので「1+Λ⁵V+Sym²V」は 28 次元で誤り。)
- 検証: Λ expected (row3), Sym expected, dims, Λ irreducible, Λ⁶=sign,
  π_lines=V+Sym²V — checks all True。
- 独立 DSH subagent `hecke-verifier` が K3112 を検証し row2/row3 の混同を指摘
  (下記); 修正後再計算。K3113/K3116 は同 subagent が CONFIRM。

## 独立検証 (`hecke-verifier`, round 38)

- W(E6) を E6 Cartan matrix から 6×6 反射行列で構成 (order51840, 25 classes)し、
  Adams/Newton と実際の固有値の2通りで Λ/Sym を再計算。
- **初版は row2 を使用していたため REFUTE**: row2=sign⊗row3; C16 (反射) で
  trace row3=+4, row2=−4; `reflection_row_index=3`。
- 真の reflection row3 では Λ rows [3,6,9,5,2,0]; odd Sym は sign twist
  (例 Sym³ row3={3,11,15})。π_lines=1+row3+row11=V+Sym²V。
- 本項目は row3 に修正済み; verifier の指摘は解消。
- **row3-verifier (round46, partial)** が Cartan lattice から W(E6) を再構成し、
  Λ/Sym (row3) を独立再計算: **K3112 CONFIRM** (odd row2 = sign twist も確認)。
  その後 K3118 以降の計算で slow/failed (PI_AI_ERROR); 完全 report は未完了。

## 検証

- ゲート `REFLAM/*` (run.py)、テスト `ReflectionLambdaRingTests` (row3 用に修正)。

## 限界

- reflection V の k≤6 の exterior/symmetric powers のみ; Schur functors は K3117。
- row は character table の行 index; χ15/χ15' 等の同定は rows で表示。
- 独立検証済み (hecke-verifier; 修正後)。
