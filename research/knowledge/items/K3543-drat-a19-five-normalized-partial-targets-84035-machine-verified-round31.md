---
id: K3543
title: "Round31 DRAT a19全16,807 tuples: exact direct CNF x sum18,y sum11で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample200/200、controls32checks。K3524(a23)・K3528(a21/a22)・K3531(a20)と合わせ **normalized partial-spread a19–a23全5target84,035 tuplesが個別DRAT機械検証済み**（5target solve15,018.8746秒・conflicts107,011,699・raw7.276GiB→xz1.715GiB・drat36,163.61秒）（round32 K3552がtarget18全16,807もDRAT machine verification→六target a18–a23計100,842 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all84035 normalized a19-a23 tuples DRAT verified
- five target partial-spread machine verified closure
- machine-checked a19 direct CNF certificate
relations:
- type: extends
  target: K3531
  note: "Round29 a20全16807とa21-a23既存DRAT closureをtarget19 xsum18,ysum11へ下方拡張。5 target各16807合計84,035 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→drat-trim pipeline;a23 K3524,a21/22 K3528,a20 K3531,a19本項"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a15–a23と別経路DRAT二系統。Round9 CP-SAT a19 negativeを直接CNFで全16807 tuple machine-checkedへ強化"
- type: related
  target: K3552
  note: "Round32 target18全16807 DRAT VERIFIEDを追加、a18–a23六target100,842 tuple closure。既存a19–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a19-round31-20261227/README.md
  role: source
  note: "a19最終要約16807 DRAT VERIFIED,target19 encoding,controls32checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a19-round31-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x18,y11,controls,aggregates/integrity/reverify,five-target totals,scope/limits"
- path: research/experiments/w37-drat-a19-round31-20261227/full/results_summary_all.json
  role: certificate
  note: "a19集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed193.83s,xz345981804/raw1448271200,heavy idx9219"
- path: research/experiments/w37-drat-a19-round31-20261227/full/results_sorted.tsv
  role: certificate
  note: "a19 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHA8dbaf2762aaf7be28393acbba652cdbb8702605e288d0b2061b5ad3beb770551"
- path: research/experiments/w37-drat-a19-round31-20261227/full/reverify_sample.json
  role: certificate
  note: "200/200 fresh drat-trim VERIFIED bad0 elapsed80.78s、every100th+boundary+top10"
- path: research/experiments/w37-drat-a19-round31-20261227/full/run_summary_20261227_201457.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed1705.4363403320312s,12workers gens57,xz345981804 raw1448271200"
- path: research/experiments/w37-drat-a19-round31-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK32checks: target19 fresh x18/y11 CardEnc blocks over10 m,SAT/UNSAT neighbors,joint accepted/rejected, target20/22/23/24 byte regressions, controls"
- path: research/experiments/w37-drat-a19-round31-20261227/control_verify.log
  role: log
  note: "target24 idx7890 SAT decoded P/N24 tracked verify_found accepted; tracked a24 witness forced projection equal"
- path: research/experiments/w37-drat-a19-round31-20261227/postaudit_round31.json
  role: certificate
  note: "oktrue rows16807 target19 metadata nv=4035+m+y_aux, proof paths all a19 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a19-round31-20261227/encode.py
  role: verifier
  note: "target19 exact encoder x sum18,y sum11、targets19-24 regression controls対応"
- path: research/experiments/w37-drat-a19-round31-20261227/run_all.py
  role: solver
  note: "a19 chunked proof logging/drat-trim runner"
