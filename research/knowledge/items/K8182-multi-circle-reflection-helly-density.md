---
id: K8182
title: 多数円対の鏡映分母合同式は素数ごとの二方向に圧縮され二条件整合性で全体が決まる
kind: proposition
status: proved
topics: [geometry, statistics, verification]
aliases: []
relations:
- type: extends
  target: K8180
  note: 二組の同時密度から任意有限組とpairwise十分性へ拡張。
artifacts:
- path: research/experiments/multi-circle-reflection-density-20261231/proof.md
  role: proof
  note: 原始法線の等方二方向と中国剰余定理、密度、限界。
- path: research/experiments/multi-circle-reflection-density-20261231/check.py
  role: verifier
  note: 121集合の直接鏡映座標周期列挙。
- path: research/experiments/multi-circle-reflection-density-20261231/result.json
  role: data
  note: 371689周期剰余点と一般合同系の反例。
- path: research/experiments/multi-circle-reflection-density-20261231/audit_minors.py
  role: verifier
  note: 最大階数小行列式gcdによる独立監査400集合。
- path: research/experiments/multi-circle-reflection-density-20261231/audit-result.json
  role: data
  note: 339整合、61不整合。
- path: research/experiments/multi-circle-reflection-density-20261231/MANIFEST.sha256
  role: manifest
  note: 証明と有限監査hash。
scope: 有限個の固定整数中心対と可変格子共通点P。各円半径はPごとに定まる。鏡映像Qの分母が所与の整数を割る条件。自然密度、有限盤とは別。
evidence: 原始法線の平方和、Hensel型持ち上げ、単模剰余座標変換、CRTによる全称証明。直接鏡映周期点と整数格子像の独立有限監査。
---

各原始法線 n_i=(a_i,b_i)、線上整数点 A_i=(u_i,v_i) について、D_i=(a_i²+b_i²)/gcd(2,a_i²+b_i²)、m_i=D_i/gcd(D_i,s_i)。鏡映像の分母が s_i を割る条件は a_i(x-u_i)+b_i(y-v_i)=0 mod m_i。

m_i の全素因子 p は 1 mod 4。p ごとに E=max_i v_p(m_i)、r²=-1 mod p^E の根を固定する。各 i の指数 e>0 では b_i/a_i≡σ_i r mod p^e（σ_i=±1）となり、条件は x+σ_i r y≡u_i+σ_i r v_i mod p^e に等しい。二方向は独立。同じ方向の最大指数条件が他の要求値全てに整合すれば全体可解である。E_{p,±} を各方向の最大指数（空なら0）とすると、整合時密度 ∏_p p^{−E_{p,+}−E_{p,−}}、不整合時0。

したがって任意有限数の鏡映由来合同式で、全二条件同時可解 iff 全条件同時可解。素因数分解・根の持ち上げ後は各条件の素因子ごとに最大指数条件と照合すれば足り、全ペア比較不要。一般の合同式では mod 5 の x=0,y=0,x+y=1 が反例。

直接座標鏡映の121集合371689周期剰余点および整数列格子の最大階数小行列式gcdによる別seed400集合を厳密照合。固定半径・有限盤の個数や勝敗については主張しない。既存格子coincidence理論の関連は証明資料に記載、学術的初出を主張しない。
