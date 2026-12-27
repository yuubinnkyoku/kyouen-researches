---
id: K3571
title: "2-coverの選択100直線collinearity graphは8-regular triangle-free：W(3,7) line graphはdegree56・triangle22,400全てconcurrent pencil、coverはload2なのでtriangleなし。Moore bound（girth≥6の8-regularは≥114頂点）より必ずinduced C4またはC5を含む。Exact全数：induced C4=960,400が **一つのPSp orbit**（stabilizer order144）、induced C5=27,659,520が **一つのPSp orbit**（stabilizer order5）。したがって全2-coverは高々2つのPSp cycle orbitのanchorで覆える。Per-cover cycle数はorbit不変：O1/O2 C4=412,C5=1488; O3/O5 C4=292,C5=1712; O4/O6 C4=342,C5=1704。Fixed anchor completionの既知六軌道conditional予測 **C4全37,296**（O1/O2 3708各,O3/O5 2628各,O4/O6 12,312各）、**C5全6,260**（465各,535各,2130各）。Bounded CP-SATはC4/C5ともUNKNOWN30秒・model0、valid-hint固定controlのみOPTIMAL0.02秒。全数anchor enumerationは未完了、outside-six候補0・分類未達。round38: naive C4 backtracking118/37296 emitted all既知・~4.4M nodes/solでexhaustive infeasible、C5 bounded14 all既知、C4-free direct SAT portfolio全timeout/UNKNOWN・SAT/UNSATなし。Round39 K3578: anchored C5 C4-free CNFを13 solvers UNSAT・CaDiCaL DRATをdrat-trim `s VERIFIED`・独立second encoding12/12 UNSAT→**C4-free2cover不存在、全2coverはinduced C4を必ず含む**。C5 anchor不要、固定C4 anchor一つへ完全還元。K3576: H order144 explicit・nonfree"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- induced C4 C5 unique PSp orbit two anchors all 2covers
- line collinearity graph triangle-free Moore bound cover cycle reduction
- conditional anchored completions 37296 C4 and 6260 C5
relations:
- type: related
  target: K3566
  note: "Six known PSp orbits sizes/profile. Per-cover C4/C5 counts constant by orbit; transitivity yields conditional known completion numbers37,296/6,260. If exhaustive anchor enumeration exceeds these excess is outside known six (potential seventh orbit)"
- type: related
  target: K3567
  note: "Independent exact Boolean e2 lift of 2covers. Cycle anchor residual CP-SAT alternative structural route toward completeness; bounded attempts only, no all-solution count"
- type: related
  target: K3536
  note: "Global spreads1176 no spread-decomposable2cover. Cycle structure selected-line graph triangle-free8regular different invariant; C4/C5 presence not spread decomposition"
- type: related
  target: K3578
  note: "Round39 decisive: anchored C5 C4-free exact CNF UNSAT13solvers+DRAT verified+independent12/12 UNSAT→no C4-free2cover. Every2cover contains inducedC4, C5 anchor unnecessary; classification reduces solely to fixed C4 anchor enumeration target37296"
- type: related
  target: K3581
  note: "Round40 K3581 H-orbit-blocking ALLSAT partial: baseline87 H-orbits raw12132 + c4sat3 new O6 + c4canon1 new O1 =91 distinct H-orbits raw12708=34.073% of conditional37296 all known. UNSAT/exact total not reached; remaining24588 raw"
artifacts:
- path: research/experiments/w37-cycle-anchor-round37-20261227/REPORT.md
  role: source
  note: "Final report triangle-free proof, cycle exact counts/PSp orbit closures, per-cover invariant counts, conditional completion targets, solver pilots/controls/limits"
- path: research/experiments/w37-cycle-anchor-round37-20261227/summary.json
  role: certificate
  note: "Geometry degree56 triangles22400 allconcurrent; C4 count960400 PSp orbit one stab144; C5 count27659520 one orbit stab5; per_cover_by_orbit412/1488,292/1712,342/1704; predicted completions C4total37296,C5total6260; pilots UNKNOWN/fixed-hintcontrol only"
- path: research/experiments/w37-cycle-anchor-round37-20261227/phase1_counts.json
  role: certificate
  note: "Exact cycle counts tri_total22400 tri_nonconcurrent0 known10080 triangle hist{0:10080}; c4=960400 unique;c5=27659520 unique"
