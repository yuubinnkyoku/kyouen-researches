---
id: K3581
title: "Anchored-C4 pure residual exact-cover all-solutionsへのH-orbit-blocking ALLSAT：118 baseline→87 H-orbits raw12,132再構成、1model blockは2nd model25秒timeoutで持続不能。H orbit単位block（CaDiCaL195,Y0 phases,baseline preblock）は新3 H-orbits solve5.058/8.699/13.157秒=ζ432、全size144 stab1、spwalk O6×3 steps9802/22692/18436。Independent c4canonは新1 H-orbit O1 step3306（他2 emittedはbaseline重複）→**合計91 distinct H-orbits=12,708 raw completions（既知六軌道conditional target37,296の34.073%）**。4th new orbitは>1511秒抵抗し0model、他solvers90秒0、CP-SAT fleet22runs970秒24 uniqueのみ・multiworker同一model反復でcounting不適。UNSAT/completeness/outside witnessなし"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- orbit-blocking ALLSAT anchored C4 partial91 H-orbits12708 raw
- incremental CDCL residual372vars20712clauses first3 new orbits O6
- H-orbit whole blocking reduces model enumeration
relations:
- type: depends_on
  target: K3576
  note: "Uses explicit full H order144 on residual candidates372; baseline118→87 orbits raw12132; H tables rechecked closure/incidence/demand. Orbit-blocking sound because equal cardinality96 makes subset→equality"
- type: depends_on
  target: K3578
  note: "C4-free impossible makes fixed C4 anchor exhaustive completion enumeration sole completeness route.本項はそのincremental CDCL orbit-blockingのbounded進捗:91 orbits12708 known assigned of conditional37296, remaining24588; not exhaustive"
- type: related
  target: K3571
  note: "Fixed inducedC4 anchor[0,7,329,16], anchor-stats372 candidates choose96, demands{0:4,1:24,2:372}; known conditional completions37296. C4 singleton orbit transitive anchor choice WLOG"
- type: related
  target: K3566
  note: "All enumerated new H-orbit reps positively spwalk-classified into known PSp six: c4sat3=O6×3,c4canon1=O1. No outside-six/asymmetric witness. 91 H-orbits raw12708 all known"
- type: related
  target: K3582
  note: "Round41 K3582 constructive complete known-six census: explicit286 H-orbits raw37296 includes previous91 (12708) as subset. The bounded enumeration orbit reps now fully accounted among known census; outside-known still open"
artifacts:
- path: research/experiments/w37-c4-sat-enum-round40-20261227/REPORT.md
  role: source
  note: "Final report pure CNF rebuilt, plain blocking negative, orbit-blocking3 new O6 reps rates/stall, canonical rep O1 classification, combined91orbits12708, limits"
- path: research/experiments/w37-c4-sat-enum-round40-20261227/summary_final.json
  role: certificate
  note: "Exact CNF372vars20712clauses SHAcf599…, baseline preblock87 raw12132, new3 orbits sizes144 solve5.058/8.699/13.157, raw12564; combined with canon raw12708; rates/fractions/no completeness"
- path: research/experiments/w37-c4-sat-enum-round40-20261227/residual.cnf
  role: data
  note: "Pure anchored residual exact-cover CNF372vars20712clauses306? bytes381906 SHA cf599b0d…edcf0dd; no C4-free/symmetry clauses; Y0 satisfies all"
- path: research/experiments/w37-c4-sat-enum-round40-20261227/cnf_meta.json
  role: data
  note: "Clause kinds d1_amo_pair504,d1_alo24,d2_amo_triple17376,d2_alo2_omit2808; Y0 vars96; demands0:4,1:24,2:372; anchor[0,7,329,16]"
- path: research/experiments/w37-c4-sat-enum-round40-20261227/run_cad195_y0_pre_orbits.tsv
  role: certificate
  note: "3 new H-orbit reps full masks hex/selected96, solve times, orbit sizes144 stab1, overlapsY066,54,54; all geometry-validated"
- path: research/experiments/w37-c4-sat-enum-round40-20261227/run_cad195_y0_pre_result.json
  role: log
  note: "Checkpoint after orbit2 statusRUNNING killed mid solve4; elapsed33.32s new3 raw432 total12564; later confirmed4th>1511s no model"
- path: research/experiments/w37-c4-sat-enum-round40-20261227/classify_new_so_far.tsv
  role: certificate
  note: "Tracked spwalk classification3/3 new reps O6,O6,O6 hits9802,22692,18436 max3M steps,0miss"
- path: research/experiments/w37-c4-sat-enum-round40-20261227/classify_canon_rep.tsv
  role: certificate
  note: "Independent c4canon new rep hex308855…10481 classified O1 hitstep3306,pop100,overlapY039,distinct from c4sat O6 orbits"
- path: research/experiments/w37-c4-canon-round40-20261227/REPORT.md
  role: source
  note: "Independent orbit-blocking validation,118 baseline full masks/H closure recheck,3 emitted orbits: idx0 baseline117,idx1 new outsidebaseline O1,idx2 baseline82; solve0→97.245→975.073s, fourth no model>15min"
