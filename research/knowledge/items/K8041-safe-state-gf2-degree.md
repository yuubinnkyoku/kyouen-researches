---
id: K8041
title: 安全局面のGF(2)正規形と残余特殊化による実11×11難局面の次数下界
kind: proposition
status: proved
topics: [residual-games, verification, certificates, search-methods]
aliases: []
relations:
- type: depends_on
  target: K0023
  note: 11×11の禁止四点族。
- type: related
  target: K0414
  note: 難局面の構造検査。
- type: depends_on
  target: K0683
  note: rank2星の整数共円残余実現。
artifacts:
- path: research/experiments/safe-state-gf2-degree-20261230/README.md
  role: proof
  note: GF(2)正規形、特殊化、top係数矛盾、星族。
- path: research/experiments/safe-state-gf2-degree-20261230/scripts/verify.py
  role: verifier
  note: 低次残余の直接SGとMobius反転、星族検査。
- path: research/experiments/safe-state-gf2-degree-20261230/output/audit.json
  role: data
  note: 三難局面の各2残余証人と星14例。
- path: research/experiments/safe-state-gf2-degree-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "安全集合downset上の通常P/N関数の展開平方自由GF(2)正規形、残余特殊化。"
evidence: "Mobius反転、勝敗方程式、top係数特殊化の全称証明、3難局面の直接SG subface照合。"
---

安全局面のP関数は禁止単項式idealを法に一意のGF(2)正規形を持つ。残余特殊化は次数・展開項数を増加させず、次数d以下なら同じd点Wの残余係数は選択拡張Uに依存しない。実11×11の三難局面で異なる拡張から同じ6点Wの係数1と0を直接SGで証明し、元の正規形次数≥7を確定した。rank2星の偶数葉m族で次数m・2^m−m項を示し次数非有界。これは展開多項式の下界であり、一般のソルバー計算量や元難局面勝敗の下界・判定ではない。

[証明・再現](../../experiments/safe-state-gf2-degree-20261230/README.md)
