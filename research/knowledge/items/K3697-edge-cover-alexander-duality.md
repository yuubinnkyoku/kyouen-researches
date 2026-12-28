---
id: K3697
title: 辺被覆型共円安全複体の被約ホモロジーは独立集合複体の次数移動に一致する
kind: proposition
status: proved
topics: [geometry, variants, maximal-safe, verification]
aliases: []
relations:
- type: depends_on
  target: K3681
  note: "最大次数4以下で直線交点容量を整数共円部分盤として実現する。"
- type: extends
  target: K3692
  note: "極小辺被覆終局長の組合せ論に対し、安全複体全体の位相不変量を与える。"
- type: related
  target: K1899
  note: "別種のcap複体のnerve法。本項では二重Alexander双対とグラフの独立集合複体を用いる。"
artifacts:
- path: research/experiments/edge-cover-alexander-duality-20261229/README.md
  role: proof
  note: "二重Alexander双対、nerve、Euler恒等式の全称証明。"
- path: research/experiments/edge-cover-alexander-duality-20261229/scripts/verify.py
  role: verifier
  note: "小グラフの安全面・独立面を直接列挙し、F2境界行列とEuler恒等式を独立監査。"
- path: research/experiments/edge-cover-alexander-duality-20261229/output/audit.json
  role: data
  note: "全n=2..5無孤立単純グラフ。"
scope: "無孤立有限単純グラフ（n>=2）の全称命題。共円実現は最大次数4以下・初期占有固有点ありの部分盤。"
evidence: "組合せ的Alexander双対と単体被覆nerveによる証明、F2直接境界行列計算。"
---

# 安全複体の位相双対

無孤立グラフ $G=(V,E)$、$n=|V|,m=|E|$ とする。安全複体 $K=\{S\subseteq E:E\setminus S\text{ は辺被覆}\}$ と独立集合複体 $I(G)$ に対し、任意体 $F$ 上の増大鎖複体で

$$\widetilde H_i(K;F)\cong\widetilde H_{i+n-m}(I(G);F).$$

また $\widetilde\chi(K)=(-1)^{m-n}\widetilde\chi(I(G))$。K3692 と同じ盤の共円安全面の位相情報を、グラフの独立集合複体に移せる。これはホモトピー同値や通常プレイGrundy値の同一性を意味しない。

[証明・監査](../../experiments/edge-cover-alexander-duality-20261229/README.md)
