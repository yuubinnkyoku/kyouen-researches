---
id: K3594
title: "Round45 excluded-orbit proof progress：長時間CaDiCaL proof runがk5 **idx22,34,35,59を新規外部DRAT UNSAT証明**→外部machine-checked **81/104 orbits・重み3,194/3,948=80.902%**（k≥6全67＋k5 14）。丸ごと残る未外部証明は23 orbits・重み754（k5は[25,46,47]のみ）。Extended multi-seed CP-SATはidx3/idx15へ**16 runs全てUNKNOWN**でCP-SAT-reported closedは102/104のまま。**idx57 no-new-block formulaをMapleChronoが912.581秒/conflicts1,901,490でUNSAT（exit0, solver-reported, DRATなし）**→known-block内部4+4のDRAT exact証明と合わせ、MapleChrono UNSATを信頼する条件付きでfixed-P exact count=8。Whole-formula DRAT certification未達。新valid identity **E0:=Σ_{O6 pair E-neutral}=12**（全37296 known masks zero failures）。T≥37296のまま"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- round45 external DRAT81 orbits weight3194 k5 new idx22 34 35 59
- MapleChrono UNSAT idx57 no new block conditional exact8
- E0 identity12 O6 degree6 points
relations:
- type: extends
  target: K3591
  note: "Round44 external DRAT77 weight2870, CP-SAT reported102/104 remaining idx3,idx15. Round45 adds4 external DRAT k5 certs idx22,34,35,59 weight324→81/104 weight3194/3948=80.902%; CP-SAT extended16 runs no closure remains102/104. idx57 whole no-new-block MapleChrono UNSAT solver-reported gives conditional fixed-P exact8 beyond Round44 internal-block DRAT exactness"
- type: related
  target: K3586
  note: "Exact total T unknown; T>=37296 only. idx57 fixed-P exact8 conditional on MapleChrono UNSAT (whole-formula DRAT absent), not global T=37296. SharpSAT etc no count."
- type: related
  target: K3585
  note: "Pair subset reps/weights/census counts. K3594 adds E0=12 aggregate identity and idx57 no-new-block solver evidence; other known orbit totals remain census frequencies"
- type: related
  target: K3608
  note: "Round46 follow-up: new external DRAT idx25,46,47→all k5 17/17 and external84/104 weight3302/3948=83.637%; CP-SAT remains102/104; final2 Round46 16runs UNKNOWN; fixed-MM split8/23 INFEASIBLE; idx57 whole proof retries timeout"
- type: related
  target: K3606
  note: "Round47 idx57 whole-formula no-new-block DRAT UNSAT verified by independent drat-trim exit0 s VERIFIED738.323s worker and739.030s root→exact count8 machine-certified, upgrading Round45 MapleChrono conditional exact8"
artifacts:
- path: research/experiments/w37-k5-proof-round45-20261227/REPORT.md
  role: source
  note: "Final long DRAT report:4 new external verified k5 idx22,34,35,59; raw/xz/conflicts totals, timings,7 timeouts,hash-only xz reverify4/4, scope"
- path: research/experiments/w37-k5-proof-round45-20261227/summary.json
  role: certificate
  note: "verified_runs4/verified_orbits[22,34,35,59],weighted324;raw772139306B,xz200035052B,conflicts6040668,solve2233.191188s,drat971.074304s;timeouts[6,8,9,23,27,7,10]"
- path: research/experiments/w37-k5-proof-round45-20261227/verified_orbits.csv
  role: data
  note: "Per-idx new4 k5 proof hashes/sizes/times/conflicts"
- path: research/experiments/w37-k5-proof-round45-20261227/proofs/idx022_cad195_r45/proof.drat.xz
  role: certificate
  note: "Example new compressed full raw DRAT proof; all4 tracked under proofs/idxNNN_cad195_r45/proof.drat.xz total200,035,052B (raw772,139,306B). Fresh drat-trim s VERIFIED exit0, xz redecompress raw hash reverified4/4"
