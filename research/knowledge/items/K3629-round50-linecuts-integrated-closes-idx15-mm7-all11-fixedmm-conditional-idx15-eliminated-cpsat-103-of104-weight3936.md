---
id: K3629
title: "Round50 **idx15 excluded orbitのconditional closure**：linecuts36を組み込んだ実CP-SATがidx15 MM7をseed18/19でINFEASIBLE（dt437.6/485.7秒）→idx15 parity-allowed全11/11 MM closed、よってidx15全体がexact integrated model上CP-SAT-reported excluded。**CP-SAT-reported closed 103/104・重み3,936/3,948=99.696%**、残るは**idx3(k2,size12,重み12)/みたび一つ**のみ。Fixed-MM累計**18/23 INF・5UNKNOWN**（残り全てidx3 MM[6,8,10,12,14]）。Linecuts36全1,342,656評価zero failures・統合PASS。新sound **1140 line-local identities**（42,517,440評価zero failures）にMM直結cuts36本など、未統合。最終2 direct alternate SATはorchestrator infra死亡で無結果不算入。Idx16/18 wholeはMapleChrono/MapleCM/MapleSat/Glucose42計8workers4320秒OS external-stop no result。External DRAT84/104・idx57 exact8 K3606不変、AI quota429 zero"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- round50 linecuts36 integrated CP-SAT closes idx15 MM7 seed18 seed19
- idx15 all11 fixed MM infeasible conditional excluded orbit closed
- CP-SAT-reported103/104 weight3936/3948 remaining only idx3 weight12
- 1140 line-local identities MM_MMp_4 validated42 million zero failures
- idx16 idx18 Maple long4320s external stop no result
relations:
- type: extends
  target: K3625
  note: "Round49 integrated r48deep6 closed3→17/23 INF6UNKNOWN, idx15 only MM7. Round50 integrates36 linecuts into actual enh2+r47new+r48deep6 CP-SAT, closes idx15MM7 via seeds18/19→idx15 11/11, overall fixedMM18/23 INF5UNKNOWN all idx3; CP-SAT-reported excludes idx15→103/104 weight3936/3948"
- type: related
  target: K3606
  note: "Idx57 exact8 whole DRAT certificate unchanged. Round50 CP-SAT closure idx15 is solver-reported conditional, NOT external DRAT. External DRAT stays84/104 weight3302/3948=83.637%; idx15 not externally cert. Exact total T still unknown"
- type: related
  target: K3638
  note: "Round52 follow-up: all1140 line-local identities integrated and fully validated (42,517,440 zero failures); 68 actual CP-SAT runs across remaining idx3 MM6,8,10,12,14 allUNKNOWN, altSAT4+CaDiCaL3 timeouts3100s, no new closure; CP-SAT-reported103/104 & fixedMM18/23 unchanged."
artifacts:
- path: research/experiments/w37-mm-linecuts-round50-20261227/REPORT.md
  role: source
  note: "Final Round50 integrated linecuts36 actual CP-SAT report:32 runs,2 INF idx15MM7 seed18/19,30UNKNOWN,no excluded/crash,full validation and tally idx15 all11 closed"
- path: research/experiments/w37-mm-linecuts-round50-20261227/summary.json
  role: log
  note: "All32 actual runs, closures idx15MM7 seed18 dt437.756 branches170169 conflicts14469;seed19 dt485.906 branches156312 conflicts15938; seeds1-24 outcomes, idx3 five base UNKNOWN2200 + three short retriesUNKNOWN"
- path: research/experiments/w37-mm-linecuts-round50-20261227/results/r50_idx15_MM7_s18_retry_t650.json
  role: certificate
  note: "Actual CP-SAT INFEASIBLE under enh2+r47new+r48deep6+linecuts36,singleworker seed18 tlim650 solve_dt437.613s branches170,169 conflicts14,469 deterministic_time135.236"
- path: research/experiments/w37-mm-linecuts-round50-20261227/results/r50_idx15_MM7_s19_retry_t650.json
  role: certificate
  note: "Second independent-seed actual INFEASIBLE seed19 solve_dt485.687s branches156,312 conflicts15,938 deterministic_time155.338; two seeds confirm solver-reported closure"
- path: research/experiments/w37-mm-linecuts-round50-20261227/linecuts_model.py
  role: verifier
  note: "Builds tracked round49 refined_model and adds36 line equalities weights ownE4+others1,29 nonzero each,no new vars;654 constraints525vars ncut6 ncut_line36 every remaining target; each cut redrived from4pt set at import"
