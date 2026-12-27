---
id: K3559
title: "Round34 DRAT a16全16,807 tuples: exact direct CNF x sum15,y sum8で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample203/203、controls67checks。既存a17–a23と合わせ **normalized partial-spread a16–a23全8target134,456 tuplesが個別DRAT機械検証済み**（8target solve23,704.7553秒・conflicts168,009,922・raw15.422GiB→xz3.059GiB・drat57,176.88秒）（round35 K3562がtarget15全16,807もDRAT machine verification→九target a15–a23計151,263 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all134456 normalized a16-a23 tuples DRAT verified
- eight target partial-spread machine verified closure
- machine-checked a16 direct CNF certificate
relations:
- type: extends
  target: K3556
  note: "Round33 a17全16807と既存a18–a23 closureをtarget16 xsum15,ysum8へ下方拡張。8 target各16807合計134,456 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23,a21/22,a20,a19,a18,a17,a16"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a15–a23と別経路DRAT二系統。Target16直接CNF全16807 tuple machine-checked"
- type: related
  target: K3562
  note: "Round35 target15全16807 DRAT VERIFIEDを追加、a15–a23九target151,263 tuple closure。既存a16–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a16-round34-20261227/README.md
  role: source
  note: "a16最終要約16807 DRAT VERIFIED,target16 encoding,controls67checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a16-round34-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x15,y8,controls,aggregates/integrity/reverify,eight-target totals,scope/limits"
- path: research/experiments/w37-drat-a16-round34-20261227/full/results_summary_all.json
  role: certificate
  note: "a16集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed28.6s,xz473372776/raw2871770839,heavy idx9219"
- path: research/experiments/w37-drat-a16-round34-20261227/full/results_sorted.tsv
  role: certificate
  note: "a16 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHA37e8f1bf463f52c5d9f0c02d932e711713821b1b5c2a001b2fcb734aeb7dcb25"
- path: research/experiments/w37-drat-a16-round34-20261227/full/reverify_sample.json
  role: certificate
  note: "203/203 fresh drat-trim VERIFIED bad0 elapsed17.40s、every100th+boundary+top10"
- path: research/experiments/w37-drat-a16-round34-20261227/full/run_summary_20261228_010609.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed2053.3425481319427s,12workers gens57,xz473372776 raw2871770839"
- path: research/experiments/w37-drat-a16-round34-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK67checks elapsed106.12s: target16 fresh x15/y8 CardEnc all10m,SAT/UNSAT neighbors,joint accepted/rejected,target17/18/19/20/22/23/24 regressions"
- path: research/experiments/w37-drat-a16-round34-20261227/control_verify.log
  role: log
  note: "target24 idx7890 SAT decoded P/N24 tracked verify_found accepted; tracked a24 witness forced projection equal"
- path: research/experiments/w37-drat-a16-round34-20261227/postaudit_round34.json
  role: certificate
  note: "oktrue rows16807 target16 metadata/proof paths all a16 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a16-round34-20261227/encode.py
  role: verifier
  note: "target16 exact encoder x sum15,y sum8、regression controls対応"
- path: research/experiments/w37-drat-a16-round34-20261227/run_all.py
  role: solver
  note: "a16 chunked proof logging/drat-trim runner"
scope: "Round34 target16 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a16–a23八target134,456 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約3.059GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target16 exact direct encoding**
  Corrected round33 target17 encoderをtarget16へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**15**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**8**。
  **Controls67/67 OK**（106.12秒）：target16 fresh mtotalizer bounds all10 m、
  x15 SAT vs14/16 UNSAT、y8 SAT vs7/9 UNSAT、joint accept(15,8) reject neighbors。
  Base A,C,D targets16–24同一。DIMACS byte regressions target17 vs tracked
  round33、target18 round32、target19 round31、target20 round29、target22 round28、
  target23/24 round27 each idx0,1,100,7890,16806 exact。Target24 idx7890 SAT
  decoded P/N24 tracked verify_found合格（hist{0:208,1:192}）、tracked a24 witness
  forced projection equal。All16807 tuple map/geometry audit OK mismatch0。
  CNF totals across16807：variables84,698,737/base69,495,861（nv4,985..5,317,
  base4,131..4,161）、clauses611,653,669/base205,193,024（35,983..38,329）。
  x-card aux3,692/clauses20,705/top4,035、y-card bound8 aux854..1,156、m分布
  従来同一 `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,
  104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run PID29284 started **2026-12-28 00:31:56→01:06:09 JST**、
  **elapsed2,053.34255秒（34.22分）**、12workers/chunk300/fresh pool、57generations、
  verified16,807,bad0,missing0,SAT0,proof failure0、rate8.19/s、stderr0、
  alerts/incomplete/retry0。Hard idx9219 clean: solve5.5121秒/conflicts39,249/
  raw3,694,717B/xz764,048B/drat3.511秒。
  ```
    a16 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      3,008.1296 (mean.1790,min.0581,max5.5121@9219)
    conflicts sum                    20,305,369 (mean1208.1495,min344,max39,249@9219)
    decisions/propagations/restarts  24,476,726 /5,614,372,572 /429,025
    proof trace lines                329,729,053 (add151,285,526/del178,443,527)
    additions-only raw/xz bytes      2,871,770,839 /473,372,776
    drat-trim time sum               7,230.678秒 (mean.4302,min.198,max3.511@9219)
    drat_lemmas/core/res steps       151,302,333 /15,018,206 /595,348,798
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity `summarize.py`28.6秒：全16,807 xz/raw SHA/size・deletion-free・
  additions count・unexpected0 **checked16,807 bad0**。Fresh deterministic sample
  **203/203 VERIFIED bad0**17.40秒。Postaudit rows16807 all target16
  metadata/proof paths/RAT0、preflight CNF snapshot76/76一致、sorted ledger SHA
  37e8f1bf…7dcb25、raw033a96e4…8b2a24a（README記載）。No proof failure。
  
  **(3) Eight-target closure partial-spread a16–a23 =134,456 tuples DRAT VERIFIED**
  ```
    target  tuples  solve_s    conflicts   raw proof B       xz proof B      drat_s
    a16     16807   3008.1296  20,305,369  2,871,770,839     473,372,776     7230.678
    a17     16807   2758.9927  19,955,542  2,886,369,604     472,440,532     6751.352
    a18     16807   2918.7584  20,737,312  2,987,919,130     497,138,896     7031.238
    a19     16807   2652.9994  20,296,113  1,448,271,200     345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605     368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349     407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199     344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324     375,222,968     6560.811
    合計   134456   23704.7553 168,009,922 16,558,775,250  3,284,571,488   57176.880
  ```
  xz合計3,284,571,488B=3.059GiB、raw16,558,775,250B=15.422GiB。
  8 target全134,456 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a16–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a15以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。Proof bodies a16約451MiB xzは
  integrity後scratch削除、trackedにはcompact ledgers・全raw/xz/CNF SHA・
  summaries・sources・controls・reverifyのみa16 tracked15.26MB保存。
  Tracked `w37-drat-a16-round34-20261227`。
---

## 要約

Partial-spread a16 normalized tuple全16,807をexact direct CNF（x合計15、y合計8、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run2,053.343秒、solve合計3,008.1296秒・
conflicts20,305,369、raw2.872GB→xz473.373MB、drat-trim7,230.678秒。
Integrity checked16,807 bad0、fresh sample203/203、controls67checks・CNF
snapshot76/76。既存a17–a23の117,649と合わせ **normalized partial-spread
a16–a23八target全134,456 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
