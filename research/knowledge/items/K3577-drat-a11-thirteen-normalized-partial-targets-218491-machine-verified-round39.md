---
id: K3577
title: "Round39 DRAT a11全16,807 tuples: exact direct CNF x sum10,y sum3で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample221/221、controls142checks。既存a12–a23と合わせ **normalized partial-spread a11–a23全13target218,491 tuplesが個別DRAT機械検証済み**（13target solve35,642.5465秒・conflicts233,703,776・raw24.447GiB→xz4.558GiB・drat98,000.17秒）（round40 K3580がtarget10全16,807もDRAT machine verification→十四target a10–a23計235,298 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all218491 normalized a11-a23 tuples DRAT verified
- thirteen target partial-spread machine verified closure
- machine-checked a11 direct CNF certificate
relations:
- type: extends
  target: K3574
  note: "Round38 a12全16807と既存a13–a23 closureをtarget11 xsum10,ysum3へ下方拡張。13 target各16807合計218,491 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23,a21/22,a20,a19,a18,a17,a16,a15,a14,a13,a12,a11"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a11–a23と別経路DRAT二系統。Target11直接CNF全16807 tuple machine-checked"
- type: related
  target: K3580
  note: "Round40 target10全16807 DRAT VERIFIEDを追加、a10–a23十四target235,298 tuple closure。既存a11–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a11-round39-20261227/README.md
  role: source
  note: "a11最終要約16807 DRAT VERIFIED,target11 encoding,controls142checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a11-round39-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x10,y3,controls,aggregates/integrity/reverify,thirteen-target totals,scope/limits"
- path: research/experiments/w37-drat-a11-round39-20261227/full/results_summary_all.json
  role: certificate
  note: "a11集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed59.74s,xz88012780/raw424711988,slowest idx5273,largest xz idx7699,longest drat idx5162"
- path: research/experiments/w37-drat-a11-round39-20261227/full/results_sorted.tsv
  role: certificate
  note: "a11 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHA758b0357a5bcf7b98058928c855604a335dc7e863d696f47e979d2b51acb4862"
- path: research/experiments/w37-drat-a11-round39-20261227/full/reverify_sample.json
  role: certificate
  note: "221/221 fresh drat-trim VERIFIED bad0 elapsed18.02s"
- path: research/experiments/w37-drat-a11-round39-20261227/full/run_summary_20261228_054721.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed1828.2735424041748s,12workers57generations,xz88012780 raw424711988"
- path: research/experiments/w37-drat-a11-round39-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK142checks elapsed355.18s: target11 fresh x10/y3 CardEnc all10m,SAT/UNSAT neighbors,joint accepted/rejected,regressions target12..24,target24 witness"
- path: research/experiments/w37-drat-a11-round39-20261227/postaudit_round39.json
  role: certificate
  note: "oktrue rows16807 target11 metadata/proof paths all a11 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a11-round39-20261227/encode.py
  role: verifier
  note: "target11 exact encoder x sum10,y sum3、regression controls対応"
- path: research/experiments/w37-drat-a11-round39-20261227/run_all.py
  role: solver
  note: "a11 chunked proof logging/drat-trim runner"
