---
id: K3580
title: "Round40 DRAT a10全16,807 tuples: exact direct CNF x sum9,y sum2で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample219/219、controls157checks。既存a11–a23と合わせ **normalized partial-spread a10–a23全14target235,298 tuplesが個別DRAT機械検証済み**（14target solve35,979.4184秒・conflicts234,518,129・raw24.716GiB→xz4.614GiB・drat106,804.34秒）（round41 K3583がtarget9全16,807もDRAT machine verification→十五target a9–a23計252,105 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all235298 normalized a10-a23 tuples DRAT verified
- fourteen target partial-spread machine verified closure
- machine-checked a10 direct CNF certificate
relations:
- type: extends
  target: K3577
  note: "Round39 a11全16807と既存a12–a23 closureをtarget10 xsum9,ysum2へ下方拡張。14 target各16807合計235,298 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23,a21/22,a20,a19,a18,a17,a16,a15,a14,a13,a12,a11,a10"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a10–a23と別経路DRAT二系統。Target10直接CNF全16807 tuple machine-checked"
- type: related
  target: K3583
  note: "Round41 target9全16807 DRAT VERIFIEDを追加、a9–a23十五target252,105 tuple closure。既存a10–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a10-round40-20261227/README.md
  role: source
  note: "a10最終要約16807 DRAT VERIFIED,target10 encoding,controls157checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a10-round40-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x9,y2,controls,aggregates/integrity/reverify,fourteen-target totals,scope/limits"
- path: research/experiments/w37-drat-a10-round40-20261227/full/results_summary_all.json
  role: certificate
  note: "a10集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed76.14s,xz59546956/raw289170662,slowest idx11907,largest xz idx12953,longest drat idx8718"
- path: research/experiments/w37-drat-a10-round40-20261227/full/results_sorted.tsv
  role: certificate
  note: "a10 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHA8bcef837e90b4d7ac9428871d3073873caed01c80c979124a10d775002a635d8"
- path: research/experiments/w37-drat-a10-round40-20261227/full/reverify_sample.json
  role: certificate
  note: "219/219 fresh drat-trim VERIFIED bad0 elapsed18.39s"
- path: research/experiments/w37-drat-a10-round40-20261227/full/run_summary_20261228_063428.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed2165.861522436142s,12workers57generations,xz59546956 raw289170662"
- path: research/experiments/w37-drat-a10-round40-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK157checks elapsed423.46s: target10 fresh x9/y2 CardEnc all10m,SAT/UNSAT neighbors,joint accepted/rejected,65 byte regressions,semantic regressions,target24 witness"
- path: research/experiments/w37-drat-a10-round40-20261227/postaudit_round40.json
  role: certificate
  note: "oktrue rows16807 target10 metadata/proof paths all a10 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a10-round40-20261227/encode.py
  role: verifier
  note: "target10 exact encoder x sum9,y sum2、regression controls対応"
- path: research/experiments/w37-drat-a10-round40-20261227/run_all.py
  role: solver
  note: "a10 chunked proof logging/drat-trim runner"
