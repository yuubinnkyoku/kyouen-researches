---
id: K3711
title: 任意グラフ頂点容量型共円ゲームのマトロイド完全分類と残余Grundy公式
kind: proposition
status: proved
topics: [geometry, variants, grundy, residual-games, verification]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: "任意単純グラフの容量0〜3の直線交点による共円実現。"
- type: extends
  target: K3708
  note: "辺被覆型のマトロイド分類を任意非負整数容量へ拡張する。"
- type: related
  target: K3692
  note: "辺被覆型の終局長スペクトル。"
artifacts:
- path: research/experiments/vertex-capacity-matroid-20261229/README.md
  role: proof
  note: "回路消去による必要条件、直和分解・rank・全残余Grundy値の証明。"
- path: research/experiments/vertex-capacity-matroid-20261229/scripts/verify.py
  role: verifier
  note: "全n<=4の容量プロファイルとn=5固定seed標本を交換公理とmexで監査。"
- path: research/experiments/vertex-capacity-matroid-20261229/output/audit.json
  role: data
  note: "有限監査結果。"
scope: "任意有限単純グラフ・任意非負整数容量。共円実現は容量0〜3・固有点の初期占有を許す有限格子部分盤。"
evidence: "回路消去公理および一様マトロイド直和による全称証明、独立交換公理・rank・全安全面mex検査。"
---

# 全頂点容量のマトロイド分類

$G=(V,E)$ の頂点容量を非負整数 $c_v$ とし、安全集合を $S\subseteq E$ で $\deg_S(v)\le c_v$ が全頂点で成り立つものとする。
容量0の端点を持つ辺集合 $L$ を除去したグラフ $H$ の次数を $d_v$、真に制約を持つ頂点を $A=\{v:0<c_v<d_v\}$ とする。

安全集合族がマトロイドである必要十分条件は、$H[A]$ の全ての辺が、$H$ の容量1の三頂点からなる三角形連結成分に属することである。
このときループ $L$、各該当三角形の $U_{1,3}$、その外の活性頂点の星の $U_{c_v,d_v}$、残るコループの直和となる。
該当三角形成分数 $t$ に対して
$$r=|E|-|L|-\sum_{v\in A}(d_v-c_v)+t,$$
安全面 $S$ の追加ゲームのGrundy値は $(r-|S|)\bmod 2$。

[証明・監査](../../experiments/vertex-capacity-matroid-20261229/README.md)
