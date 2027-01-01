---
id: K8453
title: 奇素数pで全四点持ち上げ行列式が非零なら高々p+2点
kind: proposition
status: proved
topics: [maximum-safe, geometry, verification]
aliases: []
relations:
- type: related
  target: K0143
  note: 盤サイズによらない単一奇素数のmod-p証明書という方法の上限であり、2n−O(1)問題自体はopenのまま。
- type: related
  target: K0029
  note: mod-p安全の最大値M_mod(p)と整数安全配置の最大値K_pは別の量である。
- type: related
  target: K8454
  note: p=3の尖鋭例・小盤完全計数・PG(3,2)の一般命題への反例を分離して記録する。
artifacts:
- path: research/experiments/modp-certificate-ceiling-20270101/README.md
  role: proof
  note: 持ち上げ、射影、平面弧の上限のparity proof、任意盤への還元と偶素数の境界（独立監査済み）。
- path: research/experiments/modp-certificate-ceiling-20270101/scripts/verify.py
  role: verifier
  note: 行列式の独立比較・小盤完全計数・PG(3,2)全探索・round61回帰。
- path: research/experiments/modp-certificate-ceiling-20270101/output/verification.json
  role: data
  note: 有限計算の全結果。定理の一般証明を計算から導いたものではない。
scope: "奇素数p、S⊂F_p²、ν(x,y)=[1,x,y,x²+y²]の任意四点の行列式がmod pで非零という仮定の下で|S|≤p+2。整数座標をmod pへ還元する単一素数証明書には盤サイズによらず適用する。偶数q、整数安全性そのもの、covering型の複数素数証明は含まない。"
evidence: "Pからの射影が単射で平面弧になること、平面弧の上限を接線の不存在と弧外の点を通る2接線によるペア分割で自足証明したこと、および独立監査による証明・適用範囲の確認。有限計算は確認のみ。"
---

# 単一mod-p証明書の奇素数上限

`S⊂F_p²` を `ν(x,y)=[1,x,y,x²+y²]` で `PG(3,p)` へ持ち上げる。
任意四点の行列式が非零なら四点共面がない。四点以上なら三点共線も排除され、
`P∈A` から平面への射影は `A∖{P}` を単射に写し、その像は平面の弧になる。

平面の弧 `K` は `|K|≤q+2` である。奇数 `q` で `|K|=q+2` と仮定すると、
弧の点を通る各直線がちょうど1個の他点を含むため接線は存在しない。
弧外の点を通る直線は弧と0点または2点で交わり、2点で交わる直線が弧をペアに分割する。
よって `q+2` は偶数でなければならず、奇数 `q` に矛盾する。したがって像は高々
`p+1` 点で `|S|≤p+2` を得る。完全な証明は[実験記録](../../experiments/modp-certificate-ceiling-20270101/README.md)にある。

系として、整数座標を mod `q` に還元しても単一奇素数の証明書には `|S|≤q+2` が
適用される。`|S|≤3` は自明で、`|S|≥4` では還元で二点が衝突すれば、衝突ペアを含む
四点の行列式は0になるからである。
したがって `2p−C` 点には `q≥2p−C−2` が必要で、盤と体を分離しただけではこの上限を
回避できない。全ての素数を同時に要求する証明は最小の奇素数について上限が決まり、
部分集合ごとに素数を変える covering 証明は対象外である。

これは mod-p安全 の上限であり、K0029 の整数安全配置の最大値 `K_p` を抑える定理ではない。
一般の `PG(3,2)` では五点の無四点共面集合が存在し `p+2=4` を破るため、奇素数の仮定を
外せない。偶数 `q` では同じ射影から `|A|≤q+3` を得るが、格子持ち上げへの適用は主張しない。
独立監査で証明と適用範囲を確認したためstatusは `proved` であり、有限計算を一般証明と
みなしたものではない。
