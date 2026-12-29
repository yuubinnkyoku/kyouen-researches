---
id: K8082
title: 高階禁止辺支持の例外核と半順序鎖区間の厳密Grundy分解
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: extends
  target: K8064
  note: 二点のみから高階禁止辺付きへ拡張。
- type: depends_on
  target: K8081
  note: 実局面の半順序証明書ゲート。
artifacts:
- path: research/experiments/poset-exception-core-20261230/README.md
  role: proof
  note: 区間独立性と例外支持マスクの帰納証明。
- path: research/experiments/poset-exception-core-20261230/verify.js
  role: verifier
  note: 実残余の独立mex比較。
- path: research/experiments/poset-exception-core-20261230/synthetic.js
  role: verifier
  note: 乱数半順序三点例外。
- path: research/experiments/poset-exception-core-20261230/audit.json
  role: data
  note: 実185認定うち高階54。
- path: research/experiments/poset-exception-core-20261230/synthetic-audit.json
  role: data
  note: 乱数200局面。
- path: research/experiments/poset-exception-core-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 二点安全対に推移向き付け証明書が存在する有限通常プレイ禁止clutter。高階辺支持b点。一般FPT・全11×11の解決ではない。
evidence: 区間分離と活性gap状態の全称mex帰納。実185認定局面（うち高階54）、乱数200件独立SG一致。
---

高階辺支持Bの点を含まない鎖gapは独立な純二点ゲームとして取り除き、そのSGをxorする。未選Bをもつ高々b個の活性gap端点と既選Bマスクだけで状態を記録し、着手ごとにgap分裂と剥離を繰り返す。状態上界2^b Σ_{j=0}^b(n+2)^{2j}、各状態多項式処理（XP）。実27凍結盤の350根/一手後で認定185件、うち高階54件、最大b=12、すべてraw SGと一致。一般時間速度改善は未実証。

[証明・監査](../../experiments/poset-exception-core-20261230/README.md)
