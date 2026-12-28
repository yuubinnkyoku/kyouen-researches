---
id: K3606
title: "**Idx57 fixed-P total completion count = 8をwhole-formula DRATでmachine-certified**：CaDiCaL195 proof=Trueがfixed-P全known-block除外CNF（20,734 clauses, SHA7d2554…）を1601.287秒/conflicts3,972,375でUNSAT、full raw DRAT640,265,514Bをfresh drat-trim（gcc -O3）がexit0 `s VERIFIED`738.323秒、root独立verifierもexit0 `s VERIFIED`739.030秒、RAT core0・64,356,946 resolution steps。Round44/45のknown singleton blocks内部exactness（idx57 2blocks×4=8）はDRAT exact済→**fixed-P idx57 exact count=8が完全machine-checked**（Round45 MapleChrono solver-reportedは不要）。Idx16/18はMapleChrono2320秒等timeoutでtotal未確定、T不明"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- idx57 fixed-P exact count8 whole no-new-block DRAT verified
- CaDiCaL195 idx57 640MB proof drat-trim VERIFIED738s
- fixed pair subset mask387 known blocks 4+4 exact8 certified
relations:
- type: extends
  target: K3608
  note: "Round46 own predecessor: all k5 external DRAT complete(84/104), fixed-MM8 INF. Round47 whole-formula DRAT upgrades idx57 exact count8 from Round45 MapleChrono solver-reported conditional evidence(log K3594-round45 collision caveat) to fully machine-verified; CP-SAT/external totals otherwise unchanged in K3607"
- type: depends_on
  target: K3586
  note: "Known-block internal exactness proofs from Round44/45 (idx57 2 blocks each4, DRAT additions-only VERIFIED, rereverified30/30 Round45/Round47). Together with whole no-new-block DRAT, total fixed-P count8. Global T still unknown; only one of known8 orbits total certified"
- type: related
  target: K3608
  note: "Round47 K3606 idx57 exact8 certified; K3608 external DRAT84 unchanged, CP-SAT102/104 and fixed-MM14/23 closed remain Round47 updates in log/artifacts"
artifacts:
- path: research/experiments/w37-noblock-round47-20261227/REPORT.md
  role: source
  note: "Final report:CaDiCaL195 proof result,solve stats,proof line/size/hashes,fresh drat-trim full s VERIFIED738.323s,root independent corroboration739.030s, known-block proofs, idx16/18 timeouts,CaDiCaL300 stopped,hash-only/raw kept notes"
- path: research/experiments/w37-noblock-round47-20261227/summary.json
  role: certificate
  note: "machine_certified idx57 whole formula unsat true,drat_trim_exit0,s VERIFIED738.323s; independent root log s VERIFIED739.030s; full proof hashes/files, pinning, Maple timeouts"
- path: research/experiments/w37-noblock-round47-20261227/idx57_both.cnf
  role: data
  note: "Exact formula365,078B,20,734clauses, SHA2567d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303: residual CNF+12 pair units+2 short/additions known-block clauses+8 full-model96 blockers"
- path: research/experiments/w37-noblock-round47-20261227/idx57_cadical195_both_proof.json
  role: certificate
  note: "CaDiCaL195 proof=True UNSAT solve1601.287s CPU1533.953s conflicts3,972,375 decisions4,966,916 restarts86,953 propag234,050,403; proof7,967,096 lines add3,987,228 del3,979,868; additions316,344,382B SHA b738669b…b2bed; full640,265,514B SHA066dbf30…60ceb; drat_full verified true exit0 verification738.323s"
- path: research/experiments/w37-noblock-round47-20261227/idx57_cadical195_both_proof.log
  role: log
  note: "Full solver/proof/drat verification log incl drat-trim stdout tail core counts and s VERIFIED"
- path: research/experiments/w37-noblock-round47-20261227/idx57_cadical195_both_proof.full.drat.xz.part001
  role: certificate
  note: "Verified full raw DRAT proof compressed xz174,767,724B SHA25649bd9bf4…712bc, split for GitHub100MB per-file limit into part00190,000,000B(SHAa73b7485…95d01) and part00284,767,724B(SHA dc685aa1…deff5c), tracked side-by-side; concat part001+part002 reassembles xz, decompress→raw640,265,514B SHA066db…60ceb. See PROOF_XZ_PARTS_SHA256.txt. Raw full proof with deletion lines. drat-trim verified raw full proof; additions-only240s timeout not failure"
- path: research/experiments/w37-noblock-round47-20261227/PROOF_XZ_PARTS_SHA256.txt
  role: data
  note: "Transport split/reassembly instructions and hashes for certificate xz parts"
- path: research/experiments/w37-noblock-round47-20261227/root_full_verify.log
  role: log
  note: "Root independent untimed fresh drat-trim on full raw proof and CNF:exit0,12592/20734 core clauses,2342222/3987229 core lemmas using64356946 resolution steps,0 RAT core lemmas,1879423 redundant literals,s VERIFIED,verification739.030s"
- path: research/experiments/w37-noblock-round47-20261227/formula_manifest.json
  role: data
  note: "Rebuilt CNF hashes matched tracked Round45 reports; notes tracked Round46 formula_rebuild.json both-mode hashes were ordered incorrectly (short clauses before full required)"
