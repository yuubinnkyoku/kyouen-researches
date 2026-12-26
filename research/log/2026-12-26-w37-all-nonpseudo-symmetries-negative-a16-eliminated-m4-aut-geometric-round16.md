# log: 全非pseudo素数位数symmetryを2coverから排除・a16 trade完全消去で一般下界a≥17 computational・高次m4 Aut888/888幾何実現 — 2026-12-26 round16

開始時 main be4794723e。round16新規は当初K3432–K3434としたが統合時originでK3432が他laneに使用済み・max3432まで先行していたため **K3435–K3437** へ再採番。
**K3435**（PGSp全非pseudo素数位数類の不変2cover
不存在→対称2coverはpseudo-involution B固定族に限る）、**K3436**（高次graph Aut
m4 covers22個の全888自己同型がPSp幾何実現・H不変2cover0）、**K3437**（a16
nonpartial全15正規化ケースを3ソルバ系UNSAT→a16不存在computational・一般下界a≥17）。
既存 **K3390** をround16結果で更新、**K3427** にround16固定Y0強化試行追記。
teammate/AIはcommitせずrootが独立検証・curate。

## 1. K3435: 非pseudo素数位数symmetry全滅 → 対称2coverはB固定族のみ

- Aut(W)=PGSp(4,7)、|Sp4(7)|素因数{2,3,5,7}。非自明stabilizerは素数位数元を持つ。
  Odd位数はinner PSp、outer cosetは偶数位数でouter projective involutionを含む。
- worker nondiag-symがinner order5唯一torus class、inner order7 unipotent4代表、
  outer split/nonsplit involution2類を明示行列で構成・分類。
- **inner order5**: Φ5 companion、orbits80全てsize5、fixed0。CP-SAT INFEASIBLE
  0.059秒、独立HiGHS status2 infeasible≤1.33秒。root独立30,000乱積も同一
  partitionのみ、CP-SAT INFEASIBLE0.127秒。
- **inner order7**:
  transvection[211] orbits{1:8,7:56}; [22]square-det{1:1,7:57};
  [22]nonsquare-det{1:15,7:55}; regular[4]{1:1,7:57}。全件CP-SAT INFEASIBLE
  ≤0.002秒、独立HiGHS status2≤0.01秒。f+7k=100→f≡2 mod7で3類は算術即死、
  [22]nonsquareはf=2,9可能だがfull incidence負。root独立30,000乱積でも
  cycle partitions3種だけ、15 related partitions全CP-SAT INFEASIBLE≤0.127秒。
  worker17,000乱積で[31]など他profile0。
- **outer PGSp projective involution**: PGSp/PSp指数2、odd order auto inner。
  - split type唯一類: g0=diag(1,1,6,6)=M1/2、M1=diag(2,2,5,5)、M2=diag(2,5,5,2)
    はSp conjugatorで conjugate。205 orbits={1:10,2:195}, fixedL10,fixedP16。
    固定点式が10個の固定line変数を連結等式グラフで全て同値に強制。rootが
    y=0/1全分岐solve: A(y0 INFEASIBLE55.99秒/127558conf,y1 0.14秒)、
    B(y0 INFEASIBLE62.56秒/219091conf,y1 0.30秒)。worker独立reduced CP-SATも
    M1 INFEASIBLE95.091秒(404061conf)、M2 INFEASIBLE122.584秒(494454conf)。
  - nonsplit type唯一類: M3=diag(A,A),A=[[1,3],[3,6]],M3²=3I nonsquare、linear12,
    proj2。225 orbits={1:50,2:175},fixedL50,fixedP0。200点対row各exactly-2-of-8。
    root CP-SAT INFEASIBLE0.02秒。worker generic reducedはUNKNOWN150.193秒、
    HiGHS full180秒timeout。したがってnonsplit負はroot CP-SATのみ、独立確認なし。
  - outer full-model HiGHS M1/M2/M3は180秒timeout UNKNOWN、独立確認にならず。
- inner order2: R splitはK3431 CP-SAT+HiGHS負、pseudo Bは正の既知B固定族≥8894。
  order3/6対角はK3427負。よって **非自明stabilizerを持つ2coverはpseudo-involution
  class B固定族に限る**（solver-reported、nonsplitは1実装）。既知B固定族は
  ≥8894明示（K3294）で全数未決、新非対称2coverは何も排除しない。固定Y0解が
  存在するなら非対称でなければならない。
- tracked `w37-nondiag-sym-round16-20261226`396KB scripts/REPORT/JSONs＋root独立
  evidence。root `scratch/lead-r16` logsをroot/へcurate。

## 2. K3436: 高次graph Aut m4 22個・888/888幾何実現、H不変2cover 0

- worker m4-aut-geometry: graph |Aut|≥12の明示m4 covers22個
  （r10only82高次20=r10order60 10個+r10order24 10個、r11new236 order24 2個 idx42,193）。
  全件exact m4 loads4、Python line/coloured bip Aut再計算がtracked C census一致。
