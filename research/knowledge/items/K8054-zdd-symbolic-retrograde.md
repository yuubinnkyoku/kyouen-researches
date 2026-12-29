---
id: K8054
title: 安全集合のZDDと一削除影による勝敗層の記号的厳密計算
kind: proposition
status: proved
topics: [residual-games, search-methods, verification, statistics]
aliases: []
relations:
- type: depends_on
  target: K0108
  note: 残余禁止集合表現。
- type: related
  target: K8042
  note: 全subset bit並列との比較。
- type: related
  target: K8046
  note: 成分型圧縮とは別の記号表現。
artifacts:
- path: research/experiments/zdd-retrograde-20261230/README.md
  role: proof
  note: 対象の証明と有限検証の限界。
- path: research/experiments/zdd-retrograde-20261230/scripts/verify.js
  role: verifier
  note: 独立検証。
- path: research/experiments/zdd-retrograde-20261230/output/audit.json
  role: data
  note: 有限監査結果。
- path: research/experiments/zdd-retrograde-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 有限禁止集合の一点追加通常プレイ。
evidence: 一削除影と層ごとの後退帰納。独立SG全安全状態監査。
---

安全集合族をZDDに表し、一削除影Dとサイズ層S_kから P_k=S_k−D(P_{k+1}) を後退計算する。safe ZDDの境界fに対する節数O(n2^f)と、勝敗層・中間節の増大を区別する。200乱数、80実5×5終盤、9実11×11終盤で独立SGと一致。65点の構成族で1.84×10^19安全状態を128節のsafe DAGで表現し記号P層計算に成功したが、別のパスn60では割当節上限に達した。小実終盤の一般的高速性は未主張。

[証明・監査](../../experiments/zdd-retrograde-20261230/README.md)
