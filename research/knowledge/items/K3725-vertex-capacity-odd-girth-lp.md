---
id: K3725
title: 頂点容量型共円安全拡張LPの半整数性と奇周長による鋭い整数緩和比
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, residual-games, verification]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: "有限グラフの容量0〜3を直線交点共円部分盤として実現する。"
- type: related
  target: K3711
  note: "マトロイド判定とは異なる、最大安全拡張の線形計画緩和を解析する。"
artifacts:
- path: research/experiments/vertex-capacity-odd-girth-lp-20261229/README.md
  role: proof
  note: "極点の半整数性、頂点素な奇閉路、重み付き丸め比と鋭さの全称証明。"
- path: research/experiments/vertex-capacity-odd-girth-lp-20261229/scripts/verify.py
  role: verifier
  note: "LP双対証明書を有理数で厳密検証、独立全辺部分集合と丸めを比較。"
- path: research/experiments/vertex-capacity-odd-girth-lp-20261229/output/audit.json
  role: data
  note: "全n<=4容量プロファイル、n=5標本と奇閉路の鋭い例。"
scope: "有限単純グラフ、任意非負整数容量、非負辺重み。共円適用はK3681型部分盤の残余最大安全拡張。"
evidence: "直接の摂動・偶奇閉路交互丸め証明、有限LPの厳密有理証明書と整数全列挙。"
---

# 奇周長と最大安全拡張LP

残余辺グラフ $G=(V,E)$、整数容量 $c_v\ge0$、辺重み $w_e\ge0$ に対し、$0\le x_e\le1,\sum_{e\ni v}x_e\le c_v$ の最大化LPを考える。
極点における分数辺は頂点素な奇閉路のみをなし、その値は全て1/2。
奇周長 $g$ に対し最適整数解値 $M$ とLP最適値 $P$ は $M\ge(1-1/g)P$（二部グラフでは $g=\infty$ とし $M=P$）。この比は固定非二部グラフ上の容量・重み選択で達成できる。
重み1の場合、$P-M$ は極点の分数奇閉路数の半分以下。
共円ゲームの勝敗やGrundy値の証明ではなく、安全拡張最大値の上界・保証つき下界である。

[証明・監査](../../experiments/vertex-capacity-odd-girth-lp-20261229/README.md)
