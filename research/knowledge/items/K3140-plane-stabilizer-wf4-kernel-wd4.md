---
id: K3140
title: "**plane41 stabilizer H ≅ W(F4) (order1152), plane-line kernel K ≅ W(D4) (order192)**: H の 27 lines への作用は orbits **3+24**、3 plane lines への作用で H→S3 全射 (image order6)、kernel K が3線を個別固定。**H の element-order distribution は W(F4) と完全一致** {1:1,2:139,3:80,4:228,6:464,8:144,12:96}; **K は W(D4) と一致** {1:1,2:43,3:32,4:84,6:32}; class 数 H/W(F4)=**25** (class sizes も一致), K/W(D4)=**13** (sizes 一致), center 2 対2。K の 27 lines orbits は **8,8,8,1,1,1** (plane の3線 [9,14,15] は固定、他24は3つの8-orbit)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the stabilizer of a tritangent plane in W(E6) has order 1152 and is W(F4): same element-order distribution, 25 conjugacy classes with matching class sizes, center order 2"
- "the kernel of the plane stabilizer acting on the plane's three lines is W(D4) of order 192: same element-order distribution and 13 conjugacy classes as W(D4)"
- "plane stabilizer H has line orbits 3+24; kernel K has orbits 8,8,8,1,1,1 on the 27 lines"
- "H -> S3 is surjective on the 3 lines of the tritangent plane; kernel K=W(D4)"
relations:
- type: extends
  target: K3137
  note: "plane41 stabilizer order1152 の内部構造を W(F4) と同定 (order/class/center 一致)"
- type: extends
  target: K3133
  note: "K3137 の stabilizer 1152 の構造; H≅W(F4), K≅W(D4)"
- type: related
  target: K3132
  note: "local graph 3K4 = 3 lines through plane; K fixes lines, H permutes them as S3"
- type: related
  target: K3129
  note: "plane41 lines [9,14,15]; H はこの3線を permute"
- type: related
  target: K3130
  note: "plane stabilizer order1152=|W|/45; 固定 incidence と整合"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/plane_stabilizer_wf4.py
  role: solver
  note: "W(E6) 51840 を列挙し H=plane41 stabilizer, K=3-line kernel を計算; F4/D4 root system から W(F4),W(D4) を構成し order/class/center を比較"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/plane_stabilizer_wf4.json
  role: data
  note: "order distributions, class counts/sizes, centers, line orbits, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/plane_stabilizer_wf4.log
  role: log
  note: "実行ログ: H/K/image orders, distributions, classes, center, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "WF4STAB/* ゲート (追加予定)"
---

## 設定

K3137 の plane41 stabilizer **H** (order1152) の内部構造を調べる。
H は plane41 の3線 [9,14,15] を置換するので H→S3 の準同型がある。
その kernel **K** (3線を個別固定) と H の性質を、F4/D4 root system から
構成した W(F4)/W(D4) と比較する。

## 結果 (plane_stabilizer_wf4.py)

- **H order = 1152**; **K order = 192**; H→S3 の image order **6** (全射)。
- H の 27 lines への orbits: **{3 lines of plane41} + 24**。
- K の 27 lines への orbits: **8,8,8 (other24) + 1,1,1 (lines [9],[14],[15])**。
- **element-order distributions**:
  - H = W(F4): {1:1, 2:139, 3:80, 4:228, 6:464, 8:144, 12:96}
  - K = W(D4): {1:1, 2:43, 3:32, 4:84, 6:32}
- **conjugacy classes**:
  - H: **25** classes; W(F4): 25 classes; class-size multisets 完全一致。
  - K: **13** classes; W(D4): 13 classes; class-size multisets 完全一致。
- **center**: |Z(H)|=2, |Z(W(F4))|=2。
- よって **H ≅ W(F4)**、**K ≅ W(D4)** (order/order-distribution/classes/center の
  全一致による同定; 厳密な同型写像は未構成)。
- 検証: orders, line orbits, order distributions, class counts/sizes, centers —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3129/K3133/K3137 と整合)。

## 検証

- ゲート `WF4STAB/*` (run.py)、テスト `PlaneStabilizerWF4Tests`。

## 限界

- H≅W(F4), K≅W(D4) は group invariants (order distribution/classes/center) の
  一致による同定; explicit isomorphism は未構成。
- 独立検証は未依頼。
