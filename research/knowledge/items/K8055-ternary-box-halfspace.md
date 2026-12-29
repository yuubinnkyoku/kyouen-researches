---
id: K8055
title: 3値整数箱における5次元までの最大安全集合の半空間分類
kind: proposition
status: computed
topics: [geometry, variants, maximum-safe, statistics, verification]
aliases: []
relations:
- type: extends
  target: K8047
  note: 中心対称零和箱の最大安全容量と2D方向分類の有限高次元拡張。
- type: related
  target: K8015
  note: 有限ランク圧縮による円形三次実現。
artifacts:
- path: research/experiments/ternary-box-halfspace-20261230/README.md
  role: proof
  note: 対象の証明と有限検証の限界。
- path: research/experiments/ternary-box-halfspace-20261230/scripts/verify.js
  role: verifier
  note: 独立検証。
- path: research/experiments/ternary-box-halfspace-20261230/output/audit.json
  role: data
  note: 有限監査結果。
- path: research/experiments/ternary-box-halfspace-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 3値整数箱D={−1,0,1}^d、1≤d≤5、二重2捩れを伴う有限四点零和禁止盤。
evidence: 符号付き順列正規化、完全DPLL列挙、独立ペア和検査と整数分離証人。
---

d=1..5の全最大安全配置は非零純捩れ3点と、原点通過一般位置超平面の片側を選んだ4点ファイバー全部である。最大サイズ2·3^d+1、個数2,8,96,5376,1981440。正規化解534個すべてを厳密整数内積で照合した有限完全分類でありd≥6の全称定理ではない。4項零和を保つ有限9進圧縮から既存円形三次実現へ移せる。

[証明・監査](../../experiments/ternary-box-halfspace-20261230/README.md)
