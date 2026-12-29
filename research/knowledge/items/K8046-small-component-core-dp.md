---
id: K8046
title: 小成分削除核の型多重度Grundy動的計画と11×11頂点完全性障害
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: depends_on
  target: K0108
  note: 残余最小禁止辺の表現。
- type: related
  target: K8030
  note: 核外単点型の圧縮を有界サイズ成分との比較へ。
- type: related
  target: K8034
  note: モジュールによる圧縮と小成分削除核を区別する。
artifacts:
- path: research/experiments/small-component-core-dp-20261230/README.md
  role: proof
  note: 型多重度の厳密性・XP上界・FPT核認識・構造障害。
- path: research/experiments/small-component-core-dp-20261230/scripts/verify.py
  role: verifier
  note: 独立SG比較・実幾何抽出・反例検査。
- path: research/experiments/small-component-core-dp-20261230/output/audit.json
  role: data
  note: 180乱数、26実終盤、構造障害3件と指数圧縮族。
- path: research/experiments/small-component-core-dp-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 有限禁止集合による通常プレイ。小削除核とサイズ有界連結成分の仮定。全盤勝敗・一般FPT解法ではない。
evidence: 商子集合完全一致とmex帰納。連結BFS分枝。最小次数下界。乱数・実終盤独立監査。
---

primal graphからk点を除いて各成分サイズ≤sとなる場合、核への接続を保った成分型と局所既選点集合の多重度でSG評価を正確に圧縮できる。状態上界2^k∏_t binom(m_t+2^{s_t}−1,2^{s_t}−1)、固定k+sでXP、核認識のみO((s+1)^k poly(input))のFPT。特定同型枝族で指数的圧縮、反面実5×5終盤の利得は小さい。実11×11三早期局面ではvertex integrity下界119,96,85のため小核小成分方式が不適合。核を使わない／使用後の二nimberだけでは全体の勝敗を決められない三頂点反例も示す。

[証明・監査](../../experiments/small-component-core-dp-20261230/README.md)
