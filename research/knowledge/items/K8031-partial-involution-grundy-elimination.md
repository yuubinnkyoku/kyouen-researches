---
id: K8031
title: 部分対合の二静的証明書による固定点部分ゲームへの厳密Grundy消去と指数的探索圧縮
kind: proposition
status: proved
topics: [variants, residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: extends
  target: K2636
  note: 固定ペアの静的応答判定を全Grundy消去へ拡張。
- type: related
  target: K8008
  note: 同一linkを要求しない大域対合による消去。
- type: depends_on
  target: K0683
  note: rank2/3連結証人族の共円残余実現。
artifacts:
- path: research/experiments/partial-involution-grundy-elimination-20261229/README.md
  role: proof
  note: 全称証明と適用範囲。
- path: research/experiments/partial-involution-grundy-elimination-20261229/scripts/verify.py
  role: verifier
  note: 直接探索との独立照合。
- path: research/experiments/partial-involution-grundy-elimination-20261229/output/audit.json
  role: data
  note: 実測状態数、時間は参考値。
- path: research/experiments/partial-involution-grundy-elimination-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "有限残余禁止clutter、辺サイズ≥2、通常プレイ、与えられた部分対合自己同型。"
evidence: "二静的証明書の動的条件との同値、mex帰納、連結双子なし指数族、900構造の監査。"
---

対合自己同型τの固定点Fに対し、Pair・Fixedの二静的証明書が成立すれば全τ対称安全SのSGはH|FのS∩FのSGと一致し、全2-cycleを一括削除可能。連結双子なし22点例で直接SG68,658状態、短絡PN25,422状態に対し縮約SG4状態。候補対合発見や固定11×11の性能は未検証。

[証明・再現監査](../../experiments/partial-involution-grundy-elimination-20261229/README.md)
