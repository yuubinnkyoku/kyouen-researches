---
id: K8011
title: 共円Arc Kaylesパス盤の乱貪欲終局手数の全分布・厳密一次二次モーメント・集中則
kind: proposition
status: proved
topics: [statistics, variants, strategy-length, verification, geometry]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: "任意グラフのArc Kayles残余を整数共円部分盤として実現する。"
- type: related
  target: K8002
  note: "指定極大盤確率とは異なる、パス型の終局手数全分布を解析する。"
artifacts:
- path: research/experiments/random-arc-kayles-path-moments-20261229/README.md
  role: proof
  note: "分割再帰、生成関数と一次二次モーメント、漸近集中の全称導出。"
- path: research/experiments/random-arc-kayles-path-moments-20261229/scripts/verify.py
  role: verifier
  note: "パス・閉路の直接合法辺確率DP、分割再帰、整数共円盤の独立照合。"
- path: research/experiments/random-arc-kayles-path-moments-20261229/output/audit.json
  role: data
  note: "有限監査結果。"
scope: "有限パスまたは閉路グラフのArc Kayles、逐次合法辺一様。幾何はK3681型の初期占有付き整数部分盤。"
evidence: "第一選択による分解と独立優先度、形式級数微分方程式、厳密確率照合。"
---

# 乱貪欲Arc Kaylesパス盤のモーメント

$n$頂点パスの乱貪欲選択辺数を$M_n$、未被覆頂点数を$U_n=n-2M_n$とする。確率母関数 $A_n(z)=E z^{M_n}$ は
$$(n-1)A_n(z)=z\sum_{i=0}^{n-2} A_i(z)A_{n-2-i}(z),\quad A_0=A_1=1.$$
$n≥1$で
$$E U_n=\sum_{j=0}^{n-1}(n-j)(-2)^j/j!,\quad E U_n^2=\sum_{j=0}^{n-1}(n-j)^2(-4)^j/j!.$$
従って $E M_n=(1-e^{-2})n/2-e^{-2}+o(1)$、$\operatorname{Var} M_n=e^{-4}(n+2)+o(1)$、$M_n/n$ は $(1-e^{-2})/2$ に確率収束する。
$n≥3$の閉路では終局手数の分布は $1+M_{n-2}$ と一致。
ゲーム最適対戦勝率ではなく乱貪欲追加石数についての主張である。

[証明・監査](../../experiments/random-arc-kayles-path-moments-20261229/README.md)
