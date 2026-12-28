---
id: K3696
title: 一般位置放射方向と素数半径で任意二部グラフの次数制約・C4禁止ゲームを整数共円部分盤に実現
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K0715
  note: 高次元重み2層のC4禁止と異なり平面で任意二部グラフの次数制約付きC4禁止を実現
- type: related
  target: K3652
  note: 円担い手の標点族の幾何ゲームを放射方向と同心円の二部 incidence へ拡張
artifacts:
- path: research/experiments/radial-bipartite-graph-realization-20261229/README.md
  role: proof
  note: 四点方向型分類と非零多項式格子による構成、q5以上縮約
- path: research/experiments/radial-bipartite-graph-realization-20261229/scripts/verify.py
  role: verifier
  note: 整数化行列式による四点と五点の完全照合
- path: research/experiments/radial-bipartite-graph-realization-20261229/output/audit.json
  role: data
  note: 16完全二部盤の有限再現検査
scope: "任意有限単純二部グラフの辺を整数平面の有限部分点盤へ写す。q=4で次数3以下とC4なし、q≥5で次数q−1以下の選択ゲームへ同型。"
evidence: "方向多重度分類、分母除去と非零多項式格子の全称証明。有限直接行列式監査。"
---

任意有限単純二部グラフの辺を、一般位置の有理単位方向と相異なる素数半径の積として平面に実現する。四点の方向多重度を分類すると、禁止四点族は同一左頂点、同一右頂点、またはC4の辺集合だけとなる。非強制行列式は非零多項式であり、有限格子から一括して一般位置を選べる。共通分母で整数化可能。

q≥5では同一頂点のq辺のみが禁止なので二部b-matchingゲーム（両端容量q−1）となる。最大安全数はmax-flow/min-cutで求められる。q=4ではC4制約も必要。任意部分盤の実現であり固定の正方形全盤や勝敗公式ではない。

[全称証明と検証](../../experiments/radial-bipartite-graph-realization-20261229/README.md)。
