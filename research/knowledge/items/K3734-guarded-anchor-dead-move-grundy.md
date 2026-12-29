---
id: K3734
title: 自由アンカー付き禁止集合ゲームの死に手存在時のGrundy完全変換と三次零和共円盤への適用
kind: proposition
status: proved
topics: [geometry, variants, grundy, residual-games, verification]
aliases: []
relations: []
artifacts:
- path: research/experiments/guarded-anchor-dead-move-grundy-20261229/README.md
  role: proof
  note: "アンカー残数と死に手の持続性、mex帰納による全称証明。"
- path: research/experiments/guarded-anchor-dead-move-grundy-20261229/scripts/verify.py
  role: verifier
  note: "全小複体の禁止集合直接mex、整数反転盤の四点行列式監査。"
- path: research/experiments/guarded-anchor-dead-move-grundy-20261229/output/audit.json
  role: data
  note: "全n<=4複体、n=5標本及び5個の共円部分盤。"
scope: "任意有限下方閉集合族のアンカー付きゲーム。幾何適用は三次零和の単一自由アンカー盤で、条件を満たす残余局面。"
evidence: "死に手の単調性とmexの同時帰納による全称証明、禁止集合の直接探索および整数行列式検査。"
---

# 死に手を持つ自由アンカーゲーム

有限下方閉安全族 $K$ に対し、全アンカーが占有された場合に限り基底頂点の選択集合 $S$ を $K$ に制限する。アンカー残数を $k$、未選択基底頂点数を $n$、アンカー全占有版の $S\in K$ のGrundy値を $g$ とする。

$S\in K$ だが $S+v\notin K$ となる未選択頂点 $v$ が存在する場合（制約版の死に手）、$k=1$ の自由版のGrundy値 $F$ は次表で厳密に与えられる。

| n | g | F |
|---|---|---|
| 偶数 | 0 | 2 |
| 偶数 | >0 | 0 |
| 奇数 | 1 | 3 |
| 奇数 | 1以外 | 1 |

$k\ge2$ なら $F=(n+k-1)\bmod2$。$S\notin K,k\ge1$ の合法自由版局面でも同じ偶奇式。
[三次零和共円盤（単一自由アンカー）](K3695-anchored-cubic-zerosum.md)に直接適用可能。死に手のない安全局面や任意の複数アンカーの幾何実現を主張しない。

[証明・監査](../../experiments/guarded-anchor-dead-move-grundy-20261229/README.md)
