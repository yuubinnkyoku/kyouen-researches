---
id: K8034
title: 共円残余超グラフのモジュール閉包・重み付き商mexによる階層型厳密勝敗判定と11×11適用限界
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification, geometry]
aliases: []
relations:
- type: depends_on
  target: K0002
  note: 通常プレイGrundy規約。
- type: depends_on
  target: K0108
  note: 正確な残余禁止超グラフ。
- type: related
  target: K0632
  note: 終端多項式のモジュール置換と区別。
- type: related
  target: K0336
  note: 双子圧縮から任意内部構造へ。
- type: related
  target: K0344
  note: 双子圧縮との関係。
- type: related
  target: K0496
  note: 既存残余探索との比較。
artifacts:
- path: research/experiments/hypergraph-module-weighted-grundy-20261229/README.md
  role: proof
  note: 全称証明と適用範囲。
- path: research/experiments/hypergraph-module-weighted-grundy-20261229/scripts/verify.py
  role: verifier
  note: 独立厳密照合。
- path: research/experiments/hypergraph-module-weighted-grundy-20261229/output/audit.json
  role: data
  note: 実測状態数、時間は参考値。
- path: research/experiments/hypergraph-module-weighted-grundy-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "有限通常プレイ禁止clutterの横断辺置換モジュール分割。"
evidence: "商重みmexと最小モジュール閉包の全称証明、1680閉包、180置換ゲーム、7実11×11局面の厳密監査。"
---

各横断辺がモジュールと一点だけで交差し任意の内部点に置換可能なら、内部初手子SG集合を重みとする商活性集合mexに厳密分解できる。階層最大商アリティwに対しO(2^w poly(input))。種二点から強制閉包を施して真部分モジュール不存在も証明できる。180乱数置換ゲームで直接7579状態から商1257＋内部2159＝3416状態。実11×11の深さ5–8の7局面では全15708二点種が二辺splitterだけで全体へ閉包され真部分非自明モジュールが存在せず、早期適用の限界を確認した。

[証明・再現監査](../../experiments/hypergraph-module-weighted-grundy-20261229/README.md)
