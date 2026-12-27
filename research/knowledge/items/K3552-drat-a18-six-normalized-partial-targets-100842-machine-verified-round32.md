---
id: K3552
title: "Round32 DRAT a18全16,807 tuples: exact direct CNF x sum17,y sum10で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample209/209、controls37checks。K3524(a23)・K3528(a21/a22)・K3531(a20)・K3543(a19)と合わせ **normalized partial-spread a18–a23全6target100,842 tuplesが個別DRAT機械検証済み**（6target solve17,937.633秒・conflicts127,749,011・raw10.059GiB→xz2.178GiB・drat43,194.85秒）（round33 K3556がtarget17全16,807もDRAT machine verification→七target a17–a23計117,649 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all100842 normalized a18-a23 tuples DRAT verified
- six target partial-spread machine verified closure
- machine-checked a18 direct CNF certificate
relations:
- type: extends
  target: K3543
  note: "Round31 a19全16807と既存a20–a23 closureをtarget18 xsum17,ysum10へ下方拡張。6 target各16807合計100,842 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23 K3524,a21/22 K3528,a20 K3531,a19 K3543,a18本項"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a15–a23と別経路DRAT二系統。Target18直接CNF全16807 tuple machine-checked"
- type: related
  target: K3556
  note: "Round33 target17全16807 DRAT VERIFIEDを追加、a17–a23七target117,649 tuple closure。既存a18–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a18-round32-20261227/README.md
  role: source
  note: "a18最終要約16807 DRAT VERIFIED,target18 encoding,controls37checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a18-round32-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x17,y10,controls,aggregates/integrity/reverify,six-target totals,scope/limits"
- path: research/experiments/w37-drat-a18-round32-20261227/full/results_summary_all.json
  role: certificate
  note: "a18集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed31.07s,xz497138896/raw2987919130,heavy idx9219"
- path: research/experiments/w37-drat-a18-round32-20261227/full/results_sorted.tsv
  role: certificate
  note: "a18 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHA2ad2a1e198712eea9f5e7b9b12cb80f1c6647a795eff207c730566ab30dedff8"
- path: research/experiments/w37-drat-a18-round32-20261227/full/reverify_sample.json
  role: certificate
  note: "209/209 fresh drat-trim VERIFIED bad0 elapsed25.1s、every100th+boundary+top10"
- path: research/experiments/w37-drat-a18-round32-20261227/full/run_summary_20261227_233754.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed1988.1866433620453s,12workers gens57,xz497138896 raw2987919130"
- path: research/experiments/w37-drat-a18-round32-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK37checks: target18 fresh x17/y10 CardEnc all10m,SAT/UNSAT neighbors,joint accepted/rejected,target19/20/22/23/24 DIMACS regressions"
- path: research/experiments/w37-drat-a18-round32-20261227/control_verify.log
  role: log
  note: "target24 idx7890 SAT decoded P/N24 tracked verify_found accepted; tracked a24 witness forced projection equal"
- path: research/experiments/w37-drat-a18-round32-20261227/postaudit_round32.json
  role: certificate
  note: "oktrue rows16807 target18 metadata/proof paths all a18 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a18-round32-20261227/encode.py
  role: verifier
  note: "target18 exact encoder x sum17,y sum10、targets18-24 regression controls対応"
- path: research/experiments/w37-drat-a18-round32-20261227/run_all.py
  role: solver
  note: "a18 chunked proof logging/drat-trim runner"
scope: "Round32 target18 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a18–a23六target100,842 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約2.178GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target18 exact direct encoding**
  Corrected round31 target19 encoderをtarget18へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**17**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**10**。
  **Controls37/37 OK**（52.26秒）：target18 fresh CardEnc blocks all10 m、
  x17 SAT vs16/18 UNSAT、y10 SAT vs9/11 UNSAT、joint accept(17,10) reject neighbors。
  Base A,C,D targets18/19/20/22/23/24同一。Target19 DIMACS bytes tracked round31、
  target23/24 round27、target22 round28、target20 corrected round29 each5 samples
  （idx0,1,100,7890,16806）一致。Target24 idx7890 SAT decoded P/N24 tracked
  verify_found合格（hist{0:208,1:192}）、tracked a24 witness forced projection equal。
  All16807 tuple map/geometry audit OK mismatch0。
  CNF totals across16807：variables84,698,737/base69,495,861（nv4,985..5,317,
  base4,131..4,161）、clauses611,751,499/base205,193,024（range35,991..38,329）。
  x-card aux3,692/clauses20,722/top4,035、y-card bound10 aux854..1,156/clauses
  3,182..4,842 per m。m分布従来同一 `{96:504,98:2016,99:3864,100:5292,
  101:3402,102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run started23:04:45→23:37:53 JST
  **elapsed1,988.18664秒（33.14分）**、12workers/chunk300/fresh pool、57generations、
  verified16,807,bad0,missing0,SAT0,proof failure0、rate8.45/s、stderr0、
  alerts/retryなし。Hard idx9219 clean: solve17.2346秒/conflicts162,863/
  raw12,561,707B/xz2,647,160B/drat12.791秒。
  ```
    a18 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      2,918.7584 (mean.1737,min.0322,max17.2346@9219)
    conflicts sum                    20,737,312 (mean1233.8497,min265,max162,863@9219)
    decisions/propagations/restarts  24,997,656 /5,620,365,868 /332,601
    proof trace lines                309,646,079 (add149,853,179/del159,792,900)
    additions-only raw/xz bytes      2,987,919,130 /497,138,896
    drat-trim time sum               7,031.238秒 (mean.4184,min.181,max12.791@9219)
    drat_lemmas/core/res steps       149,869,986 /15,758,028 /622,050,065
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity `summarize.py`31.07秒：全16,807 xz/raw SHA/size・deletion-free・
  additions count・unexpected0 **checked16,807 bad0**。Fresh deterministic sample
  **209/209 VERIFIED bad0**25.1秒。Postaudit rows16807 all target18
  metadata/proof paths/RAT0、preflight CNF snapshot76/76一致、sorted ledger SHA
  2ad2a1e1…dedff8、raw5dc79c46…5b6407。No proof failure。
  
  **(3) Six-target closure partial-spread a18–a23 =100,842 tuples DRAT VERIFIED**
  ```
    target  tuples  solve_s    conflicts   raw proof B      xz proof B      drat_s
    a18     16807   2918.7584  20,737,312  2,987,919,130    497,138,896     7031.238
    a19     16807   2652.9994  20,296,113  1,448,271,200    345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605    368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349    407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199    344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324    375,222,968     6560.811
    合計   100842   17937.6330 127,749,011 10,800,634,807  2,338,758,180   43194.850
  ```
  xz合計2,338,758,180B=2.178GiB、raw10,800,634,807B=10.059GiB。
  6 target全100,842 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a18–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a17以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。
  Proof bodies上記a18約474MiB xzはintegrity後scratch削除、trackedには
  compact ledgers・全raw/xz/CNF SHA・summaries・sources・controls・reverifyのみ
  a18 tracked15.09MB保存。Tracked `w37-drat-a18-round32-20261227`。
---

## 要約

Partial-spread a18 normalized tuple全16,807をexact direct CNF（x合計17、y合計10、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run1,988.187秒、solve合計2,918.7584秒・
conflicts20,737,312、raw2.988GB→xz497.139MB、drat-trim7,031.238秒。
Integrity checked16,807 bad0、fresh sample209/209、controls37checks・CNF
snapshot76/76。既存a19–a23の84,035と合わせ **normalized partial-spread
a18–a23六target全100,842 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
