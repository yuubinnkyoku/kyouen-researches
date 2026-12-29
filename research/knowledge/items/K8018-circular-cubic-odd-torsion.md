---
id: K8018
title: 平行移動Weierstrass円形三次曲線の奇捩れ実現と8点の3捩れ強制証明
kind: proposition
status: proved
topics: [geometry, variants, formalization, verification]
aliases: []
relations:
- type: extends
  target: K8012
  note: 二次項を持つWeierstrass形へ円形三次群和条件を一般化し位数3元を導入
- type: related
  target: K8015
  note: 奇捩れにより任意ランクの基本2群付き零和モデルから分離
artifacts:
- path: research/experiments/circular-cubic-odd-torsion-20261229/README.md
  role: proof
  note: 群和条件の移植、短Weierstrass障害、3捩れ構成とincidence証明
- path: research/experiments/circular-cubic-odd-torsion-20261229/scripts/verify.py
  role: verifier
  note: 独立有理群法・円行列式照合と強制係数の整数検査
- path: research/experiments/circular-cubic-odd-torsion-20261229/output/audit.json
  role: data
  note: 有限監査
- path: research/experiments/circular-cubic-odd-torsion-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "相異なる有限非零Z×Z3ラベル集合の整数共円部分盤。3捩れ無し群による零和モデルとの表現力分離。"
evidence: "弦群法と係数比較、3進付値障害、Nagell-Lutz定理、整数incidence恒等式、直接有理行列式監査。"
---

短Weierstrass形 y²=x³+Ax−b² (b≠0有理) は非零有理3捩れ点を持たない。一方、二次項を許すと円形三次曲線の群和共円辞書を保存しつつ奇捩れを実現できる。E:y²=x³+100、P=(5,15)（無限位数）、T=(0,10)（位数3）、写像(198/(x+34),y/(x+34)) により任意有限の相異なる非零Z×Z3ラベル盤が整数共円盤に実現できる。

8点の具体盤には、六つの禁止辺incidence行の整係数線形結合が非辺rowの3倍となる恒等式が存在する。そのため3捩れを持たない任意のアーベル群の四項零和モデルでは実現不能。特にZ×(Z2)^rの全rを分離する。

[証明・監査](../../experiments/circular-cubic-odd-torsion-20261229/README.md)
