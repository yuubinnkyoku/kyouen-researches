---
id: K3607
title: "Round47 fixed-MM階層split進展：enh2 cuts CP-SAT長時間runが残り15中**新規6 subcases INFEASIBLE**（idx3 MM2,16／idx15 MM3,5,11,15）→Round46分と合計**14/23 INFEASIBLE・9/23 UNKNOWN**、FEASIBLE target modelなし。Idx3残UNKNOWN MM[4,6,8,10,12,14]、idx15 MM[7,9,13]。New sound cuts：**E0A,E0B each even**、degree8 subset identities `2E0A+EoB+2zA=48+2k`等を全37,296 census masks zero failures検証（mmportfolio未使用）。K4外部DRAT attempts idx20,21,32,42cad300全timeoutでexternal84/104のまま。Idx16/18 Maple2320/2323秒timeout total未確定"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- round47 fixed MM 14 of23 infeasible remaining9 unknown
- E0A E0B even new parity cuts degree8 identities48+2k
- k4 proof idx20 21 32 timeout no new external certs
relations:
- type: extends
  target: K3608
  note: "Round46 fixed-MM23 cases8 INF15UNKNOWN. Round47 enh2-only long CP-SAT closes6 more(idx3 MM2,16;idx15 MM3,5,11,15)→14 INF,9 UNKNOWN. External DRAT stays84/104 weight3302 all k>=5; k4 attempts no new. CP-SAT-reported102/104 idx3/15 globally unresolved"
- type: related
  target: K3606
  note: "Idx57 whole-formula DRAT cert exact8 separate major Round47 result. Fixed-MM target idx3/15 no feasible target model; K3606 only count rigor"
- type: related
  target: K3608
  note: "E0=12 identity used in enh2 model; Round47 mm-theory extends with E0A,E0B even and degree8 subset identities validated census. Parity inherited from F2 rowspace not independently recertified in mm lane; CP-SAT INF status not DRAT proof"
- type: related
  target: K3624
  note: "Round48 r47new integrated into enh2 actual CP-SAT valid9 runs allUNKNOWN900s no new closure; r48deep6 stricter component identities validated but not integrated; direct CDCL timeouts, idx16/18 no result; external/fixedMM totals unchanged, AI zero"
- type: related
  target: K3625
  note: "Round49 extends fixed-MM with integrated enh2+r47new+r48deep6 actual CP-SAT:new INF idx3MM4,idx15MM9,idx15MM13→17/23 INF6UNKNOWN. Remaining idx3MM6,8,10,12,14 and idx15MM7 only. New36 linecuts validated but not integrated. Direct CDCL and noblock no new cert. See K3625"
artifacts:
- path: research/experiments/w37-mm-cases-round47-20261227/REPORT.md
  role: source
  note: "Final report:new6 INF,remaining9UNKNOWN,alternate retriesUNKNOWN,exact Round46 fingerprint controls,verify.out PASS,caveats cuts not DRAT proof/global unresolved"
- path: research/experiments/w37-mm-cases-round47-20261227/summary.json
  role: certificate
  note: "All21 runs outcomes/times/branches/conflicts;14/23 cumulative INF,9UNKNOWN"
- path: research/experiments/w37-mm-cases-round47-20261227/model.py
  role: verifier
  note: "Reconstructed enh2 formula from tracked Round44 cuts/Round45 E0/Round46 owner-target balances; exact branch/conflict fingerprints matched Round46"
- path: research/experiments/w37-mm-cases-round47-20261227/verify.out
  role: certificate
  note: "All37296 known census masks pass every enh2 identity/cut zero failures; five known fixed models OPTIMAL; known-infeasible k5 control INFEASIBLE0.20s"
- path: research/experiments/w37-mm-theory-round47-20261227/REPORT.md
  role: source
  note: "New parity audit and degree8 subset identities,validation zero failures,r47new cuts not used by mm portfolio; own short tests UNKNOWN only"
