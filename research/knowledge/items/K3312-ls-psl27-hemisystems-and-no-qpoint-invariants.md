---
id: K3312
title: "Lansdown–Niemeyer の Q(4,7) 放物型 hemisystem 構成を独立再現: B=Ω3(7)≅PSL2(7)（位数168）は直線(極大)側に32個の不変hemisystem（サイズ200・各点4本、16相補対）を持ち、A=<B,τ>（位数336）不変は0。一方 Q(4,7) 点側 m-ovoid（=W(3,7)直線側m-cover）には B/A 不変解が m=0,1,7,8 のみで m=2,3,4,5,6 は全数0。よってこの文献群は非Singer直線側m4や新しい2-coverを生まない"
kind: computation
status: computed
topics: [geometry, verification, provenance]
aliases:
- reproduced Lansdown-Niemeyer PSL(2,7) hemisystems on Q(4,7)
- 32 B-invariant hemisystems of lines of Q(4,7)
- no Omega3(7)-invariant or A-invariant point m-ovoids for m=2..6
- LS PSL2 group does not yield line-side m=4 covers of W(3,7)
- point-orbit sizes 8,56^4,42^4 under PSL2(7) on Q(4,7)
- m=1 PSL2-invariant point ovoids are elliptic hyperplane sections
relations:
- type: related
  target: K1691
  note: "K1691は文献上Q(4,q)の(q+1)/2-ovoidが全奇数qで存在し、q=7はm=4と記録した。本項はarXiv:1908.08886のd=2構成を再現し、その群B/Aの不変解は直線(極大)側のhemisystem32個であり、点側m4は0であることを明示的に分離した"
- type: related
  target: K1708
  note: "K1708のSinger不変12個は直線側W m4 cover（=Q点4-ovoid）。本項のB/A不変Q点m-ovoidはm4で0。群が変われば不変m4が存在する(K3310)ので、対称性の有無は群依存"
- type: related
  target: K3310
  note: "K3310は疑似対合・位数3×2・位数5不変の直線側m4 coverを新4軌道見つけた。本項のPSL2(7)（位数168、位数3/7元を含む）をBやA=<B,τ>全体の不変群として要求するとQ点m4は0。部分群はK3310と矛盾しない"
- type: related
  target: K3294
  note: "K3294は疑似対合不変直線側2-coverが1428個以上、K3310は対称m4の新例。本項は別群B=PSL2(7)/Aでは直線側m2,m4とも不変解0。群ごとの対称解の有無を対照する"
- type: related
  target: K1663
  note: "Q(4,7)とW(3,7)の双対（点↔直線、m-ovoid↔m-cover）と非自己双対性に基づき、Qの点側と極大(直線)側を混同しない。LSのhemisystemは極大側でQ点m4ではない"
artifacts:
- path: research/experiments/w37-ls-psl27-hemisystems-20261226/README.md
  role: source
  note: "明示5次形式・B/A群・Q(4,7)幾何・LS 32 hemisystems・B/A不変Q点m-ovoid全表・独立検算・限界"
- path: research/experiments/w37-ls-psl27-hemisystems-20261226/geometry.py
  role: source
  note: "F7^5でkappa=4z²+e0 f0+x²+y²、Q(4,7)の400特異点・400極大直線・GQ公理を直接構成。B=Ω(W)をO(W)から生成"
- path: research/experiments/w37-ls-psl27-hemisystems-20261226/ls_hemisystems.py
  role: solver
  note: "B/Aの極大直線上軌道とAB-lemma、全2^10 B-軌道合併・2^5 A-軌道選択を全数検査。B不変hemisystem32、A不変0"
- path: research/experiments/w37-ls-psl27-hemisystems-20261226/invariant_movoids.py
  role: solver
  note: "Q点側B不変m-ovoidを9軌道・m=0..8で全2^9列挙とHiGHS MILPで二重判定。m2..6は0"
- path: research/experiments/w37-ls-psl27-hemisystems-20261226/verify_independent.py
  role: verifier
  note: "別正規化・別群生成SL2(7)対称平方表現でQ(4,7)とB(168元)/Aを再構築。軌道長・m-ovoid census・32 hemisystemsを独立再現"
- path: research/experiments/w37-ls-psl27-hemisystems-20261226/output/ls_hemisystems.json
  role: certificate
  note: "m=5 A軌道(16×4,336)、n=10 B軌道(8×8,168×2)、AB選択32全件size200・load{4:400}、補完16対、B不変全数32、A不変0"
- path: research/experiments/w37-ls-psl27-hemisystems-20261226/output/invariant_movoids.json
  role: certificate
  note: "B/A点軌道9（8,56×4,42×4）、m=0:1,m=1:4,m=7:4,m=8:1,m=2..6:0。m1は楕円超平面断面Q^-(3,7)"
