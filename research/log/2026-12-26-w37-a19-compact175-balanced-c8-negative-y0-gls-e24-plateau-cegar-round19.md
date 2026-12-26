# log: a19 compact175/175 INFEASIBLE→conditionala≥20、balanced C8 140/140負・既知10080 balanced0、固定Y0 GLSが新E24 plateau、CEGAR/XORも既知orbit — 2026-12-26 round19（環境gap後2026-12-27回復・統合）

開始時 main d81dbf55f5。round19実行中に環境gap（約4時間）がありworkerは中断。
scratch成果物は永続していたためrootが回収・検証し、a19/balanced/cegar/y0の
一部を再開して完了・報告取得。round19-20新規 **K3473**（a19 compact pattern
175/175 INFEASIBLE→a19不存在conditional computational・一般下界a≥20
conditional）、**K3474**（semiregular-balanced C8 slice 140/140 CP-SAT負・
HiGHS28/28負・既知10080 balanced0）、**K3475**（固定Y0 GLSが新E24 plateau
2937 masksへ脱出、E16不変・E<16/E0観測0）。既存 **K3458**へCEGAR/XOR round19、
**K3457/K3390**へconditional a≥20追記。teammate/AIはcommitせずrootが検証・curate。

## 1. K3473: a19 trade compact pattern全175負→一般下界a≥20 conditional

- 環境gap時点でworker a19-tradeはcompact16 patterns×5=80/80 INFEASIBLE、
  残り19 patterns未実行、direct quick45_w1は45/55 JSON persisted
  (n1r27 INF1、44 UNKNOWN、10 EXTERNAL_TIMEOUT)。scratch永続を確認。
- worker再開: audit assertion bug（S=7でclass none count0を許容せずfail）を修正・
  audit再実行pass（35 brute degree tuples=derived、class counts/capacities/
  universes全合格、wall1.54秒）。残り95 casesを同tag c120_w1_p8で実行。
  第一attempt80結果はreuse、resumed driver wall117.95秒。
- **compact CP-SAT 175/175 INFEASIBLE、FOUND0、timeout0**。
  solve_s min0.165/max12.381/median0.579/sum355.86秒、
  wall sum541.32秒。35 patterns D1111..D3211等全covered。
- 還元: H8 normalization p0=0,A={line0,line1},Rpair reps{23,24,26,27,46}。
  a19 k≤2,n2≤11。4固定直線のGamma次数(r0,r1d,s1,s2)∈{1..4}⁴、
  r0+r1d≤5,s1+s2≤5,4≤S≤7→35 patterns。Class counts
  P a0=r0−1,a1=r1d−1,r1=6+s1,r2=6+s2,none=7−S;
  N a0=6+r0,a1=6+r1d,r1=s1−1,r2=s2−1,none=7−S。
  Root独立に導出式・class capacityを確認。compact modelはequal incidence/k≤2、
  x↔k2、class counts、Gamma degree exact/bounds、adjacent edge sum≤5等の
  必要条件をencode。直接full400独立モデルではない。
- direct full400 CP-SATはworker再開でrep180_w8 p1 n1全5 reps INFEASIBLE
  (r23 36.67,r24 4.08,r26 2.18,r27 17.89,r46 32.41秒)等追加、
  最終 **8/55 INFEASIBLE、47 UNKNOWN（10 external timeout含む）、FOUND0**。
  Direct全数確認は未完でcompact負と矛盾しない。
- Partial a19 n2=0はround9 partial_a19既知INFEASIBLE46.326秒。
  ⇒ **a19不存在conditional computational→一般下界a≥20 conditional
  computational**（compact還元・audit・CP-SAT exactness依存）。Direct全数未確認、
  DRAT/独立SAT engineなし。厳密組合せ下界a≥15不変。Open一般a20..23、
  partial a20..23（partial a15..19既知UNSAT）。a20未探索。
- tracked `w37-a19-trade-round19-20261226`0.65MB README(root作成)/
  worker scripts both fixed/ output results_summary/audit JSON/
  c120_w1_p8_summary+175 per-case JSONs/logs。

## 2. K3474: semiregular-balanced C8 slice 140/140負・known10080 balanced0

- 環境gap前にbalanced19がC8全結果を永続、再開してREPORT/README/results summary完成。
- 明示t=[[4,5,0,3],[5,6,6,3],[5,6,0,1],[3,1,1,4]] mod7、
  15 transvection積、t^T J t=J、projective order8（t^8=6I）。
  Points 50 orbits all size8。Lines **1²2³8⁴⁹**、49 long(size8) orbits、
  short pool8 lines [65,73,118,143,188,196,287,317]（short orbits3 pairs+2 fixed）。
- 既知K3446 normalizer closure全10080 masksのC8 weight calibration:
  **balanced（全49 long orbit weights=2）は0/10080**。各既知coverは
  deviant long orbits 23..47個。Histogram全保存。Balanced sliceは既知censusと
  交わらず、解が出れば新explicit（balanceはinvarianceでないため非対称とは限らない）。
- C8 balanced: 各49 long orbitsから2本=98＋short poolから2本。Short choices
  C(8,2)=28全列挙。392 binary long lines、49 orbit sum=2、400 point residual=2。
  5個の明示point-semireg projective order8 elements（seed1..5、全件line type同じ）
  各28 choices: **140/140 CP-SAT INFEASIBLE、FOUND0、UNKNOWN/timeout0**。
  独立HiGHS MILP crosscheck element0 **28/28 INFEASIBLE7.48秒**。
  feasible0なのでprofile/Aut解析対象なし。
