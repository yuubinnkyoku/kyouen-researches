---
id: K8445
title: 任意の有理弦配置は整数格子四角形のアフィン共円条件で実現でき同時共円化のHelly数は3
kind: proposition
status: proved
topics: [geometry, variants, verification]
aliases: []
relations:
- type: extends
  target: K3682
  note: 正定値計量に関する一次条件から、任意の有理な弦の逆実現へ。
- type: related
  target: K0518
  note: 二係数二次形式の直線配置という幾何学的接点。
artifacts:
- path: research/experiments/affine-cyclicity-rational-chords-20270101/proof.md
  role: proof
  note: 有理対角化と二つの逆構成、Helly数の証明。
- path: research/experiments/affine-cyclicity-rational-chords-20270101/check.py
  role: verifier
  note: 428本の弦の直接行列式の係数照合と鋭さの反例。
- path: research/experiments/affine-cyclicity-rational-chords-20270101/output.txt
  role: data
  note: 検算結果。
- path: research/experiments/affine-cyclicity-rational-chords-20270101/independent.py
  role: verifier
  note: 別の逆構成・Cramer法による直接円方程式検算。
- path: research/experiments/affine-cyclicity-rational-chords-20270101/independent-output.txt
  role: data
  note: 1688形式224504計量照合。
scope: 有限個の指定された厳密凸四角形の共通実アフィン共円化。各四角形は別々の円を許す。整数格子配置の存在、最終写像は任意の可逆実アフィン写像。
evidence: 有理対角化と交差弦定理・円方程式の別証明、2次元線形条件のHelly性、整数格子の鋭さの例と有限厳密照合。
---

実アフィン写像の計量を正倍率で規格化した G=[[1+x,y],[y,1−x]], x²+y²<1 の開円板で表す。有限個の有理直線 c+ax+by=0 がこの円板を横切るとする。各直線を正確に共円化条件とする、互いに素な狭義凸整数格子四角形族が存在する。

S=[[ (c+a)/2,b/2 ],[ b/2,(c−a)/2 ]] は不定符号の有理対称行列である。有理合同対角化で S=r uuᵀ−s vvᵀ (r,s>0) と書けば、四点 u,v,−ru,−sv の対角線の積がG計量で等しいことと tr(GS)=0 が同値。共通分母を払えば整数座標にでき、各四角形を平行移動すれば互いに素にできる。別構成として t=(1+r/s)/2、p=u+v,q=u−v と置くと 0,p,t(p+q),q の四点も同じ弦を実現する。

したがって任意有限族の指定四角形を一つの実アフィン写像で同時共円化できることと、任意の高々3個の部分族を同時共円化できることは同値。2本の異なる直線が開円板内で交われば、その交点は唯一なので全三組の整合性が十分。Helly数3は鋭い。対頂点 ±u,±v の (u,v) を ((1,0),(0,1)), ((1,1),(1,−1)), ((3,1),(1,−2)) と取ると、弦は x=0、y=0、5+11x+10y=0。各二組は開円板内に交点を持つが三組同時は不可能。

428本の有理弦の係数を直接4点行列式から復元、独立な逆構成で1688個の不定符号整数形式と各133個の正定値整数計量（224504照合）を円方程式で検算した。学術的初出、任意の非指定四点の挙動、固定有限盤への埋込み、有理数係数の最終写像、実行時間短縮は主張しない。

[証明・検算](../../experiments/affine-cyclicity-rational-chords-20270101/proof.md)
