---
id: K3578
title: "**C4-free 2-coverは存在しない**：PSp-transitive C5 anchor (0,7,301,58,8)を含むtriangle-free/load2/C4-free coverのexact CNF（340 free vars, 539,035 clauses）が13 SAT solvers全UNSAT、CaDiCaL103 DRAT proof117,334 linesを独立drat-trim `s VERIFIED`（27.586秒,RAT core0）。Independent second encoding v0–v4も12/12 UNSAT（72–184秒）。K3571のC5 orbit transitivityとMoore boundより **任意の2-coverはinduced C4を含む**。よって全2-cover classificationは固定C4 anchor **一つ**のcompletion enumerationへ完全還元され、既知六軌道conditional known completions=37,296。C4-free branch/第七orbitがC4-freeである可能性を排除。既知六軌道外の新orbitは必ずC4を含むのでC4 anchor enumerationに現れる"
kind: proposition
status: proved
topics: [geometry, verification, search-methods]
aliases:
- no C4-free 2cover anchored C5 CNF UNSAT DRAT verified
- every 2cover contains induced C4 single anchor completeness reduction
- thirteen SAT solvers UNSAT anchored C5 exclusive neighbor
- C4 anchor37,296 sole completeness target
relations:
- type: extends
  target: K3571
  note: "K3571: every2cover triangle-free8regular100 contains inducedC4 orC5; C5 all one PSp orbit (stab5), C4 all one orbit (stab144).本項がC5 anchor C4-free branchをUNSAT証明→C5 anchor不要、全2cover必ずC4を含む。Classificationは固定C4 anchor一つのexhaustive completionへ完全還元。C5 anchor conditional6260はもはや completenessに不要"
- type: depends_on
  target: K3566
  note: "Known six orbits all covers have C4 counts412(O1/O2),292(O3/O5),342(O4/O6)>0. Any C4-free cover would be outside six=new seventh orbit; none exists. Known conditional fixed-C4 completions sum37296"
- type: related
  target: K3290
  note: "Y0 etc actual geometry; C4-free impossibility eliminates any hypothetical alternative orbit avoiding C4 but leaves outside-six C4-containing orbits possible (must be detected by anchored C4 enumeration)"
- type: related
  target: K3574
  note: "DRAT target12 routine proof technology; new CNF here is cover-level SAT, not partial-spread trade tuples. Proof independently verified same tracked drat-trim line."
- type: related
  target: K3582
  note: "Round41 K3582 explicit known-six anchored census286 H-orbits raw37296 all valid. Known part now constructive; outside-known absence still needs SAT outside-known decision"
artifacts:
- path: research/experiments/w37-c5-sieve-round39-20261227/REPORT.md
  role: source
  note: "Final worker report: anchored theorem unconditional;13 solvers;DRAT exit0 s VERIFIED; independent ordered clause-list regeneration; corrected level1 exhaustive166796; global scope caveat uses K3571 C5 transitivity+Moore"
- path: research/experiments/w37-c5-sieve-round39-20261227/results_summary.json
  role: certificate
  note: "Machine rollup decisive anchored negative, proof hash/verification, geometry/sieve/level1 stats"
- path: research/experiments/w37-c5-sieve-round39-20261227/valid_S35_examples.json
  role: data
  note: "Correct valid S35 examples from corrected CP-SAT after root incidence-orientation bug exposed; illustrative only"
- path: research/experiments/w37-c5-sieve-round39-20261227/common.py
  role: verifier
  note: "Cleanroom lines400/adjacency, anchor [0,7,301,58,8], saturated SAT, ALLOWED365 partition E155/MULTI25/F0 185; exact load/C4 checks"
- path: research/experiments/w37-c5-sieve-round39-20261227/build_full_cnf.py
  role: verifier
  note: "Exact CNF builder: V=anchor5+E155+F0=345, free340; 30 exclusive groups exactlyone; Q365 nonanchor points exact2; all inducedC4 in V with anchor negatives simplified; outputs539035 clauses"
- path: research/experiments/w37-c5-sieve-round39-20261227/full_cnf_meta.json
  role: certificate
  note: "CNF metadata nvars340,nclauses539035,kinds group_amo325,group_alo30,q_amo2 13405,q_alo2 2565,c4 522710; q_degrees6:70,7:215,8:80; free_lines"
