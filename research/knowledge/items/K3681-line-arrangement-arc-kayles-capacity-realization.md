---
id: K3681
title: 一般位置直線の交点を用いて任意グラフ頂点容量ゲームとArc Kaylesを整数共円実現できる
kind: proposition
status: proved
topics: [geometry, variants, grundy, residual-games, verification]
aliases: []
relations:
- type: related
  target: K0438
  note: "既存のNode Kaylesの円符号化とは異なり、グラフ頂点を直線担い手・辺を共有点として容量ゲームを直接実現する。"
- type: related
  target: K3675
  note: "二担い手共有点の縮約に対し、一般位置を選べば任意グラフの共有パターンで余剰禁止を排除できる。"
artifacts:
- path: research/experiments/line-arrangement-arc-kayles-20261229/README.md
  role: proof
  note: "交点四点の非恒等零証明、有限整数傾き切片範囲、固有点追加、容量・Arc Kayles同型。"
- path: research/experiments/line-arrangement-arc-kayles-20261229/scripts/verify.py
  role: verifier
  note: "固定seed有理構成、整数行列式、マッチング安全性、独立Arc Kayles mex。"
- path: research/experiments/line-arrangement-arc-kayles-20261229/output/audit.json
  role: data
  note: "5全交点盤と1122グラフの状態別監査。"
scope: "任意有限単純グラフ、各頂点を一つの直線、辺を二直線の交点とする格子部分盤。共円・共線4点禁止。標準全格子盤は対象外。"
evidence: "4辺添字グラフの葉・4cycle分類による代数的一般位置の全称証明、有限格子多項式回避と固有点追加。小規模整数盤の全四点・全安全残余局面監査。"
---

# 任意グラフの直線配置ゲーム

$k$ 本の直線を、全相異なる交点に対して共円・共線四点が共通の担い手直線に属する場合だけ生じるように選べる。星型以外の各四交点の行列式は非零多項式となる：添字四辺グラフが葉を持つならその交点を動かし、葉なしなら4-cycleゆえ任意四角形を実現する。整数傾き切片の有界格子で全条件を同時に満たせる。指定辺の交点だけ残し各担い手の固有点を任意個追加して、整数座標へ拡大してよい。

従って任意単純グラフの各頂点に容量3（初期占有により0〜3に変更可）を課し、辺の選択が両端頂点の容量を減らすゲームを実現できる。特に各直線に2固有点を占有させると、未占有の辺交点を選ぶ残余ゲームはArc Kayles（マッチングゲーム）と全合法遷移・全Grundy値が一致する。点数は $|E|+2|V|$。

[証明・再現監査](../../experiments/line-arrangement-arc-kayles-20261229/README.md)
