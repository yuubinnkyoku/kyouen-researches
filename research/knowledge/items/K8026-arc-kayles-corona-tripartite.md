---
id: K8026
title: 私有葉付き完全三部グラフの共円Arc Kayles Grundy値の隣接パリティ閉形式
kind: proposition
status: proved
topics: [grundy, variants, geometry, verification]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: 単位容量Arc Kaylesの整数共円部分盤実現。
- type: related
  target: K8023
  note: 私有葉付き完全部グラフの乱貪欲とは異なる通常プレイ厳密値。
artifacts:
- path: research/experiments/arc-kayles-corona-tripartite-20261229/README.md
  role: proof
  note: mex帰納とグラフ削除同型。
- path: research/experiments/arc-kayles-corona-tripartite-20261229/scripts/verify.py
  role: verifier
  note: 状態の直接mexと独立辺マスク計算。
- path: research/experiments/arc-kayles-corona-tripartite-20261229/output/audit.json
  role: data
  note: 全有限監査。
scope: "任意非負整数三部サイズ、各core頂点に唯一の専用葉、通常プレイ。"
evidence: "昇順化後の差ベクトルとmex帰納、独立有限監査。"
---

私有葉付き完全三部グラフのArc Kaylesにおいて部サイズをa≤b≤cとすれば、Grundy値は2((b−a) mod2)+((c−b) mod2)。P局面は三部のパリティ一致に限る。任意三部サイズ、空部も含む。整数共円部分盤に実現可能。

[証明・監査](../../experiments/arc-kayles-corona-tripartite-20261229/README.md)
