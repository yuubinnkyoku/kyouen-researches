---
id: K3313
title: "FMXの位数96自己同型群 A=<H,σ,τ> に不変な Q(4,7) 点側 m-ovoid を全数決定: 13軌道・2^13=8192合併で m=0..8 の個数は 1,1,0,4,0,4,0,1,1。m=2,4,6 は0（HiGHSもinfeasible）、m=3は4個でうち2個がFMXパラメータ族、他2個もA不変。4個のm3と古典楕円ovoid1176個・任意のm3との定数重なり生成は全て不成立で、新しい2-cover/4-coverは出ない"
kind: computation
status: computed
topics: [geometry, verification, provenance, search-methods]
aliases:
- exact census of A(96)-invariant point m-ovoids of Q(4,7)
- no FMX-order-96 invariant line-side 2-cover or 4-cover
- four A-invariant 3-ovoids of Q(4,7), two FMX family and two additional
- no constant line overlap between FMX order-96 3-ovoids or with classical elliptic ovoids
- no 1-ovoid or 3-ovoid disjoint from an A-invariant FMX 3-ovoid
relations:
- type: depends_on
  target: K1692
  note: "追跡済みFMX明示3-ovoid・H(位数24)・σ・τ・A(位数96)・Q(4,7) 400点/400直線の構成を再利用し、a=1のM0は追跡座標集合と一致。K1692の1個から群軌道全体を調べ、A不変m-ovoidを13点軌道で全数化した"
- type: related
  target: K3312
  note: "K3312はLansdown–NiemeyerのΩ3(7)≅PSL2(7)（位数168/336）で点側m2..6不変解0。本項は別のFMX群A(位数96)でも点側m2,m4,m6不変解0と、m3が4個・m5が4個・m1,m7各1個であることを全数確認。異なる群で異なる不変mスペクトル"
- type: related
  target: K3310
  note: "K3310の新m4 coverは疑似対合・位数3×2・位数5の部分群不変。本項のFMX群A(位数96=2^5·3)を全体として不変とするQ点m4は0。Aは位数3元を含むが、部分群不変解の存在とは矛盾しない（A不変要求はより強い）"
- type: related
  target: K3294
  note: "K3294は疑似対合不変直線側2-cover、K3310は対称m4。本項はFMX96群ではそれらが0、さらに既知3-ovoid同士・古典ovoidとの組合せでも新m2/m4が出ないことを全数/二重ソルバで示す"
- type: related
  target: K1732
  note: "Q(4,7)点側m-ovoidの既知mスペクトル1,3,4,5,7等のうち、FMX群Aで不変なものはm=1,3,5,7のみ。m4は群を要求しなければ存在するがA不変では0"
artifacts:
- path: research/experiments/w37-fmx96-invariant-20261226/README.md
  role: source
  note: "Q(4,7)幾何・A群・全13点軌道・m全表・4個のA不変m3・FMXパラメータ・古典楕円ovoid・二重ソルバobstructions・独立検算・限界"
- path: research/experiments/w37-fmx96-invariant-20261226/scripts/fmx96_census.py
  role: solver
  note: "400点/400直線とA(96)を再構成、点13軌道・直線6軌道、全2^13=8192合併の一定荷重census、HiGHSクロスチェック、FMX族a,μスイープ、3-ovoid対・楕円ovoid1176個の組合せ検査"
- path: research/experiments/w37-fmx96-invariant-20261226/scripts/obstructions.py
  role: solver
  note: "各A不変m3につきcontained_m1,m2とdisjoint_m1,m3をHiGHSとOR-Tools CP-SATの両方で解く。16/16セルinfeasible"
- path: research/experiments/w37-fmx96-invariant-20261226/scripts/independent_verify.py
  role: verifier
  note: "追跡FMX/主コードをimportせず自己完結で座標・群・13軌道census・m3を再構成した独立検算"
- path: research/experiments/w37-fmx96-invariant-20261226/output/fmx96_census.json
  role: certificate
  note: "幾何/群検証、点・直線軌道、m=0..8個数、4個のm3と補集合、対組合せ、古典楕円ovoid1176個の結果"
- path: research/experiments/w37-fmx96-invariant-20261226/output/fmx96_census.log
  role: log
  note: "57/57チェックPASSの全ログ"
- path: research/experiments/w37-fmx96-invariant-20261226/output/obstructions.json
  role: certificate
  note: "4個のm3×4種のobstruction=16セル、HiGHS/CP-SATとも全件infeasible・witness0・timeout0"
- path: research/experiments/w37-fmx96-invariant-20261226/output/independent_verification.log
  role: log
  note: "自己完結独立再導出33/33 PASSのログ"