- path: research/experiments/w37-noblock-round45-20261227/REPORT.md
  role: source
  note: "MapleChrono UNSAT idx57 fixed-P all-known-blocks-excluded formula solver-reported not DRAT; formula details/hash, known30 block proofs reverified,timed out CaDiCaL proof workers, secondary idx16/18 timeout"
- path: research/experiments/w37-noblock-round45-20261227/summary.json
  role: log
  note: "idx57 MapleChrono result elapsed912.581s exit0 conflicts1901490 restarts3699 decisions2186411 propagations92737572; no DRAT whole-formula; timers/timeouts"
- path: research/experiments/w37-noblock-round45-20261227/block_proof_reverification.json
  role: certificate
  note: "Fresh drat-trim re-verification all30 Round44 known singleton-block exactness proofs s VERIFIED exit0; idx57 fixknown CNF hashes match round44 manifest"
- path: research/experiments/w37-noblock-round45-20261227/runs/idx57_proof_w1/idx57_maplechrono_both.json
  role: log
  note: "Solver-reported UNSAT raw JSON for idx57 no-new-block formula:exit0,912.581s,conflicts1901490; MapleChrono no proof emitted"
- path: research/experiments/w37-final2-round45-20261227/REPORT.md
  role: source
  note: "Extended multi-seed CP-SAT final report:16 runs seeds6-13 on idx3/15 allUNKNOWN,no feasible/infeasible; times/branches/conflicts; remains102/104"
- path: research/experiments/w37-final2-round45-20261227/summary.json
  role: log
  note: "Per-run final outcomes: idx3 seeds6-9 UNKNOWN1700s,10-13 UNKNOWN1256.4s;idx15 same. No closures,no FEASIBLE. Validator tested synthetic Y0"
- path: research/experiments/w37-agg-final-round45-20261227/REPORT.md
  role: source
  note: "New sound identity E0=sum O6 E-neutral counts=12 from12 degree6 points each on2 O6 neutrals; equivalent balances; validated all37296 known masks zero failures; enhanced-cut CP-SAT idx3/15 420s UNKNOWN, no closure"
- path: research/experiments/w37-agg-final-round45-20261227/validate_identities.out
  role: certificate
  note: "All37296 census masks pass new aggregate identities zero failures"
