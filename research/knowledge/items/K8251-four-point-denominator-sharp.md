---
id: K8251
title: 四格子点以上でも外心の既約分母の立方根指数は鋭い
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: related
  target: K8004
  note: 固定された中心の点数でなく、大分母を実現する固定点数以上の無限族。
artifacts:
- path: research/experiments/integer-radius-four-point-denominator-20261231/README.md
  role: proof
  note: 明示四点無限族、原始分母、固定B=29の有理半径への移送。
- path: research/experiments/integer-radius-four-point-denominator-20261231/check.py
  role: verifier
  note: 最終整数点から外心を復元する100例。
- path: research/experiments/integer-radius-four-point-denominator-20261231/result.json
  role: data
  note: 100例、先頭・末尾。
- path: research/experiments/integer-radius-four-point-denominator-20261231/four_crosscheck.py
  role: verifier
  note: 異なる二辺での外心と四点行列式の181例。
- path: research/experiments/integer-radius-four-point-denominator-20261231/four_crosscheck.json
  role: data
  note: 最大添字10^9までの独立標本。
- path: research/experiments/integer-radius-four-point-denominator-20261231/four_rational_check.py
  role: verifier
  note: 非整数半径二乗A/29への101例の持上げ。
- path: research/experiments/integer-radius-four-point-denominator-20261231/four_rational_check.json
  role: data
  note: 固定分母29の101例。
scope: 四つ以上の相異なる整数格子点を持つ真円。整数半径二乗 N、または既約有理半径二乗 A/29。
evidence: 明示無限族の内積・ノルム、最小分母の素因数条件および独立有理外心計算。
---

整数 j≥1, k=5j, m=k²+2, q=m²−m−1, w=(m,1), h=(m+2,2m−1) とする。0,w+h,w−h,6w は有理外心 G/q をもつ半径二乗 N/q² の円上にあり、η=(m−1)+ik (|η|²=q) により各点を η² 倍すると、整数格子四点・半径二乗 N・最小共通外心分母 q になる。N=|G|², gcd(N,q)=1, N/q³→10。したがって[整数半径の三点分母上界](../../experiments/integer-radius-shell-classes-20261231/README.md) の指数1/3は四点以上でも改善不能。

j≡3 mod29 の無限部分列では β=5+2i が η を割り、最終四点を β で割ると既約半径二乗 N/29 のまま分母 q を保つ。よって固定非整数分母29でも、[一般有理半径の分母上界](../../experiments/rational-radius-numerator-shell-20261231/README.md) の分子に対する指数1/3が四点以上で鋭い。最適定数、ちょうど四点、五点以上の指数は未決。

整数半径100+181例、非整数半径101例で最終座標の外心・距離を厳密復元。学術的初出やゲーム高速化は主張しない。

[証明と監査](../../experiments/integer-radius-four-point-denominator-20261231/README.md)