- path: research/experiments/w37-c5-sieve-round39-20261227/cnf_full_anchor.sha256
  role: certificate
  note: "SHA256 c9e368deef95f9488952ec98c3073bf1c9dec0cbce4d44e996b7b4c57a8ba4d3 of 11,023,801-byte cnf_full_anchor.cnf (body scratch deleted after proof)"
- path: research/experiments/w37-c5-sieve-round39-20261227/sat_results/cadical103_s11.log
  role: certificate
  note: "Representative log; all13 files sat_results/*.log UNSAT on full_cnf_anchor.cnf: MiniSat22 32.577s,Glucose42 50.021,MapleSat3 58.865,Glucose4 59.953,CaDiCaL103 70.007,CaDiCaL300 73.725,CaDiCaL153 75.356,CaDiCaL195 seed17 77.692,MapleChrono 77.807,CaDiCaL195 seed0 85.571,MergeSat3 114.789,Lingeling148.089,MapleCM181.218; 0SAT/0timeout"
- path: research/experiments/w37-c5-sieve-round39-20261227/proof_worker.py
  role: solver
  note: "PySAT Cadical103 proof-logging run on cnf_full_anchor.cnf"
- path: research/experiments/w37-c5-sieve-round39-20261227/proof_cadical103.json
  role: certificate
  note: "CaDiCaL103 UNSAT proof stats: proof_lines117334,bytes5034149,65.99s,restarts627,conflicts52270,decisions57485,propagations2940964"
- path: research/experiments/w37-c5-sieve-round39-20261227/proof_cadical103.drat
  role: certificate
  note: "Independent DRAT proof 5,034,149 bytes SHA256 ead45ebbbf62d860755225558755c7a438f7ede0c169c292c21adfadba4bc6a6; drat-trim s VERIFIED"
- path: research/experiments/w37-c5-sieve-round39-20261227/drat_verify_tail.txt
  role: log
  note: "Tracked drat-trim tail: 35073/539035 clauses core;42949/52798 lemmas core using1519034 resolution steps;0 RAT lemmas core;27399 redundant literals;s VERIFIED;verification27.586s"
- path: research/experiments/w37-c5-sieve-round39-20261227/exhaustive_S35_audit.json
  role: data
  note: "Corrected CP-SAT level1 census166796 valid S35, max static available residual65 tested all20 intersections; supplementary, not needed for UNSAT theorem"
- path: research/experiments/w37-c4free-sat2-round39-20261227/summary.json
  role: certificate
  note: "Independent second reduced encoding UNSAT: v0 340vars539035clauses SHA967799…,v1/v2/v3/v4 hardened up to66649vars759905clauses;12/12 completed workers UNSAT72.223–215.061s,0timeout/0SAT; CaDiCaL195x5,CaDiCaL300x3,Glucose42random,MergeSat3x2,MapleChrono; global inference"
- path: research/experiments/w37-c4free-sat2-round39-20261227/REPORT.md
  role: source
  note: "Independent reconstruction/encoding variants/solvers/UNSAT confirmation and scope"
- path: research/experiments/w37-c4free-sat2-round39-20261227/build_hardened.py
  role: verifier
  note: "Independent CNF builder v0–v4 from anchor units and UP"
