---
id: K3533
title: "Tracked a28 nonpartial tradeのconformal indecomposability: 192 single-load pointsが与える56 line-subset bits間の192 equalities graph G1はconnected（degree{6:8,7:48},55-edge spanning tree）→equality vectorは全0(empty)か全1(whole28)のみ。Nonempty proper subtrade k=1..27一切なし。OR-Tools CP-SAT・PySAT CaDiCaL・HiGHS MILP三者がk1..14全INFEASIBLE/UNSAT、extension15..27も同、controls k0/k28 OPTIMAL/SAT。K3390 incidence-connected indecomposabilityをconformal subtradeレベルへ強化"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- tracked a28 trade has no proper conformal subtrade
- a28 equality graph connected indecomposable
- only empty and full equal-incidence subsets of a28
relations:
- type: depends_on
  target: K3390
  note: "Tracked a28_trade A,R nonpartial genuine volume28 first seedless CP-SAT witness。既知のincidence support connected indecomposabilityを、任意subsets conformal subtrade非存在へ強化"
- type: related
  target: K3530
  note: "a28 genuine実例はpartial_spread false・nonpartial。K3530 restricted partial-spread S0-contained modelの範囲外。本項はその既知実例の代数的分解不能性"
- type: related
  target: K3517
  note: "Proper subtrade k<24が見つかればcapstone minimum24 conditionalと矛盾したが、全k1..27不可能。Min24と整合し新subtrade/witnessなし"
artifacts:
- path: research/experiments/w37-a28-subtrade-round30-20261227/README.md
  role: source
  note: "verdict NO_PROPER_SUBTRADE, three solvers statuses/timings, elementary connected G1 certificate, scope"
- path: research/experiments/w37-a28-subtrade-round30-20261227/REPORT.md
  role: source
  note: "詳細: canonical common.verify reproduction, incidence rows, G1 spanning tree/equality proof, CP-SAT/SAT/MILP corroboration, controls, scope"
- path: research/experiments/w37-a28-subtrade-round30-20261227/results/summary.json
  role: certificate
  note: "machine-readable NO_PROPER_SUBTRADE: CP-SAT primary k1..14 all INF/extension15..27 INF/controlsOPTIMAL; SAT allUNSAT; MILP allINFEASIBLE; G1 connected"
- path: research/experiments/w37-a28-subtrade-round30-20261227/results/connectivity_certificate.json
  role: proof
  note: "G1 56 vertices192edges degree{6:8,7:48}, BFS56/56, spanning_tree55 equalities each with point & line witness; only all-equal solutions"
- path: research/experiments/w37-a28-subtrade-round30-20261227/certify_connectivity.py
  role: verifier
  note: "independent clean-room geometry incidence graph connectivity/spanning-tree certificate"
- path: research/experiments/w37-a28-subtrade-round30-20261227/results/cpsat_results.json
  role: certificate
  note: "OR-Tools CP-SAT9.15 56 BoolVars/400eq/sum=k: k1..14 allINFEASIBLE0branches/conflicts,extension15..27 INF,controls0/28 OPTIMAL"
- path: research/experiments/w37-a28-subtrade-round30-20261227/results/sat_results.json
  role: certificate
  note: "PySAT Cadical195 direct CNF+totalizer: k1..14 allUNSAT,extension15..27 UNSAT,controls k0/k28 SAT"
- path: research/experiments/w37-a28-subtrade-round30-20261227/results/milp_results.json
  role: certificate
  note: "SciPy1.18/HiGHS 56 binaries402 eq rows: k1..14 allINFEASIBLE,extension15..27 INF,controls OPTIMAL verified integral incidence"