- path: research/experiments/w37-mm-theory-round47-20261227/newcuts_validation.json
  role: certificate
  note: "New valid identities 2E0A+EoB+2zA=48+2k and block-B twin; E0A,E0B even; exact Z_SA lines/incidence weights"
- path: research/experiments/w37-mm-theory-round47-20261227/validate_newcuts.out
  role: certificate
  note: "All37296 census masks zero failures for new cuts"
- path: research/experiments/w37-k4-proof-round47-20261227/REPORT.md
  role: source
  note: "K4 idx20,21,32 cadical195 and idx42cadical300 proof=True tlim2280 all timeout at~2282s; no proof/result; fresh checker sanity pass; external unchanged84/104"
- path: research/experiments/w37-k4-proof-round47-20261227/summary.json
  role: log
  note: "solver_runs_with_result0 verified0; four TIMEOUT_SOLVE; no errors/SAT"
scope: "CP-SAT-reported fixed-MM conditional closure on reconstructed enhanced-cut exact integer model;9 cases UNKNOWN bounded only, no FEASIBLE target. New identities checked on known census only but are sound consequences of exact point incidence (weights asserted). r47new cuts not used in reported mm-cases47 runs. No global idx3/idx15 closure, no outside witness. External DRAT84/104 unchanged; idx57 exact8 machine-certified separately K3606."
evidence: |
  **(1) Enh2-only long fixed-MM CP-SAT：new6 closures→14/23 INF**
  Worker mm-cases47。Tracked Round44 cuts_cpsat.py＋Round45 E0/balances＋Round46
  owner-target aggregatesからenh2 model rebuild。Round46 fingerprint exact一致：
  idx3 MM0 5419branches/131conflicts、idx15 MM1 7525/182、idx3 MM18 13342/709、
  k5 control P01234 INFEASIBLE588branches/0conflicts。verify.out全37,296census
  masks zero cut failures、5known fixed model OPTIMAL0.01–0.05秒。
  Singleworker seed1 tlim1150秒、new INF：
  ```
    idx  MM  time_s  branches conflicts   (Round46 was UNKNOWN@120s)
    3     2  109.47    70,344   5,266
    3    16  449.51   332,171  19,591
    15    3  143.77    79,764   6,924
    15    5  948.77   612,425  39,771
    15   11  223.27    92,802  10,723
    15   15  213.54   147,172  9,785
  ```
  New closedは idx3 MM2,MM16、idx15 MM3,MM5,MM11,MM15の6。Round46 closed8
  （idx3 MM0,18,20,22／idx15 MM1,17,19,21）と合わせ **14/23 INF、9/23 UNKNOWN**。
  残UNKNOWN：
  **idx3 MM[4,6,8,10,12,14]**、**idx15 MM[7,9,13]**。
  Baseline seed1 tlim1150 UNKNOWN branches/conflicts：idx3 MM4 880636/48005、
  MM6 511001/47023、MM8 643858/45422、MM10 429354/49017、MM12 459533/50116、
  MM14 596210/47646；idx15 MM7 665053/47927、MM9 552680/50367、MM13 910003/50366。
  Alternate retries all UNKNOWN @~900s：idx3 MM4 s3 625409/37803、MM14 s2
  481125/38923、MM6 s4 446151/39102、MM12 s3 488048/37579；idx15 MM13 s3
  632327/38781、MM7 s2 @~596s 283961/27512。21runs total、FEASIBLE target model0。
  mm-theory47のr47new cutsは本portfolio未使用（enh2 only）。CP-SAT INFはsolver-
  reported conditional on reconstructed sound formula：whole target UNSAT proofでない。
  
  **(2) New sound cuts：E0A/E0B even・degree8 subset identities**
  Worker mm-theory47。F2 rowspace rank221再現。Forced parity0 aggregates：
  E0A,E0B,EA,EB,Eo,S_A,S_B,S_XA,S_XB,S_YA,S_YB,S_tot,Z。**Genuinely new
  E0A,E0B each even**（Round46 E0A+E0B=12だけでは強制せず）。Census values
  E0A/E0B∈{2,4,6,8,10}。
  Degree8 subset identity：O6A={(0,1),(2,5),(3,4)}、
  EoB_pairs={(6,7),(6,8),(6,10),(7,11),(8,9),(9,11)}等、SA8=unique O6 neutral∈O6A
  なるoff-pair degree8 D2点72、Z_SA=SA8中4点をcoverするzero-meet neutrals36本。
  zA=Σ_{j∈Z_SA}x_jとして：
  **2E0A+EoB+2zA=48+2k**、block-B twin **2E0B+EoA+2zB=48+2k**、zB=Z−zA。
  付随E0A,E0B,EoA,EoB even。Weight assertions incidence上 O6A neutral4/O6B0/
  EoA0/EoB2/singletons2/MM0/Z36×4,36×0。全37,296census masks zero failures。
  r47new cuts own short tests idx3 MM4 seed7 170s UNKNOWN91722branches/7247conflicts、
  idx15 MM7 seed8 170s UNKNOWN64924/7470（bounded only）。r47new cutsはmm-cases47
  のどのreported runにも未使用、closure寄与なし。
  
  **(3) K4 external DRAT attempts・other Round47 bounded**
  Worker k4-proof47：untried k4 idx20,21,32 cadical195 proof=True、4th idx42
  cadical300 retry、tlim2280秒・wallmax2595。All4 TIMEOUT_SOLVE wall2282.05/
  2282.09/2282.14/2282.18秒、result/proofなしい。No SAT/proof_too_large/errors。
  Fresh drat-trim sanity tracked idx110 VERIFIED exit0＋tiny cadical195/300 proof
  controls pass。External DRAT coverage **84/104・weight3302/3948=83.637%**不変、
  k5 17/17＋k≥6全67。Unverified20 orbits weight646はk2–k4。
  Noblock MapleChrono idx16/18 high-priority pinnedもtimeout internal2320.028/
  2322.611秒・CPU2086.125/2246.062秒・conflicts5,873,586/6,366,824、resultなし。
  CaDiCaL300 idx57 proof worker forced stop13:38:01。Idx57 exact8はK3606で
  CaDiCaL195 whole proof DRAT VERIFIED独立達成。
  AI round47両model attempt1 HTTP429 free-limit reset~13:58–59、retryせずzero提案。
  
  **(4) 現状**
  CP-SAT-reported closed102/104 weight3864/3948=97.872%（未closed idx3/15のみ）。
  Fixed-MM split14/23 INF、9UNKNOWN、no global closure/no feasible/outside witness。
  External DRAT84/104。Idx57 fixed-P exact8 machine-certified K3606（one known
  orbit）。Other known counts・T=37296未確定、T≥37296のみ。
  Tracked `w37-mm-cases-round47`~55KB REPORT/summary/model/verify/results、
  `w37-mm-theory-round47`~50KB REPORT/validate outputs/scripts、
  `w37-k4-proof-round47`~15KB REPORT/summary/sanity/hashes、AI~?KB。
---

## 要約

Round47、fixed-MM階層splitはenh2 cuts single-worker長runで残り15中**6 subcases
新たにINFEASIBLE**：idx3 MM2・16、idx15 MM3・5・11・15。Round46の8件と合わせ
**14/23 INFEASIBLE、9/23 UNKNOWN**（idx3 MM[4,6,8,10,12,14]、idx15 MM[7,9,13]）。
Alternate seedsもUNKNOWN、FEASIBLE target modelなし。Cutsはsound controlled
だがCP-SAT-reportedでありtarget全体のUNSAT証明ではありません。新たに
**E0A,E0B each even**とdegree8 subset identitiesをsoundに導出・全37,296 census
zero failures検証しましたが、r47new cutsはreported runs未使用です。K4 external
DRATはidx20,21,32,42cad300全timeoutで新certなし、external84/104のまま。
Idx16/18 Mapleもtimeout。別途idx57 whole-formula exact8がK3606でmachine-certified
されたのがRound47最大の rigor成果です。T≥37296、outside witnessなし。
