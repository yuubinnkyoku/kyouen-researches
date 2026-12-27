---
id: K3568
title: "Round36 DRAT a14全16,807 tuples: exact direct CNF x sum13,y sum6で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample208/208、controls97checks。既存a15–a23と合わせ **normalized partial-spread a14–a23全10target168,070 tuplesが個別DRAT機械検証済み**（10target solve30,057.3861秒・conflicts205,763,878・raw20.366GiB→xz3.874GiB・drat73,185.28秒）（round37 K3572がtarget13全16,807もDRAT machine verification→十一target a13–a23計184,877 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all168070 normalized a14-a23 tuples DRAT verified
- ten target partial-spread machine verified closure
- machine-checked a14 direct CNF certificate
relations:
- type: extends
  target: K3562
  note: "Round35 a15全16807と既存a16–a23 closureをtarget14 xsum13,ysum6へ下方拡張。10 target各16807合計168,070 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23,a21/22,a20,a19,a18,a17,a16,a15,a14"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a14–a23と別経路DRAT二系統。Target14直接CNF全16807 tuple machine-checked"
- type: related
  target: K3572
  note: "Round37 target13全16807 DRAT VERIFIEDを追加、a13–a23十一target184,877 tuple closure。既存a14–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a14-round36-20261227/README.md
  role: source
  note: "a14最終要約16807 DRAT VERIFIED,target14 encoding,controls97checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a14-round36-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x13,y6,controls,aggregates/integrity/reverify,ten-target totals,scope/limits"
- path: research/experiments/w37-drat-a14-round36-20261227/full/results_summary_all.json
  role: certificate
  note: "a14集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed45.17s,xz432116236/raw2606036182,slowest solve idx700,top xz idx9219"
- path: research/experiments/w37-drat-a14-round36-20261227/full/results_sorted.tsv
  role: certificate
  note: "a14 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHA5eefa8d250ac69d66dc143e5ff81eae7d599395d400162f3d3347dd9b11d4949"
- path: research/experiments/w37-drat-a14-round36-20261227/full/reverify_sample.json
  role: certificate
  note: "208/208 fresh drat-trim VERIFIED bad0 elapsed18.02s、every100th+boundary+top10"
- path: research/experiments/w37-drat-a14-round36-20261227/full/run_summary_20261228_025345.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed2513.098942756653s,12workers57generations,xz432116236 raw2606036182"
- path: research/experiments/w37-drat-a14-round36-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK97checks elapsed156.9s: target14 fresh x13/y6 CardEnc all10m,SAT/UNSAT neighbors,joint accepted/rejected,target15..24 regressions"
- path: research/experiments/w37-drat-a14-round36-20261227/control_verify.log
  role: log
  note: "target24 idx7890 SAT decoded P/N24 tracked verify_found accepted; tracked a24 witness forced projection equal"
- path: research/experiments/w37-drat-a14-round36-20261227/postaudit_round36.json
  role: certificate
  note: "oktrue rows16807 target14 metadata/proof paths all a14 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a14-round36-20261227/encode.py
  role: verifier
  note: "target14 exact encoder x sum13,y sum6、regression controls対応"
- path: research/experiments/w37-drat-a14-round36-20261227/run_all.py
  role: solver
  note: "a14 chunked proof logging/drat-trim runner"
