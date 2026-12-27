---
id: K3572
title: "Round37 DRAT a13全16,807 tuples: exact direct CNF x sum12,y sum5で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample217/217、controls112checks。既存a14–a23と合わせ **normalized partial-spread a13–a23全11target184,877 tuplesが個別DRAT機械検証済み**（11target solve33,309.7613秒・conflicts222,424,285・raw22.586GiB→xz4.241GiB・drat81,594.84秒）（round38 K3574がtarget12全16,807もDRAT machine verification→十二target a12–a23計201,684 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all184877 normalized a13-a23 tuples DRAT verified
- eleven target partial-spread machine verified closure
- machine-checked a13 direct CNF certificate
relations:
- type: extends
  target: K3568
  note: "Round36 a14全16807と既存a15–a23 closureをtarget13 xsum12,ysum5へ下方拡張。11 target各16807合計184,877 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23,a21/22,a20,a19,a18,a17,a16,a15,a14,a13"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a13–a23と別経路DRAT二系統。Target13直接CNF全16807 tuple machine-checked"
- type: related
  target: K3574
  note: "Round38 target12全16807 DRAT VERIFIEDを追加、a12–a23十二target201,684 tuple closure。既存a13–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a13-round37-20261227/README.md
  role: source
  note: "a13最終要約16807 DRAT VERIFIED,target13 encoding,controls112checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a13-round37-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x12,y5,controls,aggregates/integrity/reverify,eleven-target totals,scope/limits"
- path: research/experiments/w37-drat-a13-round37-20261227/full/results_summary_all.json
  role: certificate
  note: "a13集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed54.44s,xz393947064/raw2383911840,slowest idx8036,largest xz idx14021,longest drat idx8126"
- path: research/experiments/w37-drat-a13-round37-20261227/full/results_sorted.tsv
  role: certificate
  note: "a13 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHAbafc4ea56a1aa9b81342a258188e699638e40aa6bc9b4ea4cdda41a93accc6cc"
- path: research/experiments/w37-drat-a13-round37-20261227/full/reverify_sample.json
  role: certificate
  note: "217/217 fresh drat-trim VERIFIED bad0 elapsed21.83s、every100th+boundary+top10"
- path: research/experiments/w37-drat-a13-round37-20261227/full/run_summary_20261228_035423.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed2672.1240453720093s,12workers57generations,xz393947064 raw2383911840"
- path: research/experiments/w37-drat-a13-round37-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK112checks elapsed180.8s: target13 fresh x12/y5 CardEnc all10m,SAT/UNSAT neighbors,joint accepted/rejected,target14..24 regressions"
- path: research/experiments/w37-drat-a13-round37-20261227/control_verify.log
  role: log
  note: "target24 idx7890 SAT decoded P/N24 tracked verify_found accepted; tracked a24 witness forced projection equal"
- path: research/experiments/w37-drat-a13-round37-20261227/postaudit_round37.json
  role: certificate
  note: "oktrue rows16807 target13 metadata/proof paths all a13 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a13-round37-20261227/encode.py
  role: verifier
  note: "target13 exact encoder x sum12,y sum5、regression controls対応"
- path: research/experiments/w37-drat-a13-round37-20261227/run_all.py
  role: solver
  note: "a13 chunked proof logging/drat-trim runner"
scope: "Round37 target13 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a13–a23十一target184,877 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約4.241GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target13 exact direct encoding**
  Corrected round36 target14 encoderをtarget13へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**12**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**5**。
  **Controls112/112 OK**（180.8秒）：target13 fresh mtotalizer bounds all10 m、
  x12 SAT vs11/13 UNSAT、y5 SAT vs4/6 UNSAT、joint accept(12,5) reject neighbors。
  Base A,C,D targets13–24同一。DIMACS byte regressions target14 vs tracked
  round36、target15 round35、target16 round34、17 round33、18 round32、19 round31、
  20 round29、22 round28、23/24 round27 exact。Target24 idx7890 SAT decoded P/N24
  tracked verify_found合格（hist{0:208,1:192}）、tracked a24 witness forced
  projection equal。All16807 tuple/geometry audit OK mismatch0。
  CNF totals across16807：variables84,698,737/base69,495,861（nv4,985..5,317,
  base4,131..4,161）、clauses611,657,711/base205,193,024（35,991..38,339）。
  x-card aux3,692/clauses20,705/top4,035、y-card bound5 per m、m分布従来同一
  `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run PID24356 started **2026-12-28 03:09:51→03:54:23 JST**、
  **elapsed2,672.12405秒（44.54分）**、12workers/chunk300/fresh pool、57generations、
  verified16,807,bad0,missing0,SAT0,proof failure0、throughput6.29/s（同時刻の
  outer/c47/cycle等の共有CPU負荷を含むelapsed）、stderr0、alerts/incomplete/retry0。
  Slowest solve idx8036(m100): solve2.7027秒/conflicts1,229/drat.9030秒/xz23,440B。
  Largest xz idx14021: xz70,752B/conflicts3,036/solve.5294秒。
  Longest drat idx8126:3.2560秒/xz27,744B。
  ```
    a13 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      3,252.3752 (mean.1935,min.0205,max2.7027@idx8036)
    conflicts sum                    16,660,407 (mean991.2779,min123,max4,419)
    decisions/propagations/restarts  20,683,036 /4,818,692,457 /471,893
    proof trace lines                325,133,715 (add136,338,120/del188,795,595)
    additions-only raw/xz bytes      2,383,911,840 /393,947,064
    drat-trim time sum               8,409.559秒 (mean.5004,min.212,max3.256@idx8126)
    drat_lemmas/core/res steps       136,354,927 /13,207,784 /556,916,929
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity `summarize.py`54.44秒：全16,807 xz/raw SHA/size・deletion-free・
  additions count・unexpected0 **checked16,807 bad0**。Fresh deterministic sample
  **217/217 VERIFIED bad0**21.83秒。Postaudit rows16807 all target13
  metadata/proof paths/RAT0、preflight CNF snapshot76/76一致、sorted ledger SHA
  bafc4ea5…accc6cc、completion SHA edd23da8…c6bd666d。No proof failure。
  
  **(3) Eleven-target closure partial-spread a13–a23 =184,877 tuples DRAT VERIFIED**
  ```
    target  tuples  solve_s    conflicts   raw proof B       xz proof B      drat_s
    a13     16807   3252.3752  16,660,407  2,383,911,840     393,947,064     8409.559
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
    合計   184877   33309.7613 222,424,285 24,251,316,103  4,553,904,180   81594.842
  ```
  xz合計4,553,904,180B=4.241GiB、raw24,251,316,103B=22.586GiB。
  11 target全184,877 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a13–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a12以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。Proof bodies a13約376MiB xzは
  integrity後scratch削除、trackedにはcompact ledgers・全raw/xz/CNF SHA・
  summaries・sources・controls・reverifyのみa13 tracked15.48MB保存。
  Tracked `w37-drat-a13-round37-20261227`。
---

## 要約

Partial-spread a13 normalized tuple全16,807をexact direct CNF（x合計12、y合計5、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run2,672.124秒、solve合計3,252.3752秒・
conflicts16,660,407、raw2.384GB→xz393.947MB、drat-trim8,409.559秒。
Integrity checked16,807 bad0、fresh sample217/217、controls112checks・CNF
snapshot76/76。既存a14–a23の168,070と合わせ **normalized partial-spread
a13–a23十一target全184,877 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