- path: research/experiments/w37-c4-canon-round40-20261227/summary.json
  role: certificate
  note: "H checks full closure/inverse/incidence/demand; baseline87 raw12132; emitted3 orbit size144 weight432 with two baseline duplicates; one genuinely new H-orbit; no exact total/outside witness"
- path: research/experiments/w37-c4-canon-round40-20261227/orbit_solutions.jsonl
  role: data
  note: "3 emitted full mask hex/stabilizer1/orbit_size144/solve times"
- path: research/experiments/w37-c4-canon-round40-20261227/orbit_sat.py
  role: solver
  note: "Sound/complete H-orbit-blocking ALLSAT implementation; each model validated, block all distinct h·x full assignment clauses; UNSAT would exact exhaustion"
- path: research/experiments/w37-c4-cpsat-round40-20261227/union_audit.json
  role: log
  note: "CP-SAT fleet audit: completed22 single-worker runs970.417s yielded7 distinct valid models; separate8-run fleet killed~850s each yielded17 new→combined24 unique(Y0+23 nonY0),~7770s total compute≈0.0031 unique/s; multiworker enumerate_all_solutions repeated identical Y0 six times branches0→unsound for counting. Bounded negative efficiency"
scope: "Bounded incremental CDCL/H-orbit-blocking experiments toward exact anchored-C4 completion count. Sound algorithm: blocking whole distinct H-orbit each model; however runs stopped/stalled before UNSAT. Known-positive partial accounting91 distinct H-orbits raw12708 assumes baseline87 and distinct verified; numerical raw total is exact for enumerated orbit union, NOT exhaustive count. Conditional target37296 neither confirmed nor exceeded. No outside-six/asymmetric/E0 witness. No proof of nonexistence of further orbits."
evidence: |
  **(1) Pure anchored-C4 residual exact-cover CNF**
  Anchor [0,7,329,16] fixed. Tracked anchor_stats:372 candidate lines, choose96;
  point demands {0:4,1:24,2:372}; each line8 points. No C4-free clauses（K3578で
  既に全2cover C4含むため不要）, no symmetry clauses.
  CNF **372 variables・20,712 clauses**：
  - demand1 points24：at-most1 pair clauses504（C(?,2) per incidence）+ at-least1
    big clauses24。
  - demand2 points372：at-most2 triple clauses17,376 + omission at-least2 clauses2,808。
  SHA256 `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd`、
  381,906 bytes。Y0 residual96 varsが全clause充足。Round39 c4sym residual.cnfと
  hash一致、independent rebuild。
  
  **(2) H-orbit-blocking method（sound/complete algorithm）**
  H explicit order144 on372 candidates（K3576、tracked Hcand_144x372.u16）。
  Any model x selectsちょうど96 vars。For all h∈H compute distinct images h·x
  （orbit size divides144; stabilizer size=144/orbit size）。Add blocking clause
  `∨_{v∈h·x} ¬z_v` for each distinct image。Because every model also has exactly96
  selected vars, any future model satisfying all positive variables of image must
  equal it。Thus one found model blocks entire H-orbit exactly。Repeat until UNSAT
  ⇒ one representative per orbit; total raw models =Σ orbit sizes =Σ144/|Stab_H|。
  Incomplete runs give exact known orbit union weight but not total。
  
  **(3) Negative benchmark：plain block-one-model not sustainable**
  First model Y0 with Y0 phases Cadical1950.002秒。Second raw model within25秒
  hard timeout reached by neither Cadical195(with/without Y0 phases) nor
  Glucose42(with/without)。None-phase runs0 models25秒。CaDiCaL300/Glucose42/
  MapleChrono/MergeSat3 with baseline preblock90秒each0 new models。
  Thus naive incremental raw-model blocking stalls immediately despite37k known
  solutions existing; orbit blocking essential。
  
  **(4) Baseline87 H-orbits revalidated・preblock**
  118 valid baseline solutions tracked round38 base_out.tsv→exact H-orbit
  decomposition：per-emitted sizes144:113,72:4,36:1；stabs1:113,2:4,4:1；
  **87 distinct H-orbits**（63 once,17 twice,7 thrice）, distinct orbit sizes
  82×144,4×72,1×36；raw union **82·144+4·72+36=12,132**。All12,132 orbit members
  geometry-validated; H full closure/inverse/incidence/demand independently rechecked
  by c4canon。Preblock adds12132 clauses, takes~6秒。
  
  **(5) Orbit-blocking initial progress**
  c4-sat-enum40 main run：PySAT CaDiCaL195, use_timer, Y0 phases, baseline87
  preblocked, started06:09:03:
  ```
    new H-orbit  solve_s   elapsed cumulative    orbit size/stab   raw cumulative   overlapY0  spwalk
    0             5.0583        11.318s             144 / 1           12,276            66       O6 hit9,802
    1             8.6993        20.099s             144 / 1           12,420            54       O6 hit22,692
    2            13.1567        33.318s             144 / 1           12,564            54       O6 hit18,436
  ```
  All3 valid/distinct, solve times rising. **4th new orbit resisted >1,511秒wall
  (~1,200秒CPU)>1M conflicts,0 model**, killed06:35. Full-run wall~1,572秒：
  only3 new H-orbits432 raw。Checkpoint rates at33.318秒：0.090new orbits/s,
  12.96 new raw/s,377.06 accounted raw/s；over full wall0.00191 orbits/s。
  Tracked spwalk classify max_steps3M：全3/3 positive known O6,O6,O6,miss0;
  full hexes in run_*_orbits.tsv。
  
  **(6) Independent c4-canon40 orbit-blocking**
  Independently validated residual/H and implemented sound orbit_sat.py。Emitted
  **3 H-orbits** all size144/stab1 with solve times0.000→97.245→975.073秒；4th no
  model>15min stopped。Finalize baseline membership against87 baseline H-orbits：
  - emitted idx0 hex310911…010181 = baseline orbit index117（baseline重複）、
    overlapY041。
  - emitted idx2 hex311121…010181 = baseline orbit index82（baseline重複）、
    overlapY041。
  - **emitted idx1 hex308855008842b0441a4042224192c090409280cc24068241429090a8101889248184a0134095050180a41240404081010481**
    is genuinely OUTSIDE baseline87 orbits、overlapY039、orbit size144/stab1。
    Root依頼でc4sat tracked spwalk classify：**O1、hit step3,306、miss0**。
    Hex distinct from c4sat3 O6 reps and PSp label O1≠O6 ⇒ disjoint H-orbit。
  
  **(7) Combined exact partial accounting・limits**
  ```
    component                         distinct H-orbits   raw completions
    baseline118 union (K3576)                  87             12,132
    c4sat main new O6 orbits                    3                432
    c4canon new O1 orbit                        1                144
    合計                                        91             12,708
  ```
  All **12,708 raw completions**（91 H-orbits）are known six orbit members
  (baseline all known; c4sat3 O6; c4canon1 O1). Conditional known target37,296に
  対し **12,708/37,296=34.073%**。Remaining **24,588 raw**、if all future orbits
  size144 then at least172 more H-orbits; nonfree smaller orbits possible。
  No count exceeding target, no spwalk miss, no outside-six/asymmetric witness。
  **UNSAT/exhaustive count/completenessは未達**。Stall suggests phase-seeded
  single incremental CDCL not sufficient; better symmetry-aware search,
  canonical augmentation, portfolio sharing learned clauses, exact model counter
  needed。CP-SAT alternative：completed22 single-worker runs970.417秒 gave7 distinct
  valid models；separate8-run fleet killed~850秒each gave17 new→combined24 unique
  models（Y0＋23 non-Y0）~7770秒 total compute≈0.0031 unique/s。Best sustained
  single run5 models/~677秒≈0.0074/s。multiworker `enumerate_all_solutions=True`
  repeated same Y0 six times in5.064秒 branches0→unsound for counting, excluded。
  Bounded negative efficiency、no excess/outside。**Round41 K3582 audit追記**：これらCP-SAT24 distinct modelsはH-orbit分類すると23 H-orbits（全weight144）。8はbaseline87内、10は当時stated91内、残り13（O4:3,O5:1,O6:9）はstated91外の既知anchored models。Prior-known unionはRound40時点で104 H-orbits/raw14580（baseline12132+432+144+CP-SAT追加1872）へ更新され、本Kの91/12708はそのsubsetのbounded accounting。All104はRound41 K3582 complete known-six census286/37296に包含。
  Tracked `w37-c4-sat-enum-round40-20261227`~448KB report/summary/CNF/meta/
  result/TSV/classify/probes、`w37-c4-canon-round40-20261227`~33KB report/
  summary/orbit_solutions/logs/scripts、`w37-c4-cpsat-round40-20261227`~71KB
  fleet results/union audit/scripts。
---

## 要約

固定C4 anchorのpure residual exact-cover CNF（372vars・20,712clauses）上で、
H order144のorbit全体をblocking clauseで同時禁止するincremental CDCL
AllSATを実装・検証しました。Plain raw-model blockは2つ目が25秒でも出ず
持続不能でしたが、baseline87 H-orbits（raw12,132）をpreblockしorbit単位で
blockすると、CaDiCaL195が新3 H-orbits（各size144/stab1）を5.058・8.699・
13.157秒で発見。すべてspwalkで既知 **O6** と陽性分類、hit steps9802/22692/
18436。独立c4canonも新1 H-orbit **O1**（step3306）を発見（他2 emittedは
baseline重複）。合計**91 distinct H-orbits・12,708 raw completions**をexactに
accounting、これはconditional known target37,296の**34.073%**で全て既知六軌道内。
4th new orbitは>1511秒抵抗し0model、他solvers/CP-SAT fleetも遅く、UNSAT・
exact total・outside-six witnessは未達。Bounded partial progressです。
