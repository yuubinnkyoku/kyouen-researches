---
id: K3586
title: "Anchored-C4 residual CNFの独立exact-count試行：全37,296 known masksが20,712 raw clauses全件充足→独立に **T≥37,296**。D2点のpair-line被覆footprintはA/B2ブロックで(A1B0=12,A1B1=144,A1B2=36,A2B1=36,A2B2=144)、各側最大2 pair-line→6+6分解DP候補。Custom exact-cover DPLLは~35–40k nodes/sで8秒leaf0、cache hit0。SharpSAT-TD Windows binary build成功だが15秒probeではPP段階でcount未出力。ApproxMC build失敗。Exact total T=37296かT>37296か未決定、outside witnessなし"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- independent T lower bound37296 all clauses satisfied
- D2 footprint A1B0 A1B1 A1B2 A2B1 A2B2 two-block DP
- sharpSAT-TD Windows built no count15s
relations:
- type: extends
  target: K3585
  note: "Complementary structural/counting view: block footprints for D2 points show at most2 selected pair-lines per side and candidate 6+6 DP. Confirms known-mask pattern data; completeness not reached"
- type: depends_on
  target: K3582
  note: "Independent parser checks every one of explicit37296 census masks satisfies all20712 raw residual clauses=>T≥37296. Exact total could be larger; lower bound only"
- type: related
  target: K3578
  note: "If exact T=37296 then every anchored completion is known census; since every2cover containsC4 classification complete. Neither T=37296 nor UNSAT outside-known established"
- type: related
  target: K3589
  note: "Round43:67 excluded pair orbits externally DRAT-certified and99/104 CP-SAT-closed; exact total still not established. SharpSAT-TD dedicated run no count, T>=37296 remains sole independent bound"
- type: related
  target: K3594
  note: "Round45 idx57 fixed-P total exact8 conditional on MapleChrono solver-reported UNSAT (no whole DRAT); known-block internal DRAT exact4+4. Global T>=37296 remains sole bound, no T=37296."
artifacts:
- path: research/experiments/w37-exact-count-round42-20261227/REPORT.md
  role: source
  note: "Final bounded report:independent known masks clauses,DPLL rates,SharpSAT-TD build/probe,ApproxMC fail,6+6 D2 footprint lead,honest no count"
- path: research/experiments/w37-exact-count-round42-20261227/summary.json
  role: log
  note: "Machine summary bounded no exact total/no approximate/no outside witness"
- path: research/experiments/w37-exact-count-round42-20261227/prep.py
  role: verifier
  note: "Independent parse residual CNF372vars20712clauses and all37296 masks: distinct,each selects96 vars,all satisfy every clause,zero violations"
- path: research/experiments/w37-exact-count-round42-20261227/prep_summary.json
  role: certificate
  note: "Result37296 rows distinct/all96/all clauses satisfied/zero violations=>T≥37296"
- path: research/experiments/w37-exact-count-round42-20261227/exactcover.cpp
  role: solver
  note: "Custom demand-propagation forced-selection min-combination branching component split128-bit cache exactcover DPLL"
- path: research/experiments/w37-exact-count-round42-20261227/bench_cache.log
  role: log
  note: "8s TIME_LIMIT nodes283659 leaves0 conflicts160448 comps0 cacheHits0 cacheSize123196 maxDepth30"
- path: research/experiments/w37-exact-count-round42-20261227/bench_nocache.log
  role: log
  note: "8s TIME_LIMIT nodes317492 leaves0 conflicts179740 comps0 maxDepth30"
- path: research/experiments/w37-exact-count-round42-20261227/sharpsat_probe.log
  role: log
  note: "SharpSAT-TD probe parsed p cnf37220712, PP stage P line, still running15s killed,no count"
- path: research/experiments/w37-exact-count-round42-20261227/analyze2.txt
  role: data
  note: "D2 footprints across blocks A/B:A1B0=12,A1B1=144,A1B2=36,A2B1=36,A2B2=144; no point>2 blocks each side; neutral degree216 of5,144 of4,12 of6"
- path: research/experiments/w37-exact-count-round42-20261227/analyze3.txt
  role: data
  note: "Additional footprint/singleton set structural analysis"
- path: research/experiments/w37-sharpsat-round43-20261227/REPORT.md
  role: source
  note: "Round43 SharpSAT-TD dedicated runs: upstream default killed1800s BackBone(V) no count; hedged exact counting PP-F ~18/16min decisions1.388M/1.198M conflicts~equal no count; Ganak unavailable; honest no exact T"
- path: research/experiments/w37-sharpsat-round43-20261227/summary.json
  role: log
  note: "Machine summary bounded no count, run stats, patched Windows build"
- path: research/experiments/w37-pair-count-round43-20261227/REPORT.md
  role: source
  note: "Independent completion-count attempts known8 orbits incomplete; verified model lower bounds idx57>=7/8,idx16/18>=2/14,etc; linear ranks; no exact counts/mismatch"
- path: research/experiments/w37-pair-count-round43-20261227/results.json
  role: log
  note: "Per-rep lower bounds/method outcomes"

