---
id: K3608
title: "Round46 **k5全17/17 excluded orbitsを外部DRAT証明完了**：新規idx25・46・47（各size36,重み108）をCaDiCaL195→full raw DRAT→fresh drat-trim `s VERIFIED` exit0。累計外部machine-checked **84/104 excluded orbits・重み3,302/3,948=83.637%**、残る外部未証明はk≤4の20 orbits・重み646のみ。CP-SAT-reported closedは102/104・重み3,864/3,948=97.872%のまま（external外の未監査18件＝k3 closed4＋k4全14）。Final2 idx3/15へRound46 16 runs（canonical seeds14-17 2200秒＋sym/search variants18-21 ~603秒）全UNKNOWN。Fixed-MM階層splitで**idx3/idx15計23 subcases中8件INFEASIBLE**（idx3 MM0,18,20,22／idx15 MM1,17,19,21）、残り15 UNKNOWN。idx57 whole-proof再試行は全timeoutでMapleChrono条件付きexact8のまま。T≥37296"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- round46 external DRAT84 orbits weight3302 all k5 17 certified
- idx25 idx46 idx47 long CaDiCaL DRAT verified
- final2 Round46 16 runs all unknown
- fixed MM split 8 of23 infeasible enhanced cuts
relations:
- type: extends
  target: K3591
  note: "Round45 external81/104 weight3194 remaining k5[25,46,47]. Round46 certifies all3→external84/104 weight3302/3948=83.637%, k5 17/17 complete. CP-SAT reported stays102/104 weight3864; CP-SAT-only unverified21→18(k3 closed4+k4 all14). Final2 more runs unknown; fixed-MM 8/23 subcases INF under enhanced cuts"
- type: related
  target: K3586
  note: "T unknown; T>=37296 only. External DRAT excludes84 orbits, remaining20 k<=4 unproved, known8 totals only idx57 conditional exact8. No global exact count."
- type: related
  target: K3585
  note: "Pair subset orbit structure/counts; all excluded k>=5 now externally DRAT-certified. Remaining unverified orbits all k<=4 weight646. Fixed-MM balance split derived from K3594 E0 identities."
- type: related
  target: K3606
  note: "Round47 idx57 fixed-P total exact8 completely machine-certified via whole no-new-block DRAT VERIFIED; Maple conditional evidence superseded by proof"
- type: related
  target: K3607
  note: "Round47 enh2 fixed-MM long runs close6 more→14/23 INF,9UNKNOWN; new E0A/E0B even identities validated; k4 DRAT attempts all timeout external unchanged84/104"
artifacts:
- path: research/experiments/w37-k5-proof-round46-20261227/REPORT.md
  role: source
  note: "Final report:3 new external DRAT verified idx25,46,47, full raw proofs with deletions→fresh drat-trim s VERIFIED, per-idx timings/raw/xz, all k5 complete17/17,timedout k4 attempts, reverify hashes"
- path: research/experiments/w37-k5-proof-round46-20261227/summary.json
  role: certificate
  note: "verified_runs3 verified_orbits[25,46,47] weight108; raw676088286B xz183910584B conflicts5485239 solve2560.411675s drat858.519814s; timeouts k4[42,31,19,43,33,17]"
- path: research/experiments/w37-k5-proof-round46-20261227/verified_orbits.csv
  role: data
  note: "Per idx k5 proof hashes raw/xz sizes times conflicts"
- path: research/experiments/w37-k5-proof-round46-20261227/proofs/idx025_cad195_r46/proof.drat.xz
  role: certificate
  note: "Example idx25 xz43,695,728B raw161,489,466B; idx46 xz80,798,912B raw296,856,620B; idx47 xz59,415,944B raw217,742,200B retained tracked. All3 fresh drat-trim VERIFIED exit0; reverify xz→raw hashes match"
- path: research/experiments/w37-final2-round46-20261227/summary.json
  role: log
  note: "Round46 16 runs: canonical seeds14-17 each idx3/idx15 2200s UNKNOWN (idx3 branches954,219-1,314,294 conflict~94-99k; idx15 1,241,182-1,629,238 conflict~98-103k); wave2 variants seeds18-21 (sym0/sym1/PSEUDO_COST/PORTFOLIO) ~602.6s allUNKNOWN. No FEASIBLE/INFEASIBLE"
- path: research/experiments/w37-final2-round46-20261227/REPORT.md
  role: source
  note: "Final Round46 CP-SAT report:16 jobs allUNKNOWN,wave1 canonical seeds14-17/wave2 variants,table branches/conflicts,no FEASIBLE/INFEASIBLE,queued configs not reached"
- path: research/experiments/w37-agg-final-round46-20261227/REPORT.md
  role: source
  note: "Exhaustive fixed-MM parity ranges and23 cases;8 INF under enhanced cuts,15UNKNOWN; enhanced whole seed runs900s unknown; soundness/cuts inherited caveats,target no closure"
