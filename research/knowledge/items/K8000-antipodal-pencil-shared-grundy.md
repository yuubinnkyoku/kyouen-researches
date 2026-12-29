---
id: K8000
title: "整数対蹠鉛筆q≥5の任意群数・全安全局面Grundy閉式"
kind: proposition
status: proved
topics: [geometry, variants, grundy, verification]
aliases: []
relations:
- type: related
  target: K0586
  note: "二担い手定数状態の別一般化として共通二点・任意群数を扱う。"
artifacts:
- path: research/experiments/antipodal-pencil-shared-grundy-20261229/README.md
  role: proof
  note: "全域mex帰納と全局面の明示閉式。"
- path: research/experiments/antipodal-pencil-shared-grundy-20261229/scripts/verify.py
  role: verifier
  note: "独立の個数状態mex計算。"
- path: research/experiments/antipodal-pencil-shared-grundy-20261229/output/audit.json
  role: data
  note: "q5..9の有限厳密照合。"
scope: "共通二点と任意数専用群のq≥5容量ゲーム。整数対蹠鉛筆の全安全局面・通常プレイ。q4とmisèreを除く。"
evidence: "残容量の閾値、偶奇と活性群数による全域mex帰納。有限の独立再帰。"
---

[整数対蹠鉛筆構成](K3746-rational-antipodal-pencil.md) においてq≥5の禁止族は各専用群と共通二点を合わせた容量q−1に一致する。共通占有t、専用群残容量の和と偶奇、二種の活性群の個数偶奇・最小残容量を用いて任意群数の全安全局面Grundyを閉式（0..3）で求められる。

空盤値はq奇なら0、q偶なら専用群点数≥q−2の群数の偶奇。全局面は O(群数) で評価可能。抽象の場合は専用群点数が偶数でなくても証明の閉式が成立する。

[全閉式・証明・独立監査](../../experiments/antipodal-pencil-shared-grundy-20261229/README.md)
