# log: Round49 **r48deep6 refined cutsを実CP-SATへ統合しfixed-MM 3 subcases新規INFEASIBLE**（idx3 MM4、idx15 MM9・MM13）→累計**17/23 INF・6UNKNOWN**、残りidx3 MM[6,8,10,12,14]とidx15 MM7のみ。Line-level cuts36本134万評価zero failures未統合。Direct CDCL r49b8workers3000秒全timeout、初回lostは不算入。Idx16/18 whole proof4workers3905秒外部停止no result。External84・CP-SAT102・idx57 exact8不変、AI zero — 2026-12-28 round49

開始時HEAD6385d12a04（origin同一）。Round48 r48deep6 identities検証済み
未CP-SAT統合、fixedMM14/23 INF9UNKNOWN。Round49はr48deep6を実モデルへ統合し
残り9へ長時間CP-SAT、idx3/15へ長時間direct CDCL代替solver、idx16/18 whole proof
longer、idx3 structural mathを並行。新規 **K3625**（computation/computed）、
既存K3624 relation追加。最大成果：**実CP-SATでnew3 closures→17/23 INF・6UNKNOWN**。
Idx15は11case中MM7のみ未closed、idx3は12case中7closed残5。No target feasible model。
Direct/noblockは結果なし。Idx57 K3606 exact8 machine-certified不変。

## 1. K3625(1): r48deep6統合CP-SAT→new3 INFEASIBLE・17/23 INF

Worker mm-deepcuts49（task-237）。Tracked w37-mm-newcuts-round48 newcuts_model
（enh2+r47new）へ、r48deep6 6 component identities
`4E[pr]+2EoBact_pr+2SBhit_pr+2z_pr=40+2|P∩(A\pr)|`＋B twinを追加。
Line sets recompute、incidence weights import時assert、tracked validation JSON一致。
618 constraints/525 vars、ncut6。verify_refined.out **OVERALL=PASS**：
全37,296 census masks zero failures、223,776 refined evaluations zero failures、
5 known fixed full models OPTIMAL0.01–0.06秒、control P01234 INFEASIBLE、
prior closed idx3MM0/idx15MM1/idx3MM18もINFEASIBLE。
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
Closures時刻 idx15MM9 15:35:01、idx15MM13 15:46:50、idx3MM4 15:50:22。
Alternate seeds：残り6へseed2 retry tlim600（15:51:57–16:02:15）allUNKNOWN
dt600.21–600.49 seconds/branches207k–283k/conflicts20,868–23,937。
idx15MM7独立seed2 tlim1250（15:43:42–16:05:08）UNKNOWN dt1250.422秒/
branches406,792/conflicts43,559。No FEASIBLE/OPTIMAL target model、no excluded run。
**Cumulative fixed-MM：17/23 CP-SAT-reported INFEASIBLE・6/23 UNKNOWN。**
- idx3(k2)：7/12 closed、残UNKNOWN **MM6,MM8,MM10,MM12,MM14**。
- idx15(k3)：10/11 closed、残UNKNOWN **MM7のみ**。
Conditional on sound enhanced cuts/exact model、global idx3/idx15 UNSAT/DRAT proofでない。
Tracked `w37-mm-deepcuts-round49-20261227`~95KB REPORT/summary/model/verify/results15。

## 2. K3625(2): new sound line-level cuts36・aggregate限界

Worker idx3-math49（task-238）。各O6 pair pr・各E[pr] neutral line jについて
pts=U_pr∩h2[j]（|pts|=4）。4点のexact demand2式の和：
**Σ_l |h2[l]∩pts|x_l=8**、36 equalities（2sides×3pairs×6lines）。
Own E line coeff4、opposite-block Eo lines4本coeff1、singleton16本coeff1、
Z lines8本coeff1、pair/MM係数なし。Example cutsA pr(0,1) ownx64：
`4x64+x17+x25+x28+x39+x104+x170+x241+x363+x93+x101+x137+x150+x155+x179+x191+x193+x216+x222+x253+x270+x279+x284+x298+x311+x315+x327+x353+x371=8`。
Sound as4-row sum of exact point equations any P/MM。prごと6本合計→r48deep6。
**全37,296×36=1,342,656評価、0 failures**。
Auxiliary refined aggregate relaxation（a_pr,h_pr,z_pr付きpartition/multiplicity
facts：Σa=EoB/EoA、Σh=12−2kB/12−2kA、Σz=2zA/2zB）でも**全23 parity-allowed
fixedMM OPTIMAL feasible0.08–0.33秒**。Hardnessはx-level integrality/locality。
Idx3 exact point+owner sumsは36/372varsのみ固定（x3=x19=1、pvar他10=0、
singleton zeros24）、neutral他forcedされず、局所D2 sumは新aggregate contradiction
なし。Idx15は48/372固定。Line-level cuts36は時間内CP-SAT未統合・closure寄与なし。
No structural contradiction/UNSAT proved。Agentは最終報告後transport failureしたが
artifactsはscratchに完全残存、root tracked化。
Tracked `w37-idx3-math-round49-20261227`~182KB REPORT/linecuts validation/scans/scripts。

