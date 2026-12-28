# log: Round45 外部DRATがk5追加4で**81/104 excluded orbits・weight3194/3948=80.902%**。Extended multi-seed CP-SATはidx3/15へ16 runs全UNKNOWNでclosed102/104のまま（残り2 orbits weight84）。**MapleChronoがidx57 no-new-blockを912.581秒/conflicts1,901,490でUNSAT（solver-reported, DRATなし）→known-block内部DRAT exact4+4と合わせ条件付きexact count8**。新sound identity E0=12。AI両model失敗 — 2026-12-28 round45

開始時HEADdae7690dac（origin同一）。Round44でexternal DRAT77・CP-SAT102/104
remaining idx3/idx15。Round45は残り2へextended multi-seed CP-SAT、external未証明
k5へ長時間DRAT、idx57 no-new-blockへ長時間UNSAT、aggregate cutsを並行。
新規 **K3594**、既存 **K3591,K3586** relation更新。主成果：external DRAT新規4 k5
idx22,34,35,59→**81/104 orbits・重み3194/3948=80.9017%**、残りexternal未証明
23 orbits/重み754。CP-SATは追加closureなし102/104のまま。idx57 total exact8は
MapleChrono UNSAT solver-reported条件付き（whole DRAT未取得）。E0=12新identity。

## 1. K3594(1): 新規4 k5 external DRAT証明→累計81/104・重み3194

Worker k5-proof45（task-216）。PySAT CaDiCaL195 with_proof=True、tracked residual
CNF＋各pair rep12 units、tlim1620秒（retry1500等）。Full raw DRAT with deletions→
fresh tracked-source drat-trim exit0 `s VERIFIED`のみ。
```
 idx k5 pairs       orbit size solve_s  conflicts raw bytes    xz bytes   drat_s
 22    0,1,2,3,6        72    128.392    689,245    88,696,279   22,699,828   92.230
 34    0,1,2,6,7       144    244.689  1,025,364   138,863,459   35,569,620  141.170
 35    0,2,3,6,7        72    635.714  1,748,944   214,756,222   55,887,284  257.490
 59    0,2,3,7,8        36   1224.396  2,577,115   329,823,346   85,878,320  480.180
 合計                 324   2233.191  6,040,668   772,139,306  200,035,052  971.074
```
Raw proofs772,139,306B→xz200,035,052B tracked4件
`w37-k5-proof-round45-20261227/proofs/idxNNN_cad195_r45/proof.drat.xz`。
All4 drat_exit0 s VERIFIED。Posthoc reverify_hash_only：4/4 xz decompressでxz hash・
raw SHA・size match。SHA256SUMS60entries mismatch0。Fresh drat-trim sanity control
tracked Round43 idx110 proof VERIFIED exit0。Raw proofs temporary削除後xz保持。
Timeouts proofなし：idx6(k3 size12),8(k3 size4),9(k4 size12),23(k4 size12)各~1622秒、
idx27 k4~1552秒、retry idx7/10 k4~1502秒。No SAT/unexpected。
**累計external**：R43 67(k≥6全、weight2510)＋R44 k5 10(weight360)＋R45 k5 4(weight324)
＝**81/104 excluded orbits・weight2510+360+324=3194/3948=80.9017%**。
K5 external14/17、残り[25,46,47]各size36計108。External未証明全体23 orbits・
weight3948-3194=**754（19.0983%）**。Worker closing「remaining1114」は算術誤り、
root tracked pairline table再計算で754が正（3194+754=3948確認）。
Tracked `w37-k5-proof-round45-20261227`~200MB REPORT/summary/verified CSV/
SHA256SUMS/reverify/scripts/proofs4件。

## 2. K3594(2): Extended multi-seed CP-SAT idx3・idx15 — 16/16 UNKNOWN

Worker final2-cpsat45（task-215）。Round44 managerがWindows PermissionErrorで
status更新停止したがchildren生存、resilient monitor45.pyがattachしwave2起動。
OR-Tools CP-SAT9.15.6755 single-worker,lin1=1,presolve1,sym2,varied random seeds。
```
 idx seeds6..9 tlim1700s UNKNOWN branches/conflicts
 3   s6 748,256/75,269; s7 958,654/69,605; s8 788,044/75,656; s9 663,906/77,412
 15  s6 966,679/77,809; s7 1,006,703/74,366; s8 951,865/76,826; s9 1,292,942/75,596
 idx seeds10..13 effective1256.3秒(clipped deadline11:41) UNKNOWN
 3   s10 790,613/66,914; s11 544,350/68,807; s12 754,973/66,515; s13 608,351/64,828
 15  s10 694,837/65,569; s11 957,798/68,146; s12 929,081/70,098; s13 776,948/67,469
```
16/16 UNKNOWN、INFEASIBLE0・FEASIBLE0。Validator synthetic Y0 loads{2:400}合格、
real validationなし（modelなし）。CP-SAT-reported closureは**102/104・
weight3864/3948=97.872%**から不変、未closedはidx3(k2,size12)・idx15(k3,size72)
の2 orbits・weight84のみ。CP-SAT-only未監査はRound44 25件から外部4件がexternalへ
移り**21件**（102-81）。No outside witness。
Tracked `w37-final2-round45-20261227`~89KB REPORT/summary/results16/monitor/scripts。

