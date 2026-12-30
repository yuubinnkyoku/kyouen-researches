---
id: K8257
title: 惰性素数の全アフィン二次曲線における四点合同非零認証の最大は(p+1)/2
kind: proposition
status: proved
topics: [geometry, maximum-safe, verification]
aliases: []
relations:
- type: extends
  target: K0096
  note: 多項式二次パラメータから全アフィン二次曲線への認証方式の拡張。
- type: related
  target: K3651
  note: 楕円の位相付き四点則を有限体へ拡張し偶数位数の奇位相を分類。
artifacts:
- path: research/experiments/inert-prime-conic-modular-capacity-20261231/README.md
  role: proof
  note: 全二次曲線の分類、制限和定理と奇位相等号集合。
- path: research/experiments/inert-prime-conic-modular-capacity-20261231/scripts/verify.py
  role: verifier
  note: 合同行列式・積則、全小位相と代表幾何の有限監査。
- path: research/experiments/inert-prime-conic-modular-capacity-20261231/output/audit.json
  role: data
  note: 805536四点、他二次曲線224563四点、132位相。
scope: p≡3 mod4の素数p≥19、一つの非零次数2以下のアフィン方程式、任意相異なる四点det[1,x,y,x²+y²]≠0 mod pのみ。全整数格子の上界ではない。
evidence: 有限体の二次形式、巡回群制限和の既知定理、p=19の小有限群完全検査、独立行列式。
---

p≡3 mod4, p≥19 の素数に対し、同じアフィン二次曲線（退化・直線を含む）の上で任意四点が合同非零となる最大点数は正確に(p+1)/2。非分裂のノルム1トーラスを F_{p²} で z=t+b/t に変形し、N(b)非平方としたとき、その平方元または非平方剰余類を選ぶ二通りが達成集合。四点合同零はパラメータ積 t_1t_2t_3t_4=b/bar(b) と同値。全アフィン二次曲線を非分裂/分裂/放物線/退化に分け、偶数位数巡回群の奇位相を避ける制限四和の等号分類（Girard–Griffiths–Hamidouneの既知定理を利用）と偶位相の排除で証明、p=19は小群有限監査で補完。

整数最小非負代表に持ち上げても合同非零は整数非零を保証するが、合同零でも整数非零のことがある。K8258はこの厳密な差の有限例。全格子の最適値、ゲーム速度、学術的初出ではない。

[証明と再現](../../experiments/inert-prime-conic-modular-capacity-20261231/README.md)
