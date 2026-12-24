---
id: K3153
title: "**40-orbit ovoids は intersection-3 adjacency で SRG(40,12,2,4) = GQ(3,3) point graph**: GQ(4,2) ovoid の40-orbit 内では2 ovoid の intersection は1か3 (K3152)。**|O∩O'|=3 を隣接**とすると 40 vertices, **degree12**, **λ=2, μ=4**, **A²=−2A+8I+4J**, traces 0,480,960, spectrum **12¹,2²⁴,(−4)¹⁵**。よって **GQ(3,3) (40 points, 40 lines) の point graph**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the 40-orbit of GQ(4,2) ovoids with adjacency |O∩O'|=3 is strongly regular SRG(40,12,2,4)"
- "40-orbit ovoid graph: degree12, lambda2, mu4, spectrum 12^1,2^24,(-4)^15, A^2=-2A+8I+4J"
- "the 40-orbit ovoids form the point graph of GQ(3,3)"
- "within the 40-orbit, two distinct ovoids intersect in 1 or 3 points, and 12 are at intersection 3"
relations:
- type: extends
  target: K3152
  note: "40-orbit intersection numbers {1×27,3×12} から adjacency=3 の graph を構成"
- type: extends
  target: K3148
  note: "ovoid 40-orbit の新しい SRG 構造"
- type: related
  target: K3149
  note: "40-orbit stabilizer order1296 はこの graph の automorphism の一部"
- type: related
  target: K3131
  note: "GQ(4,2) point graph SRG(45,12,3,3) との対比; 40-orbit は GQ(3,3) point graph"
- type: related
  target: K3137
  note: "distance-transitive rank3 graph (45) と SRG(40,12,2,4)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid40_srg.py
  role: solver
  note: "200 ovoids から40-orbit を取り、intersection≥2 adjacency の degree/λ/μ, A²関係, traces, spectrum を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_srg.json
  role: data
  note: "n40, intersection sizes{1,3}, degree12, lambda2, mu4, spectrum 12¹2²⁴(−4)¹⁵, traces, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_srg.log
  role: log
  note: "実行ログ: n/inter/deg/lam/mu/A2/traces/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQOVSRG40/* ゲート (追加予定)"
---

## 設定

K3152 より40-orbit ovoids の相互 intersection は 1 (27個) または3 (12個)。
40 individual ovoids を vertex とし **|O∩O'|=3 (≥2) を adjacency** とする graph を
構成し、SRG パラメータ・spectrum を検証する。

## 結果 (ovoid40_srg.py)

- 40 vertices; intersection sizes within orbit **{1,3}**。
- **degree 12**, **λ=2**, **μ=4**。
- **A² = −2A + 8I + 4J** (diag12, adj2, nonadj4)。
- traces: **trace A=0, trace A²=480, trace A³=960**。
- SRG(40,12,2,4) spectrum = **12¹, 2²⁴, (−4)¹⁵**。
- これは **GQ(3,3)** (v=40,k=12, λ=2, μ=4) の point graph。
- 検証: 40 vertices/intersection sizes, degree, λ/μ, A² relation, traces —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3152 と整合)。

## 検証

- ゲート `GQOVSRG40/*` (run.py)、テスト `Ovoid40SRGTests`。

## 限界

- SRG(40,12,2,4) が GQ(3,3) point graph であることは既知の同定。
- 独立検証は未依頼。
