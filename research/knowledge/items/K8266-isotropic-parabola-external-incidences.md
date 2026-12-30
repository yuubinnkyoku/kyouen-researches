---
id: K8266
title: 等方放物線外点の合同四点入射数の閉式と対数算術計算
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: extends
  target: K0096
  note: 分裂素数の放物線構成を固定して外点と三点の合同零個数を厳密に数える。
artifacts:
- path: research/experiments/isotropic-parabola-incidences-20261231/README.md
  role: proof
  note: 包除による個数式、極値、双対総数、射影先行研究。
- path: research/experiments/isotropic-parabola-incidences-20261231/verify.py
  role: verifier
  note: 元の座標の行列式を直接計算して閉式と全件比較。
- path: research/experiments/isotropic-parabola-incidences-20261231/audit.json
  role: data
  note: p=5,13,17,29 の全外点・全三点検査、別に大素数の閉式標本。
- path: research/experiments/isotropic-parabola-incidences-20261231/independent.py
  role: verifier
  note: 外積平面と母線の交差を独立に全点で計数。
- path: research/experiments/isotropic-parabola-incidences-20261231/independent-audit.json
  role: data
  note: 新規p=37,41,61および5再確認。
scope: p≡1 mod4 の素数p≥5、等方座標u=x+iy,v=x−iy、固定放物線v=u²と外点。整数格子全体ではない。
evidence: 相等条件の包除、次数三の多項式根数、双対計数、独立行列式全件。
---

δ=u²−v≠0、r=1+χ(v)、s=1+χ(δ)、e=1_{v=0}、h=# {z:z³−3δz−2uδ=0}。固定放物線 v=t²,u=t の相異なる3点と外点(u,v)の合同四点行列式が零となる無順序三点数は

N=(p²−4p+1+pr+3s−3pe+2h)/6。

p≥13では最小 N=(p²−6p+11)/6 を丁度v=0,u≠0で達成。p=5でもN≥1、等号集合は追加例あり。p点の固定放物線を合同非零のまま1点拡張できない。固定次数gcdでhを求め、1外点の個数をO(log p)体算術で計算する。全格子最大値や勝敗計算に対する保証ではない。

射影twisted cubicの入射分布は既知。ここではアフィン座標・無限遠点除外の特定の集合に対する直接式を確認し、学術初出を主張しない。

[詳細・再現](../../experiments/isotropic-parabola-incidences-20261231/README.md)