- Order4点semireg elements8個保存（全line type2⁴4⁹⁸）が、C4 CP-SATは
  runner interruptionでpilot結果なし、C4未実行・何も主張しない。
  負は5明示order8 elementsのsliceのみ、全order8元素/共役網羅でない。
- tracked `w37-balanced-c8-round19-20261226`0.79MB scripts/output matrix/
  calibration/c8 per-element results/MILP crosscheck/order4 elements/reports。

## 3. K3475: 固定Y0残差 GLSがE16 support basinを脱出、新E24 plateau発見

- 環境gap前にy0-escape19がraw TSV永続、再開して分析・REPORT完成。
  Round18 ls.c/geometry/seeds再利用のC/OpenMP engine拡張。全536 TASK best rows＋
  3409 distinct VISIT masks（高E含む3424）独立再展開検証、全件100free/Y0非共有/
  E再計算一致。accepted moves10,832,124（kopt2 scan除く）、sum wall約140秒相当。
  **E0 0、HIT0、E<16観測0**、overall observed minE16。
- E16 basin不変: round18 raw6 rowsはdistinct4 masksのみ。round19全E16は旧4 masks
  のexact copy、新support0（3 forward+1 reverse）。kopt2 exhaustive best2-swap:
  E16はstrict2-opt minima bestΔE+16。
- Dynamic point penalty λ1 GLS: **2008 distinct E24 masks**（1981新）、うち1253は
  全defect points D外。Overall **2937 distinct E24 masks**（2910新）、全件loads
  `{1:12,2:376,3:12}`、**1662 ordered defect supports**、**1835 masksはD外のみ**。
  新例hex `8204a0a241140910988d00908502826220149041440c8481822109219022114025240a410520131109029104c28422502250`、
  low `[2,57,65,73,89,105,351,353,354,355,356,357]`、
  high `[47,78,79,80,82,83,84,129,168,249,281,320]`、両方Dとdisjoint。
  E24はbest2-swap ΔE0のplateau minima。E16より高い別basinだがD欠損supportを
  共有しない。Round18の「D supportへ吸引」仮説を更新。
- Kicked ILS mild6–18:96tasks×5秒4.80M swaps、94 tasks E24のみ2 tasks旧E16、
  min<16なし。Strong20–50:64tasks×4秒2.48M swaps、全task/segment minE24、
  E16/E<24出現0。Recombination240 children minE16、E<16 child0。
  Warm tabu1.79M swaps: E>24の210 children改善、finals E16 95 rows旧4masksのみ、
  E24 130rows127 distinct、15 rows E32–58。GLS/fixed random weightsはstarting E
  未改善。E<16/E0一度もなし。
- 固定Y0 disjoint解は未取得、観測floorE16。Bounded stochastic heuristicで
  大域下限・非存在証明でない。SAT/CP-SAT/exact cover/DRATなし、固定Y0未解決。
- tracked `w37-y0-escape-round19-20261226`7.12MB README/REPORT/results/
  engine/scripts/raw TSV。K3459のround18結果を更新する新現象K3475。

## 4. CEGAR/XOR round19（K3458へ追記）

- 環境gap前にcegar19がsummary/results永続、再開してREPORT/README final。
- Round18の11モデル各でwalk経路を記録、transporter gから **h=gB g^-1** を
  明示回収。11/11でh(D)=D,h²=±I,8fixed lines/196pairs、検証。
- CEGAR: h-invariance禁止NAE =196 pair XOR gadget(196aux+785clauses per h)。
  round18 11 stabilizers込みinitial44,326 clauses/2556varsでGlucose42探索。
  5+3 arms中1モデル生成: `cegar_g42_pool10080_s5101` elapsed235.89秒、
  新explicit H_A、ovY0=23、Aut line/bip order4 complete、walk known1428 hit
  step80324/66219、h回収検証。Model0 exact no-good+h NAE786 clauses追加で
  nvars2752/clauses45112へ、継続したが追加モデルなし（session interruptionで
  censored、UNSATでない）。
- XOR-hash SAT: round18 crash修正、Glucose42 parity hash8arms。1モデル生成:
  `xor_g42_h1_sz200_none_s4105` solve242.33秒、新explicit H_A、ovY0=33、
  Aut line/bip order4 complete、walk known1428 hit step5266/24673、h回収検証。
  Glucose42 3arms自己780秒到達（他2 zero-model）、Cadical5arms censored。
- Round19も2新explicitとも既知orbit・Aut4・trivialAut0/neworbit0/Y0disjoint0。
  CEGARは1 stabilizer subset除外のみ、既知orbit巨大でbounded negative。
  tracked `w37-cegar-asym-round19-20261226`2.38MB src/out/logs/models/reports。

## 5. AI・副次・容量

- AI round19: Muse成功39.29秒292語。DeepSeek plain241秒timeout text0、retryなし。
  Muse提案: Y0 separator branching（全D 88 free lines>70 abort）、minimal internal
  trades、Singer torus（C24は位数3含み既に排除）、Farkas LP。RootがLP実数緩和
  直接HiGHS確認: feasible、x_l=1/3全300本が解（各点6/3=2）なのでFarkas不可。
  LP基本解はfractional225本・0境界70・1境界5。追跡価値なし。tracked
  `w37-ai-scouting-round19-20261226`。
- RootはXOR model独立NetworkX Aut order4 complete63秒確認、worker C/Aut一致。
- 新しい非対称2cover・固定Y0 disjoint解は依然未取得。a20 trade未探索。
- K3390/K3437/K3445/K3457/K3458/K3473/K3474/K3475 validate、scratch/cache削除後
  commit/push。
