---
id: K3624
title: "Round48進展と限界：**r48deep6 refined degree-8 component identities**（O6A/O6B各pair prごと24点式の和、6本）を導出し全37,296 census masks×6=223,776評価zero failures。Pure aggregate relaxationはr47new下でも全23 fixed-MM値feasibleで各caseのhardnessは局所integrality。**enh2+r47new実CP-SATは残り9 fixed-MM caseをvalid run 9/9すべてUNKNOWN@900秒**（旧23 runsはserialization AttributeError crashで除外）。Idx3/idx15 direct CDCL CaDiCaL195/300各3=6 workersは2400秒全timeout proofなし、external DRAT84/104不変。Idx16/18 whole no-new-block CaDiCaL4 workersは3096秒external stop no-result（Python Timer GILでtlim不発）、totals未確定。AI両model quota429 zero。Idx57 exact8 machine-certified K3606は不変"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- round48 r48deep6 refined component identities zero failures
- r47new valid nine UNKNOWN900 seconds no new fixed MM closure
- direct CaDiCaL final idx3 idx15 2400s timeout
- idx16 idx18 CaDiCaL whole formula3096s external stop no result
relations:
- type: extends
  target: K3607
  note: "Round47 fixed-MM14INF9UNKNOWN r47new not used. Round48 integrates enh2+r47new validated all37296 zero failures; remaining9 valid single runs allUNKNOWN900s→no closure. r48deep6 stricter component identities derived, pure aggregate still feasible all23; deeper cuts not integrated into actual CP-SAT runs. External attempts no new certs"
- type: related
  target: K3606
  note: "Idx57 exact8 whole DRAT certificate remains. Attempts to obtain analogous idx16/18 whole proof via CaDiCaL ran3096s without result/forced stop; no new exact total. Direct proof attempts idx3/15 timed out2400s no certificate"
- type: related
  target: K3608
  note: "External DRAT stays84/104 weight3302/3948=83.637%, CP-SAT-reported102/104 weight3864/3948=97.872% unchanged; bounded negatives only plus new sound refined identities"
- type: related
  target: K3625
  note: "Round49 integrates r48deep6 into actual enh2+r47new CP-SAT and closes3 more fixed-MM→17/23 INF6UNKNOWN; adds36 line-level cuts validated1342656 zero failures not yet integrated. Direct/noblock bounded no result. See K3625"
- type: related
  target: K3629
  note: "Round50 major follow-up: linecuts36 actual integration closes idx15MM7→idx15 all11 fixedMM conditional, CP-SAT-reported103/104 weight3936 only idx3 remains. K3629"
artifacts:
- path: research/experiments/w37-mm-deep-round48-20261227/REPORT.md
  role: source
  note: "r48deep6 six component identities derivation/incidence weights,validation223776 zero failures,pure aggregate relaxation all23 feasible,modular rank221/identity dim32,own240s unknown,bounded only"
- path: research/experiments/w37-mm-deep-round48-20261227/refined_cuts_validation.json
  role: certificate
  note: "All37296 census masks×6 refined identities zero failures; individual O6A/O6B pair component line sets and incidence assertions"
- path: research/experiments/w37-mm-deep-round48-20261227/refined_cuts.out
  role: log
  note: "Validation summary six identities 223776 evaluations zero failures"
- path: research/experiments/w37-mm-deep-round48-20261227/agg_scan_r47new.json
  role: data
  note: "Pure aggregate CP-SAT relaxation with r47new feasible/OPTIMAL for all23 parity-allowed fixed-MM values incl remaining9; relaxed e0A0/12 unseen census"
- path: research/experiments/w37-mm-deep-round48-20261227/linmod_basic.out
  role: data
  note: "Exact point-incidence rank221 each tested prime; rational basic-aggregate identity space dim32 incl E0=12/degree8 balances; no new short identity among140 forms"
- path: research/experiments/w37-mm-newcuts-round48-20261227/REPORT.md
  role: source
  note: "Valid enh2+r47new runs all nine remaining fixed-MM cases UNKNOWN900s;0 new INF/FEASIBLE/OPTIMAL; validation pass37296 zero failures; old23 crashed runs excluded,INCIDENT"
- path: research/experiments/w37-mm-newcuts-round48-20261227/summary.json
  role: log
  note: "Only valid r48b results nine statuses UNKNOWN times/branches/conflicts; old erroneous crashed attempts not statuses"
- path: research/experiments/w37-mm-newcuts-round48-20261227/INCIDENT.md
  role: log
  note: "Old run_case.py called nonexistent solver.DeterministicTime after solves→all23 old logs crashed output serialization no results; patched smoke idx3MM0 INF4.148s; manager2 valid9"
- path: research/experiments/w37-mm-newcuts-round48-20261227/results/r48b_idx3_MM4_s1_base_t900.json
  role: data
  note: "Example valid UNKNOWN result900.18s branches661585 conflicts35824; all9 result JSON tracked under results/r48b_*"