- path: research/experiments/w37-ls-psl27-hemisystems-20261226/output/verification.json
  role: certificate
  note: "独立モデル・独立SL2(7)群生成・軌道・census・AB 32 hemisystemsの照合結果"
scope: "W(3,7)/Q(4,7), q=7。arXiv:1908.08886 Lansdown–Niemeyer の d=2, q=7 構成の独立再現と、その群 B=Ω3(7)（位数168）および A=<B,τ>（位数336）に不変な Q(4,7) 点側 m-ovoid（W直線側m-cover）の全数m=0..8。他の群・非不変なm4/m2、固定Y0拡張、一般qは対象外。"
evidence: |
  **(1) 5次形式とQ(4,7)幾何**
  V=F7^5 基底(z,e0,f0,x,y)、Gram G=diag([[1,0,0],[0,0,1],[0,1,0]], [[2,0],[0,2]])。
  beta(v,w)=z z'+e0 f0'+f0 e0'+2xx'+2yy'、kappa(v)=beta(v,v)/2=4z²+e0f0+x²+y²。
  W=<z,e0,f0>、U=<x,y>はx²+y²=0が非零解なしの楕円2次元、V=W⊥U。
  B=Ω(W)=PSL2(7) は g⊕I_U として作用、A=<B,τ>, τ=diag(−1,1,1,1,1)（det−1,位数2）。
  Q(4,7)の特異点400・極大直線400、各直線8点・各点8直線、GQ(7,7)公理・全400×400
  を直接検査。Bは独立にSL2(7)対称平方表現から生成した168行列と一致、Aは336。

  **(2) LS hemisystemの再現（Qの極大＝直線側）**
  Bの極大直線上軌道は10個（8×8、168×2）、Aは5個（16×4、336）。
  各A軌道はτで交換される2つの同サイズB軌道に分裂。AB-lemmaの全2^5=32選択を
  作ると全て size200・全400点荷重4のhemisystem。全2^10=1024 B軌道合併を全数
  チェックすると、この32個がB不変hemisystemの全て（16相補対）。A不変は0。
  q=7,d=2ではB軌道数10・A軌道数5、得られた数は32=2^5。論文の「2n」表記は
  抽出時の上付き欠落と思われるが、本項は計算事実32を報告する。

  **(3) 新規プローブ: Q(4,7) 点側 m-ovoid（=直線側W m-cover）**
  Q点側m-ovoidは400点の部分集合Sで全極大直線Lに|S∩L|=m、サイズ50m。
  双対Q(4,7)↔W(3,7)でWの直線側m-coverに対応する。
  BとAのQ点上軌道は同一で9個、軌道長 `{8, 56×4, 42×4}`。
  全2^9=512軌道合併を全数検査し、HiGHS 0/1 MILPでも全mを独立確認:
  ```
    m      0  1  2  3  4  5  6  7  8
    count  1  4  0  0  0  0  0  4  1
  ```
  m=2,3,4,5,6 は厳密に0（MILP status2、全列挙とも0）。
  したがって **B不変・A不変のQ点4-ovoidは存在しない**。直線側W m4や新2-coverは
  この群からは出ない。Bを含むより大きい直交部分群でも同様（B不変を含意）。
  m=1の4解は楕円超平面断面Q^-(3,7)=W⊕<u>（W内8点conic＋42点1軌道、計50点）。
  古典的ovoidで新種ではない。m=7はその補集合、m=0,8は自明。
  m4解が無いので分割テストは存在せず不能。

  **(4) 独立検算**
  verify_independent.py はU平面を3倍した別二次形式kappa'=4z²+e0f0+3x²+3y²、
  別射影正規化でQ(4,7)を再構成し、SL2(7)対称平方表現から独立生成したB(168元)・
  A(336元)が元の行列集合と一致、点/直線軌道長、census、32 hemisystemsを全て再現。

  **限界** B/Aという特定の群に不変な解の全数。群を要求しない一般のQ点m4は
  K3291/K3310等で別に存在する。固定Y0を含むか、非不変Q点m2/m4の存在は本項の
  範囲外。文献PDFはarXiv:1908.08886v1に基づく。
---

## 要約

arXiv:1908.08886 の Q(4,7) 構成を独立実装し、B=Ω3(7)≅PSL2(7) が極大直線側に
32個の不変 hemisystem を持つこと（A=<B,τ> 不変は0）を全数再現した。しかし同じ群を
Q(4,7) 点側 m-ovoid（=W(3,7) 直線側 m-cover）に要求すると、不変解は
m=0,1,7,8 のみで、m=2,3,4,5,6 は全数0。したがってこの文献群から非Singerな
直線側m4や新2-coverは得られない。K3310の新m4は別の群（疑似対合・位数3・5）由来。

詳細・独立検証は
[実験 README](../experiments/w37-ls-psl27-hemisystems-20261226/README.md)。
