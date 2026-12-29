---
id: K3747
title: 実単項式グラフの円交点数は奇次数4・偶数次数6で鋭く次数に依存しない
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K3710
  note: 曲率単調枝の四点排除とは別に原点を跨ぐ全実グラフの鋭い交点上限を導く。
artifacts:
- path: research/experiments/monomial-circle-intersection-sharp-20261229/README.md
  role: proof
  note: 正負両枝のDescartes符号変化を合算する全称証明・鋭い円。
- path: research/experiments/monomial-circle-intersection-sharp-20261229/scripts/verify.py
  role: verifier
  note: 符号全列挙と有理Sturm連鎖による直接根数監査。
- path: research/experiments/monomial-circle-intersection-sharp-20261229/output/audit.json
  role: data
  note: 54符号パターンと924円多項式の正確な監査。
scope: "全実数xのグラフ y=a x^d (実a≠0, 整数d≥2)。実円、実直線。"
evidence: "Descartes符号則の同時適用、明示交点存在証明、Sturm有理演算監査。"
---

実単項式グラフ $y=ax^d$ の任意の円上の相異なる点数は、$d=2$ または奇数 $d\ge3$ なら高々4、偶数 $d\ge4$ なら高々6であり、どの非零実係数 $a$ についても鋭い。直線上の点数は奇数次数で高々3、偶数次数で高々2。したがって任意有限部分盤は前者の次数で5点禁止版、後者で7点禁止版が全点安全、通常プレイの全局面Grundyは残点数の奇偶。

原点を跨ぐ全実域の主張である。一般多項式、固定の整数全盤、実数での等号が整数点でも成立することは主張しない。

[証明・再現監査](../../experiments/monomial-circle-intersection-sharp-20261229/README.md)