- path: research/experiments/w37-cycle-anchor-round37-20261227/orbit_c5.log
  role: log
  note: "C5 generator BFS closure visited27659520 one orbit; C4 one orbit closure verified worker final"
- path: research/experiments/w37-cycle-anchor-round37-20261227/count_cycles.cpp
  role: solver
  note: "Exact C++ induced cycle enumeration"
- path: research/experiments/w37-cycle-anchor-round37-20261227/orbit_bfs.cpp
  role: solver
  note: "Generator closure on C4/C5 tuples confirming single orbit each"
- path: research/experiments/w37-cycle-anchor-round37-20261227/solve_anchor.py
  role: solver
  note: "Anchored CP-SAT exact residual model with optional complete known-cover hints; free/hinted30s UNKNOWN0 models"
- path: research/experiments/w37-cycle-anchor-round37-20261227/sat_test.py
  role: verifier
  note: "Fixed valid hint returns OPTIMAL one model equal hint; encoding control only"
- path: research/experiments/w37-cycle-anchor-round37-20261227/res_c4_test.json
  role: log
  note: "Free C4 anchor30s UNKNOWN0 models"
- path: research/experiments/w37-cycle-anchor-round37-20261227/res_c5_test.json
  role: log
  note: "Free C5 anchor30s UNKNOWN0 models"
- path: research/experiments/w37-cycle-anchor-round37-20261227/res_c4_hinttest.json
  role: log
  note: "Hinted C4 anchor30s UNKNOWN0 models"
- path: research/experiments/w37-cycle-anchor-round37-20261227/res_c5_hinttest.json
  role: log
  note: "Hinted C5 anchor30s UNKNOWN0 models"
- path: research/experiments/w37-c4-anchor-round37-20261227/c4_per_orbit.json
  role: certificate
  note: "Independent clean-room C4 counts on literal known10080 samples: O1/O2 all412 (1512 each), O3/O5 all292 (1512 each), O4/O6 all342 (2016 each), confirming orbit-invariant C4 counts"
- path: research/experiments/w37-c4-anchor-round37-20261227/anchor_stats.json
  role: data
  note: "Independent clean-room anchored C4 residual: anchor [0,7,329,16] inside Y0, saturated points,372 candidates,96 residual lines, demands"
- path: research/experiments/w37-c4-anchor-round37-20261227/enum_c4.cpp
  role: solver
  note: "Exploratory independent propagation backtracker. Earlier zero-solution runs invalid: truncated aval memcpy then stale rem within a forcing pass; fixed restart propagation immediately found first valid Y0 solution depth19 nodes207. Process killed at final stop after nodes911984 sol1; no exhaustive count/orbit breakdown, not used as completeness result"
- path: research/experiments/w37-c4-anchor-round37-20261227/enum_progress.log
  role: log
  note: "Final fixed enumerator: HINT pop96, root pivot point1 rem1 avail7 branches7 threads16, sol1 depth19 nodes207, PROGRESS nodes911984 sol1; killed per stop, no complete enumeration. Earlier36M-node sol0 runs were buggy and not valid evidence"
- path: research/experiments/w37-c4-anchor-round37-20261227/enum_all.tsv
  role: log
  note: "Only flushed solution: index0 Y0 hex308a1051…4010181 depth19, valid known cover; no outside candidate"

- path: research/experiments/w37-c4-enum-round38-20261227/REPORT.md
  role: source
  note: "Round38 naive anchored-C4 enumerator audit/soundness/520.56M nodes118 solutions/rate infeasible extrapolation/symmetry suggestions/honest limits"
- path: research/experiments/w37-c4-enum-round38-20261227/summary_partial.json
  role: log
  note: "Bounded partial C4 enumeration:520560653 nodes,118 emitted, all118 valid known positives;0 outside/miss; not exhaustive"
- path: research/experiments/w37-c4-enum-round38-20261227/base_out.tsv
  role: data
  note: "118 emitted valid known masks hex, depth; 118/37296=0.316% conditional target only"
- path: research/experiments/w37-c4-enum-round38-20261227/classify_base.tsv
  role: certificate
  note: "Positive spwalk classification all118 known:O1=15,O2=13,O3=10,O4=41,O5=5,O6=34,max hit step70089; outside0 miss0"
- path: research/experiments/w37-c5-enum-round38-20261227/REPORT.md
  role: source
  note: "Round38 independent anchored-C5 bounded run: prepY01488C5/stats; full16 stopped200s complete0,14 valid distinct models,68.7M nodes;all14 known positive, no exhaustive count"
