---
id: K8038
title: 異なる残余共円盤への固定P/N証明DAG移送の必要十分条件とビット集合一括監査
kind: proposition
status: proved
topics: [residual-games, search-methods, certificates, verification, geometry]
aliases: []
relations:
- type: depends_on
  target: K0002
  note: 通常プレイの相対P/N規約。
- type: depends_on
  target: K0108
  note: 正確な残余禁止族。
- type: related
  target: K0375
  note: 同一状態TTと異なる証明移送。
- type: related
  target: K0433
  note: 同一exact-key証明再利用との差。
- type: related
  target: K8033
  note: 同型を仮定しないラベル整列の証明検査。
- type: related
  target: K8035
  note: 終端偶奇例外法と区別。
artifacts:
- path: research/experiments/proof-dag-transfer-20261229/README.md
  role: proof
  note: 固定証明の必要十分条件・一括評価・限界。
- path: research/experiments/proof-dag-transfer-20261229/scripts/identity.py
  role: verifier
  note: 同一ラベル移送。
- path: research/experiments/proof-dag-transfer-20261229/scripts/swap_alignment.py
  role: verifier
  note: 一石交換整列。
- path: research/experiments/proof-dag-transfer-20261229/scripts/late11.py
  role: verifier
  note: 実11×11後期の兄弟証明。
- path: research/experiments/proof-dag-transfer-20261229/output/identity.json
  role: data
  note: 同一ラベル監査。
- path: research/experiments/proof-dag-transfer-20261229/output/swap_alignment.json
  role: data
  note: 一石交換監査。
- path: research/experiments/proof-dag-transfer-20261229/output/late11.json
  role: data
  note: 実後期局面・prefix・全照合。
- path: research/experiments/proof-dag-transfer-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "有限通常プレイP/N完全証明DAG、共通ラベル集合または全単射付き移送。"
evidence: "固定方策証明の必要十分条件を帰納法で証明、bitset一括監査と独立直接P/N・再帰検査。"
---

異なる残余への完全固定P/N証明DAGの移送は、各N指定子の合法性と各P合法子が全て既証明であることを再帰照合して厳密に判定できる。受理のみ勝敗確定、棄却はUNKNOWN。任意ラベル全単射および複数盤bitset一括評価に適用可能。実11×11後期9局面、530別兄弟組でidentity24、一石交換100組を正確に移送（1204独立照合一致）。早期困難局面や最適化済みsolverの速度改善は未実証。

[証明・再現](../../experiments/proof-dag-transfer-20261229/README.md)