scope: "Round39 target11 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a11–a23十三target218,491 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約4.558GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target11 exact direct encoding**
  Corrected round38 target12 encoderをtarget11へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**10**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**3**。
  **Controls142/142 OK**（355.18秒）：target11 fresh mtotalizer bounds all10 m、
  x10 SAT vs9/11 UNSAT、y3 SAT vs2/4 UNSAT、joint accept(10,3) reject neighbors。
  Base A,C,D targets11–24同一。DIMACS byte/semantic regressions target12 vs tracked
  round38、target13 round37、14 round36、15 round35、16 round34、17 round33、
  18 round32、19 round31、20 round29、22 round28、23/24 round27 exact。
  Target24 idx7890 SAT decoded P/N24 tracked verify_found合格、tracked a24 witness
  forced projection equal。All16807 tuple/geometry audit OK mismatch0。
  CNF totals across16807：variables84,698,737/base69,495,861、clauses611,666,783/
  base205,193,024（35,991..38,339）。x-card aux3,692/clauses20,705/top4,035、
  y-card bound3 per m、m分布従来同一
  `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run PID30044 started **2026-12-28 05:16:53→05:47:21 JST**、
  **elapsed1,828.27354秒（30.47分）**、12workers/chunk300/fresh pool、57generations、
  verified16,807,bad0,missing0,SAT0,proof failure0、throughput9.19/s（同時刻の
  anchored SAT/enum等CPU負荷を含むelapsed）、stderr0、alerts/incomplete/retry0。
  Slowest solve idx5273(m102): solve0.5759秒/conflicts372/drat1.2120秒/xz13,228B。
  Largest xz idx7699: xz24,008B/conflicts308/solve0.0866秒。
  Longest drat idx5162:3.0210秒/xz4,144B。
  ```
    a11 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      636.8149 (mean.0379,min.0097,max.5759@idx5273)
    conflicts sum                    2,716,196 (mean161.611,min20,max665)
    decisions/propagations/restarts  3,397,015 /899,472,456 /44,403
    proof trace lines                56,471,087 (add35,315,378/del21,155,709)
    additions-only raw/xz bytes      424,711,988 /88,012,780
    drat-trim time sum               7,541.403秒 (mean.4487,min.209,max3.021@idx5162)
    drat_lemmas/core/res steps       35,332,185 /1,848,824 /117,569,525
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity summarize59.74秒 checked16,807 bad0。Fresh deterministic sample
  **221/221 VERIFIED bad0**18.02秒。Postaudit rows16807 all target11
  metadata/proof paths/RAT0、preflight CNF snapshot76/76一致、sorted ledger SHA
  758b0357…1acb4862、completion order SHA
  2d965b96122c431f11ee289d5af9080c888cae89f30f747d5b627e5884666f0b。
  No proof failure。
  
  **(3) Thirteen-target closure partial-spread a11–a23 =218,491 tuples DRAT VERIFIED**
  ```
    target tuples solve_s   conflicts  raw proof B      xz proof B     drat_s
    a11 16807  636.8149       2,716,196   424,711,988      88,012,780     7541.403
    a12 16807 1695.9703       8,563,295 1,573,749,803     252,320,120     8863.923
    a13 16807 3252.3752      16,660,407 2,383,911,840     393,947,064     8409.559
    a14 16807 3375.8117      18,720,869 2,606,036,182     432,116,236     8731.552
    a15 16807 2976.8191      19,033,087 2,702,592,831     443,269,392     7276.851
    a16 16807 3008.1296      20,305,369 2,871,770,839     473,372,776     7230.678
    a17 16807 2758.9927      19,955,542 2,886,369,604     472,440,532     6751.352
    a18 16807 2918.7584      20,737,312 2,987,919,130     497,138,896     7031.238
    a19 16807 2652.9994      20,296,113 1,448,271,200     345,981,804     6300.942
    a20 16807 2841.9577      21,360,461 1,552,777,605     368,503,436     6347.164
    a21 16807 3517.4025      23,231,358 1,720,181,349     407,253,428     8403.383
    a22 16807 3133.0025      20,124,285 1,464,129,199     344,657,648     8551.312
    a23 16807 2873.5125      21,999,482 1,627,356,324     375,222,968     6560.811
    合計218491 35642.5465   233,703,776 26,249,777,894  4,894,237,080   98000.168
  ```
  xz合計4,894,237,080B=4.558GiB、raw26,249,777,894B=24.447GiB。
  13 target全218,491 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a11–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a10以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。Proof bodies a11約84MiB xzは
  integrity後scratch削除、trackedにはcompact ledgers・全raw/xz/CNF SHA・
  summaries・sources・controls・reverifyのみa11 tracked15.28MB保存。
  Tracked `w37-drat-a11-round39-20261227`。
---

## 要約

Partial-spread a11 normalized tuple全16,807をexact direct CNF（x合計10、y合計3、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run1,828.274秒、solve合計636.8149秒・
conflicts2,716,196、raw424.712MB→xz88.013MB、drat-trim7,541.403秒。
Integrity checked16,807 bad0、fresh sample221/221、controls142checks・CNF
snapshot76/76。既存a12–a23の201,684と合わせ **normalized partial-spread
a11–a23十三target全218,491 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