scope: "Round40 target10 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a10–a23十四target235,298 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約4.614GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target10 exact direct encoding**
  Corrected round39 target11 encoderをtarget10へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**9**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**2**。
  **Controls157/157 OK**（423.46秒）：target10 fresh mtotalizer bounds all10 m、
  x9 SAT vs8/10 UNSAT、y2 SAT vs1/3 UNSAT、joint accept(9,2) reject neighbors。
  Base A,C,D targets10–24同一。DIMACS byte regressions target11 vs tracked
  round39、target12 round38、13..24 tracked references（65比較）exact、semantic
  regressions target11..18、x blocks targets10..18 pairwise differ36/36。
  Target24 idx7890 SAT decoded P/N24 tracked verify_found合格、tracked a24 witness
  forced projection equal。All16807 tuple/geometry audit OK mismatch0。
  CNF totals across16807：variables84,698,737/base69,495,861、clauses611,672,831/
  base205,193,024（35,991..38,339）。x-card aux3,692/clauses20,705/top4,035、
  y-card bound2 per m、m分布従来同一
  `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run PID18044 started **2026-12-28 05:58:22→06:34:27 JST**、
  **elapsed2,165.86152秒（36.10分）**、12workers/chunk300/fresh pool、57generations、
  verified16,807,bad0,missing0,SAT0,proof failure0、throughput7.76/s（同時刻の
  orbit-blocking/CP-SAT等CPU負荷を含むelapsed）、stderr0、alerts/incomplete/retry0。
  Slowest solve idx11907(m104): solve0.3707秒/conflicts95/drat.4360秒/xz3,040B。
  Largest xz idx12953: xz7,924B/conflicts95/solve.0199秒。Longest drat idx8718:
  1.7990秒/xz3,056B。Max conflicts196 idx5926。
  ```
    a10 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      336.8719 (mean.0200,median.0157,max.3707@idx11907)
    conflicts sum                    814,353 (mean48.4532,max196@idx5926)
    decisions/propagations/restarts  942,605 /282,543,319 /1,097
    proof trace lines                39,661,406 (add29,617,633/del10,043,773)
    additions-only raw/xz bytes      289,170,662 /59,546,956
    drat-trim time sum               8,804.1744秒 (mean.5238,median.4490,max1.799@idx8718)
    drat_lemmas/core/res steps       29,634,440 /678,772 /44,030,612
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity summarize76.14秒 checked16,807 bad0。Fresh deterministic sample
  **219/219 VERIFIED bad0**18.39秒。Postaudit rows16807 all target10
  metadata/proof paths/RAT0、CNF snapshot76/76一致、sorted ledger SHA
  8bcef837…a635d8、completion raw order SHA87244f2b…5320ce。
  No proof failure。
  
  **(3) Fourteen-target closure partial-spread a10–a23 =235,298 tuples DRAT VERIFIED**
  ```
    target tuples solve_s    conflicts  raw proof B      xz proof B     drat_s
    a10 16807   336.8719       814,353   289,170,662      59,546,956     8804.174
    a11 16807   636.8149     2,716,196   424,711,988      88,012,780     7541.403
    a12 16807  1695.9703     8,563,295 1,573,749,803     252,320,120     8863.923
    a13 16807  3252.3752    16,660,407 2,383,911,840     393,947,064     8409.559
    a14 16807  3375.8117    18,720,869 2,606,036,182     432,116,236     8731.552
    a15 16807  2976.8191    19,033,087 2,702,592,831     443,269,392     7276.851
    a16 16807  3008.1296    20,305,369 2,871,770,839     473,372,776     7230.678
    a17 16807  2758.9927    19,955,542 2,886,369,604     472,440,532     6751.352
    a18 16807  2918.7584    20,737,312 2,987,919,130     497,138,896     7031.238
    a19 16807  2652.9994    20,296,113 1,448,271,200     345,981,804     6300.942
    a20 16807  2841.9577    21,360,461 1,552,777,605     368,503,436     6347.164
    a21 16807  3517.4025    23,231,358 1,720,181,349     407,253,428     8403.383
    a22 16807  3133.0025    20,124,285 1,464,129,199     344,657,648     8551.312
    a23 16807  2873.5125    21,999,482 1,627,356,324     375,222,968     6560.811
    合計235298  35979.4184  234,518,129 26,538,948,556 4,953,784,036  106804.342
  ```
  xz合計4,953,784,036B=4.614GiB、raw26,538,948,556B=24.716GiB。
  14 target全235,298 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a10–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a9以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。Proof bodies a10約56.79MiB xzは
  integrity後scratch削除、trackedにはcompact ledgers・全raw/xz/CNF SHA・
  summaries・sources・controls・reverifyのみa10 tracked15.24MB保存。
  Tracked `w37-drat-a10-round40-20261227`。
---

## 要約

Partial-spread a10 normalized tuple全16,807をexact direct CNF（x合計9、y合計2、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run2,165.862秒、solve合計336.8719秒・
conflicts814,353、raw289.171MB→xz59.547MB、drat-trim8,804.174秒。
Integrity checked16,807 bad0、fresh sample219/219、controls157checks・CNF
snapshot76/76。既存a11–a23の218,491と合わせ **normalized partial-spread
a10–a23十四target全235,298 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