- order60 10 masks/5pairs: H=A5、orders{1,2:15,3:20,5:24}。
  order24 12 masks/6pairs: H=S4、orders{1,2:9,3:8,4:6}。
- 各抽象自己同型から射影行列を再構成、**全888/888要素がF7-linear PGL**、
  全件M^T J M=λJ λ∈{1,2,4}平方→PSp up scalar→PGSp/GSp。行列unique、
  400点作用一致。exotic0、Stab_PGSp(C)=Aut_graph(C)=H厳密。
- 400直線上H-orbits: A5 14個 sizes{5:2,20:6,30:3,60:3}、Cは7orbits。
  S4 25個 sizes{2:1,6:1,8:7,12:4,24:12}、Cは12/13orbits。
- H全orbit和の不変2cover exact CP-SAT: **22/22 INFEASIBLE0sol**（A5≤0.019秒,
  S4≤0.081秒）。min L1 defect **22/22 OPTIMAL80**。A5全10 masksは2^14 orbit
  subsetsをbrute独立列挙でも0/最少80、defect subset直接再計算。S4はCP-SATのみ。
  A5はorder5、S4はorder3を含むのでK3435/K3427単元負と整合。
  部分群不変・任意非対称2coverは対象外。
- tracked `w37-m4-aut-geometry-round16-20261226`2.83MB README/REPORT/results
  summary/generators/high_order_geometry matrices/orbit results。

## 3. K3437: a16 trade完全消去→一般下界a≥17 computational

- worker trade-small16: round9 K3390からa≤23でk≤2、a16はmatching、n2≤3。
  partial n2=0 a16はround9既にUNSAT。残りnonpartial n2=1..3。
- 8 transvection symplectic Hのorbit certificate: points400,lines400,flags3200,
  ordered A-pairs22400,全336000 local configurationsがsize67200の5 orbits。
  正規化p0=0,A={line0,line1},R-pair reps5={2,3},{2,4},{2,6},{2,7},{4,6}。
  n2=1..3×5=15 casesで全数。
- Compact model: 98 Pc+98 Nc候補線、14 r-points各7Pc/0Nc、14 a-points dual、
  343 nonfixed points各2Pc/2Ncのequality p1+p2=n1+n2、n2≥2はx_q=p1p2と
  matching cap Σline x≤1、Σx=n2−1。必要十分、二独立builder assertion、
  full geometry verifier用意。
- **CP-SAT15/15 INFEASIBLE** wall0.063–0.166秒 conflicts0/branches0
  （presolve/probing）、RSS85–88MB、timeoutなし。
  **独立CaDiCaL153 15/15 UNSAT**0.026–0.143秒、DRAT proof logs15本
  337,207bytes保存（**drat-trim未外部検証**）。
  **独立Glucose4 15/15 UNSAT**0.012–0.036秒。Kissat404はcrash除外。
  Guard selftest外部kill成功、runawayなし。
- round9 partial a16 UNSATと合わせ **a16 trade不存在computational**、
  **一般下界a≥17 computational**（厳密組合せ下界a≥15は不変）。
  未決一般a17..23、partial a20..23。a17未実行。新2cover/Y0非存在は意味しない。
- tracked `w37-trade-small-round16-20261226`522KB README/REPORT/output54JSON/
  symmetry certificate/proofs15。K3390を新下界で更新。

## 4. 固定Y0・AI・容量

- worker y0-sat16: tracked gsp orbit histogramからStab_GSp(Y0)明示16元を抽出監査
  （orders{1:1,2:9,4:2,8:4}、点在25orbits全size16 semiregular、freeline orbits
  16/5/1個）。32bit lex-min exact symmetry breaking480aux/2820節を3,000乱assign
  と500軌道で監査。full-instance SB arms＋plain cube最大10同時を805秒（総CPU
  5,691秒）。10 running TIMEOUT=UNKNOWN、cad300 seeded1件crash、14未起動。
  **SAT0/UNSAT0/witness0/proof0**。固定Y0は依然bounded UNKNOWN。K3427追記。
  tracked `w37-y0-sat-round16-20261226`245KB。
- AI round16: Muse46.68秒296語初回成功。DeepSeek V4.1 Flash plainは220.5秒で
  timeout kill、text event0、1回のみ・retryなし（数学的負でなくtransport timeout）。
  提案は非toral部分群、flock hemisystems、Terwilliger SDP、canonical augmentation。
  非toralは幾何A5/S4不変2cover0をK3436で実施、他は未実行。tracked
  `w37-ai-scouting-round16-20261226`21.6KB。
- 正の新知見: a16完全消去でtrade下界前進、高次m4 Autの完全幾何実現。負の新知見:
  全非pseudo対称類の2cover不存在で対称解はB固定族に限定。
  新2cover orbit・非対称2cover・固定Y0・a17..23・B固定族全数は未決。
- 全solver/worker停止、scratch/cache削除、K3435/33/34・K3390/K3427 validate後
  commit/push。
