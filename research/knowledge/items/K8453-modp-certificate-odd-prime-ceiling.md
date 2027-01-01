---
id: K8453
title: 奇素数pで全四点持ち上げ行列式が非零なら高々p+2点
kind: proposition
status: needs-review
topics: [maximum-safe, geometry, verification]
aliases: []
relations:
- type: related
  target: K0143
  note: 同一盤・単一素数のmod-p証明書という方法の上限であり、2n−O(1)問題自体はopenのまま。
- type: related
  target: K8454
  note: p=3の尖鋭例・小盤完全計数・PG(3,2)の一般命題への反例を分離して記録する。
artifacts:
- path: research/experiments/modp-certificate-ceiling-20270101/README.md
  role: proof
  note: 持ち上げ、射影、平面弧、Segreの奇素数定理を使う証明骨子と偶素数の境界（独立監査待ち）。
- path: research/experiments/modp-certificate-ceiling-20270101/scripts/verify.py
  role: verifier
  note: 行列式の独立比較・小盤完全計数・PG(3,2)全探索・round61回帰。
- path: research/experiments/modp-certificate-ceiling-20270101/output/verification.json
  role: data
  note: 有限計算の全結果。定理の一般証明を計算から導いたものではない。
scope: "奇素数p、S⊂F_p²、ν(x,y)=[1,x,y,x²+y²]の任意四点の行列式がmod pで非零という仮定の下で|S|≤p+2。偶数q、整数安全性そのもの、複数素数、盤と体の分離は含まない。"
evidence: "Pからの射影が単射で平面弧になることとSegreの奇素数弧定理による証明骨子。独立監査が完了するまでprovedに昇格しない。"
---

# 単一mod-p証明書の奇素数上限（監査待ち）

`S⊂F_p²` を `ν(x,y)=[1,x,y,x²+y²]` で `PG(3,p)` へ持ち上げる。
任意四点の行列式が非零なら四点共面がない。四点以上なら三点共線も排除され、
`P∈A` から平面への射影は `A∖{P}` を単射に写し、その像は平面の弧になる。
奇素数 `p` の Segre の弧定理が像を高々 `p+1` 点に抑えるので `|S|≤p+2` を得る。

この主張は、同じ `p×p` 盤で単一素数の非零行列式だけを証明書にする方法が、
十分大きい `p` で `2p−C` 点へ届かないことを意味する。整数座標だけの安全配置や
複数素数・盤と体の分離には適用せず、K0143 を反証しない。

一般の `PG(3,2)` では五点の無四点共面集合が存在し `p+2=4` を破るため、
偶素数へ拡張しない。証明・反例・有限計算の詳細は
[実験記録](../../experiments/modp-certificate-ceiling-20270101/README.md) にある。
独立監査待ちなので現statusは `needs-review` であり `proved` ではない。
