---
id: K3638
title: "Round52 **full1140 integrated modelを完全検証**：enh2+r47new+r48deep6＋全1140 line-local identities（MM直結cuts36含む）で1,758 constraints/525 vars、全37,296 masks×1,140=**42,517,440評価zero failures**、5 known models OPTIMAL・control/prior closed INF。このモデルで残りidx3 fixed-MM 5 cases（MM6,8,10,12,14）へ**68 actual CP-SAT runs（seed1–11,20–26,30–36）全UNKNOWN**、0 INFEASIBLE・0 FEASIBLE。Idx3 direct **alternate SAT4solvers＋CaDiCaL195 proof seeds5,6,7全7workersがtlim3,100秒TIMEOUT_SOLVE**、no-proof/no-result。Round51はQUOTA中断（timeout不算入）、first18 status欠落はsolve_dt=tlim/modelなしよりUNKNOWN_INFERRED。**CP-SAT-reported103/104 weight3936/3948=99.696%、fixedMM18/23 INF残5全idx3、external84/104不変**。Idx57 exact8 K3606不変、T≥37296"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- round52 full1140 integrated model validated 42,517,440 zero failures
- 68 CP-SAT runs idx3 MM6 8 10 12 14 all UNKNOWN
- altSAT glucose42 maplecm maplesat mergesat3 cadical195 seeds5 6 7 timeout3100
relations:
- type: extends
  target: K3625
  note: "Round49 integrated linecuts36 closed fixedMM17/23. Round52 lineage: Round50 own K3629-round50 added linecuts36→idx15 all11 closed, overall CP-SAT-reported103/104; Round52 integrates all1140 line-local identities (incl36 MM-coupled) and validates them zero failures, then runs68 remaining idx3 fixed-MM CP-SAT runs allUNKNOWN, no new closure. Counts still103/104 and18/23"
- type: related
  target: K3606
  note: "Idx57 fixed-P exact8 whole DRAT machine certificate remains the only machine-verified total. Round52 adds no DRAT certificate; idx3 direct altSAT/CaDiCaL timeouts no proof. T≥37296 only"
artifacts:
- path: research/experiments/w37-mm-1140-round52-20261227/REPORT.md
  role: source
  note: "Round52 report: full1140 model/validation PASS, 68 CP-SAT runs all UNKNOWN with per-MM seeds/branches/conflicts, Round51 QUOTA interruption/status-field incident, exact totals unchanged"
- path: research/experiments/w37-mm-1140-round52-20261227/verify_full1140.json
  role: certificate
  note: "Validation PASS59.19s: census37296×1140=42,517,440 evals zero failures; independent point-load sums zero; proto 1758 constraints525vars 948/948 keys 36/36MMdirect;5known OPTIMAL;control+priorclosed INF"
- path: research/experiments/w37-mm-1140-round52-20261227/verify_full1140.out
  role: log
  note: "Full text validation log including all16 families, tracked linecuts36/MM36 direct eval zero failures, known/control/prior fixedMM outcomes"
- path: research/experiments/w37-mm-1140-round52-20261227/summary_normalized.json
  role: log
  note: "68 runs normalized outcomes:50 UNKNOWN recorded +18 UNKNOWN_INFERRED (status field missing in first18; solve_dt=tlim no model); per-MM seeds/ranges; totals branches29,352,133 conflicts2,564,514;0 INF/0 FEASIBLE"
- path: research/experiments/w37-mm-1140-round52-20261227/full1140_model.py
  role: verifier
  note: "Builds enh2+r47new+r48deep6+all1140 identities; re-derives every identity from geometry and matches snapshot SHA F93A10D5…; 618+1140=1758 constraints,525vars;36 MM_MMp_4"
- path: research/experiments/w37-mm-1140-round52-20261227/results/r52_idx3_MM6_s5_retry_t700.json
  role: data
  note: "Example status-recorded result:idx3 MM6 seed5 UNKNOWN dt700.0; all68 JSONs under results/ (some early lack status field, normalized in summary)"
- path: research/experiments/w37-mm-1140-round52-20261227/manager.log
  role: log
  note: "Root-direct Round52 manager:9 concurrent base tlim1050,45 retry tlim700; ended21:50:09 results54 closed=[]; no errors; notes Round51 interrupted log separately"
- path: research/experiments/w37-mm-1140-round52-20261227/round51_interrupted_manager.log
  role: log
  note: "Round51 attempt launched9 workers18:34:22 then QUOTA interrupted all before any result; excluded from timeout/UNKNOWN counts"
- path: research/experiments/w37-idx3-alt-cdcl-round52-20261227/REPORT.md
  role: source
  note: "Direct idx3 fixed CNF SHA2c7520de…;4 altSAT solvers+3 CaDiCaL195 proof seeds5,6,7 all TIMEOUT_SOLVE tlim3100 walls3102.05–3102.34s;no proof/result/SAT; exact fixed CNF hashes verified7/7"