- path: research/experiments/w37-c5-enum-round38-20261227/full16.tsv
  role: data
  note: "14 emitted valid models hex/depth from bounded C5 run"
- path: research/experiments/w37-c5-enum-round38-20261227/classify14.tsv
  role: certificate
  note: "Tracked spwalk classification14/14 hits0miss: O1=3,O2=1,O4=5,O5=1,O6=4; C5 hist1488x4,1712x1,1704x9 perfectly matches; steps2531..41682"
- path: research/experiments/w37-c4free-sat-round38-20261227/REPORT.md
  role: source
  note: "Round38 direct C4-free SAT exact CNF construction and bounded portfolio14timeouts2kissat crashes0SAT0UNSAT/diagnostic50000conflictsUNKNOWN/honest limits"
- path: research/experiments/w37-c4free-sat-round38-20261227/cnf_build.json
  role: data
  note: "Exact CNF: exact2 400vars986000 clauses=22400AMO+3200atleast2+960400 C4-negative; card100 version7376vars1149378clauses; SHA256/sizes"
- path: research/experiments/w37-c4free-sat-round38-20261227/portfolio_summary.json
  role: log
  note: "Wave1 12timeout420s,2kissat crashes; wave2150s2timeouts;0SAT/UNSAT/proof. Bounded only"
- path: research/experiments/w37-c4free-sat-round38-20261227/results/cadical195_exact2.json
  role: log
  note: "Strong solver running status/timeout metadata (final stats unavailable when externally killed)"

