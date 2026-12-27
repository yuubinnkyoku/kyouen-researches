---
id: K3534
title: "Restricted S0-contained a35不存在（corrected computational）: a35全66 histograms（k4 mixed(2,1,1,1)60 + k5 all1 six）をdirect 0-1 multiset modelでOR-Tools CP-SAT・HiGHS MILP両engine 66/66 INFEASIBLE（各class sum=7m_s,total35）。Independent auditor別F49 modelでk1..5全252 histogramsも両integer engine INFEASIBLE 252/252。途中factor-7 bug（class sum=m_s→total5 vs y35のvacuous INF）をauditorが検出・両者修正済み。K3527 7|a・K3530 a≤28排除と合わせrestricted nonempty S0-contained tradeはa≥42 conditional computational（round31 K3541がsolver非依存analytic family c=0,2,5×3 distinct A sides・common.verify validのexplicit a42 tradeを発見、bound sharp・restricted exact minimum42 attained。No-smaller exclusionはconditional computational、DRAT/Farkas/Lean proofなし）（round32 K3553: spread-exchange完全分類によりnonempty restricted tradeはexact a42/a49のみと構造的に判明→a35以下不存在はsolver statusesに依らず従う。a42・a49とも実在）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- restricted a35 S0-contained trade impossible corrected
- first possible restricted trade size at least42 computational
- a35 all66 histograms CP-SAT HiGHS INFEASIBLE corrected class sums7m
relations:
- type: depends_on
  target: K3530
  note: "K3527 7|aとK3530 a7/14/21/28不存在により最初の可能サイズa35。本項がa35全66 histogramsをcorrected exact integer solver statusesで排除→a≥42 conditional computational"
- type: depends_on
  target: K3527
  note: "S0-contained equal-incidence trade、n_s=7m_s,Σm_s=a/7,F49 multiset (R)を継承。Analytic Fourier rank補助は使うがunproved B_forced主張は撤回"
- type: related
  target: K3531
  note: "Round30並行成果: DRAT a20完遂でpartial a20–a23全67,228 tuples machine verified。Restricted a35 computational exclusionとは独立"
- type: related
  target: K3541
  note: "Round31 explicit analytic a42 witnesses c=0,2,5 attain a≥42 bound; exact restricted minimum volume42 achieved."

- type: related
  target: K3553
  note: "Round32 structural classification supersedes the computational lower exclusion: restricted nonempty trades exactly a42 or49, both explicitly existing"
artifacts:
- path: research/experiments/w37-a35-impossibility-round30-20261227/README.md
  role: source
  note: "Root-curated corrected final evidence: corrected class sums7m_s,totalx35,y35;66/66 CP-SAT+HiGHS INF;factor-7 bug voided earlier run and fixed;analytic exploratory only;limits"
- path: research/experiments/w37-a35-impossibility-round30-20261227/REPORT.md
  role: source
  note: "Worker corrected REPORT: §4 analytic B_forced claim withdrawn/conditional with B={1,2,3,5} nonvanishing counterexample; elimination rests solely corrected exact integer solvers"
- path: research/experiments/w37-a35-impossibility-round30-20261227/certificate.py
  role: verifier
  note: "Corrected final: CP-SAT class rows sum==7*m[s], sum(y)==35; 66 cases k4 60+k5 six; integer CP-SAT+HiGHS statuses。LP statements are not evidence"
- path: research/experiments/w37-a35-impossibility-round30-20261227/certificate.json
  role: certificate
  note: "Final corrected rerun19:30: CP-SAT INFEASIBLE66/66,HiGHS MILP infeasible66/66。k4 branches3264..3330/conflicts3..12;k5 branches4116..4151/conflicts6..23と両者genuine integer search;analytic_k4_reduction conditional/withdrawn"
- path: research/experiments/w37-a35-impossibility-round30-20261227/certificate.out
  role: log
  note: "Final corrected stdout: tested66 k5six k4mixed60;CP-SAT INFEASIBLE66/66;HiGHS MILP infeasible66/66;total wall19.11秒;VERDICT restricted a35 nonexistent→a≥42"
- path: research/experiments/w37-a35-impossibility-round30-20261227/a35_ilp.py
  role: solver
  note: "Corrected direct CP-SAT script class sum==7*m[s], totalx=y=35; k5 six supports,k4 combinations4×big4=60"
