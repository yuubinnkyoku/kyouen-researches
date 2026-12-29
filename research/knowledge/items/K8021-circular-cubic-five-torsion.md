---
id: K8021
title: 位数5捩れ円形三次曲線の整数共円実現と9点位数5強制証明
kind: proposition
status: proved
topics: [geometry, variants, formalization, verification]
aliases: []
relations:
- type: extends
  target: K8018
  note: "位数3から位数5への拡張"
- type: related
  target: K8015
  note: "基本2群付き零和モデルとの表現力分離"
artifacts:
- path: research/experiments/circular-cubic-five-torsion-20261229/README.md
  role: proof
  note: 全称証明
- path: research/experiments/circular-cubic-five-torsion-20261229/scripts/verify.js
  role: verifier
  note: BigInt有理算術による独立有限監査
- path: research/experiments/circular-cubic-five-torsion-20261229/output/audit.json
  role: data
  note: 有限監査結果
- path: research/experiments/circular-cubic-five-torsion-20261229/MANIFEST.sha256
  role: manifest
  note: SHA256
scope: "任意有限相異非零Z×Z5ラベルの整数共円部分盤。"
evidence: "楕円曲線群法・Nagell–Lutz定理・整数incidence恒等式。"
---

E:y²=x³−4x²+160x+400 上のP=(5,35) は無限位数、T=(0,−20) は位数5。写像(25/(x+5),y/(x+5)) で任意の有限相異非零Z×Z5盤を整数共円盤に実現する。9点の具体的禁止超グラフの七辺のincidence行から一非辺行の5倍を構成し、位数5元のない任意アーベル群の四項零和・固定和実現を排除する。

[証明・監査](../../experiments/circular-cubic-five-torsion-20261229/README.md)
