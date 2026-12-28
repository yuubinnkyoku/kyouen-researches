---
id: K3625
title: "Round49 **r48deep6 refined cutsを実際に組み込んだCP-SATがfixed-MM 3 subcasesを新規INFEASIBLE**：idx3 MM4（1605.2秒/1,044,050branches）・idx15 MM9（684.7秒/247,251）・idx15 MM13（1393.8秒/782,695）→累計**17/23 INFEASIBLE・6/23 UNKNOWN**、残りはidx3 MM[6,8,10,12,14]と**idx15 MM7のみ**。Seed2 retries6件はUNKNOWN600秒、FEASIBLE target model0。New sound **line-level cuts36本**を全37,296 masks×36=1,342,656評価zero failures検証（未CP-SAT統合）・r48deep6 auxiliary aggregateでも全23 feasible。Direct CDCL r49bは6 CaDiCaL proof seeds2–4＋2 MapleChrono全8 TIMEOUT3000秒（初回8workersはtransport cleanupでlost、timeoutとして数えない）。Idx16/18 whole CaDiCaL4workersは外部watchdogで3905秒停止・CPU3846–3873秒、no result/proof。External DRAT84/104不変、AI quota429 zero"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- round49 integrated r48deep6 closes idx3 MM4 idx15 MM9 idx15 MM13
- fixed-MM 17 of23 INF six remaining idx3 MM6 8 10 12 14 idx15 MM7
- 36 line-level cuts 1342656 zero failures
- r49b direct CDCL eight timeout3000s first launch lost transport
- noblock idx16 idx18 external stop3905s no result
relations:
- type: extends
  target: K3624
  note: "Round48 derived r48deep6 validated but NOT integrated, r47new valid9 allUNKNOWN. Round49 actually integrates r48deep6 into enh2+r47new CP-SAT, closes3 more fixed-MM→17/23 INF6UNKNOWN; r47new/r48deep6 sound validation retained. Adds36 line-level refinements validated but not yet CP-SAT-integrated"

- type: related
  target: K3629
  note: "Round50 integrates36 linecuts36 into actual CP-SAT, closes idx15MM7 seeds18/19→idx15 all11/11 conditional excluded, CP-SAT-reported103/104 weight3936/3948 remaining only idx3 weight12; fixedMM18/23 INF5UNKNOWN. New1140 line-local identities validated not integrated. See K3629"
artifacts:
- path: research/experiments/w37-mm-deepcuts-round49-20261227/REPORT.md
  role: source
  note: "Final integrated r48deep6 actual CP-SAT report:3 new INF,seed1 baseline9,seed2 retries6+independent alt allUNKNOWN,no model; validation PASS37296 masks zero failures,223776 refined evals; incidences asserted"
- path: research/experiments/w37-mm-deepcuts-round49-20261227/summary.json
  role: log
  note: "All actual outcomes seed1 baselines9+retries; new INF idx3MM4,idx15MM9,idx15MM13; fixedMM17/23 INF6UNKNOWN"
- path: research/experiments/w37-mm-deepcuts-round49-20261227/results/r49_idx3_MM4_s1_base_t1700.json
  role: certificate
  note: "Idx3 MM4 INFEASIBLE solve dt1605.197s branches1,044,050 conflicts49,612 under enh2+r47new+r48deep6; example result JSON. All valid results tracked under results/r49_*"
- path: research/experiments/w37-mm-deepcuts-round49-20261227/results/r49_idx15_MM9_s1_base_t1700.json
  role: certificate
  note: "Idx15 MM9 INFEASIBLE dt684.719s branches247,251 conflicts25,728"
- path: research/experiments/w37-mm-deepcuts-round49-20261227/results/r49_idx15_MM13_s1_base_t1700.json
  role: certificate
  note: "Idx15 MM13 INFEASIBLE dt1393.829s branches782,695 conflicts47,954"
- path: research/experiments/w37-mm-deepcuts-round49-20261227/refined_model.py
  role: verifier
  note: "Builds tracked enh2+r47new and adds six r48deep6 component equalities;618 constraints525vars"
- path: research/experiments/w37-mm-deepcuts-round49-20261227/verify_refined.out
  role: certificate
  note: "OVERALL PASS all37296 census masks zero failures,223776 refined evals,5 known models OPTIMAL,control and prior closed fixedMM INFEASIBLE"