- path: research/experiments/w37-audit-a35-round30-20261227/REPORT.md
  role: verifier
  note: "独立adversarial audit final corrected: own θ=5 model/counts252/252 both integer engines INF, positive controls, factor7 bug disclosure/worker fix/self-retraction, analytic B-forcing counterexample, proof status computational no DRAT/Farkas"
- path: research/experiments/w37-audit-a35-round30-20261227/results_summary.json
  role: certificate
  note: "Corrected own CP-SAT252/252 INF per-k, own HiGHS MILP252/252 status2, own LP246 INF+6 k5 feasible, positive controls, sha256"
- path: research/experiments/w37-audit-a35-round30-20261227/own_cpsat_results.json
  role: certificate
  note: "Director own corrected CP-SAT runs all252 histograms Σm5 with class sums7m_s, total35:252 INFEASIBLE"
- path: research/experiments/w37-audit-a35-round30-20261227/own_highs_results.json
  role: certificate
  note: "Director own HiGHS MILP corrected runs252 histograms:all status2 infeasible"
- path: research/experiments/w37-audit-a35-round30-20261227/counterexample_controls_results.json
  role: certificate
  note: "Analytic B-forcing counterexample B={1,2,3,5}, plus corrected-model positive controls dropping u directions feasible35 x validated"
