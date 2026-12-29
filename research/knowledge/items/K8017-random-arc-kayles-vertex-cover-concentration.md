---
id: K8017
title: 任意グラフ共円Arc Kayles乱貪欲の頂点除去単調性と最小頂点被覆型指数集中
kind: proposition
status: proved
topics: [statistics, variants, strategy-length, verification, geometry]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: "任意グラフArc Kaylesを初期占有付き整数共円部分盤で実現する。"
- type: extends
  target: K8011
  note: "パス固有の集中則とは異なる任意グラフでの非漸近集中上界。"
- type: related
  target: K8014
  note: "木の厳密母関数とは別に、閉路を含む一般グラフにも有効な分散・尾部上界を与える。"
artifacts:
- path: research/experiments/random-arc-kayles-vertex-cover-concentration-20261229/README.md
  role: proof
  note: "対称差の因果交互パス、独立所有者ブロック、有界差分マルチンゲールの全称証明。"
- path: research/experiments/random-arc-kayles-vertex-cover-concentration-20261229/scripts/verify.py
  role: verifier
  note: "辺順序、頂点削除、所有者ブロック、直接有理数DPの比較。"
- path: research/experiments/random-arc-kayles-vertex-cover-concentration-20261229/output/audit.json
  role: data
  note: "全1099グラフ、69321削除と33040ブロック比較。"
scope: "任意有限単純グラフ、優先度昇順貪欲マッチング。確率評価は独立一様優先度。K3681型整数共円部分盤。"
evidence: "対称差交互パス、有界差分の条件付き分散・指数傾斜、独立有限監査。"
---

# 頂点被覆数で制御される乱貪欲集中

固定の厳密辺優先度下で乱貪欲マッチングサイズを X(G) とする。任意頂点 v について同じ優先度を制限すると

$$0\le X(G)-X(G-v)\le1.$$

独立一様優先度下で、非空辺集合を持つグラフ G の最小頂点被覆数を τ とすれば

$$\operatorname{Var} X(G)\le\tau/4,\qquad
\Pr(|X(G)-E X(G)|\ge t)\le 2e^{-2t^2/\tau}\quad(t>0).$$

頂点除去時の対称差は、もし非空なら除去頂点から始まる一本の交互パスに限られる。このため一頂点の所有する辺優先度をまとめて変更しても終局手数は高々1しか変動しない。各辺を頂点被覆の一頂点に割り当て、独立な優先度ブロックに有界差分を適用する。辺無しの場合は X=0 確定。

[証明・独立再現監査](../../experiments/random-arc-kayles-vertex-cover-concentration-20261229/README.md)