scope: "Round36 target14 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a14–a23十target168,070 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約3.874GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target14 exact direct encoding**
  Corrected round35 target15 encoderをtarget14へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**13**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**6**。
  **Controls97/97 OK**（156.9秒）：target14 fresh mtotalizer bounds all10 m、
  x13 SAT vs12/14 UNSAT、y6 SAT vs5/7 UNSAT、joint accept(13,6) reject neighbors。
  Base A,C,D targets14–24同一。DIMACS byte regressions target15 vs tracked
  round35、target16 round34、17 round33、18 round32、19 round31、20 round29、
  22 round28、23/24 round27 exact。Target24 idx7890 SAT decoded P/N24 tracked
  verify_found合格（hist{0:208,1:192}）、tracked a24 witness forced projection
  equal。All16807 tuple/geometry audit OK mismatch0。
  CNF totals across16807：variables84,698,737/base69,495,861（nv4,985..5,317,
  base4,131..4,161）、clauses611,657,701/base205,193,024（35,991..38,329）。
  x-card aux3,692/clauses20,705/top4,035、y-card bound6 per m、m分布従来同一
  `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run PID22484 started **2026-12-28 02:11:52→02:53:45 JST**、
  **elapsed2,513.09894秒（41.88分）**、12workers/chunk300/fresh pool、57generations、
  verified16,807,bad0,missing0,SAT0,proof failure0、throughput6.69/s（同時刻の
  Boolean/Orbit BFS等の共有CPU負荷を含むelapsed）、stderr0、alerts/incomplete/retry0。
  Slowest solve idx700(m101): solve1.9996秒/conflicts2,658/raw54,500B/drat3.0720秒。
  Largest xz idx9219: xz180,524B/solve1.7335秒/conflicts7,385/raw948,586B。
  ```
    a14 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      3,375.8117 (mean.2009,min.0314,max1.9996@700)
    conflicts sum                    18,720,869 (mean1113.8733,min269,max7,385@idx9219)
    decisions/propagations/restarts  23,143,085 /5,252,525,053 /546,028
    proof trace lines                333,849,135 (add144,371,701/del189,477,434)
    additions-only raw/xz bytes      2,606,036,182 /432,116,236
    drat-trim time sum               8,731.552秒 (mean.5195,min.231,max3.072)
    drat_lemmas/core/res steps       144,388,508 /14,688,176 /588,880,312
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity `summarize.py`45.17秒：全16,807 xz/raw SHA/size・deletion-free・
  additions count・unexpected0 **checked16,807 bad0**。Fresh deterministic sample
  **208/208 VERIFIED bad0**18.02秒。Postaudit rows16807 all target14
  metadata/proof paths/RAT0、preflight CNF snapshot76/76一致、sorted ledger SHA
  5eefa8d2…b11d4949、completion SHA c51b479c…e66a49449。No proof failure。
  
  **(3) Ten-target closure partial-spread a14–a23 =168,070 tuples DRAT VERIFIED**
  ```
    target  tuples  solve_s    conflicts   raw proof B       xz proof B      drat_s
    a14     16807   3375.8117  18,720,869  2,606,036,182     432,116,236     8731.552
    a15     16807   2976.8191  19,033,087  2,702,592,831     443,269,392     7276.851
    a16     16807   3008.1296  20,305,369  2,871,770,839     473,372,776     7230.678
    a17     16807   2758.9927  19,955,542  2,886,369,604     472,440,532     6751.352
    a18     16807   2918.7584  20,737,312  2,987,919,130     497,138,896     7031.238
    a19     16807   2652.9994  20,296,113  1,448,271,200     345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605     368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349     407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199     344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324     375,222,968     6560.811
    合計   168070   30057.3861 205,763,878 21,867,404,263  4,159,957,116   73185.283
  ```
  xz合計4,159,957,116B=3.874GiB、raw21,867,404,263B=20.366GiB。
  10 target全168,070 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a14–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a13以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。Proof bodies a14約412MiB xzは
  integrity後scratch削除、trackedにはcompact ledgers・全raw/xz/CNF SHA・
  summaries・sources・controls・reverifyのみa14 tracked15.41MB保存。
  Tracked `w37-drat-a14-round36-20261227`。
---

## 要約

Partial-spread a14 normalized tuple全16,807をexact direct CNF（x合計13、y合計6、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run2,513.099秒、solve合計3,375.8117秒・
conflicts18,720,869、raw2.606GB→xz432.116MB、drat-trim8,731.552秒。
Integrity checked16,807 bad0、fresh sample208/208、controls97checks・CNF
snapshot76/76。既存a15–a23の151,263と合わせ **normalized partial-spread
a14–a23十target全168,070 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
