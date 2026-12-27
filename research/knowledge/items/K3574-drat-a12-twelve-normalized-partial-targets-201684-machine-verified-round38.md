---
id: K3574
title: "Round38 DRAT a12全16,807 tuples: exact direct CNF x sum11,y sum4で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample219/219、controls127checks。既存a13–a23と合わせ **normalized partial-spread a12–a23全12target201,684 tuplesが個別DRAT機械検証済み**（12target solve35,005.7316秒・conflicts230,987,580・raw24.051GiB→xz4.476GiB・drat90,458.77秒）（round39 K3577がtarget11全16,807もDRAT machine verification→十三target a11–a23計218,491 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all201684 normalized a12-a23 tuples DRAT verified
- twelve target partial-spread machine verified closure
- machine-checked a12 direct CNF certificate
relations:
- type: extends
  target: K3572
  note: "Round37 a13全16807と既存a14–a23 closureをtarget12 xsum11,ysum4へ下方拡張。12 target各16807合計201,684 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23,a21/22,a20,a19,a18,a17,a16,a15,a14,a13,a12"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a12–a23と別経路DRAT二系統。Target12直接CNF全16807 tuple machine-checked"
- type: related
  target: K3577
  note: "Round39 target11全16807 DRAT VERIFIEDを追加、a11–a23十三target218,491 tuple closure。既存a12–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a12-round38-20261227/README.md
  role: source
  note: "a12最終要約16807 DRAT VERIFIED,target12 encoding,controls127checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a12-round38-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x11,y4,controls,aggregates/integrity/reverify,twelve-target totals,scope/limits"
- path: research/experiments/w37-drat-a12-round38-20261227/full/results_summary_all.json
  role: certificate
  note: "a12集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed87.05s,xz252320120/raw1573749803,slowest idx16386,largest xz idx8533,longest drat idx16376"
- path: research/experiments/w37-drat-a12-round38-20261227/full/results_sorted.tsv
  role: certificate
  note: "a12 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHAbfac7720f22771e149194470ae37c5888debea56d44a22c8417b992574b01213"
- path: research/experiments/w37-drat-a12-round38-20261227/full/reverify_sample.json
  role: certificate
  note: "219/219 fresh drat-trim VERIFIED bad0 elapsed67.55s、every100th+boundary+top10"
- path: research/experiments/w37-drat-a12-round38-20261227/full/run_summary_20261228_045130.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed2429.7456498146057s,12workers57generations,xz252320120 raw1573749803"
- path: research/experiments/w37-drat-a12-round38-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK127checks elapsed385.23s: target12 fresh x11/y4 CardEnc all10m,SAT/UNSAT neighbors,joint accepted/rejected,55 byte regressions target13..24, semantic regressions,target24 witness"
- path: research/experiments/w37-drat-a12-round38-20261227/control_verify.log
  role: log
  note: "target24 idx7890 SAT decoded P/N24 tracked verify_found accepted; tracked a24 witness forced projection equal"
- path: research/experiments/w37-drat-a12-round38-20261227/postaudit_round38.json
  role: certificate
  note: "oktrue rows16807 target12 metadata/proof paths all a12 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a12-round38-20261227/encode.py
  role: verifier
  note: "target12 exact encoder x sum11,y sum4、regression controls対応"
- path: research/experiments/w37-drat-a12-round38-20261227/run_all.py
  role: solver
  note: "a12 chunked proof logging/drat-trim runner"
