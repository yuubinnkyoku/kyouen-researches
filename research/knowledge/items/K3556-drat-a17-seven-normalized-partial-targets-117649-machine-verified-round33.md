---
id: K3556
title: "Round33 DRAT a17全16,807 tuples: exact direct CNF x sum16,y sum9で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample205/205、controls52checks。既存a18–a23と合わせ **normalized partial-spread a17–a23全7target117,649 tuplesが個別DRAT機械検証済み**（7target solve20,696.6257秒・conflicts147,704,553・raw12.747GiB→xz2.618GiB・drat49,946.20秒）（round34 K3559がtarget16全16,807もDRAT machine verification→八target a16–a23計134,456 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all117649 normalized a17-a23 tuples DRAT verified
- seven target partial-spread machine verified closure
- machine-checked a17 direct CNF certificate
relations:
- type: extends
  target: K3552
  note: "Round32 a18全16807と既存a19–a23 closureをtarget17 xsum16,ysum9へ下方拡張。7 target各16807合計117,649 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23,a21/22,a20,a19,a18,a17"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a15–a23と別経路DRAT二系統。Target17直接CNF全16807 tuple machine-checked"
- type: related
  target: K3559
  note: "Round34 target16全16807 DRAT VERIFIEDを追加、a16–a23八target134,456 tuple closure。既存a17–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a17-round33-20261227/README.md
  role: source
  note: "a17最終要約16807 DRAT VERIFIED,target17 encoding,controls52checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a17-round33-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x16,y9,controls,aggregates/integrity/reverify,seven-target totals,scope/limits"
- path: research/experiments/w37-drat-a17-round33-20261227/full/results_summary_all.json
  role: certificate
  note: "a17集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed33.13s,xz472440532/raw2886369604,heavy idx9219"
- path: research/experiments/w37-drat-a17-round33-20261227/full/results_sorted.tsv
  role: certificate
  note: "a17 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHA1a8746ccbb46534d33cd44a161813b33ba71d806b75c6c3ba2aaf6cca8f2ccb7"
- path: research/experiments/w37-drat-a17-round33-20261227/full/reverify_sample.json
  role: certificate
  note: "205/205 fresh drat-trim VERIFIED bad0 elapsed22.05s、every100th+boundary+top10"
- path: research/experiments/w37-drat-a17-round33-20261227/full/run_summary_20261228_002048.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed1868.6298179626465s,12workers gens57,xz472440532 raw2886369604"
- path: research/experiments/w37-drat-a17-round33-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK52checks: target17 fresh x16/y9 CardEnc all10m,SAT/UNSAT neighbors,joint accepted/rejected,target18–24 DIMACS regressions"
- path: research/experiments/w37-drat-a17-round33-20261227/control_verify.log
  role: log
  note: "target24 idx7890 SAT decoded P/N24 tracked verify_found accepted; tracked a24 witness forced projection equal"
- path: research/experiments/w37-drat-a17-round33-20261227/postaudit_round33.json
  role: certificate
  note: "oktrue rows16807 target17 metadata/proof paths all a17 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a17-round33-20261227/encode.py
  role: verifier
  note: "target17 exact encoder x sum16,y sum9、regression controls対応"
- path: research/experiments/w37-drat-a17-round33-20261227/run_all.py
  role: solver
  note: "a17 chunked proof logging/drat-trim runner"
scope: "Round33 target17 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a17–a23七target117,649 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約2.618GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target17 exact direct encoding**
  Corrected round32 target18 encoderをtarget17へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**16**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**9**。
  **Controls52/52 OK**（75.8秒）：target17 fresh mtotalizer bounds all10 m、
  x16 SAT vs15/17 UNSAT、y9 SAT vs8/10 UNSAT、joint accept(16,9) reject neighbors。
  Base A,C,D targets17–24同一。Target18 DIMACS bytes tracked round32、target19
  round31、target23/24 round27、target22 round28、target20 round29 exact regressions。
  Target24 idx7890 SAT decoded P/N24 tracked verify_found合格（hist{0:208,1:192}）、
  tracked a24 witness forced projection equal。All16807 tuple map/geometry audit OK
  mismatch0。CNF totals across16807：variables84,698,737/base69,495,861
  （nv4,985..5,317,base4,131..4,161）、clauses611,688,613/base205,193,024
  （35,991..38,329）。x-card aux3,692/clauses20,722/top4,035、y-card bound9
  aux854..1,156、m分布従来同一 `{96:504,98:2016,99:3864,100:5292,101:3402,
  102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run started23:49:39→00:20:48 JST
  **elapsed1,868.62982秒（31.14分）**、12workers/chunk300/fresh pool、57generations、
  verified16,807,bad0,missing0,SAT0,proof failure0、rate8.99/s、stderr0、
  alerts/retry0。Hard idx9219 clean: solve12.1595秒/conflicts106,658/
  raw8,167,652B/xz1,716,544B/drat7.123秒。
  ```
    a17 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      2,758.9927 (mean.1642,min.032,max12.1595@9219)
    conflicts sum                    19,955,542 (mean1187.3352,min272,max106,658@9219)
    decisions/propagations/restarts  24,404,261 /5,400,031,995 /441,697
    proof trace lines                317,739,361 (add149,563,109/del168,176,252)
    additions-only raw/xz bytes      2,886,369,604 /472,440,532
    drat-trim time sum               6,751.352秒 (mean.4017,min.153,max7.123@9219)
    drat_lemmas/core/res steps       149,579,916 /15,183,142 /601,817,552
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity `summarize.py`33.13秒：全16,807 xz/raw SHA/size・deletion-free・
  additions count・unexpected0 **checked16,807 bad0**。Fresh deterministic sample
  **205/205 VERIFIED bad0**22.05秒。Postaudit rows16807 all target17
  metadata/proof paths/RAT0、preflight CNF snapshot76/76一致、sorted ledger SHA
  1a8746cc…f2ccb7、raw785c8695…a83282。No proof failure。
  
  **(3) Seven-target closure partial-spread a17–a23 =117,649 tuples DRAT VERIFIED**
  ```
    target  tuples  solve_s    conflicts   raw proof B       xz proof B      drat_s
    a17     16807   2758.9927  19,955,542  2,886,369,604     472,440,532     6751.352
    a18     16807   2918.7584  20,737,312  2,987,919,130     497,138,896     7031.238
    a19     16807   2652.9994  20,296,113  1,448,271,200     345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605     368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349     407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199     344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324     375,222,968     6560.811
    合計   117649   20696.6257 147,704,553 13,687,004,411  2,811,198,712   49946.202
  ```
  xz合計2,811,198,712B=2.618GiB、raw13,687,004,411B=12.747GiB。
  7 target全117,649 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a17–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a16以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。Proof bodies a17約451MiB xzは
  integrity後scratch削除、trackedにはcompact ledgers・全raw/xz/CNF SHA・
  summaries・sources・controls・reverifyのみa17 tracked15.17MB保存。
  Tracked `w37-drat-a17-round33-20261227`。
---

## 要約

Partial-spread a17 normalized tuple全16,807をexact direct CNF（x合計16、y合計9、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run1,868.630秒、solve合計2,758.9927秒・
conflicts19,955,542、raw2.886GB→xz472.441MB、drat-trim6,751.352秒。
Integrity checked16,807 bad0、fresh sample205/205、controls52checks・CNF
snapshot76/76。既存a18–a23の100,842と合わせ **normalized partial-spread
a17–a23七target全117,649 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