scope: "Round31 target19 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a19–a23五target84,035 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約1.715GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target19 exact direct encoding**
  Corrected round29 target20 encoderをtarget19へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**18**、
  C outside AMIE/AMO(Xp),AMO(Yp),x↔ORy、D C12¬(x∧y)、E redundant Σy=target−8=**11**。
  **Controls32 checks OK**（44.78秒）：target19 fresh CardEnc blocks all10 m、
  x18 SAT vs17/19 UNSAT、y11 SAT vs10/12 UNSAT、joint accept(18,11) reject neighbors。
  Base A,C,D targets19/20/22/23/24同一。Target23/24 exact DIMACS byte regression
  tracked round27、target22 round28、target20 corrected round29 each5 samples一致。
  Target24 idx7890 SAT decoded P/N24 tracked verify_found合格（hist{0:208,1:192}）、
  tracked a24 witness forced projection equal。All16807 tuple map vs round23/24/25
  ledgers crossers mismatch0、geometry audit OK。
  CNF totals across16807：variables84,698,737/base69,495,861（nv4,985..5,317,
  base4,131..4,161）、clauses611,989,600/base205,193,024（range36,008..38,356）。
  x-card aux3,692/clauses20,722/top4,035、y-card bound11 aux854..1,156/clauses
  3,182..4,852 per m。m分布従来同一 `{96:504,98:2016,99:3864,100:5292,
  101:3402,102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted full run started19:46:32→20:14:57 JST
  **elapsed1,705.43634秒（28.42分）**、12workers/chunk300/fresh pool、
  57 generations、verified_this_run16807,bad_attempts0,bad_rows0,still_missing0、
  rate9.86/s、stderr0、alerts/retryなし。Hard idx9219 clean:
  solve19.8361秒/conflicts195,737/raw16,671,795B/xz3,511,484B/drat18.897秒。
  ```
    a19 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      2,652.9994 (mean.1579,min.0298,max19.8361@9219)
    conflicts sum                    20,296,113 (mean1207.5988,min276,max195,737@9219)
    decisions/propagations/restarts  24,380,699 /5,374,224,388 /399,615
    proof trace lines                141,636,503 (add65,643,206/del75,993,297)
    additions-only raw/xz bytes      1,448,271,200 /345,981,804
    drat-trim time sum               6,300.942秒 (mean.3749,min.154,max18.897@9219)
    drat_lemmas/core/res steps       65,660,013 /15,771,797 /625,325,738
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity `summarize.py`193.83秒：全16,807 xz/raw SHA/size・deletion-free・
  additions count・unexpected0 **checked16,807 bad0**。Fresh deterministic sample
  **200/200 VERIFIED bad0**80.78秒。Postaudit rows16807 all target19
  metadata/proof paths/RAT0、preflight CNF snapshot76/76一致、sorted ledger SHA
  8dbaf276…770551、raw61e012cc…1fac79。No proof failure.
  
  **(3) Five-target closure partial-spread a19–a23 =84,035 tuples DRAT VERIFIED**
  ```
    target  tuples  solve_s    conflicts   raw proof B     xz proof B      drat_s
    a19     16807   2652.9994  20,296,113  1,448,271,200   345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605   368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349   407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199   344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324   375,222,968     6560.811
    合計    84035   15018.8746 107,011,699 7,812,715,677  1,841,619,284   36163.612
  ```
  xz合計1,841,619,284B=1.715GiB、raw7,812,715,677B=7.276GiB。
  5 target全84,035 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a19–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a18以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。
  Proof bodies上記a19約330MiB xzはintegrity後scratch削除、trackedには
  compact ledgers・全raw/xz/CNF SHA・summaries・sources・controls・reverifyのみ
  a19 tracked15.01MB保存。Tracked `w37-drat-a19-round31-20261227`。
---

## 要約

Partial-spread a19 normalized tuple全16,807をexact direct CNF（x合計18、y合計11、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run1,705.436秒、solve合計2,652.9994秒・
conflicts20,296,113、raw1.448GB→xz345.982MB、drat-trim6,300.94秒。
Integrity checked16,807 bad0、fresh sample200/200、controls32checks・CNF
snapshot76/76。既存a20–a23の67,228と合わせ **normalized partial-spread
a19–a23五target全84,035 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
