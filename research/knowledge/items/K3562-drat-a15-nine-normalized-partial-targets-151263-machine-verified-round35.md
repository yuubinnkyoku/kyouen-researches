---
id: K3562
title: "Round35 DRAT a15全16,807 tuples: exact direct CNF x sum14,y sum7で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample200/200、controls82checks。既存a16–a23と合わせ **normalized partial-spread a15–a23全9target151,263 tuplesが個別DRAT機械検証済み**（9target solve26,681.5744秒・conflicts187,043,009・raw17.939GiB→xz3.472GiB・drat64,453.73秒）（round36 K3568がtarget14全16,807もDRAT machine verification→十target a14–a23計168,070 tuples closureへ拡張）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all151263 normalized a15-a23 tuples DRAT verified
- nine target partial-spread machine verified closure
- machine-checked a15 direct CNF certificate
relations:
- type: extends
  target: K3559
  note: "Round34 a16全16807と既存a17–a23 closureをtarget15 xsum14,ysum7へ下方拡張。9 target各16807合計151,263 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23,a21/22,a20,a19,a18,a17,a16,a15"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a15–a23と別経路DRAT二系統。Target15直接CNF全16807 tuple machine-checked"
- type: related
  target: K3568
  note: "Round36 target14全16807 DRAT VERIFIEDを追加、a14–a23十target168,070 tuple closure。既存a15–a23は同内容で有効"
artifacts:
- path: research/experiments/w37-drat-a15-round35-20261227/README.md
  role: source
  note: "a15最終要約16807 DRAT VERIFIED,target15 encoding,controls82checks,integrity/sample/review scope"
- path: research/experiments/w37-drat-a15-round35-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x14,y7,controls,aggregates/integrity/reverify,nine-target totals,scope/limits"
- path: research/experiments/w37-drat-a15-round35-20261227/full/results_summary_all.json
  role: certificate
  note: "a15集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed31.38s,xz443269392/raw2702592831,heavy idx9219"
- path: research/experiments/w37-drat-a15-round35-20261227/full/results_sorted.tsv
  role: certificate
  note: "a15 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHAddd6c147592c8a8d029559bbf8a79505b0e34ccdbdb91662053b0d61b1a40e89"
- path: research/experiments/w37-drat-a15-round35-20261227/full/reverify_sample.json
  role: certificate
  note: "200/200 fresh drat-trim VERIFIED bad0 elapsed17.14s、every100th+boundary+top10"
- path: research/experiments/w37-drat-a15-round35-20261227/full/run_summary_20261228_015809.json
  role: log
  note: "single uninterrupted run16807 rows,bad0/missing0,elapsed2013.3447360992432s,12workers gens57,xz443269392 raw2702592831"
- path: research/experiments/w37-drat-a15-round35-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK82checks elapsed144.09s: target15 fresh x14/y7 CardEnc all10m,SAT/UNSAT neighbors,joint accepted/rejected,target16/17/18/19/20/22/23/24 regressions"
- path: research/experiments/w37-drat-a15-round35-20261227/control_verify.log
  role: log
  note: "target24 idx7890 SAT decoded P/N24 tracked verify_found accepted; tracked a24 witness forced projection equal"
- path: research/experiments/w37-drat-a15-round35-20261227/postaudit_round35.json
  role: certificate
  note: "oktrue rows16807 target15 metadata/proof paths all a15 additions-only RAT0;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a15-round35-20261227/encode.py
  role: verifier
  note: "target15 exact encoder x sum14,y sum7、regression controls対応"
- path: research/experiments/w37-drat-a15-round35-20261227/run_all.py
  role: solver
  note: "a15 chunked proof logging/drat-trim runner"
