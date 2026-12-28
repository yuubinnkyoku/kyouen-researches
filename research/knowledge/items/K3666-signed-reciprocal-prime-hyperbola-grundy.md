---
id: K3666
title: "符号付き素数逆数双曲線盤：全局面Grundy閉式・極大サイズ・禁止辺数"
kind: proposition
status: proved
topics: [geometry, grundy, maximum-safe, maximal-safe, verification]
aliases: []
relations:
- type: related
  target: K2189
  note: "放物線の加法零和条件に対して、双曲線では乗法積1条件を得る。符号と素因数で有限整数部分盤を構成。"
artifacts:
- path: research/experiments/signed-reciprocal-prime-hyperbola-20261229/README.md
  role: proof
  note: "積条件、ブロック型の安全性、mexの一般帰納証明。"
- path: research/experiments/signed-reciprocal-prime-hyperbola-20261229/scripts/verify.py
  role: verifier
  note: "整数円判定と実点マスクの独立完全探索。"
- path: research/experiments/signed-reciprocal-prime-hyperbola-20261229/output/audit.json
  role: data
  note: "六盤の禁止辺全照合と四盤の全安全局面Grundy照合。"
scope: "任意の相異なるm個の素数、m≥1。各pの±p, ±1/pをtとして(Lt,L/t)を採る整数座標4m点の部分盤。正方形全盤ではない。"
evidence: "円との交点四次式と素因数分解により禁止族を分類し、三段階のmex帰納で全称閉式を証明。m=1..6の整数円判定とm=1..4の全安全局面探索で独立検査。"
---

# 符号付き素数逆数双曲線盤

双曲線上の $P(t)=(t,1/t)$ は相異なる四点が共円であることとパラメータ積が1であることが同値。相異なる素数 $p_i$ とその逆数及び両方の符号を用い、素数積で座標を拡大して整数盤を得る。各素数4点がブロックとなり、指数の反対の二点が同符号なら型A、異符号なら型B。その各対を含むブロックはそれぞれ高々一個までという条件（四石なし）が安全性と等価になる。

一石ブロック数を $s$ とし、A/Bの使用済み種類数を $c$ とすると全安全局面のGrundy値は

- $c=0$: $1-(s\bmod2)$
- $c=1$: $s=0$ の場合1、そうでなければ $3-(s\bmod2)$
- $c=2$: $s\bmod2$

である。空盤は常に先手勝ち。禁止四点数は $m+8\binom m2$、最大安全サイズは $2m+1$、極大サイズ集合は $m=1$ なら $\{3\}$、$m\ge2$ なら $\{2m,2m+1\}$ である。

[証明と再現](../../experiments/signed-reciprocal-prime-hyperbola-20261229/README.md)。