scope: "Tracked explicit a28 nonpartial trade (A,R各28 lines)内のsubsets A'⊆A,R'⊆R equal incidence subtradeのみ。全k1..27不存在をelementary connected equality graphで証明＋3 solver corroboration。他のa28 trades・a28 partial-spread restricted model(K3530)・一般a<24/新2cover/Y0非存在は対象外。"
evidence: |
  **(1) 対象とsubtrade条件**
  Tracked `a28_trade.json` A(->P),R(->N)各28本distinct/disjoint、
  incidence hist `{0:192,1:192,2:16}`同一、common.verify ok・nonpartial・
  indecomposable incidence-connected。Subtradeとはnonempty subsets
  A'⊆A,R'⊆Rで400点incidence vectorsが等しいもの。k=|A'|=|R'|。
  k>14ならcomplement (A\A',R\R')もequal incidence（元全体がequalなので）
  でsize28−k<14。よってk1..14不存在＋k28 whole/emptyのみでproper全size
  不存在が従う。三solverはk15..27も直接確認。
  
  **(2) Elementary connected-equality certificate**
  Incidence `(1,1)`の192単一load点p各々について、pを通るA-line a(p)と
  R-line r(p)は各唯1本。Subtrade selection bits x_A,y_Rでは点pの
  A' incidence=x_{a(p)}、R' incidence=y_{r(p)}。Equal incidence⇒
  **x_{a(p)}=y_{r(p)}** must hold all192 points。
  56 vertices（A28+R28）に192 equality edgesを張ったbipartite graph G1:
  - degree histogram `{6:8,7:48}`（sum384=2×192）。
  - BFS from A[0] reaches **56/56 vertices**、connected。
  - **55-edge spanning tree**をpoint/line witness付きで保存。
  Connected equalities⇒全56 subset bitsが同一値。よってall0（A'=R'=empty,k0）
  かall1（whole,k28）のみ。Nonempty proper subtrade k1..27一切なし。
  16 double-load points(inc2,2)の各等式は4 variables x_ai+x_aj=y_rk+y_rl
  だが、G1で全bits equalなので自動的に0=0/2=2に還元されることを
  verify_structure.logで全16確認（simplified equations16×(empty)=empty）。
  
  **(3) Three independent exact solvers corroboration**
  ```
    backend                                  k1..14               controls k0,k28       extension k15..27
    OR-Tools CP-SAT9.15 56bools400eq+sum=k   all INFEASIBLE       both OPTIMAL          all INFEASIBLE
       total0.0147s,0branches0conflicts      （aggregate1<=k<=14 INF,0.001s）
    PySAT CaDiCaL1.95 direct CNF+totalizer    all UNSAT0.0688s     both SAT(0/28)        all UNSAT
    SciPy1.18/HiGHS MILP56bin402eq            all INFEASIBLE0.105s both OPTIMAL/int    all INFEASIBLE
  ```
  No UNKNOWN/timeout/limit。Controls k0/k28 reconstructed verified equal incidence。
  Initial CP-SAT logging TypeError fixed; final summarize.pyが全statusと
  certificate assertions通過。
  
  **(4) 位置づけ・限界**
  K3390の既知a28 nonpartial tradeはincidence-connected component[56]で
  indecomposableとされていたが、本項はsubset selection bits上のconnected
  equality graphで **conformal subtrade非存在**を初等的に証明し3solver一致。
  新subtrade・新cover・新tradeは得られず、capstone min24 conditionalと整合
  （k<24 subtradeがもしあれば矛盾だったが0）。他のa28 trades・
  K3530 restricted partial-spread model（このa28実例はpartial_spreadfalseで
  範囲外）・一般trade分類は対象外。Tracked
  `w37-a28-subtrade-round30-20261227`152KB README/REPORT/results/source。
---

## 要約

Tracked既知a28 nonpartial trade（A,R各28本、incidence hist{0:192,1:192,2:16}）が
**conformally indecomposable**であることを証明しました。192個の単一load点が
与える `x_A=a? = y_R=r?` の192 equalitiesを56 line-selection bits上の
bipartite graph G1とすると、degree hist{6:8,7:48}・connected・55-edge
spanning tree。よって全bits equalで可能なsubtradeはempty(k0)とwhole(k28)のみ、
nonempty proper subtradeはk1..27一切存在しません。OR-Tools CP-SAT、
PySAT CaDiCaL、HiGHS MILPの三者がk1..14全INFEASIBLE/UNSAT、
extension15..27も同、controls k0/k28 OPTIMAL/SATで一致。新subtrade・
新trade・新coverなし、K3390の既知実例の構造強化であり最小24と整合します。