## 3. K3625(3): Direct CDCL Round49—初回lost、再起動r49b8workers3000秒全timeout

Worker final2-cdcl49（task-235）は15:23:41に8workers（CaDiCaL195 proof seeds2,3,4
各idx＋MapleChrono各idx、tlim3300）起動。Transport failureでharnessが子process
cleanup、15:56:54全PID dead、pool logはSTART/LAUNCHのみ。Result/timeout記録なし。
**First r49w1はtransport-cleanup lost、timeout observationとして一切計上しない。**
Recovery worker final2-cdcl49b（task-240）が16:01:28 WMI root-detached poolで同8構成
r49bをtlim3000再起動、16:51:31完了、**8/8 TIMEOUT_SOLVE** wall3002.11–3002.69秒
（contention下CPU各約2455–2476秒、~0.82core share）。solved.stage/result/raw proofなし。
Idx3/15 CNF hashes tracked再hash match。No UNSAT/SAT/proof、6 proof seeds完走せず。
Direct CDCLは3000秒wallでも結果なし。ExternalDRAT84/104不変。
Tracked `w37-final2-cdcl-round49-20261227`~88KB RECOVERY_r49b.md/summary_r49b/monitor/
lost第一log/formula manifest。

## 4. K3625(4): Idx16/18 whole CaDiCaL proof3905秒OS external stop no-result

Worker noblock49（task-236）。Exact idx16/18 formulas hashes match tracked Round48。
CaDiCaL195/300 proof=True各idx4workers pinned High、solve start15:43:02–03、
tlim3900+grace5。Original supervisors2つが15:43 concurrent reader PermissionErrorで
死去、workers生存、15:54:33独立OS guardian4つがWin32 polling/taskkillで復旧。
16:48:07–09 OS external stop、wall3905.058–3905.167秒、CPU
idx16c1953845.94秒/idx18c1953872.52秒/idx16c3003869.05秒/idx18c3003868.55秒。
All still stage=solving/RUNNING、no proof/result/SAT/UNSAT stats。
Bounded EXTERNAL_STOP_AFTER_TLIM_NO_RESULT、not solver timeout/UNSAT。Idx16/18 totals
未確定、idx57 K3606 unaffected。Tracked `w37-noblock-round49-20261227`~150KB
REPORT/summary/forced_stop/guardian logs/formula manifest。

## 5. AI・検証・容量・最終commit

- AI round49両model15:21:19 HTTP429 free-limit、Muse reset16:33:34、DeepSeek
  reset16:26:01でfuture/timebox外retryせずzero answer・提案0件。
  Tracked `w37-ai-scouting-round49-20261227`。
- K3624/K3625 validation issues0、K3625 computation/computed artifacts17件欠落0。
  K3607 own file YAML自体はparses fineだがoriginが同日K3607-defを追加し重複IDの
  validation問題は別レーン項目由来。Own新規K3625 relationは曖昧重複IDを避け
  extendsK3624のみ。K3624 unique。
- **Round49主成果**：r48deep6 actual CP-SAT integrationが**new3 INF→17/23 INF・
  6UNKNOWN**（idx15残MM7のみ、idx3残MM6,8,10,12,14）。Sound linecuts36検証。
  Direct/noblockはbounded no result、初回lostを正直に除外。No new overall cert。
- External DRAT84/104・weight3302/3948=83.637%不変。CP-SAT-reported102/104・
  weight3864/3948=97.872%不変。Idx57 exact8 K3606不変。Global T/outside/idx16/18
  未確定、T≥37296、outside witnessなし。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。

追記（統合時）：originが別レーンK3613-def–K3623を追加済み。Owner Round48項目**K3624**(旧K3613)、owner Round49新規項目**K3625**(旧K3614)へ再採番しown relation/logを更新。既存origin項目不変。

