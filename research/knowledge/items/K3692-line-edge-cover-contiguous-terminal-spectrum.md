---
id: K3692
title: 直線交点共円盤の極小辺被覆終局スペクトルは支配数とマッチング数間で連続
kind: proposition
status: proved
topics: [geometry, variants, maximal-safe, strategy-length, verification]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: "任意グラフの直線交点容量ゲーム実現を利用。"
- type: related
  target: K0647
  note: "別のグラフ星型円構成では欠番が生じる一方、本容量構成では常に区間となる。"
artifacts:
- path: research/experiments/line-edge-cover-spectrum-20261229/README.md
  role: proof
  note: "極小辺被覆と全域星森、支配集合からのHall割当、最短増大道による一星増加の全称証明。"
- path: research/experiments/line-edge-cover-spectrum-20261229/scripts/verify.py
  role: verifier
  note: "全小グラフの辺被覆・支配数・マッチング数、整数点行列式と終局長監査。"
- path: research/experiments/line-edge-cover-spectrum-20261229/output/audit.json
  role: data
  note: "n=2..6の無孤立28263グラフと2幾何盤。"
scope: "無孤立有限単純グラフ一般の極小辺被覆定理。共円ゲームへの実現は最大次数4以下のグラフに限り、既占有固有点を指定した有限格子部分盤。"
evidence: "最短増大道に基づく全称証明、全小グラフ監査と整数配置925行列式検証。"
---

# 極小辺被覆の連続終局長

任意無孤立有限単純グラフの極小辺被覆は全域星森であり、その星数は最小支配数 $\gamma$ から最大マッチング数 $\nu$ までの全整数を実現する。最小支配集合から Hall の割当で $\gamma$ 星を作り、最短増大道によるマッチング反転で残る葉を再接続すると一星増加できる。

K3681 の直線交点盤で $\Delta\le4$、各直線に $4-\deg(v)$ 固有点を初期占有させると、残余の安全局面の補集合は辺被覆である。極大局面の追加石数集合は、辺数 $m$、頂点数 $n$ を用いて $[m-n+\gamma,m-n+\nu]\cap\mathbb Z$。4正則の場合は空盤からの式となる。全部標準格子盤ではなく有限部分盤である。

[証明・再現監査](../../experiments/line-edge-cover-spectrum-20261229/README.md)
