---
id: K3650
title: 10×10のJ_10は連結で直径4以下
kind: proposition
status: proved
topics: [residual-games, first-moves, square-outcomes]
aliases: []
relations:
- type: depends_on
  target: K0022
  note: 15初手代表の勝ち応手の厳密探索結果を使用する。
- type: supports
  target: K0119
  note: 10×10という有限盤に対する連結性を確定する。無界全称は未解決。
artifacts:
- path: research/experiments/n10-reply-graph-connectivity-20261228/report.md
  role: proof
  note: 勝ち応手のD4展開から得られる全域部分グラフと距離上界の証明。
- path: research/experiments/n10-reply-graph-connectivity-20261228/scripts/verify.py
  role: verifier
  note: CSVのD4展開と全頂点BFSによる検算。
- path: research/experiments/n10-reply-graph-connectivity-20261228/output/graph.json
  role: data
  note: 100頂点100辺の全域部分グラフと直径・半径。
scope: 標準10×10盤の二石P局面を辺とする勝ち応答グラフ。
evidence: K0022の厳密探索分類を前提とする数学的帰結。元の巨大探索は再求解していない。
---

# 10×10のJ_10は連結で直径4以下

K0022の15初手代表では、中央点(4,4)以外の14代表への勝ち応手が(4,4)であり、中央初手(4,4)への勝ち応手は(5,4)である（0始まり座標）。D4対称変換により中央2×2の4点が4-cycleをなし、各象限の残り24点が対応する中央1点に隣接する。

したがってJ_10はこの100頂点100辺の連結全域部分グラフを含む。全域部分グラフの直径は4、半径は3だから、J_10の直径は高々4、半径は高々3である。中央2×2の4点は連結な全域支配集合である。

[証明と検査](../../experiments/n10-reply-graph-connectivity-20261228/report.md) を参照。辺集合の完全分類ではなく、K0022の証拠が示す既知辺だけから導いた上界である。K0119の一般命題はopenのまま。