- path: research/experiments/w37-idx3-alt-cdcl-round52-20261227/alt_sat/pool/summary_altauto.json
  role: log
  note: "Glucose42/MapleCM/MapleSAT/MergeSat3 four TIMEOUT_SOLVE tlim3100 wall3102.05–3102.07"
- path: research/experiments/w37-idx3-alt-cdcl-round52-20261227/cadical/proofs/summary_r52cad.json
  role: log
  note: "CaDiCaL195 proof=True seeds5,6,7 three TIMEOUT_SOLVE tlim3100 wall3102.08–3102.34; no solved.stage/result/proof"
- path: research/experiments/w37-idx3-deep-round51-20261227/README.md
  role: source
  note: "Partial Round51 structural exploration (MM footprints/grid; foot_class crashed; no contradiction/closure) preserved honestly, not used in proof"
- path: research/experiments/w37-ai-scouting-round51-20261227/README.md
  role: source
  note: "Round51 AI scout: both free models HTTP429 quota refusals18:31 no answers; quota failure data for the round"
scope: "Full1140 model validation is soundness of redundant linear consequences of exact residual point equations on tracked known census and controls. 68 CP-SAT runs are bounded negative (tlim250/600/700/1050s) under contention; 0 INFEASIBLE/0 FEASIBLE; no global idx3 proof. Direct altSAT/CaDiCaL all wall-clock timeouts3100s no proof, not mathematical negatives. Round51 QUOTA-interrupted runs excluded. Round52 adds no new DRAT cert/exact count/model. CP-SAT-reported103/104, fixedMM18/23, externalDRAT84/104,idx57exact8 all unchanged; T>=37296, outside witness none."
evidence: |
  **(1) Full1140 integrated modelと検証PASS**
  Round51 scratchのfull1140_model.pyをRound52で完全検証。Tracked Round50
  `w37-mm-linecuts-round50` model（enh2+r47new+r48deep6+linecuts36）に、新規
  `w37-idx15-mm7-math-round50` の1140 line-local identities（16families、
  MM_MMp_4 36本 `4x[MM_j]+Σ8Eo+8S+8Z=8`、Eo_MMp_4 72本、S/Z/PAIR/E0系を含む）。
  Each identityはexact residual point equationsのsumとしてgeometryから再deriveし
  snapshot `line_local_identities.json` SHA256 F93A10D5…4C60Bとfield-by-field一致。
  新変数なし、**1,758 constraints / 525 vars**（base618+1140、各remaining target）。
  `verify_full1140.py` **OVERALL=PASS elapsed59.19s**：
  - 全37,296 census masks:96 selected、full400 loads==2、exact residual point eqs。
    **37,296×1,140=42,517,440 evaluations zero failures**、独立pointload sum
    42,517,440 zero failures。tracked linecuts36 1,342,656/0、MM_MMp_4 1,342,656/0。
  - Proto audit: 948/948 distinct keys、36/36 MM-direct、36/36 tracked linecuts、
    missing0、xonly eqs1549、1,758 constraints/525vars every target。
  - 5 known fixed full models（no fixMM）OPTIMAL0.022–0.037秒0branches/conflicts。
  - control P01234 INFEASIBLE0.470秒588branches。
  - prior closed fixedMM under all1140: idx3MM0 INF3.29秒/(5472/119)、idx15MM1
    INF5.63秒/(8515/203)、idx3MM18 INF15.06秒/(16359/753)。
  - 16 families内訳：E0_D6p_2 36,E0_OTp_4 36,E0_pair_2 36,Eo_MMp_4 72,
    Eo_OTp_2 72,Eo_pair_2 72,MM_MMp_4 36,MM_pair_4 36,PAIR_D1_2 12,
    PAIR_pair_6 12,S_D1_1 144,S_MMp_2 144,S_OTp_4 144,S_pair_1 144,Z_MMp_4 72,
    Z_OTp_4 72（計1140）。
  - Validation harness修正：fixMMなしbase制約617（fixed時618）へのassert修正、
    `solver.deterministic_time`がOR-Tools9.15.6755でfloat propertyであること対応。
  
  **(2) 68 actual CP-SAT runs—全UNKNOWN・新closureなし**
  Round51 attemptは18:34:22に9workers起動したがsubagent4件がQUOTA失敗しchild消滅、
  resultなし（**timeout/UNKNOWNに不算入**、round51_interrupted_manager.logにのみ記録）。
  Round52 20:33:38 root-direct再開：
  - manager 54runs：base9runs tlim1050（seed1全5case＋seed2 on MM6/8/10/12）、
    retries45runs tlim700。21:50:09 MANAGER DONE results54 closed=[]。
  - root direct extras14runs：r52x seeds20–26 tlim600（MM6s20,MM8s21/25,
    MM10s22/26,MM12s23,MM14s24）、r52y seeds30–36 tlim250（同様）。
  - **合計68runs：UNKNOWN68、INFEASIBLE0、FEASIBLE/OPTIMAL0、model file0**。
    Branch total29,352,133、conflict total2,564,514。
  ```
   MM  runs  seeds                     branches min–max   conflicts min–max
   6    13   1–11,20,30                143,715–726,461     15,843–55,172
   8    15   1–11,21,25,31,35          141,049–644,014     14,645–54,220
   10   15   1–11,22,26,32,36          131,119–691,490     14,777–55,283
   12   12   1–10,23,33                138,236–772,617     14,265–56,094
   14   13   1–11,24,34                142,843–710,684     15,092–52,691
  ```
  tlim内訳1050×9、700×45、600×7、250×7。No crash/ERROR/excluded actual run。
  **Incident**：first18 manager resultsはrun_case_full.pyがstatus fieldを書く前の
  codeで生成、statusなし。全件solve_dt==tlimかつFEASIBLE_OR_OPTIMAL fileなしのため
  UNKNOWN_INFERRED（summary_normalized.jsonに明記）。Patch後50runsはstatus=UNKNOWN
  記録。Raw manager_summaryはclosed=[]。
  
  **(3) Direct alternate SAT & CaDiCaL—7workers全timeout3100秒**
  Only remaining idx3(k2,mask5,pairs0,2) fixed CNF：tracked residual+12pair units、
  361,266B20724clauses SHA256 `2c7520de…d699f`、7 fixed copies all hash一致。
  Root-detached pool 20:39:21 start：
  - altSAT proof=False tlim3100：glucose42 wall3102.05秒、maplecm3102.07秒、
    maplesat3102.07秒、mergesat3 3102.07秒、allTIMEOUT_SOLVE。
  - CaDiCaL195 proof=True tlim3100：seed5 wall3102.08秒、seed6 3102.22秒、
    seed7 3102.34秒、allTIMEOUT_SOLVE、no proof/result/SAT。
  No result.json/solved.stage/model/proof、get_proof未到達。Wall-clock timeouts
  under contention（同時刻CP-SAT9workers）、数学negativeでない。Round51 altSAT/cdcl
  の未起動scriptはtimeout不算入。External DRAT84/104不変。
  
  **(4) Round51 partial exploration（honest preserved）**
  `w37-idx3-deep-round51`：MMp144点、全36 MM identitiesがEo8+S8+Z8 weight1、
  MM rows/cols6×6、footprint/row-column equation histogramsを列挙。foot_class.pyは
  unpack ValueErrorで未完。構造的矛盾/UNSAT proof/新closureなし。timebox途中で
  QUOTA中断のため未完成としてのみ保持。
  AI Round51は18:31両modelHTTP429 quota refusal（Muse reset19:42、DeepSeek19:32）、
  answer0B・提案0件。Artifact tracked。
  
  **(5) 最新到達点**
  - CP-SAT-reported excluded **103/104・weight3936/3948=99.696%**：唯一未closed
    **idx3(k2,size12,weight12)**のみ。Round52は該当fixedMM5caseへ68runs追加したが
    全UNKNOWN、closure進展なし。
  - Fixed-MM **18/23 INF・5UNKNOWN（idx3 MM6,8,10,12,14）**、FEASIBLE0。
  - External DRAT **84/104・weight3302/3948=83.637%**不変。Idx57 exact8 K3606
    whole DRAT machine certificate不変。
  - Round52 full1140 modelは再現可能なtracked artifact（scripts/snapshot/results）
    として保存。新identitiesはsoundに検証されたがidx3閉鎖には不十分という
    bounded negative。Global exact T/outside非存在未達、T≥37296、outside witnessなし。