scope: "Machine-verified UNSAT of idx57 fixed-P no-new-block formula conditional on exact tracked residual CNF/known model list and drat-trim/CaDiCaL trust. Combined with Round44 known-block internal exact counts4+4 verified independently DRAT→fixed-P mask387 total exactly8. Does NOT prove other known pair subsets counts, idx16/18 totals, global T=37296, or outside-six absence. Proof bodies large; full raw proof compressed tracked174.8MB. Lean not used."
evidence: |
  **(1) Whole no-new-block formula and solver**
  Worker noblock47。Tracked Round45 artifactsからexact formulaを再構築：
  tracked residual.cnf SHA cf599…＋idx57固定P 12 pair-unit clauses＋2 short
  known-singleton-block clauses（additions-only known block exclusion）＋8 full-model
  blockers（長さ96、known8 completions）。**372 vars・20,734 clauses・365,078B、
  SHA256 7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303**。
  PySAT CaDiCaL195 `with_proof=True`（pinned CPU4 High）：
  - **UNSAT**、solve elapsed**1,601.287秒**、process CPU1,533.953秒。
  - restarts86,953、conflicts**3,972,375**、decisions4,966,916、
    propagations234,050,403。
  - Raw proof tracing **7,967,096 lines＝additions3,987,228＋deletions3,979,868**。
  - Additions-only UTF proof316,344,382B SHA256
    `b738669b672f00508b815a72c3c264c5afb9795451e01299e69f997ab38b2bed`。
  - Full raw DRAT with deletions640,265,514B SHA256
    `066dbf30d8eaf94666404a4c12e71b1a85403a57bb29b1aee08bfdea25d60ceb`。
  
  **(2) Independent fresh drat-trim full verification**
  Worker compile fresh drat-trim from official source (gcc-O3 MinGW UCRT64,
  getc_unlocked→getc patch; binary SHA e803d0c7…392a). Additions-only attemptは
  internal240秒timeoutで未完了（failureでない、drat-trim default backward on huge
  additions proof very slow）。Full raw proof verification継続、worker parent suspendで
  child存続。
  - **exit0・`s VERIFIED`**、verification time**738.323秒**（subprocess elapsed792.39秒）。
  - Parsed372vars20,734clauses、detected empty clause→backward checking。
  - **12,592 of20,734 clauses in core**。
  - **2,342,222 of3,987,229 lemmas in core using64,356,946 resolution steps**。
  - **0 RAT lemmas in core**、redundant literals1,879,423。
  - Root自身も独立にuntimed fresh drat-trimをraw full proofへ実行：
    **exit0・`s VERIFIED`、739.030秒**、same core counts/resolution steps、
    root_full_verify.log tracked。Worker verificationとroot独立verification二系統。
  - Full xz compressed174,767,724B（preset1）tracked。raw decompress SHA256
    066dbf…60cebと一致確認。Raw full proof scratch削除。
  
  **(3) 既知block内部DRAT exactと合わせfixed-P total=8を完全machine-check**
  Round44 pair-count44：idx57 known8 completions=2 singleton blocks×各4 neutral
  completions。Each known blockでpair+singleton units固定・known neutral completions
  blocking→CaDiCaL195 UNSAT→drat-trim additions-only DRAT VERIFIED（30 known blocks
  全件、idx57 k0/k4各4）。Round45 noblock45が30/30 proofをfresh checkerで再検証、
  Round47 formula rebuildでもhash一致。
  全known8 modelsをblockしたwhole formulaがUNSAT DRAT verified⇒**no new singleton
  block**。Known2 blocks内部は4＋4 exact⇒
  **fixed-P idx57（mask387,k4,pairs0,1,7,8）total completion count=8が完全
  machine-checked**。Round45 MapleChrono UNSAT912.581秒は有力な先行solver-reported
  evidenceだったが、Round47で不要な条件付きから検証済み定理へ昇格。
  
  **(4) 限界・他known orbits**
  - Idx57 only one of known8 pair subsets/orbits。Idx16/18には触れない：Round47
    MapleChrono both pinned Highでidx16 elapsed2320.028秒/CPU2086.125秒/conflicts
    5,873,586、idx18 elapsed2322.611秒/CPU2246.062秒/conflicts6,366,824で
    TIMEOUT_INTERNAL、UNSAT/DRATなし、totals未確定。CaDiCaL300 idx57 proof workerは
    internal interrupt不奏功の後13:38:01 root force-stop wall2657.5秒/proofなし。
  - Whole proofは特定idx57 formulaに対するUNSAT certificate。Residual CNF・
    20,734-clause formulaの出自・hash・WLOG固定Pはtracked auditに依拠。
  - Global exact total Tは依然unknown（T≥37296のみ）。Idx57=8はknown censusの
    一つの振動子countを独立に確定したに過ぎず、known全orbits合計37296や
    outside-six/asymmetric/E0非存在を証明しない。
  Tracked `w37-noblock-round47-20261227`~175MB REPORT/summary/formula CNF/manifest/
  result+log/full proof xz/root verify log。
---

## 要約

**Idx57 fixed-P全completion count=8をwhole-formula DRATでmachine-certifiedしました。**
Fixed pair mask387（pairs0,1,7,8）について、known8 modelsをすべてblockし短い
known-block clausesも加えた20,734-clause formulaを、PySAT CaDiCaL195 proof=Trueが
**1,601.287秒・3,972,375 conflicts**でUNSAT。生成された640,265,514B full raw DRAT
（7,967,096行）をfresh drat-trimが**exit0・`s VERIFIED`・738.323秒**、root独立
drat-trimも**exit0・`s VERIFIED`・739.030秒**で検証しました。Core12,592 clauses、
2,342,222 lemmas、64,356,946 resolution steps、RAT core0。既知2 singleton blocks
内部の4＋4 completionsはRound44/45でDRAT exact済なので、**no-new-blockと内部count
が揃いfixed-P total8が完全に機械検証済み**です。Round45のMapleChrono UNSATは
条件付きevidenceでしたが、今回CaDiCaL proofで確定しました。ただしidx16/18 totals・
other pair subsets・global T=37296・outside非存在は未解決のままです。T≥37296。