scope: "Q(4,7)（W(3,7)の双対、点側m-ovoid=W直線側m-cover）を、FMX 3-ovoidの位数96自己同型群A=<H,σ,τ>全体に不変な点集合に限ってm=0..8全数決定。4個のA不変m3、1176個の古典楕円ovoid、および二重ソルバで排除する組合せを対象にする。A不変でないm2/m4の非存在や全3-ovoid分類、固定Y0拡張は主張しない。"
evidence: |
  **(1) 幾何・群** K1692の明示模型 V=F7×F7×F49×F7、f=x1x2+y^8−z^2、
  GF(49)=GF(7)[t]/(t²−3) を再利用。Q(4,7)は400点・400直線、各8点/8直線、
  全11200共線点対が相異なりGQ(7,7)。H位数24、σ,τを加えたA=<H,σ,τ>の位数96、
  全96行列がpolar formを保ち点・直線を置換することを検証。
  Aの点軌道は13個、長さ `[2,6,8,24×4,48×6]`（和400）。
  Aの直線軌道は6個、長さ `[16,48,48,96,96,96]`。6×13 incidence profilesは
  全行相異なり各直線軌道上で定数。

  **(2) A不変m-ovoid全数** 全2^13=8192点軌道合併をソルバなしで列挙し、
  全400直線で荷重一定のものを数えた。結果:
  ```
    m       0  1  2  3  4  5  6  7  8
    count   1  1  0  4  0  4  0  1  1
  ```
  合計12。各解はサイズ50m・荷重{m:400}を直接検証。HiGHSの13変数軌道商0/1 MILP
  でもm=2,4,6はstatus2 INFEASIBLE、他はfeasible witnessが列挙解に含まれることを確認。
  よって **A-不変なQ点2-,4-,6-ovoidは存在しない**（W直線側m2/m4/m6不変解0）。
  A不変m4が0なので、この枝でのm4分割テストは対象が存在せず不能。非A不変の
  m2(K1717)やm4(K3310)とは矛盾しない。

  **(3) A不変m3は4個、m5はその補集合4個**
  ```
    name                     A点軌道           mask(10bit)  由来
    M0_FMX_a1_tracked        [1,3,6,8,11]       2378       追跡three_ovoid.jsonと一致
    M1_FMX_a6                [1,3,5,8,11]       2346       FMX (2.1) a=-1
    M2_extra_not_FMX2p1      [1,3,5,7,11]       2218       A不変だがFMX(2.1) sweep外
    M3_extra_not_FMX2p1      [1,3,6,7,11]       2250       同上
  ```
  各150点・全400直線と交点3。FMX(2.1)許容パラメータはa∈{1,6},d∈{3,4},μ^8=−1の
  8個、計2×2×8=32通りすべて3-ovoidだが点集合はa=1とa=−1の2個だけ。残2個は
  同じAに不変な追加m3（FMX族の別パラメータではない）。射影同値性は未判定。

  **(4) 3-ovoid同士・古典楕円ovoidとの定数重なり**
  4個のA不変m3の6対すべてで線別重なり k_Lは非定数:
  ```
    M0-M1 |交差|126 k_L {2:192,3:208}
    M0-M2 |交差| 78 k_L {0:16,1:144,2:240}
    M0-M3 |交差|102 k_L {0:16,2:336,3:48}
    M1-M2 |交差|102 同上
    M1-M3 |交差| 78 {0:16,1:144,2:240}
    M2-M3 |交差|126 {2:192,3:208}
  ```
  各対のintersection/union/2種の差/対称差、計30集合を直接荷重検査しm2/m4なし。
  Q(4,7)の古典楕円quadric 1-ovoidはPG(4,7)の1176個の楕円超平面断面（50点）ちょうど。
  各A不変m3 Mとの交点サイズ分布は
  `{3:8,10:105,17:684,24:349,31:24,38:6}`（全件3 mod7）、0も50もない。
  よって楕円ovoidはどのMにも含まれず素でない（M∖Oのm2やO∪Mのm4なし）。
  楕円ovoid同士の交点は{1:176400,8:514500}で素な対0。

  **(5) 二重ソルバによる強いobstructions**
  4個のMそれぞれに対し、400直線等式そのまま・対称性破りなしで:
  - `contained_m1`: M内の1-ovoid（150変数）
  - `contained_m2`: M内の2-ovoid（150変数）
  - `disjoint_m1`: Mと素な1-ovoid（250変数）
  - `disjoint_m3`: Mと素な3-ovoid（250変数）
  をHiGHS MILPとOR-Tools CP-SATの両方で解き、**16/16セルが両ソルバでINFEASIBLE**、
  witness0・timeout0。従ってM∈{4個}と任意の3-ovoid M'に対し、線別重なりk_Lが
  定数になれるのはM'=M（k≡3）のみ。
  k=0ならM,M'は素（disjoint_m3）。k=1ならM∩M'がm1-ovoid（contained_m1）。
  k=2ならM∩M'がM内のm2-ovoid（contained_m2）。いずれも上記obstructionで不可能。
  従ってA不変m3を含むいかなる対・組合せからも新m2/m4は出ず、Mを含むm4もない
  （M4∖MがMと素な1-ovoidになるため）。

  **(6) 独立検算** independent_verify.pyは追跡FMXコードをimportせず自己完結で
  座標・群・軌道・census・m3を再構成し33/33 PASS。
  fmx96_census.logは57/57 PASS。obstructions.jsonは16/16二重infeasible。

  **限界** A=<H,σ,τ>という特定の位数96群に不変な点側m-ovoidの全数。非A不変m2/m4や
  他の3-ovoid、2個の追加m3の射影軌道分類、固定Y0拡張は対象外。
---

## 要約

FMX 3-ovoid の自己同型群 A（位数96）に不変な Q(4,7) 点側 m-ovoid は
m=0..8 で `1,1,0,4,0,4,0,1,1` 個。m=2,4,6 は全数0で、この群から直線側Wの
2-coverや4-coverは出ない。A不変m3は4個（FMX族2個＋追加2個）あり、それらの
線別重なりはどの対でも非定数。さらに二重ソルバで、M内/外の1-ovoid・M内のm2・
Mと素なm3が存在しないため、任意の3-ovoidとの定数重なり組合せからもm2/m4は
生じない。古典楕円ovoid1176個とも含む/素の関係はない。A非不変のm2,m4は別に存在する。

詳細・独立検証は
[実験 README](../experiments/w37-fmx96-invariant-20261226/README.md)。