scope: "Independent lower bound and bounded exact-counting prototypes. All37296 explicit census masks verified satisfying raw CNF proves T≥37296 (solid). T=37296 not proved; no larger-T model/outside witness found. SharpSAT-TD binary built in scratch only, not tracked; its15s probe gave no count. ApproxMC unavailable/no interval. DPLL rate8s not extrapolated as exact result. No Lean proof."
evidence: |
  **(1) Independent lower bound T≥37,296**
  Tracked residual.cnf SHA cf599b0d…372vars20,712clauses matches meta。Independent
  prep.py parsed every clause and tested all explicit census37296 masks：37,296 rows、
  37,296 distinct、each selects exactly96 candidate variables、**all satisfy every
  one of raw20,712 clauses, violations0**。Thus at least37296 distinct models exist,
  T≥37296. This agrees K3582 but checks raw CNF directly rather than valid covers.
  Whether T=37296 or larger remains open。
  
  **(2) DPLL exact counting not reached**
  Custom C++ exactcover.cpp：demand propagation、forced selection、minimum-combination
  branching、component splitting、128-bit residual cache。
  - No-cache8秒：nodes317,492、conflicts179,740、leaves0、components0、maxDepth30
    （~40k nodes/s）。
  - Cache8秒：nodes283,659、cacheHits0、cacheSize123,196、leaves0、components0
    （~35k nodes/s）。
  No leaf in8s; no count. Generic DPLL hopeless at current rate without stronger
  decomposition。
  - SharpSAT-TD clone/build eventually succeeded on Windows/MinGW after patching
    missing sys/resource.h/freeram/WIFEXITED and flow_cutter executable invocation。
    15秒probe parsed372vars20712clauses and reached PP stage
    `PP: P 372 20712 0 0.5337588`, still running at15秒 killed,no count。Ready
    scratch binaries `sharpSAT.exe`,`flow_cutter_pace17.exe` could be tried longer
    next round; not tracked artifacts/result。
  - pyapproxmc PyPI source tarball only; MSVC CMake sbva build failed after259秒,
    no installed package/no approximation interval。No estimated T was obtained。
  
  **(3) D2 two-block footprints — candidate6+6 decomposition**
  D1 matched blocks A/B each6 pairs。Classify D2 points by how many selected pair-lines
  from each block cover them（pair-lines within block disjoint sets）：
  ```
    footprint A count,B count   number D2 points
    A1 B0                            12
    A1 B1                           144
    A1 B2                            36
    A2 B1                            36
    A2 B2                           144
    合計                            372
  ```
  No D2 point touches more than2 pair-lines from either side。Neutral lines cover
  only D2 points：neutral degree216 lines of5、144 lines of4、12 lines of6
  （sum1080+576+72=1728=D2 neutral incidences）。
  This suggests a concrete DP/decomposition target:6 pairs A ×6 pairs B, track
  only boundary D2 points touched from both sides, plus neutral selections。
  Not implemented to exact completion this round。
  
  **(4) Interpretation**
  T≥37296 is independently verified。Exact T=37296 would imply classification
  completeness because K3578 every2cover containsC4 and fixed anchor isWLOG。
  Current data neither proves T=37296 nor finds T>37296 model。Known pattern
  K3585 predicts T=37296 zero mismatch on known census and CP-SAT closes85/104
  excluded pair-subset orbits，but remaining19 unknown and feasible-orbit counts
  not independently re-enumerated。Outside-known absence remains open。
  Tracked `w37-exact-count-round42-20261227`~82KB REPORT/summary/prep/exactcover/
  benchmarks/analysis/sharpsat probe logs。Built binaries21MB scratch removed later。
  
  **(5) Round43 dedicated follow-up（no exact count）**
  - SharpSAT-TD upstream `Laakeri/sharpsat-td@0c234c11` rebuilt Windows/MinGW;
    tiny CNF smoke exact count4 correct。Dedicated residual run upstream default
    FPVSEGV: F/P preprocessing done milliseconds, then BackBone(V) remained after
    ~23min with `c o SAT`, killed1800秒, CPU~1252秒, no count/stageV completion。
    Hedged `SHARPSAT_PP_TECH=F` (exact counting unaffected): preprocess0.099秒,
    flowcutter TD width315, solving~12秒; two configs (~18min and~16min) reached
    decisions1,388,321/conflicts1,388,289 and1,198,046/1,198,016 respectively,
    conflict≈decisions throughout, no count/cache final, manually stopped。
    Ganak Windows release missing libflint-24/openblas not runnable。**No exact T,
    no approximation; T≥37296 remains sole independent bound。**
  - Pair-count43 independent counts on known8 orbits NOT completed: CP-SAT idx57
    4/8@30秒, C++ DPLL idx57 4/8@30秒, CaDiCaL simple3/8@34.8秒; hierarchical
    CaDiCaL verified actual model lower bounds：idx57≥7/8(expected8),idx16≥2/14,
    idx18≥2/14,idx2≥2/132,idx4≥2/72,idx13≥1/80; idx0/idx1 none independently
    enumerated。Linear exploratory neutral incidence rank191/nullity25 overR,F2,F5;
    full396×372 rank221/nullity151。No mismatch/excess/outside model,no exact counts。
  - Tracked `w37-sharpsat-round43-20261227`~47KB REPORT/summary/count/patch/logs、
    `w37-pair-count-round43-20261227`~35KB REPORT/results/scripts。
---

## 要約

Explicit known census37296件をraw residual CNFへ独立照合し、全件distinct・各96変数・
全20,712 clauses充足・violations0を確認。よって **T≥37,296** が独立に確定しました。
Custom exact-cover DPLLはcache有無とも~35–40k nodes/sで8秒leaf0・cacheHits0、
SharpSAT-TDはWindows binary buildに成功したものの15秒probeではPP段階でcount未出力、
ApproxMCはbuild失敗。Exact total T=37296かT>37296かは未決定です。
構造面ではD2 372点のpair-line footprintが
`A1B0=12,A1B1=144,A1B2=36,A2B1=36,A2B2=144`で各側最大2本、neutral degree分布
216×5,144×4,12×6。6+6ブロック分解DPの具体的入口を得ました。Outside witnessなし、
完全性未証明。T≥37296 lower boundと二ブロック構造が今回の厳密なcount系成果です。
