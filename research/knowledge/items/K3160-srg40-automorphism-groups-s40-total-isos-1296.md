---
id: K3160
title: "**Aut(distance2 graph)=Aut(Schlafli−9K3)=S_40 (order1296), 全 isomorphism は1296個**: networkx GraphMatcher で **|Aut(B)|=|Aut(S)|=1296**; ovoid stabilizer S_40 (order1296) は27 distance2 ovoids に **推移的 (orbit27)・忠実 (kernel1)** に作用するので image order1296 → **Aut(B)=S_40**。よって B→S の全 isomorphism は **1296個**; うち group-preserving は **3個** (K3158; 割合1/432)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the automorphism group of the distance-2 graph of SRG(40,12,2,4) has order 1296 and equals the ovoid stabilizer S_40"
- "Aut(Schlafli graph minus nine line-triangles) also has order 1296"
- "there are 1296 isomorphisms between the distance2 graph and Schlafli-9K3; exactly 3 of them are group-preserving"
- "S_40 acts transitively (27) and faithfully on the 27 distance2 ovoids"
relations:
- type: extends
  target: K3158
  note: "group-preserving isos 3個 を全 isos 1296個 の一部として位置付け"
- type: extends
  target: K3159
  note: "3 iso の torsor C11 と Aut group S_40 の関係"
- type: extends
  target: K3157
  note: "distance2 graph B ≅ S=Schläfli−9K3 の Aut を計算"
- type: extends
  target: K3149
  note: "S_40 (ovoid stabilizer order1296) の B 上作用が Aut(B) 全体"
- type: related
  target: K3153
  note: "SRG(40,12,2,4)=GQ(3,3) point graph の distance2"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/ovoid40_automorphisms.py
  role: solver
  note: "B,S を構成; S40 の B 上 orbit/kernel; networkx GraphMatcher で Aut(B),Aut(S) を数え, equals S40 を検証 (networkx 使用; uv run --with networkx)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_automorphisms.json
  role: data
  note: "aut_B1296, aut_S1296, S40_order1296, orbits[27], kernel1, total isos1296, group-preserving3, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/ovoid40_automorphisms.log
  role: log
  note: "実行ログ: autB/autS/S40/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GQ40AUT/* ゲート (追加予定)"
---

## 設定

B = SRG(40,12,2,4) の distance2 graph (27 vertices), S = Schläfli − O の9
line-triangles (K3157) とする。**Aut(B), Aut(S)** を networkx GraphMatcher で
数え、ovoid stabilizer S_40 (order1296, K3149) の B 上作用と比較する。

## 結果 (ovoid40_automorphisms.py)

- **|Aut(B)| = 1296**、**|Aut(S)| = 1296**。
- ovoid stabilizer **S_40** (order1296) は B の27 vertices に **推移的
  (orbit27)**、**忠実 (kernel1)** → image order =1296。
  ⇒ **Aut(B) = S_40**。
- **B→S の全 isomorphism 数 = 1296** (=|Aut(B)|; isomorphic graphs)。
- うち **group-preserving は3個** (K3158); 割合 **3/1296 = 1/432**。
- 検証: S40 order/transitive/faithful, AutB=1296, AutS=1296, equals S40,
  total1296/group3 — checks all True。
- 注: Aut の数は networkx GraphMatcher による (script は
  `uv run --with networkx python ovoid40_automorphisms.py`; 他は pure Python)。
  独立 DSH subagent 再計算は未依頼 (lead exact; K3149/K3157/K3158 と整合)。

## 検証

- ゲート `GQ40AUT/*` (run.py)、テスト `Ovoid40AutomorphismTests`。

## 限界

- Aut count の検証は networkx に依存; 純粋 Python の独立な群論的証明は未。
- 独立検証は未依頼。
