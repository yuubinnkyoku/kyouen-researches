# log: Round50 **linecuts36統合CP-SATがidx15 MM7を2 seedsでINFEASIBLE→idx15 parity-allowed全11/11 closed、idx15 excluded orbit全体がconditional CP-SAT-reported eliminated。CP-SAT-reported103/104・重み3936/3948=99.696%、残るはidx3(k2,size12,weight12)のみ**。Fixed-MM18/23 INF・残5全てidx3。New1140 line-local identities42,517,440評価zero failures未統合。AltSAT infra失敗不算入、idx16/18 long 8workers4320秒OS external-stop no result、AI quota429 zero — 2026-12-28 round50

開始時HEADc5c9d57982（origin同一）。Round49 linecuts36検証済み未統合、
fixedMM17/23 INF残り6（idx15MM7のみ・idx3五件）。Round50はlinecuts36を
actual enh2+r47new+r48deep6 CP-SATへ統合し残りへ長時間、alternate SAT、idx15
MM7構造解析、idx16/18 longer Mapleを並行。新規 **K3629**（computation/computed）、
既存K3624/K3625 relation追加。**最大成果：idx15 MM7 closure→idx15全11/11→
CP-SAT-reported103/104 weight3936/3948、残るidx3のみ**。外部DRAT・idx57 exact8不変。

## 1. K3629(1): linecuts36統合actual CP-SAT→idx15 MM7 closure・idx15全11/11

Worker mm-linecuts50（task-241）。Tracked Round49 refined_model
（enh2+r47new+r48deep6）へ36 line equalities
`Σ_l w_l x_l=8`（各O6 pair pr×E[pr] neutral line jの4点集合、ownE line coeff4＋
28others coeff1、新変数なし）を追加。各cut import時4点から再derive・tracked
snapshotと一致。**654 constraints/525vars、ncut6,ncut_line36**。
verify_linecuts.py **OVERALL=PASS**（89.8秒）：
- census37,296×36=**1,342,656評価zero failures**（各cut LHS常に8）、independent
  4-point sumsもzero、prior refined6 223,776 zero、全census loads2/96selected。
- Proto audit36/36 exact constraints every remaining target。
- 5 known fixed full models OPTIMAL0.01–0.09秒0branches。
- control P01234 INFEASIBLE0.503秒588branches、prior closed idx3MM0/idx15MM1/
  idx3MM18もINFEASIBLE。
Actual CP-SAT singleworker lin1 presolve on start17:11:39–41、9 concurrent。
**Idx15 MM7 new INFEASIBLE、二独立seed（tlim650 retry）**：
```
 run                              status      dt(s) wall(s) branches conflicts det_time
 r50_idx15_MM7_s18_retry_t650     INFEASIBLE  437.756 461.2 170,169 14,469 135.236
 r50_idx15_MM7_s19_retry_t650     INFEASIBLE  485.906 510.9 156,312 15,938 155.338
```
closure18:07:49/18:08:43。Seeds1–3 baseline2200秒UNKNOWN dt2200.97/2201.24/
2200.57、branches845,542/637,360/765,964、conflicts50,291/56,426/50,833。
Other retries seeds4–17,20–24もUNKNOWN650秒。Actual runs32件中30UNKNOWN+
2INFEASIBLE+0FEASIBLE、crash/excluded valid runなし。
Round46/47/49/50 sound enhanced modelsのunionでidx15 parity-allowed MM
**1,3,5,7,9,11,13,15,17,19,21全11件CP-SAT-reported INFEASIBLE**。
Idx15はexact residual model上これ以外MM値なし→**idx15 excluded orbit全体が
conditionalにCP-SAT-reported excluded**。

Idx3(k2)はseed1 baselines5件MM6,8,10,12,14すべてUNKNOWN2200秒：
dt2200.50/2200.85/2201.03/2201.67/2200.87、branches716,558/570,235/524,926/
559,052/764,402、conflicts50,893/54,018/51,385/49,652/50,208。Short seed2 retries
MM6 t356、MM8 t302、MM10 t250もUNKNOWN、MM12/14 retry時間なし。
**Fixed-MM累計18/23 CP-SAT-reported INF・5/23 UNKNOWN（全てidx3 MM6,8,10,12,14）・
FEASIBLE target model0。**
**CP-SAT-reported excluded全体103/104・重み3936/3948=99.696%**、未closedは
**idx3(k2,mask5,pairs0,2,orbit size12,重み12=0.304%)のみ**。Solver-reported
conditional（sound cuts依存）であり外部DRAT/Lean proofでない。External DRATは
84/104のまま、idx15は未外部cert。
Tracked `w37-mm-linecuts-round50-20261227`~153KB REPORT/summary/model/verify/results32。

## 2. K3629(2): New sound1140 line-local identities・MM-direct cuts36

