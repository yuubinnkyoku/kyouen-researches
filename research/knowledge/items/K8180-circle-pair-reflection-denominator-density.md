---
id: K8180
title: 整数中心の二円対の鏡映交点の分母と同時合同条件密度
kind: proposition
status: proved
topics: [geometry, statistics, verification]
aliases: []
relations:
- type: related
  target: K0429
  note: 特定四行円の鏡映合同式とは異なる一般整数中心の二円対を扱う。
- type: related
  target: K0228
  note: 円中心の分母ではなく既知格子交点の鏡映像の分母。
artifacts:
- path: research/experiments/circle-pair-denominator-density-20261231/proof.md
  role: proof
  note: 反射分母と単模基底による二条件の合同密度証明。
- path: research/experiments/circle-pair-denominator-density-20261231/check.py
  role: verifier
  note: 根軸・Vieta他根、全周期格子点における独立検算。
- path: research/experiments/circle-pair-denominator-density-20261231/result.json
  role: data
  note: 4977交点、204同時条件。
- path: research/experiments/circle-pair-denominator-density-20261231/parent_audit.py
  role: verifier
  note: 直交射影と216独立合同周期の監査。
- path: research/experiments/circle-pair-denominator-density-20261231/MANIFEST.sha256
  role: manifest
  note: 再現資料hash。
scope: 可変格子交点Pと固定した異なる整数中心の組。円半径はPごとに定まる。接点・零半径は重根延長。自然密度であり有限盤の個数ではない。
evidence: 鏡映公式、原始性、単模基底、周期計数による証明。Vieta・直交射影の二方式による有限監査。
---

原始整数法線n、整数中心Aを持つ中心線について、格子点Pを通る二円のもう一方の交点Qは線に関する鏡像である。D=(n·n)/gcd(2,n·n) とすると最小共通分母は D/gcd(D,n·(P−A))。分母が正整数sを割ることは n·P≡n·A (mod m)、m=D/gcd(D,s) と同値で単独密度1/m、ちょうどd|Dの密度φ(d)/D。

二組について δ=gcd(m1,m2,det(n1,n2)) とすると、同時条件の自然密度は δ が n2·(A2−A1) を割れば δ/(m1 m2)、割らなければ0。n1 に対する単模基底によって第1合同式を解き、第2合同式の剰余像がδの倍数全体であることから従う。接点を除いても自然密度は変わらない。

単独1/5・1/5でも同時密度0、1/25、1/5が非平行線で実現する。Vietaによる実交点4977件、45組の周期点合計145053件・204閾値、さらに親の射影式2000件と216合同密度を厳密照合。既知の格子coincidence理論の応用として位置付け、固定半径や11×11盤の勝敗、学術的初出は主張しない。
