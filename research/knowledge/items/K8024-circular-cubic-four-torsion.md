---
id: K8024
title: 位数4捩れ円形三次曲線の整数共円実現と9点による指数4強制
kind: proposition
status: proved
topics: [geometry, variants, formalization, verification]
aliases: []
relations:
- type: extends
  target: K8018
  note: 二次項付き円形三次の群和辞書で非基本2群の有理捩れを実現
- type: related
  target: K8015
  note: 2捩れ元の数でなく位数4そのものを強制し基本2群付き全モデルから分離
- type: related
  target: K8021
  note: 素数位数強制から二つの非辺を用いた素数冪位数強制へ拡張
artifacts:
- path: research/experiments/circular-cubic-four-torsion-20261229/README.md
  role: proof
  note: 4捩れ構成と二本の整数incidence恒等式による強制証明
- path: research/experiments/circular-cubic-four-torsion-20261229/scripts/verify.py
  role: verifier
  note: 有理群法、直接整数円行列式、強制恒等式検査
- path: research/experiments/circular-cubic-four-torsion-20261229/output/audit.json
  role: data
  note: 有限監査
- path: research/experiments/circular-cubic-four-torsion-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "相異なる有限非零Z×Z4ラベルの整数共円部分盤及び位数4元のないアーベル群の固定和モデルとの分離。"
evidence: "楕円曲線群法、Nagell-Lutz定理、K8018、整数行恒等式の全称証明と有限有理行列式監査。"
---

E:y²=x³−9x²+25x のP=(9,15) は無限位数、T=(5,5) は位数4。写像(110/(x+20),y/(x+20)) により任意有限相異非零Z×Z4ラベル盤を整数共円盤に実現する。9点盤には禁止辺の整数行結合から4r(Q)と2r(Q)−r(R)が生成される二つの非辺Q,Rが存在し、任意のアーベル群固定和モデルは位数4元を必要とする。位数2元を任意個持つ群でも位数4元がなければ実現不能。

[証明と監査](../../experiments/circular-cubic-four-torsion-20261229/README.md)
