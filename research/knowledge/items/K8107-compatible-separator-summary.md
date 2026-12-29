---
id: K8107
title: 安全対グラフ任意分離集合の境界出口nimber集合による厳密合成
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: extends
  target: K8096
  note: 二手後の辺ブロック局所化を任意幅の分離境界へ。
- type: related
  target: K8105
  note: 別の表容量削減パラメータとの比較。
artifacts:
- path: research/experiments/compatible-separator-summary-20261230/README.md
  role: proof
  note: 境界出口集合の完全合成、置換、streaming空間上界。
- path: research/experiments/compatible-separator-summary-20261230/verify.py
  role: verifier
  note: 凍結実盤の独立全状態SG照合。
- path: research/experiments/compatible-separator-summary-20261230/audit.json
  role: data
  note: 27盤のseparator、局所幅、SG。
- path: research/experiments/compatible-separator-summary-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 単点禁手除去済み有限通常プレイ、任意分離集合Kとその外成分。高階辺も保持。
evidence: 安全集合cliqueによる片側永久局所化、境界option-set和集合mex、全6367合法状態の独立照合。
---

安全対グラフから分離集合Kを除いた各成分C_iへの着手は、以後K∪C_iに局所化する。境界安全集合S⊆Kに対し各成分の外点初手の子nimber集合をexportし、その和集合と境界内初手の全体nimberから逆順mexする。同一exportは置換・重複消去可能で、xorや単一mexの合成ではない。b=max_i|K∪C_i|、時間poly(n,m)Σ_i2^|K∪C_i|、streaming作業空間O((n+1)2^|K|+log(n+2)2^b)bit。実27終盤の近傍separator heuristicでは局所幅nより1～4減、全6367SG一致。時間・全盤改善未実証。

[証明・監査](../../experiments/compatible-separator-summary-20261230/README.md)