scope: "Round38 target12 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a12–a23十二target201,684 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約4.476GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target12 exact direct encoding**
  Corrected round37 target13 encoderをtarget12へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**11**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**4**。
  **Controls127/127 OK**（385.23秒）：target12 fresh mtotalizer bounds all10 m、
  x11 SAT vs10/12 UNSAT、y4 SAT vs3/5 UNSAT、joint accept(11,4) reject neighbors。
  Base A,C,D targets12–24同一。DIMACS byte regressions target13 vs tracked
  round37、target14 round36、15 round35、16 round34、17 round33、18 round32、
  19 round31、20 round29、22 round28、23/24 round27 exact（55比較）。
  Target24 idx7890 SAT decoded P/N24 tracked verify_found合格
  （hist{0:208,1:192}）、tracked a24 witness forced projection equal。
  All16807 tuple/geometry audit OK mismatch0。
  CNF totals across16807：variables84,698,737/base69,495,861（nv4,985..5,317,
  base4,131..4,161）、clauses611,662,247/base205,193,024（35,991..38,339）。
  x-card aux3,692/clauses20,705/top4,035、y-card bound4 per m、m分布従来同一
  `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run PID2620 started **2026-12-28 04:11:00→04:51:30 JST**、
  **elapsed2,429.74565秒（40.50分）**、12workers/chunk300/fresh pool、57generations、
  verified16,807,bad0,missing0,SAT0,proof failure0、throughput6.92/s（同時刻の
  anchored枚举/C4free SAT等CPU負荷を含むelapsed）、stderr0、alerts/incomplete/retry0。
  Slowest solve idx16386(m101): solve0.6733秒/conflicts1,074/drat1.1300秒/xz22,724B。
  Largest xz idx8533: xz70,764B/conflicts2,804/solve.3594秒。
  Longest drat idx16376:1.9210秒/xz18,252B。
  ```
    a12 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      1,695.9703 (mean.1009,min.0119,max.6733@idx16386)
    conflicts sum                    8,563,295 (mean509.5076,min40,max2,804@idx8533)
    decisions/propagations/restarts  10,620,321 /2,645,456,116 /207,145
    proof trace lines                238,436,898 (add99,021,404/del139,415,494)
    additions-only raw/xz bytes      1,573,749,803 /252,320,120
    drat-trim time sum               8,863.923秒 (mean.5274,min.223,max1.921@idx16376)
    drat_lemmas/core/res steps       99,038,211 /6,441,511 /337,002,090
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity `summarize.py`87.05秒：全16,807 xz/raw SHA/size・deletion-free・
  additions count・unexpected0 **checked16,807 bad0**。Fresh deterministic sample
  **219/219 VERIFIED bad0**67.55秒。Postaudit rows16807 all target12
  metadata/proof paths/RAT0、preflight CNF snapshot76/76一致、sorted ledger SHA
  bfac7720…b01213、completion order SHA
  28a67cad09466c2dba7154a75aae94957d0f34aa83066320162eaca718af3e79。
  No proof failure。
  
  **(3) Twelve-target closure partial-spread a12–a23 =201,684 tuples DRAT VERIFIED**
  ```
    target  tuples  solve_s    conflicts   raw proof B       xz proof B      drat_s
    a12     16807   1695.9703   8,563,295  1,573,749,803     252,320,120     8863.923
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
    合計   201684   35005.7316 230,987,580 25,825,065,906  4,806,224,300   90458.765
  ```
  xz合計4,806,224,300B=4.476GiB、raw25,825,065,906B=24.051GiB。
  12 target全201,684 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a12–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a11以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。Proof bodies a12約241MiB xzは
  integrity後scratch削除、trackedにはcompact ledgers・全raw/xz/CNF SHA・
  summaries・sources・controls・reverifyのみa12 tracked15.44MB保存。
  Tracked `w37-drat-a12-round38-20261227`。
---

## 要約

Partial-spread a12 normalized tuple全16,807をexact direct CNF（x合計11、y合計4、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run2,429.746秒、solve合計1,695.9703秒・
conflicts8,563,295、raw1.574GB→xz252.320MB、drat-trim8,863.923秒。
Integrity checked16,807 bad0、fresh sample219/219、controls127checks・CNF
snapshot76/76。既存a13–a23の184,877と合わせ **normalized partial-spread
a12–a23十二target全201,684 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