---

## 要約

Round52、Round51で検証済みだった全**1,140 line-local identities**（MM直結cuts36本
を含む）を統合したfull1140モデルを完全検証しました。**37,296 masks×1,140＝
42,517,440評価zero failures**、proto audit（1,758 constraints/525 vars、948/948
distinct keys、36/36 MM-direct）、5 known models OPTIMAL、control・prior closed
fixedMM INFを確認し`OVERALL=PASS`（59.19秒）。このモデルで残りidx3 fixed-MM 5 cases
（MM6,8,10,12,14）へmanager54runs＋root extra14runs＝**68 actual CP-SAT runs**を
実行しましたが、**68/68 UNKNOWN、0 INFEASIBLE、0 FEASIBLE**（branches29.35M、
conflicts2.56M）。Idx3 direct CNFへGlucose42・MapleCM・MapleSAT・MergeSat3と
CaDiCaL195 proof seeds5,6,7、計7workersをtlim3,100秒で投入しましたが**全件
TIMEOUT_SOLVE**（wall3102.05–3102.34秒）、proof/resultなし。Round51 attemptは
platform QUOTAで中断しresultなし（timeout不算入）、first18 resultsのstatus欠落は
solve_dt==tlim・modelなしからUNKNOWN推論と明記。**CP-SAT-reported103/104・
weight3936/3948、fixedMM18/23 INF残5全idx3、external84/104は不変**、idx57 exact8
K3606不変、T≥37296、outside witnessなしです。