- path: research/experiments/w37-final2-proof-round48-20261227/REPORT.md
  role: source
  note: "Direct residual fixed CNFs idx3/idx15 checked hashes; six CaDiCaL195/300 workers tlim2400 allTIMEOUT_SOLVE no proof/SAT; fresh checker sanity only"
- path: research/experiments/w37-final2-proof-round48-20261227/summary_r48w1.json
  role: log
  note: "Pool start14:06:11 end14:46:17;6 TIMEOUT_SOLVE walls2402-2405s; no solved.stage/result/proof"
- path: research/experiments/w37-final2-proof-round48-20261227/formula_manifest.json
  role: data
  note: "Idx3 fixedCNF361266B SHA2c7520de…d699f pairs0,2;idx15 361265B SHAf5d97cd9…7d97e pairs0,2,6;both20724 clauses tracked residual+12units"
- path: research/experiments/w37-noblock-round48-20261227/REPORT.md
  role: source
  note: "Idx16/18 exact rebuilt formulas hashes match;4 pinned CaDiCaL proof workers started14:14:40 still solving at3096s external stop15:06:18 CPU3057-3074s each no result/proof; Python Timer GIL defect documented; no whole conclusion"
- path: research/experiments/w37-noblock-round48-20261227/forced_stop.json
  role: log
  note: "Measured four worker wall3096s CPU3057.47/3073.22/3074.03/3072.36s statuses stopped no result"
- path: research/experiments/w37-noblock-round48-20261227/formula_manifest.json
  role: data
  note: "Six rebuilt CNF hashes match Round47: idx16both02a11cf0…fe24,idx18both614b9899…e560 etc"
