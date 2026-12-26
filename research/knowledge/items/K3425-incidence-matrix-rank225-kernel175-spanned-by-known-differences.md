---
id: K3425
title: "W(3,7)点–直線incidence行列A(400×400)はrank_Q=225・右kernel次元175。明示1621個の有効2-cover差分trade 1620本から作る175独立ベクトルが有理右kernel全体を張る（全7素数でrankA225,rankD175,AD^T=0）。既知orbit差分の線形spanの外にあるisotypic trade方向は0"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- incidence matrix rank225 kernel dimension175 over Q
- known1621 2-cover differences span entire rational kernel
- no isotypic complement outside known orbit span
relations:
- type: depends_on
  target: K3420
  note: "round13の明示1621有効2covers（A186+B1428+E7）の差分tradeをD行列として使用。round13の全pair connected構造を線形代数側から説明する基礎事実"
- type: related
  target: K3416
  note: "E16 repairで得た186有効2coversもこの1621 poolに含まれ、その差分はincidence kernel全体の有理基底を既知1428差分とともに張る"
- type: related
  target: K3390
  note: "tradeは整数incidence kernel t（At=0, t∈{−1,0,1}等）そのもの。本項はkernelの線形次元と既知差分spanを決定。a<24tradeの非存在や整数ラティス指数までは主張しない"
- type: related
  target: K3417
  note: "既知orbit差分spanがkernel全体である一方、明示pool内pair差は全て単一連結で二親hybrid不能（K3420）、trade適用もendpointのみ（round14）。線形方向は尽きているが非線形新構成の不在は別"
artifacts:
- path: research/experiments/w37-incidence-kernel-round14-20261226/README.md
  role: source
  note: "root統合要約: 行列定義、7素数rank結果、mod p rankからQ上rank225/kernel175を厳密に帰結する証明"
- path: research/experiments/w37-incidence-kernel-round14-20261226/kernel_span.json
  role: certificate
  note: "p=2,3,5,7,11,13,1000003各々でrankA225,kernel_dim175,rankD175,D_in_kernel true,cockernelD0"
- path: research/experiments/w37-incidence-kernel-round14-20261226/kernel_span.log
  role: log
  note: "root実行ログ・elapsed各3.7–6.3秒"
scope: "W(3,7)400点×400直線の0/1 incidence行列と、明示1621有効2coversの差1620本から作ったDのmod p rank計算。Q上のrank/kernel次元とspan fullはmod p rankの整数liftで厳密。整数ラティスの指数・新2cover/非対称2cover非存在・任意の{−1,0,1}tradeが既知差分の非負整数結合であることは意味しない。"
evidence: |
  **(1) 行列とrank計算**
  A[p,l]=1 iff p∈l、400×400整数行列。対象poolはK3420の明示1621有効
  covers（tracked `w37-m2-hybrids-round13.../among186/pools.json.gz`）。
  各coverは1_m∈{0,1}^400でA1_m=2·1。base m0に対する残り1620本の差
  `D_i[l]=1_{m0(l)=1,m_i(l)=0}−1_{m0(l)=0,m_i(l)=1}` は整数tradeベクトルで
  `A D_i^T=0`、entries∈{−1,0,1}。Dは1620×400整数行列。
  p∈{2,3,5,7,11,13,1000003}の各有限体上でGaussian eliminationにより:
  ```
    p          rank A   nullity A   rank D   rank([A;D])   AD^T=0   nullity−rankD
    2            225       175        175         351         true          0
    3            225       175        175         400         true          0
    5            225       175        175         400         true          0
    7            225       175        175         260         true          0
    11           225       175        175         400         true          0
    13           225       175        175         400         true          0
    1000003      225       175        175         400         true          0
  ```
  全素数でrankA225、右kernel次元175、rankD175、AD^T=0（整数等式のmod p）かつ
  Dはkernel全体を張る。F7だけstacked rank260だがD rank175=nullityで右kernel
  spanはfull。

  **(2) Q上への厳密lift**
  - mod p rank A=225 ⇒ ある225×225 minorの行列式det≠0 mod p ⇒ 整数det≠0
    ⇒ rank_Q A≥225。
  - Dは175本の整数rowでmod p rank175 ⇒ その175×175 minorの整数det≠0
    ⇒ Dの175 rowsはQ上独立。各rowはA D^T=0を整数で満たす ⇒ D⊂ker_Q A
    ⇒ dim_Q ker A≥175 ⇒ rank_Q A≤400−175=225。
  - 以上より **rank_Q A=225、dim_Q ker A=400−225=175**、Dの175独立rowsは
    ker_Q Aの基底。**明示1621有効2coversの差分trade spanは有理右kernel全体**。
  - K3420がMuse round14提案の「K/S isotypic complement」を検証した計算に対応。
    S=span_Q{1_D−1_Y0}⊂ker_Q A=Kで、K/S=0。既知orbit差分が張らない線形trade
    方向は存在しない。任意のbalanced rational trade t（At=0,Σt=0等）は既知
    差分の有理係数線形結合で書ける。F2〜F1000003でも同様にfull span。
  - 注意: 線形spanの事実であり、整数tradeラティスker_Z AがDの整数spanより
    大きい可能性、すべての{0,1}2coversが既知orbit内であること、非線形構成の
    非存在は導かない。新しい2cover発見には今後の非線形/整数ラティス探索が必要。
---

## 要約

W(3,7)の点–直線incidence行列Aは **rank_Q=225、右kernel次元175**。明示1621個の
有効2-cover（既知1428＋修復186＋root4＋closure2＋Y0）の差分から作った1620本の
tradeベクトルのうち175独立本が、**有理右kernel全体を張る**ことを複数素数の
modular rankと整数liftで示した。既知orbit差分の線形spanの外にあるtrade方向は
存在しない（K/S=0）。ただし整数ラティス指数や非線形新2coverの非存在は別問題で、
新しい2-cover・非対称2-cover・固定Y0解決は未取得。

詳細は [incidence kernel README](../experiments/w37-incidence-kernel-round14-20261226/README.md)。
