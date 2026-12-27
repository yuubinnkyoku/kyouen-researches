---
id: K3531
title: "Round29 DRAT a20 sound-mix全16,807 tuples: exact direct CNF x sum19,y sum12で全件UNSAT_VERIFIED・drat-trim VERIFIED exit0、RAT core0・0SAT/0fail/0missing。Integrity全16,807 bad0、fresh sample203/203、controls30checks。K3524(a23)・K3528(a21/a22)と合わせ **normalized partial-spread a20–a23全67,228 tuplesが個別DRAT機械検証済み**（4target solve合計12,365.8752秒・conflicts86,715,586・raw5.927GiB→xz1.393GiB・drat29,862.67秒）（round31 K3543がtarget19全16,807もDRAT machine verification→五target a19–a23計84,035 tuples closureへ拡張。存在/境界はK3541参照）"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all67228 normalized a20-a23 tuples DRAT verified
- machine-checked a20 sound-mix certificate
- partial-spread DRAT closure a20
relations:
- type: extends
  target: K3528
  note: "Round28 a21/a22各16807とK3524 a23全16807のDRAT検証を、target20 xsum19,ysum12へ拡張し全4target67,228 tuple closure"
- type: depends_on
  target: K3524
  note: "Same CaDiCaL195 proof-logging→additions-only deletion-free DRAT→drat-trim pipeline; a23 K3524,a21/a22 K3528,a20本項"
- type: depends_on
  target: K3484
  note: "Round24 a21/a22 homogeneous backtracking negatives、K3517 a23、K3482 a20 mixed certificateを別経路DRATで全件再検証。Full independent enumerator一致とも二系統"
- type: related
  target: K3530
  note: "Round29別成果。DRATはnormalized partial-spread a20–a23のmachine-checked UNSAT、K3527/K3530はS0-contained tradeのrigorous bound a≥35 restricted。互いに独立"
- type: related
  target: K3543
  note: "Round31 target19全16807 DRAT VERIFIEDを追加、a19–a23五target84,035 tuple closure。既存a20–a23は同内容で有効"

artifacts:
- path: research/experiments/w37-drat-a20-round29-20261227/README.md
  role: source
  note: "round29 a20最終要約:16807 DRAT VERIFIED、target20 encoding controls、integrity/sample/recovery scope"
- path: research/experiments/w37-drat-a20-round29-20261227/REPORT.md
  role: source
  note: "詳細報告: exact direct CNF, controls30checks, aggregates/integrity/reverify, scope/limits"
- path: research/experiments/w37-drat-a20-round29-20261227/full/results_summary_all.json
  role: certificate
  note: "a20集約:16807 verified,RATcore0,integrity checked16807 bad0 elapsed201.75s,xz368503436/raw1552777605,heavy idx9219"
- path: research/experiments/w37-drat-a20-round29-20261227/full/results_sorted.tsv
  role: certificate
  note: "a20 authoritative16807 rows idx順、raw/xz/CNF SHA・drat-trim stats。SHA eecfa0d1498fa0e4018b98d527f646005979bb4b3fc270b2ebdaf18d11fd1856"
- path: research/experiments/w37-drat-a20-round29-20261227/full/reverify_sample.json
  role: certificate
  note: "203/203 fresh drat-trim VERIFIED bad0 elapsed86.21s、every100th+boundary+top10"
- path: research/experiments/w37-drat-a20-round29-20261227/full/run_summary_20261227_185923.json
  role: log
  note: "single uninterrupted run16807 rows, bad0/missing0, elapsed1724.4976975917816s,12workers chunk300 gens57,xz368503436 raw1552777605"
- path: research/experiments/w37-drat-a20-round29-20261227/control_audit.log
  role: log
  note: "CONTROL AUDIT OK30checks: target20 x19/y12 semantic tests全m, target23/24 byte regression, a24 control accepted"
- path: research/experiments/w37-drat-a20-round29-20261227/control_verify.log
  role: log
  note: "target24 idx7890 SAT decoded P/N24 tracked verify_found VERIFIED"
- path: research/experiments/w37-drat-a20-round29-20261227/postaudit_round29.json
  role: certificate
  note: "oktrue rows16807 target20 metadata/proof paths all a20 additions-only RAT0;76/76 CNF snapshots match; errors[]"
- path: research/experiments/w37-drat-a20-round29-20261227/encode.py
  role: verifier
  note: "target20 exact encoder x sum19,y sum12、assert targets20–24/target23/24 controls対応"
- path: research/experiments/w37-drat-a20-round29-20261227/run_all.py
  role: solver
  note: "a20 chunked proof logging/drat-trim runner"
