---
id: K8022
title: 曲率の臨界点数による円交点上限k+3と任意kの整数等号多項式グラフ
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations:
- type: extends
  target: K3710
  note: 曲率微分の相異零点数kによる上限と任意kの等号構成。
artifacts:
- path: research/experiments/curvature-critical-circle-sharp-20261229/README.md
  role: proof
  note: Rolle上界と有理係数多項式近似の構成。
- path: research/experiments/curvature-critical-circle-sharp-20261229/scripts/verify.js
  role: verifier
  note: BigInt有理Sturm厳密監査。
- path: research/experiments/curvature-critical-circle-sharp-20261229/output/audit.json
  role: data
  note: 六つの等号例。
- path: research/experiments/curvature-critical-circle-sharp-20261229/MANIFEST.sha256
  role: manifest
  note: SHA256。
scope: "C³区間グラフ、f''≠0、符号付き曲率微分の相異零点数高々k。"
evidence: "Rolleと一様C¹収束の全称証明、整数円座標化、Sturm有限検査。"
---

曲率の臨界点がk個以下の厳密凸・凹グラフは任意の実円と高々k+3点で交わる。任意の非負整数kで有理係数多項式グラフの等号例を構成し、共円点を整数化できる。固定全格子盤での等号は主張しない。

[証明・監査](../../experiments/curvature-critical-circle-sharp-20261229/README.md)