scope: "Bounded proof/count progress. New4 external full raw DRAT certificates conditional tracked CNF+pair units. Cumulative external81/104 orbits weight3194/3948=80.902% computed from tracked pairline weights; k5 external14/17 leaves[25,46,47], k>=6 all67 external. CP-SAT-reported closures remain102/104 weight3864/3948=97.872% (not all proof-audited). idx57 fixed-P exact8 conditional on trusting MapleChrono solver-reported UNSAT; whole-formula DRAT/machine proof absent. idx16/18 totals unresolved; no exact total T. No outside witness."
evidence: |
  **(1) 新規4 k5 orbitsの外部DRAT証明→累計81/104**
  Worker k5-proof45：PySAT CaDiCaL195 with_proof=True、tracked residual CNF＋
  各excluded pair repの12 pair units、tlim1620秒（retry1500等）。Full raw DRAT
  with deletionsをfresh tracked-source drat-trimがexit0 `s VERIFIED`したもののみ。
  ```
    idx k5 pairs          orbit size solve_s  conflicts raw bytes    xz bytes   drat_s
    22     0,1,2,3,6          72    128.392    689,245    88,696,279   22,699,828   92.230
    34     0,1,2,6,7         144    244.689  1,025,364   138,863,459   35,569,620  141.170
    35     0,2,3,6,7          72    635.714  1,748,944   214,756,222   55,887,284  257.490
    59     0,2,3,7,8          36   1224.396  2,577,115   329,823,346   85,878,320  480.180
    合計                     324   2233.191  6,040,668   772,139,306  200,035,052  971.074
  ```
  All4 drat_exit0・s VERIFIED、raw proof bytes total **772,139,306B**→xz
  **200,035,052B** tracked `w37-k5-proof-round45/proofs/idxNNN_cad195_r45/proof.drat.xz`。
  Posthoc reverify_hash_only：all4 xz decompressでxz hash・raw SHA・size match4/4、
  SHA256SUMS60entries mismatch0。Fresh drat-trim sanity control tracked Round43
  idx110 proof VERIFIED exit0。Raw proofs temporary deleted after xz。
  Timeouts（proofなし）：idx6(k3 size12),8(k3 size4),9(k4 size12),23(k4 size12)
  各~1622秒、idx27 k4~1552秒、retry idx7/10 k4~1502秒。No SAT/unexpected。
  
  **累計external coverage**：
  Round43 67(k≥6: k6 22,k7 17,k8 15,k9 7,k10 4,k11 1,k12 1) weight2510。
  Round44 +10 k5 weight360。Round45 +4 k5 weight324。
  合計 **81/104 excluded orbits・重み2510+360+324=3194/3948=80.9017%**。
  k5はexternal verified **14/17**、残り外部未証明k5は **[25,46,47]**（各size36、
  合計108）。残りexternal未証明全体は **23 orbits・重み754/3948=19.098%**。
  （worker closing messageの「remaining1114」は算術誤り；tracked orbit tableから
  root再計算で754が正、3194+754=3948を確認。）
  
  **(2) Extended multi-seed CP-SAT idx3/idx15：16 runs all UNKNOWN**
  Worker final2-cpsat45：OR-Tools CP-SAT9.15.6755 single-worker、lin1=1,presolve1,
  sym2, random seeds。Round44のmanagerはWindows PermissionErrorでstatus更新停止
  したがchildren生存、resilient monitor45.pyがattachしwave2起動。
  ```
    idx  seeds6..9: 1700秒 UNKNOWN branches / conflicts
    3    s6 748,256/75,269; s7 958,654/69,605; s8 788,044/75,656; s9 663,906/77,412
    15   s6 966,679/77,809; s7 1,006,703/74,366; s8 951,865/76,826; s9 1,292,942/75,596
    idx  seeds10..13: 1256.4秒 UNKNOWN
    3    s10 790,613/66,914; s11 544,350/68,807; s12 754,973/66,515; s13 608,351/64,828
    15   s10 694,837/65,569; s11 957,798/68,146; s12 929,081/70,098; s13 776,948/67,469
  ```
  16/16 UNKNOWN、INFEASIBLE0・FEASIBLE0。Validator synthetic Y0 loads{2:400}合格。
  CP-SAT-reported closureはRound44の **102/104・重み3864/3948=97.872%**から不変。
  残る未closedは **idx3(k2,size12)・idx15(k3,size72)** の2 orbits・重み84のみ。
  幾何/CNF妥当性はtracked residual.cnf/round44 inputs使用。
  
  **(3) idx57 no-new-block：MapleChrono UNSAT solver-reported→条件付きexact8**
  Worker noblock45：fixed-P idx57 formula=`both`：
  tracked residual.cnf（SHA cf599…再検証）＋12 fixed-P unit clauses＋8 full-model
  blocking clauses(length96)＋2 short known-singleton-block clauses。20734 clauses、
  SHA256 `7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303`。
  Short clausesはRound44のknown-block内部exact proofsからentailed。
  PySAT **MapleChrono**が **UNSAT**、exit0、elapsed**912.581秒**、conflicts
  **1,901,490**、restarts3699、decisions2,186,411、propagations92,737,572。
  Known blocks2つ（k0,k4、内部4+4）の30 block proofs全件をfresh drat-trimで再検証
  30/30 `s VERIFIED` exit0、idx57 fixknown CNF hashesもRound44 manifest一致。
  ⇒ **MapleChrono UNSATを信頼する条件付きで新singleton blockなし、fixed-P
  idx57 total completion count=8（4+4）**。
  **厳格な限界**：MapleChronoはDRAT proofをemitしない（toy UNSATでもget_proof空）。
  CaDiCaL195/300 proof workersは1230秒external wallでkillされ結果/proofなし、
  c195 allvars/glucose42/c153もtimeout。Whole no-new-block formulaのDRAT
  certificateは**未取得**、完全machine-checked exact count8ではない。
  Secondary idx16/18：MapleChrono＋CaDiCaL300 proof各300秒全EXTERNAL_TIMEOUT、
  結果/proofなし。Known-block internal counts14 eachはRound44でDRAT exactのまま。
  Excess/outside modelなし。
  
  **(4) New sound aggregate identity E0=12・cuts**
  Worker agg-final45：D2のoff-pair 300点を分類。degree6の12点はO6各pairから1本ずつ
  計6本のE-neutralのみを含み、各O6 E-neutralはその12点中ちょうど2点を通る。
  Degree6点はdemand2なので合計から **E0 := Σ_{pr∈O6} E_pr = 12** を得る。
  同値balanced identities `Z−MM=12+3k`、`Eo+2Z=72+4k`も追加。全37,296 known
  census masksで**zero failures**検証。Enhanced-cut CP-SATはknown固定P control
  accepted／known-infeasible k5 control INFEASIBLE0.89秒、idx3 seed1 420秒
  UNKNOWN181,989branches/19,587conflicts、idx15 seed2 420秒UNKNOWN206,772/
  20,678。Cutsはsoundに強化するがfull point equationsと独立でなくclosureせず、
  定量speedup主張なし。No partial combinatorial theorem。
  
  **(5) 現状と限界**
  - External DRAT **81/104 orbits・weight3194/3948=80.902%**。外部未証明23 orbits
    weight754。k5残3[25,46,47]、k4等未外部。
  - CP-SAT-reported **102/104・weight3864/3948=97.872%**、未closedはidx3/idx15
    のみ。CP-SAT-only closures未監査分はRound44と同じ25件（外部77→今回81で増えた
    外部4件は元々CP-SAT-onlyだったためCP-SAT-onlyは25から21へ減少：
    102-81=21）。外部81の内訳k≥6 67＋k5 14。
  - Exact counts：idx57は条件付きsolver-reported exact8（内部DRAT exactは確立、
    no-new-block whole DRAT未取得）。idx16/18 total未確定。T≥37296のみ。
  - AI round45は両model失敗（HTTP429→retry transport ETIMEDOUT,zero answer）で
    提案0件。Raw/meta/README tracked。No outside witness/completeness未達。
  Tracked `w37-k5-proof-round45-20261227`~200MB REPORT/summary/hash list/xz proofs4、
  `w37-final2-round45-20261227`~89KB REPORT/summary/scripts/results、
  `w37-noblock-round45-20261227`~?KB REPORT/summary/reverification/logs、
  `w37-agg-final-round45-20261227`~45KB REPORT/identity outputs/logs。
---

## 要約

Round45、excluded orbitsの外部DRAT証明がk5 **idx22・34・35・59**の4件増え、
**81/104 excluded orbits・重み3,194/3,948=80.902%**がmachine-checked UNSATに
なりました。新規4件のraw proof772,139,306B→xz200,035,052B、conflicts6,040,668。
一方extended multi-seed CP-SATはidx3/idx15へ16 runsすべてUNKNOWNで、
CP-SAT-reported **102/104・重み3,864/3,948=97.872%**から進まず、残るは
**idx3(k2)・idx15(k3)の2 orbits・重み84のみ**。Known idx57はfixed-P
no-new-block formulaを**MapleChronoが912.581秒/1,901,490 conflictsでUNSAT**
（solver-reported、DRATなし）。Known-block内部4+4はDRAT-exactなので、
MapleChronoを信頼する条件付きで**fixed-P exact count=8**。ただしwhole-formula
DRAT証明は未取得、idx16/18 totals未確定、T≥37296のままです。新たにsoundな
aggregate identity **E0=12**を全37,296 known masksで検証しました。Outside witnessなし。