- path: research/experiments/w37-idx3-math-round49-20261227/REPORT.md
  role: source
  note: "36 line-level sound cuts,auxiliary refined aggregate feasibility all23,propagation observations idx3 fixes36/372 vars; honest no structural contradiction. Agent reported then transport failure after artifacts written"
- path: research/experiments/w37-idx3-math-round49-20261227/linecuts_validation.json
  role: certificate
  note: "36 line-level equalities Σ_l|h2[l]∩pts|x_l=8 for each O6pair×Eneutral line; weights/points/validation all37296×36=1,342,656 zero failures;not CP-SAT integrated Round49"
- path: research/experiments/w37-idx3-math-round49-20261227/linecuts.txt
  role: data
  note: "Explicit36 linear equalities; example 4x64+x17+...+x371=8"
- path: research/experiments/w37-idx3-math-round49-20261227/agg_refined_scan_ref.json
  role: data
  note: "Auxiliary refined aggregate relaxation OPTIMAL feasible all23 parity-allowed fixedMM incl remaining"
- path: research/experiments/w37-final2-cdcl-round49-20261227/RECOVERY_r49b.md
  role: source
  note: "Final honest recovery report:first r49w1 eight runs LOST TO TRANSPORT CLEANUP zero observations,not timeout; replacement r49b8 allTIMEOUT_SOLVE wall3002.11–3002.69s no proof/SAT/UNSAT; fresh CNF hashes match"
- path: research/experiments/w37-final2-cdcl-round49-20261227/summary_r49b.json
  role: log
  note: "Eight replacement runs:6 CaDiCaL195 proof seeds2,3,4 each idx3/15 +MapleChrono each idx, allTIMEOUT_SOLVE, wall3002.11–3002.69s, solved_stage absent"
- path: research/experiments/w37-final2-cdcl-round49-20261227/pool_r49w1_LOST_TO_TRANSPORT.log
  role: log
  note: "First launch only START+LAUNCH lines; workers dead by15:56:54; contributes zero timeout observations; root did not count as solver timeout"
- path: research/experiments/w37-noblock-round49-20261227/REPORT.md
  role: source
  note: "Idx16/18 wholeproof four CaDiCaL195/300 workers run15:43:02/03–16:48:07/09 wall3905s CPU3845.94/3872.52/3869.05/3868.55 at OS forced stop; all still solving no result/proof;GIL-safe guardians recovered after2 supervisors PermissionError; totals unchanged"
- path: research/experiments/w37-noblock-round49-20261227/forced_stop.json
  role: log
  note: "Per-worker measured wall3905.058–3905.167s CPU3845.94–3872.52s;taskkill_exit0 dead confirmed no SAT/UNSAT returned"
- path: research/experiments/w37-noblock-round49-20261227/summary.json
  role: log
  note: "All four ALL_FOUR_EXTERNAL_STOP_AFTER_TLIM_NO_RESULT,no proof/Drat,hash-certified formulas idx16both02a11cf0…fe24 idx18both614b9899…e560"