scope: "Round35 target15 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a15–a23九target151,263 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies約3.472GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target15 exact direct encoding**
  Corrected round34 target16 encoderをtarget15へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**14**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**7**。
  **Controls82/82 OK**（144.09秒）：target15 fresh mtotalizer bounds all10 m、
  x14 SAT vs13/15 UNSAT、y7 SAT vs6/8 UNSAT、joint accept(14,7) reject neighbors。
  Base A,C,D targets15–24同一。DIMACS byte regressions target16 vs tracked
  round34、target17 round33、target18 round32、target19 round31、target20 round29、
  target22 round28、target23/24 round27 exact。Target24 idx7890 SAT decoded
  P/N24 tracked verify_found合格（hist{0:208,1:192}）、tracked a24 witness forced
  projection equal。All16807 tuple/geometry audit OK mismatch0。
  CNF totals across16807：variables84,698,737/base69,495,861（nv4,985..5,317,
  base4,131..4,161）、clauses611,653,669/base205,193,024（35,983..38,329）。
  x-card aux3,692/clauses20,705/top4,035、y-card bound7 per m、m分布従来同一
  `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run PID24900 started **2026-12-28 01:24:36→01:58:09 JST**、
  **elapsed2,013.34474秒（33.56分）**、12workers/chunk300/fresh pool、57generations、
  verified16,807,bad0,missing0,SAT0,proof failure0、rate8.35/s、stderr0、
  alerts/incomplete/retry0。Hard idx9219 clean: solve3.5437秒/conflicts19,109/
  raw2,001,397B/xz389,892B/drat2.264秒。
  ```
    a15 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      2,976.8191 (mean.1771,min.0551,max3.5437@9219)
    conflicts sum                    19,033,087 (mean1132.45,min302,max19,109@9219)
    decisions/propagations/restarts  23,630,116 /5,326,570,821 /625,530
    proof trace lines                333,419,857 (add148,120,662/del185,299,195)
    additions-only raw/xz bytes      2,702,592,831 /443,269,392
    drat-trim time sum               7,276.851秒 (mean.433,min.195,max2.264@9219)
    drat_lemmas/core/res steps       148,137,469 /14,890,790 /590,378,681
    RAT core positive rows            0（全deletion_free additions-only）
  ```
  Integrity `summarize.py`31.38秒：全16,807 xz/raw SHA/size・deletion-free・
  additions count・unexpected0 **checked16,807 bad0**。Fresh deterministic sample
  **200/200 VERIFIED bad0**17.14秒。Postaudit rows16807 all target15
  metadata/proof paths/RAT0、preflight CNF snapshot76/76一致、sorted ledger SHA
  ddd6c147…a40e89、raw55d3c29…c3d95c。No proof failure。
  
  **(3) Nine-target closure partial-spread a15–a23 =151,263 tuples DRAT VERIFIED**
  ```
    target  tuples  solve_s    conflicts   raw proof B       xz proof B      drat_s
    a15     16807   2976.8191  19,033,087  2,702,592,831     443,269,392     7276.851
    a16     16807   3008.1296  20,305,369  2,871,770,839     473,372,776     7230.678
    a17     16807   2758.9927  19,955,542  2,886,369,604     472,440,532     6751.352
    a18     16807   2918.7584  20,737,312  2,987,919,130     497,138,896     7031.238
    a19     16807   2652.9994  20,296,113  1,448,271,200     345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605     368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349     407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199     344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324     375,222,968     6560.811
    合計   151263   26681.5744 187,043,009 19,261,368,081  3,727,840,880   64453.731
  ```
  xz合計3,727,840,880B=3.472GiB、raw19,261,368,081B=17.939GiB。
  9 target全151,263 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a15–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a14以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。Proof bodies a15約423MiB xzは
  integrity後scratch削除、trackedにはcompact ledgers・全raw/xz/CNF SHA・
  summaries・sources・controls・reverifyのみa15 tracked15.36MB保存。
  Tracked `w37-drat-a15-round35-20261227`。
---

## 要約

Partial-spread a15 normalized tuple全16,807をexact direct CNF（x合計14、y合計7、
Z0 exact-one、outside incidence equality、x/y排他）へ符号化し、
proof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof
failure/missing、RATcore0**。Run2,013.345秒、solve合計2,976.8191秒・
conflicts19,033,087、raw2.703GB→xz443.269MB、drat-trim7,276.851秒。
Integrity checked16,807 bad0、fresh sample200/200、controls82checks・CNF
snapshot76/76。既存a16–a23の134,456と合わせ **normalized partial-spread
a15–a23九target全151,263 tuplesが個別DRAT機械検証済み**。別実装full再現と
併せ二系統。符号化/WLOG/checker trusted、Lean未形式化、proof bodies cleaned。