scope: "Round29 target20 normalized partial-spread全16,807 tupleのmachine-checked DRAT UNSAT。K3524 a23・K3528 a21/a22と合わせ4 target67,228 tuplesがexact direct encodingの下drat-trim VERIFIED。Encoding soundness/completeness・WLOG・tuple map・checkerはpaper proof+controls/auditに依拠しLean end-to-end formal proofではない。Proof bodies計約1.393GiB xzはintegrity後scratch削除、compact ledgers+全SHA/sources/controls/reverifyのみtracked。Nonpartial CP-SAT・a≥24 trade・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target20 generalized exact direct-selection CNF**
  Round28 a21/a22 runnerさらに一般化。Fixed K8 crossers、x_l343 Skew0=P\{line0}、
  y_l C12 m=N_extra。A Z0 exact-one x、B Σx=target−1=**19**、
  C outside336点AMO(Xp),AMO(Yp),x→ORy,y→ORx（Yp空はunit¬x）、
  D C12で¬(x∧y)、E Σy=target−8=**12** redundant。
  Controls30checks: target23/24 byte-identical tracked round27、target22 identical
  tracked round28 on5 samples；target20 m10値96,98,99,100,101,102,103,104,111,126で
  actual x block=fresh CardEnc.equals(bound19)、y block=fresh equals(bound12)。
  Semantic x19 SAT vs x18/20 UNSAT、y12 SAT vs y11/13 UNSAT、joint(19,12)SAT
  他UNSAT。Base A,C,D targets20/22/23/24同一。Target24 idx7890 SAT
  conflicts4,566 decoded P/N24 tracked verify_found合格、tracked round25 witness
  forced projection also accepted。Full all16807 tuple map vs round23/24/25 ledgers
  crossers mismatch0、history audit22.5s。
  CNF totals across16807: variables84,698,737/base69,495,861（nv4,985..5,317,
  base4,131..4,161）、clauses611,958,550/base205,193,024（range36,008..38,356）。
  x-card aux3,692/clauses20,722/top4,035、y-card bound12 aux854..1,156/clauses
  3,182..4,852 per m。m分布 `{96:504,98:2016,99:3864,100:5292,101:3402,
  102:672,103:504,104:504,111:48,126:1}`。
  
  **(2) Full run and verified aggregate**
  Single uninterrupted run started18:30:38→18:59:23 JST **elapsed1,724.4977秒
  （28.74分）**、12workers/chunk300/max25 tasks worker、57 fresh pool generations、
  verified_this_run16,807,bad_attempts0,bad_rows0,still_missing[],rate9.75/s。
  Hard idx9219 clean: solve20.6989秒/conflicts206,370/raw18,333,297B/xz3,839,928B/
  drat-trim20.712秒。次点xz234,604B/solve1.7855秒で残り小さい。
  ```
    a20 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      2,841.9577 (mean.1691,min.0472,max20.6989@9219)
    conflicts sum                    21,360,461 (mean1270.9265,min327,max206,370@9219)
    decisions/propagations/restarts  25,265,247 /5,768,525,966 /301,689
    proof trace lines                144,815,857 (add67,671,535/del77,144,322)
    additions-only raw/xz bytes      1,552,777,605 /368,503,436
    drat-trim time sum               6,347.164秒 (mean.3777,min.167,max20.712@9219)
    drat_lemmas/core/res steps       67,688,342 /15,932,509 /631,496,892
    RAT core positive rows            0（全proof deletion_free additions-only）
  ```
  Integrity `summarize.py`201.75秒：全16,807 xz/raw SHA/size・deletion-free末尾0・
  additions count・unexpected0 **checked16,807 bad0**。Fresh deterministic sample
  **203/203 VERIFIED bad0**86.21秒（CNF再生成SHA・xz/raw一致）。Postaudit
  rows16,807 all target20 metadata/proof paths/all RAT0、preflight CNF snapshot
  76/76一致、ledger sorted SHA eecfa0d1…fd1856・raw66b26c0a…af7e。
  
  **(3) Four-target closure partial-spread a20–a23 =67,228 tuples DRAT VERIFIED**
  ```
    target  tuples  solve_s   conflicts  raw proof B    xz proof B     drat_s
    a20     16807   2841.9577 21,360,461 1,552,777,605   368,503,436    6347.164
    a21     16807   3517.4025 23,231,358 1,720,181,349   407,253,428    8403.383
    a22     16807   3133.0025 20,124,285 1,464,129,199   344,657,648    8551.312
    a23     16807   2873.5125 21,999,482 1,627,356,324   375,222,968    6560.811
    合計    67228   12365.8752 86,715,586 6,364,444,477 1,495,637,480 29,862.670
  ```
  xz合計1,495,637,480B=1.393GiB、raw6,364,444,477B=5.927GiB。
  4 target全67,228 rows **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RAT core0、
  SAT/proof failure/missing0**。Round26–28の独立C++ enumerator full再現
  （K3482 a20 sound mix全行、K3517 a23/a21/a22全行）と合わせ、normalized
  partial a20–a23は **別実装full再現＋全tuple独立DRAT** の二系統。
  DRATはencoding correspondenceが正しいconditional machine-checked UNSATで、
  WLOG正規化・符号化完全性・CNF builder・drat-trimはpaper proof/audits/trusted。
  Lean/Coq end-to-end formalizationではない。a20以前やnonpartial CP-SAT、
  a≥24 trade、新2cover/Y0非存在は対象外。
  Proof bodies上記約1.393GiBはscratch-onlyでroot cleanup、trackedには
  compact ledgers・全raw/xz/CNF SHA・summaries・sources・controls・reverify
  のみ保存。a20 tracked15MB、a21/22各14.8MB、a2320.9MB。
  Tracked `w37-drat-a20-round29-20261227`README/REPORT/full ledger+summary+
  reverify/control/pre/postaudit/scripts。
---

## 要約

Partial-spread a20 sound-mix certificate全16,807 tupleを、exact direct-selection
CNF（x合計19、y合計12、Z0 exact-one、outside incidence equality、x/y排他）に
対しproof-logged CaDiCaL195→deletion-free additions-only DRAT→独立drat-trimで
全件検証しました。**16,807/16,807 UNSAT_VERIFIED・VERIFIED exit0、0 SAT/proof
failure/missing、RAT core0**。Run1,724.4977秒、solve合計2,841.9577秒・
conflicts21,360,461、raw1.553GB→xz368.5MB、drat-trim6,347.16秒。全xz+raw
再hash checked16,807 bad0、fresh sample203/203、controls30checks・CNF snapshot
76/76。K3524(a23)・K3528(a21/a22)と合わせ **normalized partial-spread
a20–a23全67,228 tupleが個別DRAT機械検証済み**となり、別実装full再現と併せ
二系統の検証が完成しました。符号化/WLOG・checkerのtrusted baseとLean未形式化・
proof bodies cleanedは従来通りです。
