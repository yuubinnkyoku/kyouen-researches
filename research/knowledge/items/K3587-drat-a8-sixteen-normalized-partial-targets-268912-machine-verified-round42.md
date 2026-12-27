---
id: K3587
title: "Round42 DRAT a8全16,807 tuples: exact direct CNF x sum7,y sum0（m units）で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RATcore0・0SAT/0fail/0missing。Attempt1が984行検証後parent消失→--resumeで残り15,823完了。Integrity全16,807 bad0、fresh sample214/214、controls187checks。既存a9–a23と合わせ **normalized partial-spread a8–a23全16target268,912 tuplesが個別DRAT機械検証済み**（16target solve36,392.5465秒・conflicts234,761,902・raw25.214GiB→xz4.710GiB・drat130,528.91秒）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all268912 normalized a8-a23 tuples DRAT verified
- sixteen target partial-spread machine verified closure
- machine-checked a8 direct CNF y0 unit certificate
relations:
- type: extends
  target: K3583
  note: "Round41 a9全16807と既存a10–a23 closureをtarget8 xsum7,ysum0へ下方拡張。16 target各16807合計268,912 tuple全部個別machine-verified"
- type: depends_on
  target: K3524
  note: "Same proof-logged CaDiCaL195→additions-only deletion-free DRAT→independent drat-trim pipeline;a23,a21/22,a20,a19,a18,a17,a16,a15,a14,a13,a12,a11,a10,a9,a8"
- type: depends_on
  target: K3484
  note: "Full independent C++ enumerator negatives partial a8–a23と別経路DRAT二系統。Target8直接CNF全16807 tuple machine-checked"
artifacts:
- path: research/experiments/w37-drat-a8-round42-20261227/README.md
  role: source
  note: "a8最終要約16807 DRAT VERIFIED,target8 encoding y0 units,proof cleanup d-lines stripped,controls187checks,interrupted attempt1/resume provenance,integrity/sample/scope"
- path: research/experiments/w37-drat-a8-round42-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF x7,y0 unit,CaDiCaL proof tail cleanup,controls,aggregates/integrity/reverify,attempt1/resume,sixteen-target totals,scope/limits"
- path: research/experiments/w37-drat-a8-round42-20261227/full/results_summary_all.json
  role: certificate
  note: "a8集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed92.26s,xz57573800/raw284763604,slowest idx5374,largest xz idx8394,longest drat idx5241"
- path: research/experiments/w37-drat-a8-round42-20261227/full/results_sorted.tsv
  role: certificate
  note: "a8 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHAb45d9b9126f29f6c3ac064e83a150850ecb8ccee804be681ce901d4c0a4314ec"
- path: research/experiments/w37-drat-a8-round42-20261227/full/reverify_sample.json
  role: certificate
  note: "214/214 fresh drat-trim VERIFIED bad0 elapsed17.0s"
- path: research/experiments/w37-drat-a8-round42-20261227/full/run_summary_20261228_084217.json
  role: log
  note: "Resumed attempt2:retained984,verified_this_run15823,bad0/missing0,elapsed2635.214164495468s,12workers53generations,xz54246504 raw268337937 this segment"
- path: research/experiments/w37-drat-a8-round42-20261227/full/run_provenance.json
  role: log
  note: "Attempt1 PID33384 launched07:52:59, committed984 rows before parent vanished~07:54:37 stderr0; orphan workers stopped,tmp cleaned;attempt2 WMI PID29864 resume07:58:22 retained984"
- path: research/experiments/w37-drat-a8-round42-20261227/full/run_full_attempt1.log
  role: log
  note: "First attempt progress through984 committed rows before parent disappearance"
- path: research/experiments/w37-drat-a8-round42-20261227/full/run_full.log
  role: log
  note: "Resumed attempt2 log through15823 verified rows and END summary"
- path: research/experiments/w37-drat-a8-round42-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK187checks elapsed740.95s: target8 x7/y0 all10m SAT/UNSAT neighbors,joint(7,0),75 byte regressions,semantics,a24 witness"
- path: research/experiments/w37-drat-a8-round42-20261227/postaudit_round42.json
  role: certificate
  note: "oktrue rows16807 target8 metadata/proof paths all a8 additions-only RAT0;nv4131..4161/base4035+m;76/76 CNF snapshots match;errors[]"
