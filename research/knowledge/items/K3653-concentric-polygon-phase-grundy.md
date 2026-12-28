---
id: K3653
title: 同心正多角形二層盤の弦方向共鳴と全次数・全位相での空盤Grundy値
kind: proposition
status: proved
topics: [geometry, variants, grundy, verification]
aliases: []
relations:
- type: related
  target: K0001
  note: "円と直線を含む禁止四点規則を、非格子の有限二層盤に適用。"
- type: related
  target: K0068
  note: "十分長で全終端が同じサイズになる議論との比較。ここでは同心正多角形の位相別例外を扱う。"
artifacts:
- path: research/experiments/concentric-phase-chord-game-20261229/README.md
  role: proof
  note: "弦の制限2和対応、混合辺数、延長定理、有限例外の表。"
- path: research/experiments/concentric-phase-chord-game-20261229/scripts/verify.py
  role: verifier
  note: "円分行列式と全合法局面のmex。"
- path: research/experiments/concentric-phase-chord-game-20261229/output/audit.json
  role: data
  note: "各次数・代表位相の決定的監査結果。"
scope: "異なる正半径の同心正n角形、同じ次数n≥3。共線四点も禁止。任意の相対位相。"
evidence: "全次数の幾何・十分大次数の全局面式は直接証明。残るn=3..8は全局面の厳密列挙。"
---

# 同心正多角形二層盤の位相共鳴

相対回転角を $\phi$、$d=n\phi/\pi$ とする。非整数 $d$ なら混合禁止四点はなく、整数 $d$ の混合禁止四点は、各層から選んだ二つの添字の和の差が $d\pmod n$ となる四点に限る。幾何的には二つの弦が平行という条件である。

空盤Grundy値が1となるのは $n=4$ の奇数 $d$、$n=5$ のすべての整数 $d$、$n=6$ の偶数 $d$ の場合だけ。他は0。全 $n\ge9$ または任意の非整数 $d$ ではさらに、全安全局面の値が $(6-|A|-|B|)\bmod 2$ となる。十分閾値9は二層正多角形の全局面式についても鋭い。

[証明・集計・再現法](../../experiments/concentric-phase-chord-game-20261229/README.md)
