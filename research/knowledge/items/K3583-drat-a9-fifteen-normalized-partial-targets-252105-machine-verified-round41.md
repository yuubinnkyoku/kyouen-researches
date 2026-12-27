---
id: K3583
title: "Round41 DRAT a9全16,807 tuples: exact direct CNF x sum8,y sum1で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample220/220、controls172checks。既存a10–a23と合わせ **normalized partial-spread a9–a23全15target252,105 tuplesが個別DRAT機械検証済み**（15target solve36,282.5224秒・conflicts234,745,404・raw24.949GiB→xz4.656GiB・drat119,001.80秒）（round42 K3587がtarget8全16,807もDRAT machine verification→十六target a8–a23計268,912 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all252105 normalized a9-a23 tuples DRAT verified
- fifteen target partial-spread machine verified closure
- machine-checked a9 direct CNF certificate
relations:
- type: extends
  target: K3580
  note: "Round40 a10全16807と既存a11–a23 closureをtarget9 xsum8,ysum1へ下方拡張。15 target各16807合計252,105 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23,a21/22,a20,a19,a18,a17,a16,a15,a14,a13,a12,a11,a10,a9"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a9–a23と別経路DRAT二系統。Target9直接CNF全16807 tuple machine-checked"
- type: related
  target: K3587
  note: "Round42 target8全16807 DRAT VERIFIEDを追加、a8–a23十六target268,912 tuple closure。既存a9–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a9-round41-20261227/README.md
  role: source
  note: "a9最終要約16807 DRAT VERIFIED,target9 encoding,controls172checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a9-round41-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x8,y1,controls,aggregates/integrity/reverify,fifteen-target totals,scope/limits"
- path: research/experiments/w37-drat-a9-round41-20261227/full/results_summary_all.json
  role: certificate
  note: "a9集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed83.47s,xz45664436/raw249891965,slowest idx11921,largest xz idx13133,longest drat idx12291"
- path: research/experiments/w37-drat-a9-round41-20261227/full/results_sorted.tsv
  role: certificate
  note: "a9 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHA23d7ed81f2e4bca9058373b44c786c9a78c866a3c5b2d8bf9eca9675e8938936"
- path: research/experiments/w37-drat-a9-round41-20261227/full/reverify_sample.json
  role: certificate
  note: "220/220 fresh drat-trim VERIFIED bad0 elapsed18.8s"
- path: research/experiments/w37-drat-a9-round41-20261227/full/run_summary_20261228_073914.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed2923.2982680797577s,12workers57generations,xz45664436 raw249891965"
- path: research/experiments/w37-drat-a9-round41-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK172checks elapsed474.22s: target9 fresh x8/y1 CardEnc all10m,SAT/UNSAT neighbors,joint accepted/rejected,byte regressions,SATa24 witness"
- path: research/experiments/w37-drat-a9-round41-20261227/postaudit_round41.json
  role: certificate
  note: "oktrue rows16807 target9 metadata/proof paths all a9 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a9-round41-20261227/encode.py
  role: verifier
  note: "target9 exact encoder x sum8,y sum1、regression controls対応"
- path: research/experiments/w37-drat-a9-round41-20261227/run_all.py
  role: solver
  note: "a9 chunked proof logging/drat-trim runner"
