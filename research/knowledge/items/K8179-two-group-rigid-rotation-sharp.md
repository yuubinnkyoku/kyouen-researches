---
id: K8179
title: 剛体回転する二群の共円・共線変化の例外角数は混合四組数の2倍が鋭い
kind: proposition
status: proved
topics: [geometry, variants, verification]
aliases: []
relations:
- type: related
  target: K8173
  note: 一点多項式運動に対し、二つの点群の剛体相対回転を扱う。
- type: depends_on
  target: K0434
  note: 持ち上げ行列式による一般化円判定。
artifacts:
- path: research/experiments/two-group-rigid-rotation-20261231/README.md
  role: proof
  note: 一次調波と一般位置摂動による鋭い上界の証明。
- path: research/experiments/two-group-rigid-rotation-20261231/verify.py
  role: verifier
  note: 有理数4+4点の根の分離と独立円行列式照合。
- path: research/experiments/two-group-rigid-rotation-20261231/result.json
  role: data
  note: 68混合四組、136の相異なる例外角。
- path: research/experiments/two-group-rigid-rotation-20261231/parent_audit.py
  role: verifier
  note: 別有理座標・置換展開・Sturm実根数・gcdによる独立監査。
- path: research/experiments/two-group-rigid-rotation-20261231/MANIFEST.sha256
  role: manifest
  note: 再現資料hash。
scope: 固定m点と一体回転するn点。剛体回転一周期、四点は相異なり一般化円は真円または直線。恒等零と孤立零点は区別。
evidence: Laplace展開、ずれた円上の単純根、有限の閉疎集合の回避、2つの有理座標4+4例による独立検算。
---

固定群と一体回転群の混合四組の持ち上げ行列式は、共通の回転角θに対して c+u cosθ+v sinθ となる。座標2列に関するLaplace展開で、同じ群の行列式面積は不変、異なる群の面積は一次調波、半径二乗差は不変だからである。非恒等零の四組は一周に高々2根を持つ。M=binom(m+n,4)−binom(m,4)−binom(n,4) と置けば合併の例外角数は高々2M。

回転中心と異なる円の上に全点を置くとθ=0で全混合四組が根を持つ。各混合四組の角微分は円上のパラメータの非零有理関数であることを1+3、2+2、3+1それぞれ示し、有限零条件と半径一致を同時回避する。全混合四組の二単純根を維持する小近傍で、二つの異なる四組に共通する根は各組の専有点を動かして回避できる閉疎集合である。純粋四組も非零にできる。有限合併を避ける有理座標配置が存在するので上界は任意m,nで鋭い。

別々の4+4点の有理構成双方で68二次式、136相異なる角と2278対の根非共有を厳密検査。純粋四組に永久辺のない実現である。個別の真円のみの例外数、固定格子盤の高速化、学術的新規性は主張しない。
