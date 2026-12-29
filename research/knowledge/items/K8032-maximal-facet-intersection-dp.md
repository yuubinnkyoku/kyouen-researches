---
id: K8032
title: 極大安全集合の双対交叉DPによる厳密共円勝敗判定と連鎖グラフ族の指数的状態削減
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification, geometry]
aliases: []
relations:
- type: depends_on
  target: K0108
  note: 正確な残余禁止超グラフ。
- type: depends_on
  target: K0002
  note: 通常プレイSG。
- type: depends_on
  target: K0438
  note: 任意グラフの整数部分盤残余実現。
- type: related
  target: K0493
  note: 既存閉形式縮約との比較。
- type: related
  target: K0496
  note: 既存閾値残余探索との比較。
- type: related
  target: K1899
  note: 最大capのnerveとは異なる全極大安全集合の交叉。
artifacts:
- path: research/experiments/maximal-facet-intersection-dp-20261229/README.md
  role: proof
  note: 全称証明と適用範囲。
- path: research/experiments/maximal-facet-intersection-dp-20261229/scripts/verify.py
  role: verifier
  note: 直接探索との独立照合。
- path: research/experiments/maximal-facet-intersection-dp-20261229/output/audit.json
  role: data
  note: 実測状態数、時間は参考値。
- path: research/experiments/maximal-facet-intersection-dp-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "完全facet一覧またはSAT完全性証明付き、有限安全downsetの通常プレイ。"
evidence: "共通自由点の分離と交叉降下mex、三値判定、全抗鎖・乱数・整数格子監査。"
---

全極大安全集合を入力としてlive facet index交叉だけを戦略状態とし、共通部分の自由手偶奇を分離する。点の最大facet所属数dなら≤1+n2^d状態。連鎖グラフ族では直接全SG(t+2)2^(t−1)状態を(t+1)(t+2)/2まで削減。t=12で28672→91。小格子では通常短絡探索より不利な例もあり、facet列挙費用は別途必要。

[証明・再現監査](../../experiments/maximal-facet-intersection-dp-20261229/README.md)