scope: "CP-SAT-reported conditional fixed-MM closures on exact reconstructed integer model with sound enhanced cuts;17/23 INF,bounded UNKNOWN rest,no target feasible witness. CP-SAT results not DRAT/Lean certificates. Linecuts36 sound validated census but NOT run in CP-SAT, no closure contribution. Direct r49b only wall timeouts under contention no proof; first lost launch excluded. Noblock external stop no result not proof. ExternalDRAT84/104,CP-SAT-reported102/104 unchanged;idx57 exact8 K3606 unaffected;global T unknown."
evidence: |
  **(1) r48deep6を実CP-SATへ統合→new3 INF・累計17/23**
  Worker mm-deepcuts49（task-237）。Tracked w37-mm-newcuts-round48 model
  （enh2+r47new）に、r48deep6 six component identities
  `4E[pr]+2EoBact_pr+2SBhit_pr+2z_pr=40+2|P∩(A\pr)|`とB twinを追加。
  Line sets recompute、incidence weights import時assert、tracked validation JSON一致。
  618 constraints/525 vars、ncut6。verify_refined.out **OVERALL=PASS**：
  全37,296 census masks zero failures、223,776 refined evaluations zero failures、
  5 known fixed full models OPTIMAL0.01–0.06秒、control P01234 INFEASIBLE、
  prior closed fixedMM idx3MM0/idx15MM1/idx3MM18もINFEASIBLE。
  Actual CP-SAT singleworker seed1 tlim1700、9 concurrent start15:23:32：
  ```
    case          status      solve dt(s) wall(s) branches conflicts
    idx3 MM4      INFEASIBLE   1605.197  1609.6  1,044,050  49,612
    idx15 MM9     INFEASIBLE    684.719   688.6    247,251  25,728
    idx15 MM13    INFEASIBLE   1393.829  1397.7    782,695  47,954
    idx3 MM6      UNKNOWN      1700.125          713,306  53,611
    idx3 MM8      UNKNOWN      1700.156          576,006  56,452
    idx3 MM10     UNKNOWN      1700.138          528,203  55,985
    idx3 MM12     UNKNOWN      1700.136          570,838  54,640
    idx3 MM14     UNKNOWN      1700.169          748,009  52,098
    idx15 MM7     UNKNOWN      1700.146          900,753  58,758
  ```
  New3 closures：idx3MM4 at15:50:22、idx15MM9 at15:35:01、idx15MM13 at15:46:50。
  Alternate seeds：残り6へseed2 retry tlim600（15:51:57–16:02:15）allUNKNOWN
  dt600.21–600.49/branches207k–283k/conflicts20,868–23,937。idx15MM7独立seed2
  tlim1250（15:43:42–16:05:08）UNKNOWN dt1250.422/branches406,792/conflicts43,559。
  No FEASIBLE/OPTIMAL target model、no crashed/excluded valid run。
  **Cumulative fixed-MM：17/23 CP-SAT-reported INFEASIBLE、6/23 UNKNOWN。**
  - idx3(k2)：7/12 closed、残UNKNOWN **MM6,MM8,MM10,MM12,MM14**。
  - idx15(k3)：10/11 closed、残UNKNOWN **MM7のみ**。
  Conditional on sound cuts/exact model;not global idx3/idx15 UNSAT/DRAT proof。
  
  **(2) New sound line-level cuts36・aggregate refinement限界**
  Worker idx3-math49（task-238）。各O6 pair pr、各E[pr] neutral line jについて
  pts=U_pr∩h2[j]（|pts|=4）。4点のexact demand2式を足し：
  **Σ_l |h2[l]∩pts|x_l=8**、36 equalities（2sides×3pairs×6lines）。
  Own E line coefficient4、opposite-block Eo lines4本coeff1、singleton16本coeff1、
  Z lines8本coeff1、pair/MM係数なし。Example cutsA pr(0,1) ownx64：
  `4x64+x17+x25+x28+x39+x104+x170+x241+x363+x93+x101+x137+x150+x155+x179+x191+x193+x216+x222+x253+x270+x279+x284+x298+x311+x315+x327+x353+x371=8`。
  Sound as4-row sum exact point equations any P/MM。6本/pr合計→r48deep6。
  **全37,296×36=1,342,656評価zero failures**。
  Auxiliary refined aggregate relaxation：a_pr,h_pr,z_pr付きpartition/multiplicity
  facts実行済み（Σa=EoB/EoA、Σh=12−2kB/12−2kA、Σz=2zA/2zB）。
  **全23 parity-allowed fixedMM OPTIMAL feasible0.08–0.33秒**。Hardnessはx-level
  integrality/locality。Idx3 exact point+owner sumsは36/372varsのみ固定
  （x3=x19=1、他pvar10=0、singleton zeros24）、neutral他はforcedされず、局所D2 sum
  は新aggregate contradictionなし。Idx15同様48/372固定。
  Line-level cuts36はCP-SAT portfolioへ時間内未統合・closure寄与なし。
  Aggregate-level closure不可能のnegative structural insight。No combinatorial
  contradiction/UNSAT proved。Agentは最終報告後transport failureしたがartifacts
  scratchに完全残存しroot tracked化。
  Tracked `w37-mm-deepcuts-round49-20261227`~95KB REPORT/summary/model/verify/results15、
  `w37-idx3-math-round49-20261227`~182KB REPORT/linecuts36 validation/scans/scripts。
  
  **(3) Direct CDCL Round49：first launch lost、replacement r49b8 allTIMEOUT3000秒**
  Worker final2-cdcl49（task-235）は15:23:41に8workers（CaDiCaL195 proof seeds2,3,4
  各idx＋MapleChrono各idx、tlim3300）起動もtransport failureでharnessが子process
  cleanup、15:56:54には全PID dead、pool logはSTART/LAUNCHのみ。Result/timeout記録なし。
  **First r49w1はtransport-cleanup lostでtimeout observationとして一切計上しない。**
  Recovery worker final2-cdcl49b（task-240）が16:01:28 WMI root-detached poolで
  同8構成r49bをtlim3000で再起動。16:51:31完了、**8/8 TIMEOUT_SOLVE**、
  wall3002.11–3002.69秒（contention下CPU各約2455–2476秒、~0.82core share）。
  solved.stage/result/raw proofなし。Idx3/15 CNF hashes tracked再hash match。
  No UNSAT/SAT/proof、6 proof seedsも完走せず。Direct CDCLは3000秒wallでも
  結果なし。ExternalDRAT84/104不変。
  Tracked `w37-final2-cdcl-round49-20261227`~88KB RECOVERY/summary_r49b/monitor/
  lost第一launch log/formula manifest。
  
  **(4) Idx16/18 whole CaDiCaL proof 3905秒外部stop no-result**
  Worker noblock49（task-236）。Exact idx16/18 formulas hashes match tracked Round48。
  CaDiCaL195/300 proof=True各idx4workers pinned High、solve start15:43:02–03、
  tlim3900+grace5。Original supervisors2つが15:43 concurrent reader PermissionErrorで
  死去したがworkers生存、15:54:33独立OS guardian4つがWin32 polling/taskkillで復旧。
  16:48:07–09 OS external stop、wall3905.058–3905.167秒、CPU
  idx16c1953845.94秒/idx18c1953872.52秒/idx16c3003869.05秒/idx18c3003868.55秒。
  All still stage=solving/RUNNING、no proof/result/SAT/UNSAT stats。
  Bounded EXTERNAL_STOP_AFTER_TLIM_NO_RESULT、not solver timeout/UNSAT。Idx16/18
  totals未確定、idx57 K3606 unaffected。Tracked `w37-noblock-round49-20261227`~150KB
  REPORT/summary/forced_stop/guardian logs/formula manifest。
  
  **(5) AI・現状**
  AI round49両model15:21:19 HTTP429 free-limit、Muse reset16:33:34、DeepSeek
  reset16:26:01でfuture/timebox外retryせずzero answer・提案0件。
  Tracked `w37-ai-scouting-round49-20261227`~?KB raw/meta/README。
  External DRAT **84/104・weight3302/3948=83.637%**不変。CP-SAT-reported
  **102/104・weight3864/3948=97.872%**不変（idx3/15未closed）。
  Fixed-MM **17/23 INF・6UNKNOWN**（new3）へ前進。Idx57 exact8 K3606不変。
  Global T/exact totals/outside非存在未達、T≥37296、outside witnessなし。
---

## 要約

Round49最大の進展は、Round48で未統合だった**r48deep6 refined cutsを実際にCP-SATへ
組み込み、fixed-MM 3 subcasesを新規INFEASIBLEにした**ことです：idx3 MM4（dt1605.2秒）、
idx15 MM9（684.7秒）、idx15 MM13（1393.8秒）。累計**17/23 CP-SAT-reported INFEASIBLE、
6/23 UNKNOWN**、残りはidx3 MM6,8,10,12,14と**idx15 MM7のみ**。Alternate seedsも
UNKNOWN、FEASIBLE target modelなし。加えて36本のsound line-level cutsを全37,296
masks×36=1,342,656評価zero failuresで検証しましたが未CP-SAT統合です。Direct CDCLは
初回8workersがtransport cleanupでlost（timeoutと数えない）、再起動r49b8workersは
3000秒全timeout proofなし。Idx16/18 whole proof4workersはOS watchdogで3905秒停止、
CPU3846–3873秒でも結果なし。External84・CP-SAT102の全体集計とidx57 exact8は不変、
T≥37296、outside witnessなしです。
