# log: Round46 **k5 17/17全件外部DRAT証明完了** — 新規idx25,46,47→external **84/104 excluded orbits・重み3302/3948=83.637%**。CP-SAT-reportedは102/104のまま、Final2追加16 runs全UNKNOWN、fixed-MM split8/23 INFEASIBLE。idx57 whole proof retry timeout・条件付きexact8維持。AI失敗 — 2026-12-28 round46

開始時HEAD455890318e（origin同一）。Round45 external81、残りk5[25,46,47]未挑戦。
Round46はこの3件へCaDiCaL proof=True長時間、最終2idx3/15へCP-SAT新seed・variant、
E0=12 enhanced cutsでfixed-MM階層split、idx57 whole proof再挑戦を並行。
新規 **K3600**、既存 **K3594,K3591** relation更新。主成果：**k5全17/17 excluded
orbitsが外部machine-checked DRAT UNSAT完了**、累計**84/104・重み3302/3948=
83.637%**、残る外部未証明はk≤4の20orbits・重み646。CP-SAT closed102/104不変。
Fixed-MM 23 subcases中8 INFEASIBLE/15UNKNOWN。T≥37296、outside witnessなし。

## 1. K3600(1): 残りk5 idx25,46,47全件外部DRAT証明→k5 complete・external84

Worker k5-proof46（task-220）。PySAT CaDiCaL195 proof=True、tracked residual CNF＋
pair rep12 unit clauses、wave1 tlim1800秒。Full raw DRAT with deletions→fresh
tracked-source drat-trim exit0 `s VERIFIED`のみ。
```
 idx k5 pairs       size solve_s  conflicts raw bytes    xz bytes   drat_s
 25    0,1,3,4,6      36    430.878  1,238,209  161,489,466  43,695,728  201.84
 46    0,2,3,6,8      36   1286.349  2,413,221  296,856,620  80,798,912  401.48
 47    1,2,3,6,8      36    843.185  1,833,809  217,742,200  59,415,944  255.20
 合計                108   2560.412  5,485,239  676,088,286 183,910,584  858.52
```
Raw proofs676,088,286B→xz183,910,584B tracked3件
`w37-k5-proof-round46/proofs/idxNNN_cad195_r46/proof.drat.xz`。
All3 exit0 s VERIFIED。reverify_hash_only all_ok xz/raw/cnf hashes match。
SHA256SUMS69files、fresh drat-trim sanity tracked idx110 VERIFIED。Stored xz SHA：
idx25 `38d22417…de3b`、idx46 `09eace53…05cd8`、idx47 `1f01812c…6c12c`。
Deviation：xz preset=1 instead of tracked preset3でcompression latency短縮、
solver/raw DRAT/fresh check不変。
Bounded negatives：k4 short probe20秒9件alltimeout。Wave1 k4 idx42,31,19,43,33
各~1802–1803秒TIMEOUT_SOLVE proofなし、replacement idx17 tlim1080が1082秒timeout。
No SAT/outside。Cumulative k5 **17/17 externally DRAT-verified weight792**。
```
 k external verified/total weight verified
 5 17/17                     612
 6 22/22                     924
 7 17/17                     792
 8 15/15                     495
 9 7/7                       220
 10 4/4                       66
 11 1/1                       12
 12 1/1                        1
 合計84/104                  3,302/3,948=83.637%
```
External未証明は**20 orbits・重み646/3948=16.363%**、全てk≤4：
k2 idx3、k3 idx5,6,8,14,15、k4 idx7,9,10,17,19,20,21,23,27,31,32,33,42,43。
Weights k2 12+k3 148+k4 486=646。No external proof for k≤4 yet。
Tracked `w37-k5-proof-round46-20261227`~184MB REPORT/summary/CSV/hashes/xz3/logs。

## 2. K3600(2): Final2 idx3/idx15 Round46追加16 runs全UNKNOWN

Worker final2-cpsat46（task-221）。Single-worker CP-SAT9.15.6755。
- Wave1 canonical `lin1=1,presolve1,sym2` seeds14–17各idx3/idx15、tlim2200秒→
  8/8 UNKNOWN。idx3 branches954,219–1,314,294/conflicts93,653–98,737。
  idx15 branches1,241,182–1,629,238/conflicts98,220–103,329。
- Wave2 variants seeds18–21 each idx、eff_tlim602.5秒→8/8 UNKNOWN。
  sym0 seed18、sym1 seed19、PSEUDO_COST_SEARCH seed20、PORTFOLIO_SEARCH seed21。
  idx3 branches230,904–445,410/conflicts29,140–34,468。idx15 branches278,686–
  630,179/conflicts30,170–35,678。
FEASIBLE0・INFEASIBLE0、real validationなし（synthetic Y0 validator loads2合格）。
RANDOMIZED_SEARCH/LP_SEARCH/lin2/presolve0 queued未到達。
累計seeds2–21両idx UNKNOWNのまま、CP-SAT-reported closed **102/104・重み3864/3948=
97.872%**不変。CP-SAT-only未監査は**18件**（k3 closed4 idx5,6,8,14＋k4 all14）。
残る未closed idx3(k2,size12)・idx15(k3,size72)の2 orbits・重み84のみ。
Tracked `w37-final2-round46-20261227` REPORT/summary/results16/monitor/scripts。

