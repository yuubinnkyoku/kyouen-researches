# log: Round48 r48deep6 refined degree8 component identities 6本を全37296 masks検証（223776評価zero failures）。enh2+r47new valid9 runsは残り9 fixed-MM allUNKNOWN900秒、旧23runsはserialization crashで除外。Idx3/15 direct CaDiCaL6workers2400秒全timeout、idx16/18 whole proof4workers3096秒external stop no-result。External84・CP-SAT102・fixedMM14/23不変、AI quota429 zero — 2026-12-28 round48

開始時HEAD eaacd3f5f3（origin同一）。Round47でidx57 exact8 whole DRAT
machine-certified、fixed-MM14/23 INF9UNKNOWN、r47new cuts検証済み未使用。
Round48は残りidx3/15へCDCL direct proof、idx16/18 whole proof、fixed-MM残り9へ
r47new実装CP-SAT、further aggregate identitiesを並行。新規 **K3624**
(computation/computed)、既存K3607 relation追加。直接closure/newcertはなし。
Sound new identities r48deep6と実CP-SAT有効9run UNKNOWN、bounded negativesを記録。

## 1. K3624(1): r48deep6 refined degree8 component identities

Worker mm-deep48（task-233）。O6A={(0,1),(2,5),(3,4)}各pair prについて
U_pr=SA8中six E[pr] neutral lines上24点。EoBact_pr=EoB12lines中U_pr上weight2、
SBhit_pr=B-owned singletons24中U_pr上weight2（B owner各4）、z_pr=Z_SA24中
U_pr上weight2。各completionで
**4E[pr]+2EoBact_pr+2SBhit_pr+2z_pr=40+2|P∩(A\pr)|**。
O6B pr∈{(6,9),(7,8),(10,11)}にも対称
**4E[pr]+2EoAact_pr+2SAhit_pr+2z'_pr=40+2|P∩(B\pr)|**。
各式はdemand2の24点式の和、incidence weights assertions実行。3本A合計→N1、
3本B合計→N2でstrict refinement（x上の線形等式、新変数不要）。
全37,296 masks×6=**223,776評価zero failures**（refined_cuts_validation.json）。
Pure aggregate relaxationはr47new下でも23 parity-allowed MM値全件feasible/OPTIMAL、
remaining9含む。Relaxed solution e0A0/12も許容しcensus実績e0A∈{2,4,6,8,10}に
出ず、hardnessはfiner/local integrality。Exact point incidence rank221 every
tested prime、basic140 formsのrational identity space dim32（E0=12/degree8
balances含む）、他new short identityなし。Own r48deep6 CP-SAT smoke1worker seed1
240s：idx3 MM4 UNKNOWN240.21秒110781br/9102cf、idx15 MM7 UNKNOWN240.21秒
119222/9700。Bounded negativesのみ。r48deep6は実portfolioへ時間内未統合、
closure寄与なし。Tracked `w37-mm-deep-round48-20261227`~84KB REPORT/summary/
refined validation/scans/scripts。

## 2. K3624(2): enh2+r47new actual CP-SAT valid9 runs allUNKNOWN900秒

Worker mm-newcuts48（task-232）。Enhanced modelへE0A/E0B even halves、EoA/EoB
even lifts、N1/N2 degree8 identities統合。Geometry再計算・tracked JSON一致、
EoB pair(8,10)使用（theory REPORT prose(6,8) typo）。verify_fast_new.out PASS：
全37,296 masks zero failures、5known fixed models OPTIMAL、control P01234
enh2 INF0.256秒588br/0cf、enh2+r47new INF0.301秒588/0。Enh2 fingerprint
idx3 MM0 5419/131、idx15 MM1 7525/182、idx3 MM18 13342/709 exact一致。
r47new closed triples6586/135,10535/241,16510/629で木やや大、speedupなし。
Valid recovery run：14:56:32 start singleworker seed1 tlim900、9 concurrently
（deadlineのため9、本来8max）、15:11:38–39完了、**9/9 UNKNOWN**：
```
 idx MM time_s branches conflicts
 3   4  900.17  661,585  35,824
 3   6  900.18  450,752  36,755
 3   8  900.31  443,958  37,144
 3  10  900.18  456,184  38,757
 3  12  900.22  483,327  38,188
 3  14  900.14  595,650  38,670
 15  7  900.37  532,170  38,915
 15  9  900.14  504,063  40,086
 15 13  900.23  671,151  38,910
```
New INF0・FEASIBLE/OPTIMAL0。Fixed-MM tally **14/23 CP-SAT-reported INF・
9/23 UNKNOWN・0 target model**不変。Alternate retry timeなし。
**Incident**：initial run_case.pyがsolve後serializationで存在しない
solver.DeterministicTime() AttributeError、旧baselines8(tlim1500)＋queued1＋
seed2 retries7＋short seed3 retries7の計23runs全crash・出力なし。管理log/INCIDENT
明記、**old runsはUNKNOWNとしても計上しない**。Patch後smoke idx3 MM0 enh2+r47new
INFEASIBLE4.148秒6431br/132cf JSON正常、manager2.pyでvalid9再実行。
r48deep6 refined cutsは到着遅く本portfolio未統合・未使用。Tracked
`w37-mm-newcuts-round48-20261227`~79KB REPORT/INCIDENT/summary/valid results9。

