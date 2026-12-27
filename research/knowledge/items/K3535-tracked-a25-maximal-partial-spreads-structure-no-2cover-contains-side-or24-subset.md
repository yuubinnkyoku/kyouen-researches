---
id: K3535
title: "Tracked a25 trade全8 sidesの構造と2cover包含不能: 各sideは25-line maximal partial spread（support S200点, skew candidate0）、全400直線がSと≥2点で交わりS内full linesはP∪N50本のみ・二つの25-line resolutionはP,Nだけ。P,Nはspread/ovoid/hemisystem/m-ovoidでない。Stab(hint P)=Stab(hint N)=D25 order50 in PSp。Any100-line2coverがfull sideを含む残余系は全8 sides CP-SAT+HiGHS両engine INFEASIBLE→PGSp像含め不存在。Hint sidesは24-subsetも包含不能→overlap≤23、known attain19/17。新cover0"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all tracked a25 sides maximal partial spreads with D25 stabilizer
- no 2cover contains a25 side or 24 subset of hint sides
- a25 trade structural no-new-2cover negative
relations:
- type: depends_on
  target: K3390
  note: "Tracked known a25 genuine partial-spread trade（round5 hint P,NとT0/T1/T2）の構造解析。新規coverなし、既知a25を起点とする2cover構成のnegative"
- type: related
  target: K3517
  note: "Minimum trade a24 conditional computational。a25 sidesの2cover包含不能は新2cover非存在ではなくこれら8 sides限定。Any proper subtrade<24の可能性は別K3533"
- type: related
  target: K3536
  note: "全spread1176・spread-decomposable2cover0。本項はa25 maximal partial spreads側からの別no-new-2cover negative。一般non-decomposable2coverは存在しうる"
artifacts:
- path: research/experiments/w37-a25-structure-round30-20261227/README.md
  role: source
  note: "全8 sides maximal/D25/no2cover contains full side・hint24-subset不能/known overlap/residual mod/limits"
- path: research/experiments/w37-a25-structure-round30-20261227/REPORT.md
  role: source
  note: "詳細: support blocking set、line intersection spectra、P-N graph spectrum、D25 lift proof、CP-SAT/HiGHS残余model statuses、near-containment/known overlaps、limits"
- path: research/experiments/w37-a25-structure-round30-20261227/results/summary.json
  role: certificate
  note: "compact verdict new2coverfalse: a25 sides spectra/candidates0,bip graphs,D25 lifts50,known overlap,all8 two_cover CP-SAT&HiGHS INF,near24 hint INF,modular rank225"
- path: research/experiments/w37-a25-structure-round30-20261227/results/analysis.json
  role: data
  note: "full side arrays, line spectra, bip graph invariants,known10080 overlap hists,containment"
- path: research/experiments/w37-a25-structure-round30-20261227/results/milp_crosscheck.json
  role: certificate
  note: "SciPy/HiGHS MILP all8 sides residual 100-line2cover load system INFEASIBLE status2"
- path: research/experiments/w37-a25-structure-round30-20261227/results/stabilizer_hint.json
  role: certificate
  note: "50 graph autos all lifted unique projective symplectic similitudes,multiplayer squares,orders,C25 regular,P/N/support transitive,D25"
- path: research/experiments/w37-a25-structure-round30-20261227/lift_aut.py
  role: verifier
  note: "GraphMatcher color-preserving auts and geometric lift verification"
- path: research/experiments/w37-a25-structure-round30-20261227/cpsat_extend.py
  role: solver
  note: "exact residual100-line2cover containment CP-SAT per side"
- path: research/experiments/w37-a25-structure-round30-20261227/crosscheck_milp.py
  role: verifier
  note: "independent HiGHS MILP crosscheck all8 residual systems"