- path: research/experiments/w37-mm-linecuts-round50-20261227/verify_linecuts.out
  role: certificate
  note: "OVERALL=PASS:37296×36=1,342,656 evaluations zero failures and independent4-point sums zero; prior6 refined223776 zero;proto36/36 exact;5known full models OPTIMAL;controls and prior closed INF. 89.8s"
- path: research/experiments/w37-idx15-mm7-math-round50-20261227/REPORT.md
  role: source
  note: "1140 sound line-local identities16families validated42,517,440 zero failures;MM-coupled MM_MMp_4 etc;idx15MM7 aggregate split a0..6;bound propagation no contradiction,GF2 rank233;new cuts not CP-SAT tested"
- path: research/experiments/w37-idx15-mm7-math-round50-20261227/newids_validation.json
  role: certificate
  note: "Validation of1140 new identities all37296 masks zero failures; includes MM_MMp_4 36, Eo_MMp_4 72, tracked linecuts reproduction36"
- path: research/experiments/w37-idx15-mm7-math-round50-20261227/mm_linecut_identities.json
  role: data
  note: "New MM-direct MM_MMp_4 cuts:4*x[MM_j]+sum8Eo+8S+8Z=8 uniform; recommended next integration for idx3"
- path: research/experiments/w37-idx15-mm7-math-round50-20261227/line_local_identities.json
  role: certificate
  note: "Explicit1140 line-local identities with jtype/pointclass/weights/validation families;not integrated Round50"
- path: research/experiments/w37-alt-sat-round50-20261227/REPORT.md
  role: source
  note: "Alternate SAT lane attempt6workers glucose42/maplecm/mergesat3/maplesat. Orchestrator PermissionError on summary_live replace17:24:27 after1048s killed workers; NO result/proof/timeout observation. Infrastructure failure excluded"
- path: research/experiments/w37-noblock-long-round50-20261227/REPORT.md
  role: source
  note: "Idx16/18 whole MapleChrono primary +MapleCM/Maplesat/Glucose42 secondaries total8workers tlim4320s OS guardian external stop wall4330.0–4330.45s no result;Kissat wrapper crash startup not timeout;hash matches"
- path: research/experiments/w37-noblock-long-round50-20261227/forced_stop.json
  role: log
  note: "Primary MapleChrono idx16 wall4330.227 CPU4034.641;idx18 wall4330.361 CPU4300.312; six secondaries CPU4239.844–4299.531 alltaskkill exit0 dead, still solving no result"