- path: research/experiments/w37-agg-final-round46-20261227/summary.json
  role: certificate
  note: "Per-MM statuses/timers/ranges; modular no obstruction; control checks"
- path: research/experiments/w37-agg-final-round46-20261227/agg_scan_central.json
  role: data
  note: "Enhanced aggregate feasible MM ranges idx3 MM8/10,idx15 MM7/11 etc; constraints derived from sound balances"
- path: research/experiments/w37-noblock-round46-20261227/REPORT.md
  role: source
  note: "Round46 idx57 proof-capable retries and idx16/18 Maple longer: all10 workers externally stopped at12:39:16 around997s wall~718-740CPU still solving, no new UNSAT/SAT/proof/excess. Formulas rebuilt hashes match Round45. Bounded negative only; previous MapleChrono idx57 UNSAT conditional exact8 unchanged"
- path: research/experiments/w37-noblock-round46-20261227/summary.json
  role: log
  note: "Workers statuses EXTERNAL_TIMEOUT_AT_TIMEBOUND, any_drat_verified false, any_sat false, any new unsat none"
scope: "Bounded proof/count progress. New3 external full raw DRAT certificates conditional tracked CNF+pair units. External totals84/104 orbits weight3302/3948=83.637% computed tracked pairline weights; all17 excluded k5 + all k>=6 external; remaining20 external-unproved all k<=4 weight646. CP-SAT-reported102/104 weight3864 not all proof-audited; CP-SAT-only18=k3 closed4+k4 all14. Final2 extra16 runs allUNKNOWN bounded. Fixed-MM enhanced-cut INFEASIBLE8/23 is CP-SAT-reported under redundant E0/F2/colour cuts on exact point equations, not DRAT whole proof; remaining15UNKNOWN. idx57 MapleChrono result prior solver-reported no whole DRAT. No outside witness, T unknown."
evidence: |
  **(1) 残りk5 3 orbits全件外部DRAT証明→k5 17/17 complete**
  Worker k5-proof46：PySAT CaDiCaL195 proof=True、tracked residual CNF＋pair units12、
  tlim1800秒。Full raw DRAT with deletions→fresh tracked-source drat-trim
  exit0 `s VERIFIED`のみ。
  ```
    idx k5 pairs        orbit size solve_s  conflicts raw bytes    xz bytes   drat_s
    25    0,1,3,4,6         36    430.878  1,238,209  161,489,466  43,695,728  201.84
    46    0,2,3,6,8         36   1286.349  2,413,221  296,856,620  80,798,912  401.48
    47    1,2,3,6,8         36    843.185  1,833,809  217,742,200  59,415,944  255.20
    合計                    108   2560.412  5,485,239  676,088,286 183,910,584  858.52
  ```
  Raw→xz tracked proofs3件 `w37-k5-proof-round46/proofs/idxNNN_cad195_r46/
  proof.drat.xz`。All3 exit0 s VERIFIED。reverify_hash_only all_ok xz/raw/cnf
  hashes match、SHA256SUMS69files、sanity control tracked idx110 VERIFIED。
  idx46 pairs/canonical exact fields in verified_orbits.csv/REPORT。
  K4 w1 idx42,31,19,43,33各~1802秒timeout、replacement idx17 1082秒timeout、
  no proofs。9 untried k4 20秒no-proof probe全timeout（bounded）。
  
  **累計external coverage**：
  ```
    k external verified / total   weight verified
    5   17/17                       612  (Round45 14共504 +new3 108)
    6   22/22                       924
    7   17/17                       792
    8   15/15                       495
    9    7/7                        220
    10   4/4                         66
    11   1/1                         12
    12   1/1                          1
    合計84/104                     3,302 /3,948 excluded subsets =83.637%
  ```
  **全excluded k5 17/17 + k≥6全67が外部machine-checked DRAT UNSAT**。
  外部未証明は **20 orbits・重み646/3948=16.363%**、全てk≤4：
  k2 idx3、k3 idx5,6,8,14,15、k4 idx7,9,10,17,19,20,21,23,27,31,32,33,42,43。
  （weights合計 k2 12 +k3 148 +k4 486=646。）
  
  **(2) Final2 CP-SAT Round46：16 runs全UNKNOWN**
  Worker final2-cpsat46：single-worker CP-SAT9.15.6755,lin1=1,presolve1。
  - Wave1 canonical sym2 seeds14–17 each idx3/idx15、tlim2200秒→8/8 UNKNOWN。
    idx3 branches 954,219–1,314,294、conflicts93,653–98,737。
    idx15 branches1,241,182–1,629,238、conflicts98,220–103,329。
  - Wave2 variants seeds18–21 on both idx、eff_tlim602.5秒→8/8 UNKNOWN。
    含sym0/sym1/PSEUDO_COST_SEARCH/PORTFOLIO_SEARCH。idx3 branches230,904–
    445,410/conflicts29,140–34,468；idx15 branches278,686–630,179/conflicts
    30,170–35,678。
  FEASIBLE0・INFEASIBLE0。Validator synthetic Y0 loads{2:400}合格、real modelなし。
  累計seeds2–21を両idxでUNKNOWN、CP-SAT-reported closedは**102/104・重み3864/3948=
  97.872%**不変。CP-SAT-only未監査は**18件**（k3 closed4 idx5,6,8,14＋k4 all14）。
  未closedはidx3(k2,size12)・idx15(k3,size72)の2 orbits・重み84のみ。
  
  **(3) Fixed-MM階層split：23 subcases中8件INFEASIBLE・15UNKNOWN**
  Worker agg-final46。Sound balancesから fixed P k毎：
  idx3 k2：EA=24−MM、EB=32−MM、Z=18+MM、Eo=44−2MM。
  idx15 k3：EA=25−MM、EB=29−MM、Z=21+MM、Eo=42−2MM。
  Eo≥0,MM≥0,MM≡k mod2からexhaustive ranges：
  **idx3 MM∈{0,2,…,22}（12 cases）**、**idx15 MM∈{1,3,…,21}（11 cases）**。
  Enhanced cuts（E0=12、colour/parity balances等）＋exact point equationsで
  MM固定・1worker・seed1・120秒/case：
  ```
    target INFEASIBLE MM(秒)                         UNKNOWN@120秒
    idx3   MM0(8.26),18(18.45),20(1.05),22(0.51)      2,4,6,8,10,12,14,16
    idx15  MM1(7.10),17(15.60),19(0.71),21(0.28)      3,5,7,9,11,13,15
  ```
  **8/23 case CP-SAT-reported INFEASIBLE**、残り15 UNKNOWN、FEASIBLE target modelなし。
  これは両target全体のUNSAT証明でない。Enhanced whole run：idx3 seed21 900.16秒
  UNKNOWN334453branches/34224conflicts、idx15 seed22 900.24秒UNKNOWN350673/
  36430。Enhanced model known census complete assignments5件accepted、known-infeasible
  k5 control P(0,1,2,3,4) INFEASIBLE0.59秒。Cutsはexact point equationsへ冗長に
  追加されたsound consequences（E0=12はK3594、F2 parityはRound44 rowspace）、
  F2 parity liftsを本laneで独立再certifyせず、fixed-MM INFEASIBLEはCP-SAT-reported
  status。modular linear consistencyは固定P等式がF_p p=2..97でsolvable、rank233/372、
  no mod-p obstruction。No analytic theorem/closure。
  
  **(4) Noblock Round46・AI**
  Worker noblock46：Round45 tracked artifactsからformulaを独立rebuildしhash
  一致（idx57 both20734SHA7d2554…等）。idx57 proof-capable CaDiCaL300/195/153
  both/allvars/seed1＋idx16/18 MapleChrono/CaDiCaL300計10 workersを12:22:57–23:00
  起動。12:39:16 deadline全worker still solvingのままPowerShell stop、wall~997秒
  （共有CPU負荷でCPU~718–740秒/worker）。**新UNSAT/SAT/DRAT proof/excessなし**、
  bounded EXTERNAL_TIMEOUTのみ。前Round45 MapleChrono idx57 UNSAT912.581秒は
  solver-reportedのままで、whole-formula DRAT未取得。idx16/18 totals未確定。
  AI round46は両model attempt1 transport失敗（DeepSeek ETIMEDOUT25s、Muse EACCES31s）、
  retry12:10両方ETIMEDOUT、exit1 text0 answer0B、**提案0件**。raw/meta/README tracked。
  Tracked `w37-k5-proof-round46`~184MB REPORT/summary/CSV/hashes/xz3、
  `w37-final2-round46`~?KB summary+results16/monitor/scripts、
  `w37-agg-final-round46`~25KB REPORT/summary/results/scan、
  `w37-noblock-round46`~?KB REPORT/summary/formula manifest/logs、
  `w37-ai-scouting-round46`~22KB。
---

## 要約

Round46、**k5の残り3 excluded orbits idx25・46・47がすべて外部DRAT UNSAT証明済み**
となりました。Raw proofs676,088,286B→xz183,910,584B、fresh drat-trim全件exit0
`s VERIFIED`。これで**k5 17/17・k≥6全67が外部machine-checked**、累計
**84/104 excluded orbits・重み3,302/3,948=83.637%**。外部未証明はk≤4の20 orbits・
重み646のみです。CP-SAT-reported closedは**102/104・重み3,864/3,948=97.872%**の
まま（未closed idx3・idx15の2 orbitsのみ、CP-SAT-only未監査18件）。Round46の
Final2追加16 runsも全UNKNOWN。Idx3/idx15のfixed-MM階層splitでは**23 subcases中
8件をCP-SATがINFEASIBLE**とし、残り15 UNKNOWNまで細分化しました。Idx57 whole-formula
DRAT再試行はtimeoutで、MapleChrono条件付きexact8のまま。T≥37296、outside witnessなし。