## 3. K3600(3): Fixed-MM階層splitで8/23 subcases INFEASIBLE・15 UNKNOWN

Worker agg-final46（task-223）。Sound balancesから fixed P k：
- idx3(k2)：EA=24−MM、EB=32−MM、Z=18+MM、Eo=44−2MM。
- idx15(k3)：EA=25−MM、EB=29−MM、Z=21+MM、Eo=42−2MM。
Eo≥0,MM≥0,MM≡k mod2からexhaustive：
**idx3 MM∈{0,2,…,22}（12 cases）**、**idx15 MM∈{1,3,…,21}（11 cases）**。
Enhanced cuts（E0=12、colour/parity balances等）＋exact point equations、MM固定、
1worker seed1 120秒/case：
```
 idx3 INFEASIBLE: MM0 8.26s, MM18 18.45s, MM20 1.05s, MM22 0.51s
      UNKNOWN@120s: MM2,4,6,8,10,12,14,16
 idx15 INFEASIBLE: MM1 7.10s, MM17 15.60s, MM19 0.71s, MM21 0.28s
      UNKNOWN@120s: MM3,5,7,9,11,13,15
```
**8/23 CP-SAT-reported INFEASIBLE**、15 UNKNOWN、FEASIBLE target modelなし。
Whole enhanced run idx3 seed21 900.16秒UNKNOWN334453branches/34224conflicts、
idx15 seed22 900.24秒UNKNOWN350673/36430。Enhanced model known census complete
assignments5件OPTIMAL、known-infeasible k5 control P01234 INFEASIBLE0.59秒。
Cutsはexact point equationsへ冗長sound consequences（E0=12 K3594、F2 parity
Round44 rowspace由来；本laneでF2 parity独立再certifyせず）。Modular linear
consistencyはfixed-P equation F_p p=2..97全solvable、rank233/372、mod-p障害なし。
Fixed-MM INFEASIBLEはCP-SAT-reported statusでtarget全体UNSAT proofでない。
No analytic theorem/closure。Tracked `w37-agg-final-round46-20261227`~25KB
REPORT/summary/results/scan/scripts。

## 4. Noblock Round46・AI

- Worker noblock46（task-222）：Round45 tracked artifactsからformula独立rebuild、
  hash Round45と一致（idx57 both20734SHA7d2554…等）。idx57 proof-capable
  CaDiCaL300/195/153 both/allvars/seed1＋idx16/18 MapleChrono/CaDiCaL300計10workers、
  12:22:57–23:00起動。12:39:16 deadline全worker still solvingのままPowerShell
  Stop-Process、wall~997秒（CPU~718–740秒/worker共有負荷）。**新UNSAT/SAT/DRAT/
  excessなし**、bounded EXTERNAL_TIMEOUT_AT_TIMEBOUNDのみ。Round45 MapleChrono
  idx57 solver-reported UNSAT912.581秒は変わらず、whole-formula DRAT未取得。
  idx16/18 totals未確定。Tracked `w37-noblock-round46-20261227`~?KB REPORT/
  summary/formula manifest/logs。
- AI round46両model失敗：attempt1 12:00:30 timeout180、DeepSeek ETIMEDOUT25.01秒・
  Muse EACCES31.44秒、retry12:10両方ETIMEDOUT~12秒。exit1・text0・answer0B、
  **提案0件**。Raw/meta/README/hash tracked `w37-ai-scouting-round46-20261227`~22KB。

## 5. 検証・容量・最終commit

- K3586/K3591/K3594/K3600 validation等最終確認。K3600 computation/computed。
  External DRAT84 weight3302/3948=83.637%、CP-SAT-reported102 weight3864/3948=
  97.872%、CP-SAT-only18、残る2 idx3/15 weight84、fixed-MM8/23 INF、T不明明記。
- **Round46主成果**：k5全17/17外部DRAT完了→累計external84/104・weight3302=83.637%、
  残るexternal未証明k≤4 20orbits weight646。Final2 16 runs全UNKNOWNでCP-SAT
  102不変。Fixed-MM exhaustive splitで8/23 INF・15UNKNOWN。No outside witness、
  T=37296未達。
- 全worker停止・scratch/cache削除後commit/push。

注：新規Round46項目は当初K3595と仮採番したがoriginに別レーンK3595–K3599が追加済みだったため、本lane項目を**K3600**へ再採番し自身のrelation/log参照を更新。既存main番号不変更。
Final commit/push下記。


注（Round47統合時）：本Round46のown新規項目K3600はorigin別レーンが`K3600-def2-d10-faroos.md`を追加しK番号重複したため、owner自身のRound46項目を**K3608**へ再採番。本logは当時の番号K3600を歴史記録として保持し、現行参照はK3608-round46...。
