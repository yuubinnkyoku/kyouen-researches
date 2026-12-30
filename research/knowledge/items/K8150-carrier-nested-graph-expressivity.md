---
id: K8150
title: 任意nested pairグラフの有限整数subboard実現と全二手SG表のBoolean行列積還元
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K8149
  note: carrierと外点一個の二層profile表現の表現力。
artifacts:
- path: research/experiments/carrier-joker-profiles-20261230/README.md
  role: proof
  note: 有理anchorの存在とBoolean行列積の表出力還元。
- path: research/experiments/carrier-joker-profiles-20261230/verify.py
  role: verifier
  note: 整数座標構成の全四点行列式監査、三部グラフ照合。
- path: research/experiments/carrier-joker-profiles-20261230/audit.json
  role: data
  note: 15,16,26点構成例と600個の積成分照合。
- path: research/experiments/carrier-joker-profiles-20261230/integration.txt
  role: data
  note: 親の独立再実行と構成の審査。
scope: 指定された有限整数点だけから成るsubboard、合法prefix、同一carrier上のlive点と高々一つの外点。全二手SG表への隣接入力還元。整数座標bit長の多項式保証、全長方形格子、根勝敗単体の下界はなし。
evidence: 有理単位円+有限回避anchorの構成証明、3整数board全四点組の独立照合、80三部グラフ600指定二手SGの照合。
---

任意のnested無向グラフJ⊆Bを、外点選択前後のpair合法性として実現する。有理単位円上の相異なる有理点と、その円外かつ全pair割線外の有理外点zを置く。Bの非辺abは直線ab上の二個のprivate anchorで、B−Jの辺abは円abz上の一個のprivate anchorで禁止する。各targetは円との交点がその指定pairのみなので相異なる。有理点が無限にある各target上で、元の円、他target、過去の三点を通る別の一般化円、既存点を避ける（有限点除外）。最後に加えたanchorによる四点禁止を論じれば予定したquadしか増えず、anchorだけのprefixは合法。共通分母倍で整数化しても一般化円条件は保持。外点なしなら永久非辺のみ。矩形の全格子点を使う主張ではない。

二つの0/1行列のBoolean積は、三部U,V,WのcompatibilityでU−VとV−Wを各入力、U−Wを完備とした場合の全指定二手(u,w)のSGに一致する（第三点があれば後続は高々一手）。隣接入力モデルで頂点線形・表現二次の還元。これは全表出力の問題であり、根SG・単一勝敗・一般座標入力fine-grained下界ではない。

[構成・再現実験](../../experiments/carrier-joker-profiles-20261230/README.md)