scope: "Tracked a25 hint P,NとT0/T1/T2計8 sidesの構造、およびこれらのfull side/hint24-subsetを固定包含する100-line2cover existence probesのみ。新2cover候補は得られず。All2cover/固定Y0/newtrade非存在の証明でなく、他のpartial spreads/images一般・normalizer全体の完全分類・T2 Aut次数・near23は未決/未主張。"
evidence: |
  **(1) 8 sides= maximal partial spreads size25**
  Sides: hint_P/hint_N（tracked a25 hint）＋T0_P/N,T1_P/N,T2_P/N計8。
  各25 skew lines、point loads hist`{0:200,1:200}`、support S size200。
  **skew completion candidate lines=0**（maximal partial spreads size25）。
  より強く全400linesがSと少なくとも2点で交わる。Exact line×S
  intersection-size spectrum：
  - TypeA: hint_P/N,T0_P/N,T1_P/N → `{2:75,3:150,4:50,5:50,6:25,8:50}`。
  - TypeB: T2_P/N → `{2:100,3:100,4:50,5:100,8:50}`。
  S内に完全に含まれるfull linesはちょうど**50本=P∪N**、Sの25-line
  resolutionsはP,Nの2つのみ（各side skew completion0と整合）。
  Sはnon-uniform 2-fold blocking set、complement Tは200点（150でない）で
  full lineを含まない。P/Nは50-line spreadでも50点ovoidでもhemisystem/m-ovoid
  でもない（supportのline intersection非一定、25点でない等）。
  
  **(2) P–N incidence graph**
  25+25 vertices、200 simple edges、両側8-regular、connected、girth4。
  - TypeA hint/T0/T1: P-pair common-N-neighbour hist
    `{0:25,1:25,2:125,3:75,4:50}`、4-cycles650、spectrum ±8 once＋
    他の固有値全てmultiplicity2。
  - TypeB T2: `{1:50,2:150,3:50,4:50}`、4-cycles600、±8 once＋
    12 other ± pairs each mult4。
  いずれもGQ incidence graphでない。
  
  **(3) Stabilizer・symmetry**
  Normalized hint P,Nについて exact `Stab(P)=Stab(N)=D25` order50 inside
  PSp(4,7)。理由：P∪NがS内full lines全体50本なので、gがPを保てばSを保ち
  Nも保つ。Color-preserving graph autos全50（NetworkX GraphMatcher complete、
  30.75秒）がunique projective symplectic similitudeへ全件lift。
  Multipliers `{1:15,2:22,4:13}`（全てF7*の平方）、projective orders
  `{1:1,2:25,5:4,25:20}`、P/N/全200 support points上transitive、C25 regular
  per side。T0/T1はp5 invariant≥C5、T0/T1 graph Aut50はhintとのtracked
  isomorphismから。T2 Aut enumerationはlead wrapで停止、次数主張なし。
  
  **(4) No 100-line2cover contains any full side（decisive bounded exact negative）**
  各side S_iを固定包含する100-line2cover（各点load2）の残余exact load system：
  **全8 sidesがOR-Tools CP-SAT INFEASIBLE**（1.51–5.06秒、conflicts≤29,864）、
  かつ独立**SciPy/HiGHS MILPも全8 INFEASIBLE status2**（6.34–23.31秒）。
  Timeout/UNKNOWN0。よってどのsideも如何なる100-line2coverにも含まれない。
  PGSp/Sp collineationで移送しても同様：g(S_i)を含むcoverがあればg^-1で
  S_iを含むcoverへ戻り矛盾。**これら8 sidesの全共変像は如何なる2cover
  （known/unknown）にもcontainedされない**。
  P∪N cannot extend at all（human proof）：load2 on S/0 onT、remaining全lineが
  Sと≥2点交わるので1本追加でS load≥3。50linesではincidences400のみで
  2cover必要800に不足。
  
  **(5) Near containment・known10080 overlaps**
  Hint_P line0を除く24本固定、Hint_N line7を除く24本固定：
  CP-SAT residual **INFEASIBLE**（8.93秒/conflicts296、10.14秒/conflicts341、
  tlimit30）。D25は各side上transitiveなのでomitted-line選択は全て同値。
  よって**如何なる2coverもhint_P/hint_Nの任意の24-subsetを含めない**
  ⇒hint sidesとのoverlap≤23。Known10080最大overlapはhint_P19・hint_N17で
  達成。60秒max-overlap probeはFEASIBLE19・bound25止まりでexact maxは
  UNKNOWN[19,23]。
  Known10080全件再照合load2、side overlap maxima：
  hint_P19,hint_N17,T0_P18,T0_N18,T1_P17,T1_N16,T2_P17,T2_N18。
  All8 sides full containment0、P∪N containment0。Union overlap ranges
  hint3–22,T0 3–22,T1 4–20,T2 3–21で全known coverがunionと交わる。
  
  **(6) Residual linear consistency・no new cover**
  CP-SAT/HiGHS残余系はF2,3,5,7,11,13でlinear consistent（free/augmented
  rankとも225）、infeasibilityはintegral/binaryでmodular-linear obstruction
  でない。Bounded optional near23 probeとT2自動同型はwrap時停止し結果主張なし。
  新2cover・新explicit cover0、spwalk membership不要。Solver-status two engines
  evidenceでDRAT/LRAT proofなし。Scope tracked8 sides/literal10080のみ。
  Tracked `w37-a25-structure-round30-20261227`430KB README/REPORT/results/
  scripts/logs。
---

## 要約

Tracked a25 partial-spread tradeの全8 sides（hint P,N＋T0/T1/T2）を構造解析
しました。各sideは25 skew linesで200点supportを各1回覆い、skew completion
candidate0のmaximal partial spread。全400linesがsupport Sと≥2点交わり、
S内のfull linesはP∪N50本だけ、Sの25-line resolutionsはP,Nのみでした。
P–N graphは8-regular25+25,200edges,girth4でGQ incidenceでなく、normalized
hintのstabilizerはPSp内D25 order50、全graph autosがgeometricにliftし
transitive。決定的negativeとして、**8 sidesのいずれをfull containedする
100-line2coverも存在しない**（CP-SAT＋HiGHS MILP全8 INFEASIBLE）、
PGSp/Sp像も同様。Hint_P/Nは任意の24-subsetすらも如何なる2coverに含まれず
overlap≤23（known最大19/17）。新cover0で、PGSp像を含むこれら8 sides限定の
構造・構成negativeです。
