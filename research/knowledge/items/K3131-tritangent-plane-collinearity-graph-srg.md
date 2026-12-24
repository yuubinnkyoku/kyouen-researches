---
id: K3131
title: "**45 tritangent planes の collinearity graph は SRG(45,12,3,3)**: 2 planes が line を共有するとき隣接。各 line はちょうど **5 planes** に属し (27·5=135=45·3)、各 vertex degree **12**、隣接 pair の共通隣接数 **λ=3**、非隣接 **μ=3**。**A²=9I+3J**、edges=270、triangles=270、trace A,A²,A³ = 0,540,1620、spectrum **12¹,3²⁰,(−3)²⁴**。GQ(4,2) (45 points, 27 lines of size5, 各 point は3 lines 上) の point graph。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the collinearity graph of the 45 tritangent planes of the E6 cubic surface is strongly regular SRG(45,12,3,3)"
- "each of the 27 lines lies in exactly 5 tritangent planes; each plane intersects 12 other planes in a line"
- "tritangent-plane adjacency A satisfies A^2 = 9I + 3J; spectrum 12^1, 3^20, (-3)^24; 270 edges and 270 triangles"
- "tritangent planes are the 45 points of the generalized quadrangle GQ(4,2) (lines size5, 3 lines through each point)"
relations:
- type: extends
  target: K3130
  note: "45 tritangent planes の fixed-point incidence に、planes 間の line 共有 graph 構造を追加"
- type: related
  target: K3129
  note: "plane41 (lines [9,14,15]) はこの graph の vertex"
- type: related
  target: K3069
  note: "tritangent planes 45 / lines27 の incidence"
- type: related
  target: K3124
  note: "C13/C12/C14 はこの graph の automorphism; Coxeter orbit 分解と整合"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/tritangent_plane_graph.py
  role: solver
  note: "45 planes の line 共有 graph を構成; degree/lambda/mu, A²=9I+3J, edges/triangles/traces を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tritangent_plane_graph.json
  role: data
  note: "n45, line multiplicity5, degree12, lambda3, mu3, edges270, triangles270, traces, spectrum, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tritangent_plane_graph.log
  role: log
  note: "実行ログ: degree/lam/mu/edges/triangles/traces/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TRIGRAPH/* ゲート (追加予定)"
---

## 設定

45 tritangent planes (3-line subsets of the 27 lines) を vertex とする graph を、
2 planes が **line を共有**するとき隣接と定義する。SRG パラメータ・spectrum・
line 所属数を検証する。

## 結果 (tritangent_plane_graph.py)

- 45 planes, 27 lines; **各 line はちょうど5 planes に属する**
  (27·5=135=45·3)。
- 各 plane は 3 lines を持ち、各 line は4個の他の plane と共有 →
  **regular degree 12** (45·12/2=270 edges)。
- **λ=3** (隣接 pair の共通隣接数)、**μ=3** (非隣接 pair) — 全 pair で確認。
- **A² = 9I + 3J** (対角12, 非対角3)。
- **edges=270, triangles=270**; **trace A=0, trace A²=540, trace A³=1620**。
- SRG パラメータ (45,12,3,3) の spectrum は **12¹, 3²⁰, (−3)²⁴**
  (trace 0, 540, 1620 と整合)。
- この graph は **GQ(4,2)** (45 points, 27 lines of size5, 各 point は3 lines 上) の point graph。
- 検証: planes/lines, line multiplicity5, degree12, λ=μ=3, A²=9I+3J,
  edges/triangles, traces — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3069/K3129/K3130 と整合)。

## 検証

- ゲート `TRIGRAPH/*` (run.py)、テスト `TritangentPlaneGraphTests`。

## 限界

- graph 同型 (GQ(4,2) との同型) は既知の解釈; 本計算は SRG パラメータと spectrum の
  検証。
- 独立検証は未依頼。
