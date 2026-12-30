---
id: K8126
title: 深さ有界の局所比較可能性証明と三値勝敗判定
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K8064
  note: 各子で独立に区間SG漸化式を適用する。
- type: related
  target: K8081
  note: 純pairの比較可能性証明を深さ有界探索の葉に利用する。
- type: related
  target: K8082
  note: 根全体の比較可能性を要せず、上位rankの消滅後に利用する別の条件。
artifacts:
- path: research/experiments/local-comparability-circular-gap-20261230/README.md
  role: proof
  note: 局所SGと三値P/Nの帰納証明、XP上界、適用率。
- path: research/experiments/local-comparability-circular-gap-20261230/verify.py
  role: verifier
  note: 独立原始禁止辺mexと局所証明の全比較。
- path: research/experiments/local-comparability-circular-gap-20261230/audit.json
  role: data
  note: 全合法局面の有限監査と適用率。
- path: research/experiments/local-comparability-circular-gap-20261230/integration.txt
  role: data
  note: 親の証明監査・再実行。
- path: research/experiments/local-comparability-circular-gap-20261230/MANIFEST.sha256
  role: manifest
  note: 再現成果物のSHA-256。
scope: 有限通常プレイ禁止clutter、純pair比較可能性を葉に用いる保守的な部分判定。固定探索深さdのXP。一般FPT・実測高速化・11×11全盤勝敗を主張しない。
evidence: 深さ帰納による全称証明。全5点以下7020clutterの116416合法状態、凍結27盤・独立7×7の36盤の12802合法状態で全確定出力がraw SGと一致。親再実行でJSON byte一致。
---

根の安全pairグラフが比較可能でなくても、深さd以内の残余で純pairかつ検証済み推移的向き付けを得れば区間SG DPを適用できる。全合法子のSGが確定したときのみmexを返す。P/Nについては既知P子が1個でもN、全子既知NならP、それ以外UNKNOWN。P/N値をSGとしてxorしてはならない。固定dで異なる合法prefix数は高々Σ_{i≤d} binom(n,i)、各prefixは多項式処理なのでXP。

凍結27盤で根SG確定2→5→12、P/N確定2→15→20（d=0/1/2）。独立36盤で根SG6→13→22、P/N6→24→29。両標本のlive≥6、上位rank残余にも確定範囲が広がる。比較対象は純pair葉のみでありK8082等との実時間優越を示さない。深さ2でも各7根はP/N未知。

[証明・再現](../../experiments/local-comparability-circular-gap-20261230/README.md)