scope: "Exact finite geometry reduction K3571 triangle-free/Moore/single C5 orbit plus cover-level SAT. C4-free 2covers globally impossible conditional on tracked geometry, K3571 PSp transitivity on induced C5, CNF exactness audited/builder and proof checker trust. CaDiCaL103 UNSAT proof drat-trim VERIFIED exit0 (worker report), 13 solvers agree; independent second encoding12/12 UNSAT. Does NOT prove every C4-containing cover lies in known six: outside-six C4-containing orbits remain possible until exhaustive fixed-C4 anchor enumeration yields exactly37296 all known. Does NOT prove E0/asymmetric nonexistence outside known union. Lean not used."
evidence: |
  **(1) Reduction to anchored-C4-free impossibility**
  K3571 exact finite geometry：
  - Any2-cover selected-line graph is triangle-free8regular100. Moore bound
    girth≥6 needs≥114⇒contains inducedC4 orC5.
  - All inducedC5 form ONE PSp(4,7) orbit size27,659,520 (stab5). So any
    C4-free cover Z has some inducedC5; some g∈PSp sends it to fixed anchor
    C5=(0,7,301,58,8). C4-free property PSp-invariant. Hence existence of any
    C4-free cover⇔ existence of a C4-free2cover containing this anchor.
  C4-free cover would be outside known six because every known cover has
  C4 count412/292/342>0 (K3571,K3566). It would be a seventh orbit candidate.
  
  **(2) Exact anchored C4-free CNF**
  Cleanroom W(3,7): points/lines400, adjacency degree56, edges11200,
  triangles22400 all concurrent. Anchor cyclic(0,7,301,58,8). Its5 consecutive
  intersection points SAT=[0,103,260,8,1] already load2; any additional line
  through SAT impossible.
  - ALLOWED=lines outside anchor avoiding SAT points:365.
  - UNION_E=155 lines adjacent to exactly one anchor vertex, partitioned into30
    anchor-point groups (six per anchor vertex) sizes5/6; each group exactly one
    (anchor line needs6 other lines at its6 nonsaturated points, load2).
  - MULTI=25 lines adjacent to≥2 anchor vertices: impossible (through saturated
    point or C4 with anchor path), fixedfalse.
  - F0=185 lines adjacent to no anchor and avoiding SAT points.
  - V=anchor5+E155+F0185=345 potential selected lines; **free variables340**
    (E+F0), anchor fixedtrue, other55 fixedfalse.
  CNF clauses total **539,035**：
  - `group_amo`325 + `group_alo`30: each E group exactly one ⇒ E selected30.
  - Qpts = points on no anchor line =365. `q_amo2`13,405 triple-neg AMO +
    `q_alo2`2,565 (omission clauses) exact2 incidence from free lines at every
    Q point. Incident candidate degree distribution6:70,7:215,8:80.
  - `c4`522,710: every inducedC4 among V gets four-negative clause; anchor
    literals true removed, leaving negatives on free lines. Quads involving
    fixedfalse lines auto-satisfied hence omitted.
  Every anchor point either SAT(already2,forbidden extras) or gets anchor1+one
  group line=2; every Q point gets2. Total loads2 all400⇒triangle-free
  (all triangles concurrent pencils). C4 clauses forbid every selected C4 among
  V; all selected vertices⊂V. Thus models⇔C4-free2covers containing anchor.
  Root independently audited builder/common/meta; `c4_induced_in` counts
  opposite-pair quads twice and asserts unique half, yielding522,710.
  CNF SHA256 `c9e368deef95f9488952ec98c3073bf1c9dec0cbce4d44e996b7b4c57a8ba4d3`、
  11,023,801 bytes.
  
  **(3) 13 independent SAT solvers all UNSAT**
  ```
    solver             time(s)   result
    MiniSat22           32.577   UNSAT
    Glucose42           50.021   UNSAT
    MapleSat3           58.865   UNSAT
    Glucose4            59.953   UNSAT
    CaDiCaL103          70.007   UNSAT
    CaDiCaL300          73.725   UNSAT
    CaDiCaL153          75.356   UNSAT
    CaDiCaL195(seed17)  77.692   UNSAT
    MapleChrono         77.807   UNSAT
    CaDiCaL195(seed0)   85.571   UNSAT
    MergeSat3          114.789   UNSAT
    Lingeling           148.089   UNSAT
    MapleCM            181.218   UNSAT
  ```
  全13/13 UNSAT、SAT0・timeout0。SAT solver status evidence単独でも強いが、
  下記独立proof verificationあり。
  
  **(4) DRAT proof generation and independent drat-trim verification**
  PySAT Cadical103 `with_proof=True` on exact CNF：
  - UNSAT、proof **117,334 lines／5,034,149 bytes**、proof logging elapsed65.99秒、
    restarts627,conflicts52,270,decisions57,485,propagations2,940,964。
  - SHA256 `ead45ebbbf62d860755225558755c7a438f7ede0c169c292c21adfadba4bc6a6`。
  - Tracked drat-trim（vendor source compiled locally）:
    core clauses35,073 of539,035、core lemmas42,949 of52,798 using
    **1,519,034 resolution steps**、**RAT lemmas in core0**、redundant core
    literals27,399、**`s VERIFIED`**、verification time**27.586秒**。
  Proof body tracked5.03MB (compact relative). DRAT UNSAT certificate conditional
  on exact CNF builder audited and trusted CaDiCaL/drat-trim, not Lean.
  
  **(5) Independent second encoding confirmation（c4free-sat2-39）**
  Separate worker rebuilt reduced CNF from anchor unit propagation independently：
  v0 nv340,nclauses539,035,SHA96779953…; hardened variants v1 anchorE_i totalizer
  nv890/clauses540,540、v2 degree nv63,635/clauses727,950、v3 nv64,185/clauses
  729,455、v4 global|U|95 nv66,649/clauses759,905。Portfolio **12/12 completed
  solvers UNSAT**, times72.223–215.061秒,0timeout,0SAT (CaDiCaL195×5,
  CaDiCaL300×3,Glucose42 random,MergeSat3×2,MapleChrono across v0–v4).
  Independent builder+encoding agreement。All12 workers exited rc0/WAVE_DONE。
  This worker saved no DRAT itself; strengthened UNSAT corroborates c5-sieve
  full-CNF UNSAT and independent DRAT verification.
  
  **(6) Conclusion・limits**
  No C4-free2cover, so **every2cover contains inducedC4**. K3571's "C4 orC5"
  becomes **C4 mandatory**. Therefore:
  - C5 anchored completion enumeration（known conditional6260）is no longer
    needed for completeness.
  - All2cover classification/completeness reduces to **exhaustive enumeration of
    completions of ONE fixed inducedC4 anchor**. Conditional known six target
    remains **37,296**（O1/O2 3708 each,O3/O5 2628 each,O4/O6 12,312 each）。
    Any outside-six orbit must contain C4, so contributes additional anchored
    completions beyond37,296 and would appear in that enumeration.
  - Round38 naive C4 DFS118/37296 and symmetry work still insufficient；exact
    exhaustive C4 anchor count not yet achieved. Outside-six C4-containing
    orbits, asymmetric covers, Y0-disjoint E0 outside known six are NOT ruled out
    by C4-free impossibility. Only C4-free branch eliminated.
  - c5 corrected exhaustive CP-SAT level1 enumeration OPTIMAL461.33秒：
    **166,796 valid S35**、static availability max65（20件at65,20件at64）。
    All20 availability-65 cases forced to take all65 candidates fail loads/C4
    （loads{0:7,1:104,2:192,3:77,4:19,5:1} with3294 C4s or other similar2990+
    zeroav60/66）。This is supplementary direct combinatorial check agreeing with
    UNSAT; proof itself does not rely on it。Root's earlier S35 attempts used
    wrong incidence orientation and are invalid, documented in c5 report;
    excluded from all evidence.
  Tracked `w37-c5-sieve-round39-20261227`（scripts/meta/proof13MB? incl proof5MB）,
  `w37-c4free-sat2-round39-20261227`（REPORT/summary/results93KB）。
---

## 要約

**C4-freeな2-coverは存在しません。** C4-free coverは必ずinduced C5を含み、
PSpがC5全体に推移的（K3571: 27,659,520が単一orbit）なので、固定C5 anchor
`(0,7,301,58,8)`を含む場合に帰着。Cleanroom geometryから340 free lines・
539,035 clausesのexact CNFを構築し、**13独立SAT solvers全UNSAT**。
CaDiCaL103の117,334行・5,034,149B DRAT proofを独立drat-trimが
**`s VERIFIED`（27.586秒、RAT core0、1,519,034 resolution steps）**。
独立再構築したsecond encoding v0–v4でも**12/12 solvers UNSAT**。
したがって全2-coverは**必ずinduced C4を含み**、C5 anchorは不要、分類は
**固定C4 anchor一つ**のexhaustive completion enumerationへ完全還元されました。
既知六軌道conditional known completionsは**37,296**。Naive C4 DFSはまだ
118/37,296のみで、全数enumeration・六軌道外C4含有orbit/asymmetric/E0非存在は
未解決です。ただしC4-free第七orbitの可能性は消えました。