Worker idx15-mm7-math50（task-243）。任意line jを或るpoint class上で集めたexact
point equationsの和から**1140 identities（16families）**導出。All37,296 masksで
**42,517,440評価zero failures**（newids_validation.json）。
- **MM_MMp_4 cuts36本**：各MM neutral line j・そのdegree7 MM点4個：
  `4*x[MM_j]+Σ_{8Eo}x+Σ_{8S}x+Σ_{8Z}x=8`（他weights1、distinct lines、
  other MM変数なし）。Selected MM lineは他sum4、unselectedは8。Fixed MMと
  Eo/S/Zを直接couple、idx3向け次期integration候補。
- Eo_MMp_4 72本：`4x_j+4Eo+4MM+8S+8Z=8`。Tracked linecuts36本E0_OTp_4も
  同family再現。MM-line identitiesはtracked linecutsに無い新規。
- Idx15 MM7 aggregate split：E0=12,Eo=28,EA18,EB22,Z28,MM7；
  E0A=2a,E0B=12−2a,EoA=18−2a,EoB=10+2a,zA=22−3a,zB=6+3a、a∈{0..6}の7cases。
- 1610 equalities bound propagation：既知48vars（12pvar+36Szeros）のみ固定、
  矛盾なし。GF2 rank233 consistent even MM7 parity、mod2障害なし。
- **New1140/MMcutsはCP-SAT未統合・speedup未測定**。構造的矛盾/UNSAT proofなし。
Tracked `w37-idx15-mm7-math-round50-20261227`~844KB REPORT/newids validation/
line_local_identities.json/mm_linecut_identities.json/scripts。

## 3. K3629(3): Alternate SAT lane—infra failureで無結果、timeout不算入

Worker alt-sat50（task-242）。Exact fixed CNFs idx3 SHA2c7520de…、idx15f5d97cd9…
作成hash一致。17:06:59 WMI-detached6workers：idx3 Glucose42/MapleCM/MergeSat3、
idx15 Glucose42/MapleSat/MergeSat3、tlim3200意図。17:08:47各CPU~96秒RSS42–46MB
正常computing。しかし17:24:27 orchestratorがread-only waiterとのsummary_live.json
os.replace競合PermissionError、exception handlerが全worker kill。Wall1048.0秒で
tlim未達、result/model/UNSAT/SAT/proofなし。Tool gapでhard deadline18:05越え再起動なし。
**Infrastructure failureとして除外、3200秒timeoutやUNSAT証拠にしない。**
Tracked `w37-alt-sat-round50-20261227`~67KB REPORT/summary/audit/logs。

## 4. K3629(4): Idx16/18 long proof8workers4320秒OS external-stop no-result

Worker noblock-long50（task-244）。Exact CNFs idx16 SHA02a11cf0…fe24、idx18
614b9899…e560 hash一致。Independent detached OS guardians（Win32 poll/taskkill,
breakaway）でMapleChrono primary＋MapleCM/Maplesat/Glucose42 secondaries計8workers、
tlim4320+grace10、start17:07:56–17:09:46。18:19:56–18:21:46 external stop、全worker
still solving/RUNNING、no result/proof/stats。Primary MapleChrono idx16 wall4330.227秒
CPU4034.641秒、idx18wall4330.361秒CPU4300.312秒、taskkill exit0/dead。Secondaries
MapleCM idx16CPU4239.844/idx18CPU4288.547、Maplesat4275.969/4299.531、
Glucose42 4294.953/4296.406、全no result。Kissat404 idx16/18はPySAT constructorで
rc3221225477起動crash（toy再現）、timeoutでなくwrapper障害。Bounded
EXTERNAL_STOP_NO_RESULT、数学negativeでない。Idx16/18 totals OPEN/UNKNOWN、
idx57 K3606不変。Tracked `w37-noblock-long-round50-20261227`~486KB REPORT/summary/
forced_stop/monitor/sentinel/runs JSON/scripts。

## 5. AI・検証・容量・最終commit

- AI round50両model17:04:23 HTTP429 free-limit、DeepSeek reset18:04:49、Muse
  reset18:09:59 future/timebox外retryせずzero answer・提案0件。Tracked
  `w37-ai-scouting-round50-20261227`。
- K3624/K3625/K3629 validation issues0、K3629 artifacts13欠落0。K3629
  computation/computed。
- **Round50主成果**：linecuts36 actual integrationが**idx15 MM7 closure→idx15
  全11/11→idx15 excluded orbit conditional CP-SAT-reported elimination**。
  CP-SAT-reported **103/104 weight3936/3948=99.696%**、残るは**idx3のみ**。
  Fixed-MM18/23 INF残5全idx3。New1140 line-local identities sound検証（未統合）。
  AltSAT infra lost不算入、whole long no result。No new external cert/model。
- External DRAT84/104 weight3302=83.637%不変。Idx57 exact8 K3606 machine-certified
  不変。Global T=37296/outside非存在未達、T≥37296、outside witnessなし。
- 全worker停止・scratch/cache削除後commit/push。

追記（統合時）：origin別レーンがK3626-def–K3628を追加済みだったため、本Round50新規項目を**K3629**へ再採番しown relation/log参照を更新。既存origin項目不変。
Final commit/push下記。