scope: "CP-SAT-reported conditional closures on exact fixed-P/fixed-MM integer model plus sound redundant enhanced cuts. Idx15 all11 closed across sound models→excluded CP-SAT-reported, but NOT externally DRAT-certified and not Lean proof.Global CP-SAT-reported103/104 weight3936/3948 derived union; sole unresolved idx3 weight12. FixedMM18/23 INF,5 bounded UNKNOWN allidx3.1140 new identities validated known census but NOT integrated/tested CP-SAT;altSAT attempt excluded infra failure;whole-proof runs bounded no result.External DRAT84/104,idx57 exact8K3606, T>=37296 unchanged; no exact total/witness."
evidence: |
  **(1) Linecuts36を実CP-SATへ統合→idx15 MM7 closure・idx15全11/11**
  Worker mm-linecuts50（task-241）。Tracked Round49 refined_model
  （enh2+r47new+r48deep6）へ36 line equalities
  `Σ_l w_l x_l=8`（各O6pair pr×E[pr]neutral line jの4点集合、ownE line4＋
  28others1の29nonzero、新変数なし）を追加。各cut import時4点から再derive、
  tracked snapshot weights一致。**654 constraints/525vars、ncut6,ncut_line36**。
  verify_linecuts.py **OVERALL=PASS**(89.8秒)：
  - census37,296×36=**1,342,656評価zero failures**（各cut LHS常に8）、
    独立4点式和も1,342,656/0、prior refined6 223,776/0、全census loads2/96selected。
  - Proto audit36/36 exact equalities in every remaining target。
  - 5 known fixed full models OPTIMAL0.01–0.09秒/0branches。
  - control P01234 INFEASIBLE0.503秒588branches、prior closed idx3MM0/idx15MM1/
    idx3MM18もINFEASIBLE。
  Actual CP-SAT singleworker,lin1,presolve on、start17:11:39–41。
  **Idx15 MM7 newly INFEASIBLE (two independent seeds, tlim650 retry)**：
  ```
   run                              status      dt(s) wall(s) branches conflicts det_time
   r50_idx15_MM7_s18_retry_t650     INFEASIBLE  437.756 461.2 170,169 14,469 135.236
   r50_idx15_MM7_s19_retry_t650     INFEASIBLE  485.906 510.9 156,312 15,938 155.338
  ```
  Closed at18:07:49/18:08:43。Seeds1–3 baseline tlim2200もUNKNOWN
  dt2200.97/2201.24/2200.57、branches845,542/637,360/765,964、conflicts
  50,291/56,426/50,833。Other retries seeds4–17,20–24もUNKNOWN650秒。
  Round46/47/49/50のsound enhanced modelsでのunion：
  idx15 parity-allowed MM **1,3,5,7,9,11,13,15,17,19,21全11件がCP-SAT-reported
  INFEASIBLE**。Idx15はexact residual model上これ以上MM値なし→
  **idx15 excluded orbit全体がconditionalにCP-SAT-reported excluded**。
  - idx3(k2)：seed1 baselines5件MM6,8,10,12,14すべてUNKNOWN2200秒（dt
    2200.50/2200.85/2201.03/2201.67/2200.87、branches716,558/570,235/524,926/
    559,052/764,402、conflicts50,893/54,018/51,385/49,652/50,208）。
    short seed2 retries MM6 t356,MM8 t302,MM10 t250もUNKNOWN、MM12/14retry時間なし。
  - **Fixed-MM累計18/23 CP-SAT-reported INF、5/23 UNKNOWN（全てidx3 MM6,8,10,12,14）、
    FEASIBLE target model0、crash/excluded actual run0。**
  - **CP-SAT-reported excluded全体：103/104・重み3936/3948=99.696%**。
    未closedは**idx3(k2,mask5,pairs0,2,orbit size12,重み12=0.304%)のみ**。
    これはsolver-reported conditional status（sound cuts依存）、外部DRAT/Lean
    proofではない。External DRAT84/104のまま（idx15は未外部cert）。
  Tracked `w37-mm-linecuts-round50-20261227`~153KB REPORT/summary/model/verify/
  results32/scripts。
  
  **(2) 新sound 1140 line-local identities・MM直結cuts36**
  Worker idx15-mm7-math50（task-243）。任意のline jを或るpoint class上で集めた
  exact point equationsの和から**1140 identities（16families）**導出。
  All37,296 masksで**42,517,440 evaluations、0 failures**（newids_validation.json）。
  - **MM_MMp_4 cuts36本**：各MM neutral line jとそのdegree7 MM点4個について
    `4*x[MM_j]+Σ_{8Eo}x+Σ_{8S}x+Σ_{8Z}x=8`（他weights1、distinct lines、
    other MM変数なし）。Selected MM lineは他sum4、unselectedは8。Fixed MM
    aggregateとEo/S/Zを直接couple、idx3向け次期integration候補。
  - Eo_MMp_4 72本：`4x_j+4Eo+4MM+8S+8Z=8`。Tracked linecuts36本E0_OTp_4も
    同familyから再現。MM-line identitiesはtracked linecutsに存在せず新規。
  - Idx15 MM7 aggregate split：E0=12,Eo=28,EA18,EB22,Z28,MM7；
    E0A=2a,E0B=12−2a,EoA=18−2a,EoB=10+2a,zA=22−3a,zB=6+3a、a∈{0..6}の7cases。
  - 1610 equalities（exact points+aggregates+refined6+linecuts36+new1140）で
    bound propagation：既知48vars（12pvar+36Szeros）のみ固定、矛盾なし。
    GF2 rank233でfixedP/MM7parity/all parity aggregates consistent、mod2障害なし。
  - **New1140/MMcutsはCP-SAT未統合・speedup未測定**。構造的矛盾/UNSAT proofなし。
  Tracked `w37-idx15-mm7-math-round50-20261227`~844KB REPORT/newids validation/
  line_local_identities.json/mm_linecut_identities.json/scripts。
  
  **(3) Alternate SAT solvers lane：infrastructure failureで無結果、timeout不算入**
  Worker alt-sat50（task-242）。Exact fixed CNFs idx3 SHA2c7520de…、idx15
  f5d97cd9…を作成hash一致。17:06:59 WMI-detached6workers：idx3 Glucose42/
  MapleCM/MergeSat3、idx15 Glucose42/MapleSat/MergeSat3、tlim3200意図。
  17:08:47各CPU~96秒RSS42–46MBで正常computing確認。しかし17:24:27
  orchestratorがread-only waiterとのsummary_live.json os.replace競合PermissionError、
  exception handlerが全worker kill。Wall1048.0秒でtlim未到達、result.json/
  model/UNSAT/SAT/proofなし。Tool gapでhard deadline18:05越え再起動なし。
  **Infrastructure failureとして除外、3200秒timeoutやUNSAT証拠に一切しない。**
  Tracked `w37-alt-sat-round50-20261227`~67KB REPORT/summary/audit/logs。
  
  **(4) Idx16/18 whole proof long attempts：8workers4320秒OS external stop no-result**
  Worker noblock-long50（task-244）。Exact CNFs idx16 SHA02a11cf0…fe24、idx18
  614b9899…e560 tracked hash一致。Independent detached OS guardians（win32 poll/
  taskkill,TIGへのbreakaway）でMapleChrono primary＋MapleCM/Maplesat/Glucose42
  secondaries合計8workers、tlim4320+grace10、start17:07:56–17:09:46。
  18:19:56–18:21:46 external stop、全worker still solving/RUNNING、no result/proof/stats。
  Primary MapleChrono：idx16 wall4330.227秒CPU4034.641秒、idx18 wall4330.361秒
  CPU4300.312秒、taskkill exit0/dead。Secondaries MapleCM idx16CPU4239.844/
  idx18CPU4288.547、Maplesat4275.969/4299.531、Glucose42 4294.953/4296.406、
  全no result。Kissat404 idx16/18はPySAT constructorでrc3221225477起動crash
  （toyでも再現）、timeoutでなくwrapper障害。Bounded EXTERNAL_STOP_NO_RESULT、
  not mathematical negative。Idx16/18 totals OPEN/UNKNOWN、idx57 K3606不変。
  Tracked `w37-noblock-long-round50-20261227`~486KB REPORT/summary/forced_stop/
  monitor/sentinel/runs JSON/scripts。
  
  **(5) AI・現状**
  AI round50両model17:04:23 HTTP429 free-limit、DeepSeek reset18:04:49、Muse
  reset18:09:59 future/timebox外、retryせずzero answer・提案0件。Tracked
  `w37-ai-scouting-round50-20261227`。
  **最新到達点**：
  - CP-SAT-reported excluded **103/104・weight3936/3948=99.696%**：
    idx15全11MM closureでidx15 orbit eliminated、残るは**idx3(k2,size12,weight12)
    のみ**。Idx3は12 fixedMM中7 closed、残5 MM6,8,10,12,14。
  - External DRAT **84/104・weight3302/3948=83.637%**不変（idx15未外部cert）。
  - Fixed-MM **18/23 INF・5UNKNOWN（全てidx3）**。
  - Known count：idx57 exact8 K3606 machine-certifiedのみ。Idx16/18 totals他
    known counts/global T=37296未確定。T≥37296のみ、outside witnessなし。
