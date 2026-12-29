---
id: K8007
title: 二共有頂点以下の有理共円盤をMöbius変換で自由接合できる
kind: proposition
status: proved
topics: [geometry, variants, verification]
aliases: []
relations:
- type: extends
  target: K3676
  note: 素な盤の実現を共有頂点高々2の自由接合へ拡張（座標幅評価は別）。
- type: related
  target: K3680
  note: 円ブロック単位でなく任意内部禁止族を持つ既存有理盤の接合。
artifacts:
- path: research/experiments/mobius-two-anchor-amalgamation-20261229/README.md
  role: proof
  note: 固定二錨点、非定数交比、有限多項式除外、真円への整数化。
- path: research/experiments/mobius-two-anchor-amalgamation-20261229/scripts/verify.py
  role: verifier
  note: 75接合例の射影判定・整数行列式・共線三点排除。
- path: research/experiments/mobius-two-anchor-amalgamation-20261229/output/audit.json
  role: data
  note: 有限監査結果。
scope: "有限有理平面点盤2個、指定の共有頂点が高々2。標準一般化円四点禁止および全q≥4。"
evidence: "複素交比の非定数性、有限次数多項式の格子回避、有理Möbius変換。整数直接監査。"
---

任意の有限有理共円盤2個を指定された共有頂点高々2で自由接合し、成分内部の全一般化円禁止組だけを保持した整数部分盤を構成できる。混合禁止四点組を全て排除できるため全q≥4の禁止族にも同時適用できる。終端変換によって共線三点すら存在しなくでき、禁止はすべて真円で実現される。

逐次的に既存の合併と高々2点を共有する成分を接合できる。3共有点以上では同一一般化円の強制により一般には不成立。固定正方形全盤や座標幅の多項式保証は主張しない。

[証明・監査](../../experiments/mobius-two-anchor-amalgamation-20261229/README.md)
