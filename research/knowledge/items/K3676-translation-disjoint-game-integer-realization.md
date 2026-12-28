---
id: K3676
title: 任意有限整数点盤の共円ゲーム直和はO(N^4)幅の整数平行移動のみで実現可能
kind: proposition
status: proved
topics: [geometry, variants, grundy, verification]
aliases: []
relations:
- type: depends_on
  target: K0002
  note: "直和のGrundy値は成分xorとなる。"
- type: related
  target: K0322
  note: "幾何的な占有追加がGrundy直和でないという注意に対し、混合禁止辺を回避して直和を実現する明示的構成。"
artifacts:
- path: research/experiments/translation-disjoint-game-20261229/README.md
  role: proof
  note: "混合判定の二次以下非零多項式、有限格子の零点計数、逐次整数平行移動構成とゲーム同型。"
- path: research/experiments/translation-disjoint-game-20261229/scripts/verify.py
  role: verifier
  note: "決定的構成・整数行列式・二次補間監査・全安全局面mex。"
- path: research/experiments/translation-disjoint-game-20261229/output/audit.json
  role: data
  note: "21構成例、13974安全局面、7350補間照合。"
scope: "複数の任意有限整数点盤、各盤の内部に相異なる点。総点数N。共円・共線四点を禁止する格子部分盤の通常プレイ。"
evidence: "非零二変数多項式の次数評価と有限格子上の零点個数による全称証明。小規模直接行列式とmexの監査。"
---

# 整数平行移動で共円ゲームの直和を作れる

任意の有限整数点盤をそれぞれ平行移動し、混合禁止四点を完全に避けて、成分内部の禁止四点だけを残すことができる。移動の各座標は $0$ 以上 $2(\binom N4+\binom N2)$ 以下で十分である（$N$ は全成分の点数総計）。平行移動する成分に混合禁止判定が生じない条件は総次数高々2の非零多項式を避ける形で書けるため、有限格子上の零点数を数えて整数移動を選ぶ。

全合法局面に対してGrundy値のxorと合法手の成分直和が成立し、安全・極大安全母関数も積となる。整数格子の部分点盤による幾何的な直和の構成であって、全格子点を含む標準盤での直和ではない。

[証明・再現法](../../experiments/translation-disjoint-game-20261229/README.md)