## 3. K3594(3): idx57 no-new-block MapleChrono UNSAT→条件付きexact count8

Worker noblock45（task-217）。Fixed-P idx57 formula=`both`：tracked residual.cnf
SHA cf599…再検証＋12 fixed-P units＋8 full-model blocking clauses(length96)＋
2 short known-singleton-block clauses。20734 clauses、SHA256
`7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303`。
PySAT **MapleChrono UNSAT**：exit0、elapsed**912.581秒**、conflicts**1,901,490**、
restarts3699、decisions2,186,411、propagations92,737,572。
Known blocks2つ（k0,k4内部4+4）のRound44 30 block proofs全件をfresh drat-trimで
再検証30/30 `s VERIFIED` exit0（19.1秒）、idx57 fixknown k0/k4 CNF hashもmanifest一致。
⇒MapleChrono UNSATを信頼する条件付きで新singleton blockなし、
**fixed-P total completion count=8（4+4）**。
**厳格限界**：MapleChronoはDRATをemitしない（get_proof空）。CaDiCaL195/300 proof
workersは1230秒external killで結果/proofなし、c195 allvars/glucose42/c153 timeout。
Whole no-new-block formulaのDRAT certificate未取得、完全machine-checked exact8でない。
Secondary idx16/18：MapleChrono＋CaDiCaL300 proof各300秒全EXTERNAL_TIMEOUT、結果
なし。Known-block内部14 eachはRound44でDRAT exactのまま、total未確定。
Excess/outside modelなし。
Tracked `w37-noblock-round45-20261227`~?KB REPORT/summary/block_proof_reverification/
idx57 Maple JSON/logs。

## 4. K3594(4): New sound aggregate identity E0=12・enhanced cuts

Worker agg-final45（task-218）。D2 off-pair300点分類：degree6の12点はO6各pairから
1本ずつ計6本のE-neutralのみを含み、各O6 E-neutralは12点中ちょうど2点を通る。
Degree6点demand2なので合計から **E0:=Σ_{pr∈O6}E_pr=12**。同値balanced identities
`Z−MM=12+3k`、`Eo+2Z=72+4k`。全37,296 known census masks zero failures検証。
Enhanced-cut CP-SAT：idx3 seed1 420秒UNKNOWN181,989branches/19,587conflicts、
idx15 seed2 420秒UNKNOWN206,772/20,678。Known fixedP controls accepted、
known-infeasible k5 control INFEASIBLE0.89秒。Sound強化だがfull point equationsと
独立でなくclosureせず、speedup定量主張なし。No partial theorem。
Tracked `w37-agg-final-round45-20261227`~45KB REPORT/identity outputs/logs。

## 5. AI・検証・容量・最終commit

- AI round45両model失敗：Muse・DeepSeek attempt1 HTTP429 `provider.free-limit`
  （retryAfter ~64min→reset~11:59）、retry10:56は両方transport ETIMEDOUT・
  zero answer・text0。**モデル提案0件**。raw/meta/zeros/README/hash tracked
  `w37-ai-scouting-round45-20261227`~22KB。外部提案・scoutフォールバックなし。
- K3585/K3586/K3589/K3591/K3594 validation等最終確認。K3594 computation/computed。
  81 external weight3194/3948=80.9017%、CP-SAT-reported102/104 weight3864/3948=
  97.872%、CP-SAT-only21、残りidx3/15、idx57 conditional exact8、E0=12、T不明を明記。
- **Round45主成果**：external DRAT **81/104 weight3194/3948=80.9017%**（新k5 4件）、
  idx57 no-new-block MapleChrono UNSATで条件付きexact8、sound E0=12 identity。
  CP-SAT final2 16 runsは全UNKNOWNでclosure追加なし、残りidx3/15 weight84。
  Outside witnessなし、完全分類・T=37296未達。
- 全worker停止・scratch/cache削除後commit/push。

注：新規Round45項目は当初K3592と仮採番したがoriginに別レーンK3592/ K3593が追加済みだったため、本lane項目を**K3594**へ再採番し自身のrelation/log参照を更新。既存main番号不変更。
Final commit/push下記。
