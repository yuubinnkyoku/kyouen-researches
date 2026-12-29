---
id: K8095
title: 残余辺による動的活性gap成分分解と実終盤のメモ削減
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: extends
  target: K8082
  note: 活性gapを一括状態にせず残余高階辺の連結成分ごとにmexする。
- type: related
  target: K8046
  note: primalの成分分解とは異なるgapベースの集約表現。
artifacts:
- path: research/experiments/dynamic-gap-components-20261230/README.md
  role: proof
  note: 不可到達残余辺除去とgap成分xorの帰納証明。
- path: research/experiments/dynamic-gap-components-20261230/verify.js
  role: verifier
  note: 同一半順序ゲートとraw SG、旧活性表との独立比較。
- path: research/experiments/dynamic-gap-components-20261230/audit.json
  role: data
  note: 実認定185件のmemo count。
- path: research/experiments/dynamic-gap-components-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: K8082の半順序認定可能な通常プレイ残余。動的活性gap分解。全盤速度や一般FPTを主張しない。
evidence: 区間間比較の自動成立と残余高階辺成分の独立性による全称mex帰納、実185認定SG・663子照合。
---

着手後の高階残余辺から既選点を除き、不可到達頂点を含む辺や非極小辺を捨てる。残存辺が触るgapを結んだ成分は互いに独立なので各成分のSGをxorする。実185認定件すべて厳密解一致。K8082の非空活性gap memo 2014→1196（40.62%減、空gapも含む旧表2322）。純区間表・正規化など費用は別であり、時間改善は未計測。

[証明・監査](../../experiments/dynamic-gap-components-20261230/README.md)
