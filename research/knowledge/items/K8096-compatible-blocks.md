---
id: K8096
title: 安全対グラフの辺ブロック幅による高階禁止残余の二手後局所mex
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K8082
  note: 半順序や高階辺数でなく安全対の辺ブロックで制限。
artifacts:
- path: research/experiments/compatible-blocks-20261230/README.md
  role: proof
  note: 二手後の一意なブロックと根の合成。
- path: research/experiments/compatible-blocks-20261230/verify.py
  role: verifier
  note: 全根・一手後の独立照合。
- path: research/experiments/compatible-blocks-20261230/audit.json
  role: data
  note: 凍結27実残余。
- path: research/experiments/compatible-blocks-20261230/synthetic.py
  role: verifier
  note: 乱数200と鎖状ブロック正例。
- path: research/experiments/compatible-blocks-20261230/synthetic-audit.json
  role: data
  note: 49点までの幅3の例。
- path: research/experiments/compatible-blocks-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 単点禁手除去済み通常プレイ有限禁止集合。安全対グラフの橋を含む辺ブロック。
evidence: 安全集合のクリーク性による局所化とmex帰納、27実終盤、乱数200盤、鎖状4盤照合。
---

最大辺ブロック位数wなら二手後以降の全局面を単一ブロックに限定し、O(n+m2^w)個以下の表キーで正確SGを得る。初手では複数ブロックにまたがる選択肢の和集合のmexを取り、xorではない。実終盤で複数辺ブロックは3/27と限られる。
