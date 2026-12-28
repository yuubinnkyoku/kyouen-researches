---
id: K3652
title: 一般化円支持盤のq=4満容量閾値は全幅で三点予算に一致する
kind: proposition
status: proved
topics: [geometry, variants, grundy, maximal-safe]
aliases: []
relations:
- type: generalizes
  target: K0068
  note: 標準整数長方形の十分長を任意の一般化円上の非共有標点盤に拡張し、この広い盤族における最小性も示す
- type: related
  target: K0796
  note: 幅2の閾値9は標準二行盤でも鋭いが、一般の幅の下界構成は格子盤を仮定しない
- type: related
  target: K0318
  note: 対象支持曲線に対し、三点・点対の禁止予算を実割線の一般位置構成で同時に達成する
artifacts:
- path: research/experiments/generalized-circle-carrier-threshold-20261229/README.md
  role: proof
  note: 予算上界、実割線の開条件、有限個の一致を除く鋭さの存在証明と真円化
- path: research/experiments/generalized-circle-carrier-threshold-20261229/scripts/verify.py
  role: verifier
  note: 有理種点の禁止四点と制限多項式の実根分離を整数演算で検査
- path: research/experiments/generalized-circle-carrier-threshold-20261229/output/certificates.json
  role: data
  note: 幅2から7の具体的な種点座標と検査件数
scope: "平面の異なるw本の一般化円上の有限標点。全標点はちょうど一つの支持曲線に所属。通常のq=4共円・共線禁止。全盤に一様な閾値であり、特定の固定配置の最小値とは限らない。"
evidence: "全幅に対する数学的証明。幅2〜7では行列式・判別式・終結式による具体構成の整数検査も収録。"
---

# 一般化円支持盤の鋭い閾値

w 本の支持曲線（真円または直線）上に標点を置く。支持曲線の交点には置かない。各曲線上の標点数が少なくとも

    T_w = 3 + 2 ( C(3w−2,3) − (w−1) )

なら、すべての極大安全局面が 3w 石で、すべての安全局面の通常 Grundy 値は (3w−|S|) mod 2。しかも全 w≥1 について **各曲線に T_w−1 点ずつあるのに 3w−1 石で終わる盤**が存在する。従って T_w はこの盤族での一様最小値である。支持曲線をすべて真円に限っても同じ。禁止には支持曲線以外の一般化円も全て数える。

上界は不足する曲線上の既占有点（高々二点）と外部 3(w−1) 個のスロットの三点予算による。下界では外部種点を水平線に近く配置し、外部三点の円をすべて縦軸の実二割線にする。縦軸に二種点を置き、一般位置にして禁止の新交点をすべて分離すれば、三点予算を一つも失わず使い切れる。標準格子の幅3の閾値24を69に置き換える結果ではない。証明、仮定、具体例は上記実験記録を参照。