scope: "Round41 target9 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a9–a23十五target252,105 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約4.656GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target9 exact direct encoding**
  Corrected round40 target10 encoderをtarget9へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**8**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**1**。
  **Controls172/172 OK**（474.22秒）：target9 fresh mtotalizer bounds all10 m、
  x8 SAT vs7/9 UNSAT、y1 SAT vs0/2 UNSAT、joint accept(8,1) reject neighbors。
  Base A,C,D targets9–24同一。DIMACS byte regressions target10 vs tracked
  round40、target11..24 tracked references exact、semantic regressions、
  target24 idx7890 SAT decoded tracked verify_found合格、tracked a24 witness equal。
  All16807 tuple/geometry audit OK mismatch0。
  CNF totals across16807：variables84,698,737/base69,495,861、clauses582,581,921/
  base205,193,024（34,408..35,921）。x-card aux3,692/clauses20,705/top4,035、
  y-card bound1 per m、m分布従来同一
  `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run PID34544 started **2026-12-28 06:50:31→07:39:14 JST**、
  **elapsed2,923.29827秒（48.72分）**、12workers/chunk300/fresh pool、57generations、
  verified16,807,bad0,missing0,SAT0,proof failure0、throughput5.75/s（同時刻の
  orbit-portfolio14solver・lex solvers・known census等によるheavy CPU
  oversubscriptionを含むelapsed；初期rate10.2/s→後半2–3/sへ低下）、stderr0、
  alerts/incomplete/retry0。Slowest solve idx11921(m102): solve.4161秒/conf15/
  drat1.4120秒/xz2,488B。Largest xz idx13133 6,796B/conf20/solve.2177秒。
  Longest drat idx12291 3.1990秒/xz2,252B。
  ```
    a9 ledger                        16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      303.104 (mean.0180,min.0056,max.4161@idx11921)
    conflicts sum                    227,275 (mean13.5226,min2,max30)
    decisions/propagations/restarts  270,227 /81,266,361 /80
    proof trace lines                35,484,810 (add25,589,384/del9,895,426)
    additions-only raw/xz bytes      249,891,965 /45,664,436
    drat-trim time sum               12,197.46秒（mean.7257,min.235,max3.199@idx12291）
    drat_lemmas/core/res steps       25,606,191 /206,299 /12,288,811
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity summarize83.47秒 checked16,807 bad0。Fresh deterministic sample
  **220/220 VERIFIED bad0**18.8秒。Postaudit rows16807 all target9
  metadata/proof paths/RAT0、CNF snapshot76/76一致、sorted ledger SHA
  23d7ed81…e8938936。No proof failure。
  
  **(3) Fifteen-target closure partial-spread a9–a23 =252,105 tuples DRAT VERIFIED**
  ```
    target tuples solve_s    conflicts  raw proof B       xz proof B      drat_s
    a9  16807    303.104       227,275   249,891,965       45,664,436      12197.460
    a10 16807    336.8719      814,353   289,170,662       59,546,956       8804.174
    a11 16807    636.8149    2,716,196   424,711,988       88,012,780       7541.403
    a12 16807   1695.9703    8,563,295 1,573,749,803      252,320,120       8863.923
    a13 16807   3252.3752   16,660,407 2,383,911,840      393,947,064       8409.559
    a14 16807   3375.8117   18,720,869 2,606,036,182      432,116,236       8731.552
    a15 16807   2976.8191   19,033,087 2,702,592,831      443,269,392       7276.851
    a16 16807   3008.1296   20,305,369 2,871,770,839      473,372,776       7230.678
    a17 16807   2758.9927   19,955,542 2,886,369,604      472,440,532       6751.352
    a18 16807   2918.7584   20,737,312 2,987,919,130      497,138,896       7031.238
    a19 16807   2652.9994   20,296,113 1,448,271,200      345,981,804       6300.942
    a20 16807   2841.9577   21,360,461 1,552,777,605      368,503,436       6347.164
    a21 16807   3517.4025   23,231,358 1,720,181,349      407,253,428       8403.383
    a22 16807   3133.0025   20,124,285 1,464,129,199      344,657,648       8551.312
    a23 16807   2873.5125   21,999,482 1,627,356,324      375,222,968       6560.811
    合計252105  36282.5224  234,745,404 26,788,840,521 4,999,448,472   119001.802
  ```
  xz合計4,999,448,472B=4.656GiB、raw26,788,840,521B=24.949GiB。
  15 target全252,105 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a9–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a8以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。Proof bodies a9約43.55MiB xzは
  integrity後scratch削除、trackedにはcompact ledgers・全raw/xz/CNF SHA・
  summaries・sources・controls・reverifyのみa9 tracked15.18MB保存。
  Tracked `w37-drat-a9-round41-20261227`。
---

## 要約

Partial-spread a9 normalized tuple全16,807をexact direct CNF（x合計8、y合計1、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run2,923.298秒、solve合計303.104秒・
conflicts227,275、raw249.892MB→xz45.664MB、drat-trim12,197.46秒。
Integrity checked16,807 bad0、fresh sample220/220、controls172checks・CNF
snapshot76/76。既存a10–a23の235,298と合わせ **normalized partial-spread
a9–a23十五target全252,105 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