## 3. K3624(3): Direct CDCL on final2 idx3/idx15→6/6 timeout2400秒

Worker final2-proof48（task-230）。Tracked residual SHA cf599…＋12 pair units。
idx3 mask5 pairs0,2 units lines11,34：361266B20724clauses SHA
`2c7520de1b860f4d7c3b9131b5a6716f49f32f3bc7ab2628725ca8ce569d699f`。
idx15 mask69 pairs0,2,6 units lines11,34,63：361265B20724clauses SHA
`f5d97cd98817b185d7fe29babe3184598f35d1ab087aee13cdeb4746f9f7d97e`。
CaDiCaL195 default・cadical300 default・cadical195 seed1を各idx、6workers
tlim2400、start14:06:11 end14:46:17。**6/6 TIMEOUT_SOLVE** wall2402.02–2404.72秒。
solved.stage/result/raw proofなし、no UNSAT/SAT。Fresh checker sanity tracked
idx110 VERIFIED0.365秒＋tiny controlsのみ。Direct CDCLもfinal2を2400秒では閉じず
proof取得経路未達。External DRAT84/104不変。Tracked `w37-final2-proof-round48`~
20KB REPORT/summary/formula manifest/sanity/logs。

## 4. K3624(4): Idx16/18 whole proof CaDiCaL→3096秒external stop no-result

Worker noblock48（task-231）。Round47 manifestからformula byte-exact rebuild
全6hash一致：idx16_both368884B20752clauses SHA`02a11cf0…fe24`、idx18_both
368898B20752clauses SHA`614b9899…e560`等。CaDiCaL195/300 proof=True各idx、
4workers CPU8/10/12/14 High pin、start14:14:40。PySAT solve_limitedがGIL保持し
Python Timer threadのtlim2600/watchdog2675不発、全worker alive solvingのまま
15:06:18 root force-stop。Wall3096秒、process CPU3057.47/3073.22/3074.03/3072.36秒。
raw proof/resultなし。Bounded EXTERNAL_STOP_AFTER_TLIM、no UNSAT/SAT conclusion。
Idx16/18 totals未確定。Idx57 K3606 exact8 machine certificate独立・不変。
Tracked `w37-noblock-round48-20261227`~56KB REPORT/summary/manifest/forced_stop/
scripts。

## 5. AI・検証・容量・最終commit

- AI round48：両model attempt1 14:03:56 HTTP429 free-limit、Muse reset~15:05:49、
  DeepSeek reset~15:13:21でtimebox外・retryせずzero answer・提案0件。raw/meta/
  zeros/README tracked `w37-ai-scouting-round48-20261227`。
- K3607/K3624 validation error0警告0、K3624 computation/computed、artifact15件
  欠落0。**Round48は新規tracked proof本体なし**（direct/noblockとも結果なし）。
- External DRAT84/104・weight3302/3948=83.637%、CP-SAT-reported102/104・weight
  3864/3948=97.872%、fixedMM14/23 INF・9UNKNOWN不変。Idx57 exact8 K3606のみ
  完全machine-certified。Global exact T/outside非存在/idx16/18 totals未達、
  T≥37296、outside witnessなし。
- **Round48主成果**：r48deep6 sound refined identities6本223,776評価zero failures
  ＋実r47new CP-SAT valid9有効UNKNOWNデータ＋direct CDCL/noblock bounded negatives
  ＋incidentの正直な記録。No new closure/new cert/new model。
- 全worker停止・scratch/cache削除後commit/push。

注（統合時）：新規Round48項目は当初K3609と仮採番したがorigin別レーンがK3606-def/K3607-def/K3608-def/K3609-def/K3610/K3611を追加済みでK3606–K3609が重複したため、本Round48新規項目を**K3624**へ再採番しown relation/logを更新。既存origin項目は不変。Own K3606–K3608は既に前回push済みのため保持し、重複をfinalで明示。
Final commit/push下記。


追記（Round49開始時）：Round48 merge後にorigin別レーンがK3612-def2d5-law-v12.mdを追加しown K3612と重複したため、owner自身のRound48項目を**K3624**へ再採番しrelation/logを更新。Origin K3612-defは不変。

追記（Round49統合時）：origin別レーンがK3606–K3623を追加しown K3613/K3614も重複したため、owner Round48項目を**K3624**へ再採番。既存origin項目は不変。