- path: research/experiments/w37-drat-a8-round42-20261227/encode.py
  role: verifier
  note: "target8 exact encoder x sum7 over343 Skew0,y bound0 exactly m unit ¬y (aux0,nv4035+m)"
- path: research/experiments/w37-drat-a8-round42-20261227/run_all.py
  role: solver
  note: "a8 chunked proof logging/drat-trim runner; strips CaDiCaL trailing cleanup d lines before additions-only storage"
scope: "Round42 target8 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。a8–a23十六target268,912 tuplesがexact direct encoding下drat-trim VERIFIED。Encoding soundness/completeness・WLOG a≥8・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。CaDiCaL target8 proofs mostly unit-prop refutations; trailing cleanup deletion lines dropped, stored proofs deletion-free additions-only ending empty clause0 and independently drat-trim verified. Proof bodies約4.710GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・general trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target8 exact direct encoding**
  Corrected round41 target9 encoderをtarget8へ下方一般化。Fixed K8、x_l343 Skew0、
  y_l C12 m。A Z0 exact-one x、B Σx=target−1=**7**、C outside AMO/双方向含意、
  D C12¬(x∧y)、E redundant Σy=target−8=**0**。y bound0 fresh mtotalizerは
  ちょうどm個のunit `¬y_l`、aux0、nv=base4035+m（4131..4161）、clauses
  32,905..33,613。x bound7 fresh mtot aux3,692/clauses20,705/top4,035。
  **Controls187/187 OK**（740.95秒）：target8 fresh mtotalizer all10 m、
  x7 SAT vs6/8 UNSAT、y0 SAT vs1 UNSAT、joint(7,0) accept、(6,0),(8,0),(7,1)
  reject、75 DIMACS byte regressions target9 vs round41 + targets10..24 refs、
  semantic regressions target9..18、target24 idx7890 SAT decoded verify_found合格、
  tracked a24 forced witness equal。All16807 tuple/geometry audit OK mismatch0。
  m分布従来同一 `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,
  103:504,104:504,111:48,126:1}`。
  Proof-log edge：target8のCaDiCaL proofは主にunit-propagation refutationで
  空clause`0`の後にcleanup deletion lines（例`d -4138 0`）が続く。旧assertが
  これをALERTにしたが、全ての`d `行をdropしたadditions-only proof（空clauseで終了）
  を保存しdrat-trim VERIFIED。Pilot idx0 additions-only raw12,073B/xz2,576B合格。
  Protocolはdeletion-free additions-only維持。
  
  **(2) Interrupted attempt1・resumed completion**
  - Attempt1：07:52:59 JST detached12workers PID33384。**984 rowsを
    UNSAT_VERIFIED**（各CaDiCaL UNSAT＋fresh drat-trim VERIFIED）までcommitした後、
    parent processが~07:54:37にtraceback/END/summaryなしで消失（stderr0）。
    Orphaned12 workersをparent PIDで特定・停止、stale tmp除去、committed proofs保持。
  - Attempt2：07:58:22 JST WMI detached PID29864 `run_all.py --resume`、
    984 rows retained、remaining**15,823 todo**、12workers/chunk300/fresh pools
    53generations。Ended~08:42:17 JST、resumed segment elapsed
    **2,635.21416秒（43.92分）**、平均6.00 rows/s、stored xz54.25MB/raw268.34MB
    in this segment、0alert/incomplete/retry、stderr0。
  - 984＋15,823=**16,807/16,807 UNSAT_VERIFIED**。Combined final proof totals
    raw284,763,604B/xz57,573,800B。Attempt1は独立完了runでなくresumed completion、
    timingは共有host負荷・中断/再開を含む。Full records run_full_attempt1.log、
    run_full.log、run_provenance.json、run_summary_20261228_084217.json。
  
  **(3) Final verified aggregate（16,807 rows）**
  ```
    UNSAT_VERIFIED / VERIFIED exit0   16,807 /16,807
    SAT/nonUNSAT/proof fail/missing   0/0/0/0（bad attempts0）
    solve_s sum                       110.0241（mean.0065,min.0015,max.2912@idx5374）
    conflicts sum                     16,498（mean.9816,min0,max1；y0 unit簡略化）
    decisions/propagations/restarts   0 /27,695,727 /0
    proof trace lines                 43,129,191（add32,011,011/del11,118,180 cleanup dropped）
    stored additions-only raw/xz      284,763,604 /57,573,800（271.57/54.91MiB）
    drat-trim sum                     11,527.111秒（mean.6859,min.187,max4.223@idx5241）
    drat_lemmas/core/res steps        32,027,818 /16,807 /419,003
    RAT core positive rows             0（全deletion-free additions-only）
  ```
  Slowest solve idx5374 .2912秒/conf1/drat?; largest xz idx8394 7,180B/conf1/
  solve.0031秒；longest drat idx5241 4.2230秒/conf1/xz?。Integrity summarize
  92.26秒 checked16,807 bad0,unexpected files none。Fresh sample
  **214/214 VERIFIED bad0**17.0秒。Postaudit16,807 rows all target8 metadata/
  proof paths/RAT0、nv distribution exact、CNF snapshot76/76一致。Sorted ledger SHA
  b45d9b9126f29f6c3ac064e83a150850ecb8ccee804be681ce901d4c0a4314ec。
  
  **(4) Sixteen-target closure partial-spread a8–a23 =268,912 tuples DRAT VERIFIED**
  ```
    target tuples solve_s    conflicts  raw proof B      xz proof B     drat_s
    a8  16807    110.0241     16,498    284,763,604      57,573,800    11527.111
    a9  16807    303.1040    227,275    249,891,965      45,664,436    12197.460
    a10 16807    336.8719    814,353    289,170,662      59,546,956     8804.174
    a11 16807    636.8149  2,716,196    424,711,988      88,012,780     7541.403
    a12 16807   1695.9703  8,563,295  1,573,749,803     252,320,120     8863.923
    a13 16807   3252.3752 16,660,407  2,383,911,840     393,947,064     8409.559
    a14 16807   3375.8117 18,720,869  2,606,036,182     432,116,236     8731.552
    a15 16807   2976.8191 19,033,087  2,702,592,831     443,269,392     7276.851
    a16 16807   3008.1296 20,305,369  2,871,770,839     473,372,776     7230.678
    a17 16807   2758.9927 19,955,542  2,886,369,604     472,440,532     6751.352
    a18 16807   2918.7584 20,737,312  2,987,919,130     497,138,896     7031.238
    a19 16807   2652.9994 20,296,113  1,448,271,200     345,981,804     6300.942
    a20 16807   2841.9577 21,360,461  1,552,777,605     368,503,436     6347.164
    a21 16807   3517.4025 23,231,358  1,720,181,349     407,253,428     8403.383
    a22 16807   3133.0025 20,124,285  1,464,129,199     344,657,648     8551.312
    a23 16807   2873.5125 21,999,482  1,627,356,324     375,222,968     6560.811
    合計268912  36392.5465 234,761,902 27,073,604,125 5,057,022,272  130528.913
  ```
  xz合計5,057,022,272B=4.710GiB、raw27,073,604,125B=25.214GiB。
  16 target全268,912 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、
  SAT/proof failure/missing0**。Round26–28独立C++ enumerator full再現と合わせ、
  normalized partial a8–a23は別実装full再現＋全tuple独立DRATの二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSAT、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a7以前やnonpartial CP-SAT、
  general trade、新2cover/Y0非存在は対象外。Proof bodies a8約54.91MiB xzは
  integrity後scratch削除、trackedにはcompact ledgers・全raw/xz/CNF SHA・
  summaries・sources・controls・reverifyのみa8 tracked14.97MB保存。
  Tracked `w37-drat-a8-round42-20261227`。
---

## 要約

Partial-spread a8 normalized tuple全16,807をexact direct CNF（x合計7、y合計0＝
m個のunit ¬y）へ符号化し、proof-logged CaDiCaL195→cleanup deletionsを除去した
deletion-free additions-only DRAT→独立drat-trimで全件検証。**16,807/16,807
UNSAT_VERIFIED・VERIFIED exit0、0SAT/proof failure/missing、RATcore0**。
Attempt1が984行検証後にparent消失したため、--resumeで残り15,823を完了
（resumed2,635.214秒、最終solve合計110.0241秒・conflicts16,498、raw
284.764MB→xz57.574MB、drat-trim11,527.111秒）。Integrity checked16,807 bad0、
fresh sample214/214、controls187checks・CNF snapshot76/76。既存a9–a23の
252,105と合わせ **normalized partial-spread a8–a23十六target全268,912 tuplesが
個別DRAT機械検証済み**。別実装full再現と併せ二系統。符号化/WLOG/checker trusted、
Lean未形式化、proof bodies cleaned。
