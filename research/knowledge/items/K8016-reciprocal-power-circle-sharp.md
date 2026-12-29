---
id: K8016
title: 任意正実指数の逆冪二枝グラフの円交点上限は異符号4・同符号6で鋭い
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K3664
  note: 通常双曲線の四点共円積則に対し任意実逆冪の最大交点数を分類。
artifacts:
- path: research/experiments/reciprocal-power-circle-sharp-20261229/README.md
  role: proof
  note: 任意実指数一般化Descartesの証明・正負枝の上界・一様等号円。
- path: research/experiments/reciprocal-power-circle-sharp-20261229/scripts/verify.py
  role: verifier
  note: 抽象符号列全数と有理指数多項式化による厳密Sturm正根計数。
- path: research/experiments/reciprocal-power-circle-sharp-20261229/output/audit.json
  role: data
  note: 有限監査と鋭い円の枝別実根数。
scope: "a∈R, a≠0, r>0任意実数、x>0でy=a x^(−r)、x<0でy=ε a |x|^(−r)、ε=±1。実円・実直線。"
evidence: "Rolle帰納による実指数符号変化則、正負枝合算、一様固定円の中間値証人。Sturm有理算術による有限監査。"
---

任意実指数r>0の逆冪二枝グラフでは、実円との相異なる交点数は枝の符号が反対なら高々4、同じなら高々6であり、すべての非零係数aと指数rで鋭い。指数が整数である必要も円多項式が通常多項式になる必要もない。各直線は各枝高々2点で、全枝高々4点。

従って任意有限部分盤はそれぞれ5点以上・7点以上禁止版で全点安全。整数座標で同じ上限に達するとの主張はしない。

[証明・監査](../../experiments/reciprocal-power-circle-sharp-20261229/README.md)