---

## 要約

Round50は決定的な進展がありました。**linecuts36本を実際のCP-SATへ組み込んだ
統合モデルがidx15 MM7をseed18・seed19の二系統でINFEASIBLEにした**ため、
idx15のparity-allowed全11 MM valuesがCP-SAT-reported INFEASIBLEとなり、
**idx15 excluded orbit全体がexact integrated model上conditionalに排除**されました。
これにより**CP-SAT-reported closedは103/104・重み3,936/3,948=99.696%**、
残るは**idx3(k2,size12,重み12)のただ一つ**です。Fixed-MM累計は**18/23 INF・
5/23 UNKNOWN（全てidx3 MM6,8,10,12,14）**、FEASIBLE target modelなし。
Idx3はlinecuts込みでもseed1 bases全てUNKNOWN2200秒・short retriesもUNKNOWNでした。
新たにMM直結cuts36本を含む**1140 line-local identities**が全37,296 masks×=42,517,440
評価zero failuresでsound検証されましたが未CP-SAT統合です。Alternate SAT laneは
orchestrator PermissionErrorで無結果（timeout不算入）、idx16/18 long runs8workersは
4320秒OS external-stopで無結果、AIはquota429で提案0件。External DRAT84/104と
idx57 exact8のmachine certificateは不変、T≥37296、outside witnessなしです。