scope: "Exact finite geometry/cycle census and orbit transitivity under five tracked PSp generators. Moore-bound cycle-existence lemma rigorous. Conditional anchored completion counts exact IF all covers lie in known six orbits; not enumeration results or completeness proof. Bounded CP-SAT/hint controls no new candidate. C4-free covers containing C5 not ruled out. No claim seventh orbit absent, E0 absent outside six, or all2covers classified. Earlier buggy intermediate per-cover counts516/522 etc deleted and not used; final values independently corroborated for C4 by c4-anchor clean-room counts."
evidence: |
  **(1) Triangle-free 8-regular selected graph**
  W(3,7) isotropic lines400 vertices collinearity graph degree56。Exact C++：
  full line graph triangles **22,400**、全て同一pointを通る3-line pencil
  （nonconcurrent0）。2-coverでは各点load exactly2なので同一pointの3本は
  選ばれ得ない⇒選択100-line induced subgraphはtriangle-free。各selected lineは
  8点各にload2の他のselected line1本と会う⇒degree**8**、100 vertices。
  Known literal10080全件・orbit39000 distinct38,996非literal全てでinduced degree8・
  triangle count0を独立検証。
  Moore bound：girth≥6の8-regular graphは
  `n≥2(1+(8−1)+(8−1)^2)=2(1+7+49)=114`。100<114なのでtriangle-freeなら
  girth≤5、すなわちinduced C4 or C5を含む。
  
  **(2) Exact induced C4/C5 census・single PSp orbit each**
  ```
    cycle  exact induced count   PSp orbits (generator closure sizes)  stabilizer order
    C4          960,400          [960,400] ONE orbit                  144 =138,297,600/960,400
    C5       27,659,520          [27,659,520] ONE orbit                 5 =138,297,600/27,659,520
  ```
  C4/C5 tuples exact C++ enumeration后、五tracked PSp transvection generatorsで
  BFS閉包、訪問数=全数⇒各々一つの軌道。C5_orbitsは5個ではなく1 orbit・
  stabilizer order5。C4 stabilizer144。したがって**任意2-coverはただ二つの
  PSp cycle orbit（C4一つ・C5一つ）の代表anchorにより被覆可能**。
  
  **(3) Per-cover cycle invariants・conditional anchored completion counts**
  Induced cycle数はselected-line graphのPSp不変量⇒orbit上constant。Final集計：
  ```
    orbit pair  |O|        C4/cover  C5/cover
    O1,O2       8,643,600   412       1488
    O3,O5       8,643,600   292       1712
    O4,O6      34,574,400   342       1704
  ```
  Independent c4-anchor clean-roomもliteral各orbitサンプル全件O1/O2=412,
  O3/O5=292,O4/O6=342を確認。Cycle workerの以前のbuggy中間値
  （516/522等）は削除済み・不使用。
  PSp transitivity on cycle orbitより固定anchorを含むknown completions数
  `m_O=|O|c_O/|cycle orbit|`。Conditional prediction（既知六軌道のみなら）：
  ```
    anchor             O1   O2   O3   O5   O4    O6    total
    C4 [0,1,8,57]     3708 3708 2628 2628 12312 12312 37,296
    C5 [0,1,8,64,112]  465  465  535  535  2130  2130  6,260
  ```
  C4: N/960,400=9 for O1/O2/O3/O5、36 for O4/O6。
  C5: N/27,659,520=5/16 for small、5/4 for large。
  これらは既知六軌道が全てならの**exact conditional target**であり、
  実enumeration結果ではない。Exhaustive anchor enumerationがtargetを超えれば
  超過分は六軌道外=第七orbitのexplicit証人。一致してもC4-free/C5 anchor側の
  完全性が必要。
  
  **(4) Anchored solver pilots：bounded negative・encoding controls**
  OR-Tools CP-SAT9.15 anchored residual model、8workers、30秒：
  - C4 free anchor：UNKNOWN,0 solutions。 C4 complete valid known hint：UNKNOWN,0。
  - C5 free anchor：UNKNOWN,0。 C5 complete hint：UNKNOWN,0。
  - CaDiCaL195 exact2-of-8 anchored CNF C4：>90秒no modelでkill。
  - Positive encoding controls：transported known covers to contain anchors
    （C4 202 transvection steps、C5 19,535 steps）でvariablesをそのvalid hintに
    fixするとCP-SAT OPTIMAL0.02秒でexactly hint1 model。これはencoding検証のみで
    independent search modelではない。
  - 全solution enumeration未完了、新規/asymmetric/Y0-disjoint候補0。
    CP-SAT hintsは不完全/無視される可能性あり、bounded UNKNOWNは非存在証明でない。
  
  **(5) 意義・限界**
  Moore bound＋二つのcycle orbit全数同定により、全2cover分類問題は
  **たった二つのfixed anchor completion問題**（C4代表・C5代表）へ厳密に還元。
  Conditional known解数はC4 37,296・C5 6,260と有限で、exhaustive enumerationの
  具体的目標を与える。Independent c4-anchor37のclean-room C4 residual：
  anchor[0,7,329,16] insideY0、saturated[0,2,104,360]、372 candidatesから96本、
  demands{0:4,1:24,2:372}、C4 per orbit412/292/342確認、conditional target
  37,296を独立算出。CP-SATはY0 hintでも20秒UNKNOWN。C++ propagation
  backtracker初期zero-solution runsはtruncated aval memcpy・forcing後のstale
  rem未再起動というworker側bugで**invalid evidence**。修正後最初のvalid
  solutionがnodes207・depth19で即座にY0 hex
  `308a1051884806446242422070280c1419820486216120282442508c0d408424825111301094848454050480104204010181`
  と一致（known valid cover）。Final stop時点nodes911,984・sol1、kill。
  全数count・orbit breakdown・outside候補なし。K3571のexact cycle census・
  conditional targetには不採用。したがってcompleteness未達、
  第七orbit/asymmetric/E0非存在は未解決。
  Tracked `w37-cycle-anchor-round37-20261227`~77KB REPORT/summary/scripts/results。

  **(6) Round38 follow-up attempts（すべてbounded・網羅未達）**
  - **Naive C4 anchor backtracker**：tracked fixed enum_c4.cpp（sound/complete review、
    pruning bugなし）を16threads指定で再実行。実際はroot residual branches7のため
    7threadsのみ稼働、04:12:09–04:54:01 2512秒、**520,560,653 nodes・118 emitted**、
    aggregate~207k nodes/s、~4.4M nodes/solution。全118独立validation合格
    （100 distinct/loads2/anchor[0,7,329,16]含む/induced C4 chordなし/duplicate0）。
    Tracked spwalk positive classification **118/118 known**、max hit70,089：
    O1=15,O2=13,O3=10,O4=41,O5=5,O6=34、outside0/miss0。Root branches point1
    counts{8:15,9:7,10:25,11:12,12:14,13:20,14:25}。Y0 index0 nodes207再現。
    しかし**118/37296=0.316%**のみ、naive extrapolate~1.6e11 nodes infeasible。
    Exhaustive count・outside不在証明でない。次はH stabilizer order144による
    symmetry reduction/canonical augmentation、binary include-exclude＋強い
    propagation等が必要。
  - **Independent C5 anchor bounded run**：Y0内inducedC5 anchor cyclic
    (0,7,301,58,8)、Y0 C5数1488確認、saturate5pts・30pts load1・365pts load2、
    residual365候補・95本必要。CP-SAT/hint controlは不調、C++ backtracker
    full16は200秒で**68,739,073 nodes・14 solutions**、complete0。全14 valid distinct、
    tracked spwalk **14/14 positive known**（steps2,531–41,682、miss0/outside0）：
    O1=3,O2=1,O4=5,O5=1,O6=4。C5 per-cover histも1488×4(O1/O2),1712×1(O5),
    1704×9(O4/O6)で一致。Bounded14のみ、6260 known conditional targetに対し
    全数countでない。
  - **Direct C4-free 2cover SAT（decisive attempt）**：Clean-room W geometry/
    inducedC4全960400再生成・独立verify。Exact CNF `exact2`400vars・**986,000
    clauses**（22,400 atmost2＋3,200 atleast2＋960,400 four-negative C4）20.54MB、
    `card100`7,376vars・**1,149,378 clauses**23.48MB（totalizer weight100）。
    Any modelはload2/trianglefree/C4-freeで既知六軌道外必須＝第七orbit候補。
    Portfolio wave1:12timeouts420s、Kissat4042crashes（5.5s/3.1s、答なし）。
    Wave2:Cadical300/MapleCM timeout150s。**0 SAT/0 UNSAT/0 proof**。
    Post diagnostic CaDiCaL195 seed42 conf_budget50000: UNKNOWN44.4s、
    conflicts50,000/restarts268/decisions55,832/prop2,783,380。Nontrivialだが
    bounded UNKNOWNのみでC4-free不存在も存在も証明せず、no outside candidate。
  - Round38によってcompleteness・第七orbit/asymmetric/E0非存在は依然未解決。
    ただしnaive anchor DFSの現実的困難、C4-free direct SATの現状hardさ、
    小部分118+14=132 emitted known-onlyが定量的に記録された。


  **(7) Round39 decisive follow-up：C4-free branch排除・C4 anchor一つのみへ完全還元**
  K3578にて、C4-free2coverが存在しないことを証明。任意のC4-free coverは
  Moore boundでinduced C5を含み、PSpがC5全体に単一推移（本K3571 exact census）
  なので固定C5 anchor(0,7,301,58,8)を含む場合へ帰着。340 free vars・539,035
  clausesのexact CNFを構築し、13独立SAT solvers全UNSAT、CaDiCaL103 DRAT proof
  117,334行を独立drat-trimがexit0 `s VERIFIED`27.586秒。独立second encoding
  v0–v4でも12/12 UNSAT。⇒**全2-coverはinduced C4を必ず含む**。
  従ってC5 anchor conditional6260はcompletenessに不要、全分類は固定C4 anchor
  **一つ**のexhaustive completion enumerationのみへ完全還元。既知六軌道
  conditional known target **37,296**は不変。Any outside-six orbit must contain
  C4 and contributes extra anchored completions beyond37,296。Exact enumeration
  自体は未達（Round38 naive118/37296、Round39 H order144 explicit K3576だが
  nonfreeでlex/canonical prototypes未決着、exact count/outside witnessなし）。
  Outside-six C4含有orbit/asymmetric/E0非存在は依然未解決。

---

## 要約

任意の2-coverが選ぶ100直線のcollinearity graphは8-regular・triangle-free
（W(3,7)の22,400 trianglesは全て同一点の3本pencilでload2に反する）。
Moore bound114>100より必ずinduced C4またはC5を含みます。Exact全数と
generator closureで **induced C4=960,400は一つのPSp orbit**（stab144）、
**induced C5=27,659,520も一つのPSp orbit**（stab5）。よって全2-coverは
高々二つのcycle orbit代表anchorで覆えます。Per-cover C4/C5数は
O1/O2=(412,1488)、O3/O5=(292,1712)、O4/O6=(342,1704)。
固定anchor既知completionsのconditional予測は **C4全37,296**、
**C5全6,260**。Bounded CP-SAT/hinted/CaDiCaLはmodelなしUNKNOWN、
valid-hint固定controlのみOPTIMAL0.02秒。全solution enumerationは未完了、
outside-six候補0、classification/completeness・E0非存在は未解決です。