scope: "Bounded/negative Round48. New r48deep6 identities sound consequences of incidence validated on known census, but not integrated into CP-SAT portfolio; pure aggregate relaxation feasible doesn't prove actual feasibility. r47new real runs allUNKNOWN900s only bounded negative. Direct CDCL alltimeout no DRAT cert; no outside witness. Idx16/18 no result due forced stop not proof. External84/104 and CP-SAT-reported102/104 and fixedMM14/23 unchanged. Idx57 exact8 K3606 unaffected; global T unknown."
evidence: |
  **(1) r48deep6：degree8 subset identitiesのpair成分 refinement**
  Worker mm-deep48。Round47 N1/N2を各O6 pair成分へ分解。
  O6A={(0,1),(2,5),(3,4)}各prについてU_pr=SA8の24点のうちsix E[pr]
  neutral lines上の点。EoBact_pr=EoB12linesのうちU_pr上weight2、
  SBhit_pr=B-owned singletons24本のうちU_pr上weight2（B owner各4）、
  z_pr=Z_SA lines24本のうちU_pr上weight2として、各completionで
  **4E[pr]+2EoBact_pr+2SBhit_pr+2z_pr=40+2|P∩(A\pr)|**。
  O6B pairs pr∈{(6,9),(7,8),(10,11)}にもSB8対称式：
  **4E[pr]+2EoAact_pr+2SAhit_pr+2z'_pr=40+2|P∩(B\pr)|**。
  各式はdemand2の24点式のliterally和、incidence weights実行検証、3本A合計→N1、
  B合計→N2でstrictly stronger refinement。全37,296 masks×6=**223,776評価zero failures**
  （refined_cuts_validation.json）。No new variables linear equalities on x。
  
  Pure aggregate relaxation r47new下では全23 parity-allowed MM値（残り9含む）
  feasible/OPTIMALだった（agg_scan_r47new.json）。Relaxed solutionsはe0A=0/12も
  許容しcensus実績e0A∈{2,4,6,8,10}に現れず、hardnessはfiner/local integrality。
  Exact point incidence rank221 every tested prime、basic140 aggregatesのrational
  identity space dim32（E0=12/degree8 balances含む）、新short identityなし。
  Own r48deep6 CP-SAT smoke1worker seed1 240s：idx3 MM4 UNKNOWN240.21s
  110781br/9102cf、idx15 MM7 UNKNOWN240.21s119222/9700、boundedのみ。
  r48deep6はr47new portfolioへ時間内未統合・closure寄与なし。
  
  **(2) enh2+r47new actual CP-SAT：残り9 allUNKNOWN900秒**
  Worker mm-newcuts48。Enhanced modelにE0A/E0B even halves・EoA/EoB even lifts・
  N1/N2 degree8 identitiesを統合。Tracked JSON/geometryのEoB pair(8,10)を使用
  （theory REPORT prose(6,8) typo）。verify_fast_new.out PASS：全37,296 masks
  zero failures、5known fixed models OPTIMAL、control P01234 enh2 INF0.256s588/0、
  enh2+r47new INF0.301s588/0、enh2 fingerprint5419/131,7525/182,13342/709一致。
  R47new closed tripleは6586/135,10535/241,16510/629で木はやや大、speedupなし。
  Valid recovery run：14:56:32 start singleworker seed1 tlim900、9 concurrently、
  all complete15:11:38–39 **9/9 UNKNOWN**：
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
  No new INF/FEASIBLE/OPTIMAL。Fixed-MM tally **14/23 CP-SAT-reported INF、
  9/23 UNKNOWN、0 target model**のまま。
  Incident：initial run_case.pyがsolve後serializationでnonexistent
  solver.DeterministicTime() AttributeError、旧8baselines+queued+7retry+7short
  =23 runs全crash出力なし。管理log/INCIDENTに明記し**old runsはUNKNOWNとしても
  計上しない**。patch後smoke idx3MM0 enh2+r47new INF4.148s6431/132、manager2が
  valid9を実行。No alternate retry fit time。
  
  **(3) Direct CDCL on final2 idx3/idx15：6/6 timeout2400s no cert**
  Worker final2-proof48。Tracked residual SHA cf599…＋12 pair unitsからfixed CNF。
  idx3 mask5 pairs0,2 units line11,34：361266B20724clauses SHA
  `2c7520de1b860f4d7c3b9131b5a6716f49f32f3bc7ab2628725ca8ce569d699f`。
  idx15 mask69 pairs0,2,6 units lines11,34,63：361265B20724clauses SHA
  `f5d97cd98817b185d7fe29babe3184598f35d1ab087aee13cdeb4746f9f7d97e`。
  CaDiCaL195 default/cadical300 default/cadical195 seed1を各idxへ、6workers
  tlim2400 start14:06:11 end14:46:17。**All6 TIMEOUT_SOLVE** wall2402.02–2404.72秒。
  solved.stage/result/raw proofなし、SAT/UNSAT結論なし。Fresh drat-trim sanity
  tracked idx110 VERIFIED0.365s＋tiny controlsのみ。External DRAT84/104不変。
  Direct CDCLもfinal2を2400秒では閉じず、proof取得経路未達。Bounded negative。
  
  **(4) Idx16/18 whole proof CaDiCaL：3096s external stop no result**
  Worker noblock48。Round47 manifestからformula byte-exact rebuild全6hash一致：
  idx16_both368884B20752clauses SHA`02a11cf0…fe24`、idx18_both368898B20752clauses
  SHA`614b9899…e560`等。CaDiCaL195/300 proof=True各idx、4workers CPU8/10/12/14
  High pin、start14:14:40。PySAT solve_limitedがGIL保持しPython Timer threadの
  tlim2600/watchdog2675不発、全worker alive solvingのまま15:06:18 root force-stop。
  Wall3096秒、process CPU3057.47/3073.22/3074.03/3072.36秒、raw proof/resultなし。
  Bounded EXTERNAL_STOP_AFTER_TLIM、UNSAT/SAT結論なし。Idx16/18 totals依然未確定。
  Idx57 K3606 exact8 machine-certificateは独立・不変。
  
  **(5) AI・現状**
  AI round48両model attempt1 14:03:56 HTTP429 free-limit、Muse reset~15:05:49、
  DeepSeek reset~15:13:21でtimebox外・retryせずzero answer・提案0件。
  Tracked `w37-mm-deep-round48-20261227`~84KB REPORT/refined validation/scans、
  `w37-mm-newcuts-round48-20261227`~79KB REPORT/INCIDENT/summary/valid results9、
  `w37-final2-proof-round48-20261227`~20KB REPORT/summary/manifest/logs、
  `w37-noblock-round48-20261227`~56KB REPORT/summary/manifest/forced_stop/scripts、
  `w37-ai-scouting-round48-20261227`~?KB。
  External DRAT84/104 weight3302/3948=83.637%、CP-SAT-reported102/104 weight
  3864/3948=97.872%、fixedMM14/23 INF、all unchanged。Idx57 exact8 K3606のみ
  完全machine-certified。Global T/outside/idx16/18未確定、T≥37296。
---

## 要約

Round48は直接突破こそありませんでしたが、**degree8 subset identitiesをO6A/O6B
各pair成分へrefineした6本のsound identities（r48deep6）**を導出し、全37,296
census masks×6=223,776評価zero failuresを確認しました。Pure aggregate relaxationは
r47new下でも全23 fixed-MM値でfeasibleとなり、残り9 caseのhardnessは局所的な
integralityにあると分かりました。**enh2+r47newを実装したCP-SATは残り9 caseを
各1 valid run（900秒）実行し9/9 UNKNOWN**、旧23runsはserialization crashのため
一切計上しません。Direct CDCL proof attemptsはidx3/idx15各CaDiCaL195/300/seed付き
計6workersが2400秒全timeout、idx16/18 whole proof4workersは3096秒外部停止で
結果なし。External DRAT84/104・CP-SAT-reported102/104・fixedMM14/23 INFは不変、
idx57 exact8のK3606 machine certificateも不変です。T≥37296、outside witnessなし。