scope: "Round28/29 restricted model: standard S0に片側Rを含むnonempty disjoint equal-incidence partial-spread tradeのみ。k≤3 analytic K3530、a35 k4/k5全66はcorrected direct0-1 integer CP-SAT/HiGHS exact INFEASIBLE statusesにconditional computational。途中vacuous bug runとanalytic B_forced overclaimは撤回済み。DRAT/LRAT/Farkas/Lean proofなし。K3527/K3530と合わせnonempty restricted tradeはa≥42 conditional computational（round31 K3541でa42 explicit analytic witness3件・restricted exact minimum42 achieved、bound sharp。他spread orbits・general/nonpartial trades・既知a24–28実例・新2cover/Y0非存在は範囲外）。"
evidence: |
  **(1) a35 histograms・修正済みmodel**
  K3527: n0=0,n_s=7m_s(s≠0),Σm_s=a/7。a35でΣm_s=5、B={s:m_s>0},
  k=|B|≤5、A_s={a_i:b_i=s},|A_s|=7m_s。
  - k≤3：K3530 analytic Fourier rank R1により各A_sがF49全49点上uniform
    ならmultiplicity m_s/7非整数で矛盾。よって全k≤3 hist不存在（analytic）。
  - k4 mixed (2,1,1,1)：support4 of6=15 ×doubled class4=**60 histograms**。
  - k5 all m_s=1：support5 of6=**6 histograms**。Total66。
  - Earlier exploratory k4 fileはsupport5＋big2でΣm=6=a42の誤labeled data。
    Rootが検出、workerがcorrected script/resultへ置換。旧物は tracked evidence
    から除外。
  - **Critical factor-7 bug**: intermediate `a35_ilp.py`/`certificate.py`が
    `Σ_a x[s,a]=m_s`（1 or2）としtotal x=5なのにΣy=35→vacuous INFEASIBLE。
    Independent auditorが同じbugを自初回runでも検出・自らvoid申告。
    Worker/auditor両者がclass sumを **7m_s**（7 or14）、total x=Σ|A_s|=35、
    Σy=|T|=35へ修正・全件再実行。Faulty初回INFEASIBLEは証拠から完全撤回。
  
  **(2) Corrected direct 0-1 multiset model**
  φ_{a,s}(x)=a x+s x^7 nonsingular cells a∈F49\sμ8（s∈B）。
  `x[s,a]∈{0,1}` for those cells、`y[t]∈{0,1}` t∈F49*。
  制約：
  - `Σ_a x[s,a]=7m_s`（各classサイズ）
  - `Σ_t y[t]=35`
  - 全t∈F49*,u∈μ8で `Σ_{s∈B} x[s,t−s u]=y[t]`。
  LHSはmultiset `{a+s u:a∈A_s,s∈B}`のt重複度。u非依存binary yに等しい
  ことがK3527 multiset (R)とexact同値。t=0はx[s,−su]=0（−μ8=μ8）で
  forbidden cellsと一致。逆に解あればA graphsがRとdisjoint equal-incidenceの
  restricted a35 trade。Symmetry breakingなし。
  
  **(3) Corrected exact integer solver results**
  - Worker final certificate rerun（19:30、total wall19.11秒）:
    **OR-Tools CP-SAT 9.15.6755: 66/66 INFEASIBLE**。
    Final corrected runはk4 mixed60もgenuine integer search
    branches3264..3330/conflicts3..12、k5 six branches4116..4151/
    conflicts6..23で全件INF。Timeout/UNKNOWN0。
    **SciPy1.18.0 embedded HiGHS MILP: 66/66 infeasible**。
  - Independent adversarial auditor audit-a35-30が**別F49表現 θ=5**（workerθ=3）
    とown enumerationでk1..5全252 histograms（k1:6,k2:60,k3:120,k4:60,k5:6、
    Σm=5）をown CP-SAT・own HiGHS MILPで再実行。Corrected class sums7m_s、
    total35：
    **own CP-SAT 252/252 INFEASIBLE**、**own HiGHS MILP 252/252 status2
    infeasible**。Worker 66/66を独立再現し、analytic k≤3境界もcomputationalに
    再確認。No discrepancy in corrected integer statuses。
    Positive controls on own corrected model：全8 u directionsを落として
    {1}または{1,−1}だけにするとk4・k5 profiles等でFEASIBLE status0、
    selected x35個がretained directions上validated。Full8-u modelが
    trivially contradictoryなencodingでないことを確認。
  - LP-relaxation side results are not used as theorem evidence。Corrected own LP
   は246 infeasible/6 feasible（k5 six）とworker final outputと整合するが、
   本項は **integer CP-SAT/HiGHS statusesのみ**に依拠。
  
  **(4) Retracted analytic overclaim**
  Earlier draft claimed direction-D size4 null relations force B={1,2,3,4} and
  eliminate classes s∈{5,6}. Auditor found counterexample: for B={1,2,3,5}、
  polynomial supported on {0,1,2,3,5} vanishing on Z_c is
  `P=a G_Z(X)(X−g1)` with X4 coefficient canceled and **X5 coefficient a≠0**。
  よってα_c^(5)は0強制されず、B_forced/m_forcedはunproved。Worker
  REPORT §4 corrected/downgraded to conditional exploratory only、certificate.json
  もconditional/withdrawn明記、root tracked README修正。Analytic部分は
  histogram削除に不使用。K3530 k≤3のみvalid analytic。
  
  **(5) 帰結・scope**
  K3527 `7|a`、K3530 a7/14/21/28不存在、本項corrected computational a35不存在
  ⇒ restricted S0-contained nonempty tradeは **a≥42 conditional computational**。
  Round31 K3541がsolver非依存analytic family c=0,2,5でa42 trade3件を明示し
  boundはsharp・restricted exact minimum42 attained。No-smaller exclusionは
  exact integer solver statuses二engine＋independent own-model全252再現だが、
  DRAT/LRAT・rational Farkas・Lean proofなし。
  他spread orbits・非Desarguesian・general/nonpartial trades・既知a24–28実例・
  新2cover/Y0非存在は対象外。K3534はkind computation/status computed
  （K3530 analytic propositionとはtrust baseを区別）。
  Tracked `w37-a35-impossibility-round30-20261227` root-curated corrected
  README/REPORT/certificate/scripts、independent audit tracked別dir。
---

## 要約

Restricted S0-contained tradeのa35をcorrected exact integer solver statusesで
computationalに排除しました。a35 histogramsは全66（k≤3はK3530 analytic排除、
k4 mixed profile(2,1,1,1)60、k5 all-one six）。Direct 0-1 multiset model
`Σ_a x[s,a]=7m_s`、`Σy=35`、`Σ_s x[s,t−su]=y[t]`をOR-Tools CP-SATとHiGHS
MILPが**66/66 INFEASIBLE**。独立auditorが別F49 model・own enumerationで
k1..5全252 histogramsもown CP-SAT252/252・own HiGHS252/252 INFEASIBLEを再現。
途中class sum=m_sとするfactor-7 bugのvacuous初回runと、B_forced analytic
overclaim（B={1,2,3,5}反例）は検出後撤回し、最終証拠は修正版integer statuses
のみ。K3527・K3530と合わせ **restricted nonempty S0-contained tradeは
a≥42 conditional computational**（round31 K3541でa42 explicit analytic存在・bound sharp／exact minimum42 attained、no-smaller exclusionはDRAT/Farkas/Leanなし）。
一般trade・既知a24–28実例・新2cover/Y0非存在とは別です。
