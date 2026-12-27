# log: 全spread1176独立全列挙・transitivity・disjoint pair0→spread-decomposable2cover不在、restricted a35 corrected integer solver排除→a≥42 conditional computational、a28 conformal indecomposable、a25構造/包含不能 — 2026-12-27 round30

開始時 main1f51a68404。Round30新規 **K3536**（全spreads1176独立全列挙・
explicit transitivity・disjoint pair0→spread-decomposable2cover/k≥2 spread
packing不存在）、**K3533**（tracked a28 nonpartial tradeのconformal
indecomposability：192 equalities connected graph→empty/fullのみ、3 solvers）、
**K3534**（restricted a35 computational不存在→a≥42 conditional computational。
途中factor-7 bug/analytic overclaim検出・撤回・corrected final）、**K3535**
（tracked a25全8 sides maximal partial spreads・D25 stabilizer・full side/24-subset
を包含する2cover不存在）。既存 **K3527/K3530** にa≥42 computational更新、
**K3390** にa≥42とround29監査参照。Teammate/AIはcommitせずrootが検証・curate。

注: 新規global-spread項目は当初K3532としたが、originが別laneのK3532-edge-block-eformを既に採用していたため重複検出。既存main番号は変更せず、本laneの新規項目を**K3536（global spread分類）**へ再採番し、自身の参照・logを更新した。K3533・K3534・K3535は一意。Round29既存の当方K3529/K3530/K3531もorigin側に同番号別項目が事後追加されているが、これらは既にmainの既存番号であり当方は変更せず、upstream側の整理を要する。


## 1. K3536: Global W(3,7) spread classification独立監査・no spread-decomposable2cover

- Worker global-spreads30。Tracked round6 pack1176を独立検証：全件valid
  （size50,distinct,pairwise point-disjoint,loads{1:400},全集合distinct）。
  全C(1176,2)=**690,900 pairs**再計算hist **`{1:176400,8:514500}`**、
  disjoint0、各spread partner hist{1:300,8:875}同一、max8/min1。
- Clean-room W(3,7) geometryと独立unrestricted exact-cover DFS
  （root正規化・symmetry breaking・forced linesなし）が全spread **1176 sets、
  nodes1,425,967、capfalse、13.19秒**を列挙。Tracked packとsymmetric
  difference0、nodesも一致。Tracked mode=allがunrestrictedであることも静的確認。
  Hash note recorded be36bd1c…4794cbcはglobally sorted flattened multiset hash、
  per-spread-sorted concatはb4d23618…e5c4a644。REPORT「525KB」は実464,111Bの
  非数学nit、data issueなし。
- Five explicit symplectic transvections `t_v(x)=x+B(x,v)v`
  v=e1,e2,e3,e4,(1,1,0,0)：全160,000 point pairsでB保存をexact確認。
  Unordered skew pair{0,57}のBFS orbitが**全68,600 skew pairs**に一致
  （pair orbit0.131秒,total3.1秒）⇒Sp/PSp transitive。Orbit-stabilizer
  arithmetic Sp276,595,200/68600=4032、PSp138,297,600/68600=2016整数。
  Independent forced-pair DFS21 spreadsがtracked indices0..20・round29
  48-cliquesと一致。全68,600 skew pairsのtracked local count hist{21:68600}、zero missing0。
  Each spread1225 skew pairs、1176×1225=1,440,600=68600×21、
  double count **68600×21/1225=1176**。Eachline全400lineで147spreads。
- **Corollary**：Spread S,Tのunionが2cover⇔S∩T=∅（共有lineがあればその点の
  distinct line count1、各spread各点1本なのでload2に2 distinct必要）。
  全1176間にdisjoint pair0⇒**二つのspreadのunionである2coverは存在しない**。
  k≥2 pairwise disjoint spreads packingも不存在。Y0-disjoint候補も同様。
  K3525 known10080内部spread0を全2cover仮説へ強化。一般non-decomposable
  2covers（known H_A/H_B/Y0_type）の存在・非存在、固定Y0 E0、trade min24は別。
  Computational certificate（clean-room exhaustive DFS＋explicit finite group orbit）、
  Lean formal proofでない。CP-SAT k2/k4 INFEASIBLE・known_scanはtracked logsを
  inspectのみで結論に不要。Tracked `w37-global-spreads-round30-20261227`360KB。

## 2. K3534: restricted a35 computational不存在→a≥42 conditional computational

- K3527 `7|a`、K3530 a7/14/21/28不存在により最初の可能a35。Worker a35-moments30
  がa35 histogramsを列挙：Σm_s=5、k≤3はK3530 analytic R1で排除、
  k4 mixed(2,1,1,1)=C(6,4)15×big4=**60**、k5 all m_s=1=**6**、total66。
  k≤3 hist総数 C(6,1)+C(6,2)*partitions? 6+60+120=186だがanalyticで十分。
  Corrected direct 0-1 multiset model：
  x[s,a]∈{0,1} a∈F49\sμ8 nonsingular cells、Σ_a x[s,a]=**7m_s**（7 or14）、
  y[t]∈{0,1} t∈F49*、Σ_t y[t]=**35**、全t,u∈μ8で
  `Σ_{s∈B} x[s,t−s u]=y[t]`。LHSは{a+s u}のt重複度、u非依存binary y等価が
  K3527 multiset (R)とexact同値。Inverse solution→A graphs restricted a35 trade。
- **Corrected final integer solver result**：
  - OR-Tools CP-SAT9.15.6755：**66/66 INFEASIBLE**。k4 mixed branches3264..3330/
    conflicts3..12、k5 branches4116..4151/conflicts6..23と両者genuine integer
    search。Unknown/timeout0。Total wall19.112秒（LP checks含む）。
  - SciPy/HiGHS MILP：**66/66 status2 infeasible**（k4 ~.01-.04秒、k5~1.4-2.3秒）。
  - LP side：corrected worker/auditor一致でk4 LP60/60 infeasible、k5 LP6/6
    fractional feasible（integrality used）。ただし**LPは定理証拠に不使用**。
  - Independent adversarial auditor audit-a35-30がown θ=5 field
    F49=F7[z]/(z²−5)（worker θ=3）、own enumerationでk1..5全**252**
    histograms（k1:6,k2:60,k3:120,k4:60,k5:6）を独立実行：
    **own CP-SAT252/252 INFEASIBLE、own HiGHS MILP252/252 status2**。
    k≤3もcomputational再確認。Positive controls full8-uを{1}または{1,−1}に
    緩めるとk4/k5 profiles等でFEASIBLE status0、selected x35 retained
    directionsでvalidated→modelはtrivially矛盾でない。Integer statuses完全一致。
- **Critical false starts caught & corrected（重要）**：
  1. Worker intermediate a35_ilp.py/certificate.pyがclass row sumを`m_s`（1/2）
     としtotal x=5なのにΣy=35→vacuous INFEASIBLE。Auditorが同じbugを自初回
     runでも検出し、両者void申告・class sum7m_sへ修正・全件rerun。Old
     INFEASIBLE statusesは証拠から完全撤回。Rootも一時K3534/更新を撤回し
     corrected rerun後に再記載。
  2. Worker analytic claimed direction-D null relation forces B={1,2,3,4}・
     classes5/6 vanish。Auditor counterexample B={1,2,3,5},c=(1,1),Z={2,3,4,5}：
     unique null relation G_Z(X)(X−g1) support{0,1,2,3,5}、X5係数1≠0、
     coeffs on s1,2,3,5=(−4.048917,−4.048917,−2.24698,**1**)、
     α_c^(5)は0強制されず。B_forced/m_forcedはunproved。Worker REPORT §4
     conditional/exploratoryへdowngrade、certificate.jsonもwithdrawn明記、
     root tracked README corrected。Analytic部分はeliminationに不使用。
  3. Earlier exploratory `ilp_k4_results.json`30entriesはsupport5 sum m6=a42の
     mislabeled data。Rootが検出、corrected60へ置換、旧物trackedから除外。
  4. Auditor自身の最初のLP「all252 infeasible」も同じfactor7 bug由来で撤回、
     corrected LP k4 INF/k5 feasibleでworkerと一致。
- Corrected integer statuses二engine＋independent own-model全252再現のみが
  a35 computational exclusionを支持。DRAT/LRAT・rational Farkas vector・
  Lean proofなし。よって **restricted S0-contained nonempty tradeは
  a≥42 conditional computational**（a42存在未主張）。他spread orbits・
  general/nonpartial trades・既知a24–28実例・新2cover/Y0非存在は範囲外。
  Tracked `w37-a35-impossibility-round30-20261227` corrected README/REPORT/
  certificate/scripts（旧stale結果はtrackedせず）、`w37-audit-a35-round30`257KB
  corrected independent audit。

## 3. K3533: Tracked a28 nonpartial tradeはconformally indecomposable

- Worker a28-subtrade30。Tracked `a28_trade.json` SHA6f93031c…、A,R各28 lines
  inc hist{0:192,1:192,2:16}、common.verify ok nonpartial。Subtrade=
  nonempty subsets A'⊆A,R'⊆R equal incidence。k>14ならcomplementもsubtrade
  size28−k<14なのでk1..14排除＋whole/emptyのみで全proper k1..27不存在。
- **Elementary certificate**：192 single-load(1,1)点各々でpを通るA-line a(p)・
  R-line r(p)は唯一⇒任意subtradeでx_{a(p)}=y_{r(p)}。56 line-selection bits
  （A28+R28）に192 equality edgesを張ったbipartite G1は
  degree hist{6:8,7:48}、BFS56/56 connected、55-edge spanning tree
  （各edge point/line witness付き保存）。Connected⇒全56 bits equal→all0(empty,k0)
  かall1(whole,k28)のみ。**Nonempty proper subtrade一切なし**。16 double点の
  4var等式も全bits equal下で0=0/2=2に還元されること全16確認。
- Three independent exact solvers corroborate：
  - OR-Tools CP-SAT9.15: k1..14 allINFEASIBLE0.0147秒total（aggregate1<=k<=14もINF）、
    extension k15..27 allINF、controls k0/k28 OPTIMAL verified。
  - PySAT CaDiCaL1.95 direct CNF+totalizer: k1..14 allUNSAT0.0688秒、
    extension15..27 UNSAT、controls SAT。
  - SciPy1.18/HiGHS MILP56 binaries402eq: k1..14 allINFEASIBLE0.1048秒、
    extension15..27 INF、controls OPTIMAL integral verified。
  Unknown/timeout0。Earlier logging TypeError修正後final rerun。
- No new subtrade/trade/cover、k<24 subtrade見つからずcapstone min24 conditional
  と整合。このa28はnonpartialなのでK3530 S0/partial-spread modelの範囲外。
  Conformal indecomposabilityは既知tradeのみの性質で他のa28/global lowerを
  主張しない。Tracked `w37-a28-subtrade-round30-20261227`151.6KB README/REPORT/
  results/scripts。

## 4. K3535: Tracked a25全8 sidesの構造・2cover包含不能・新cover0

- Worker a25-structure30。Tracked a25 hint P,NおよびT0/T1/T2 P,N計8 sides。
  各25 skew lines、loads{0:200,1:200}、support S200点、**skew completion
  candidates0**のmaximal partial spreads size25。更に全400linesがSと≥2点で
  交わる。Line×S intersection-size spectrum：
  - TypeA hint/T0/T1: `{2:75,3:150,4:50,5:50,6:25,8:50}`。
  - TypeB T2: `{2:100,3:100,4:50,5:100,8:50}`。
  S内full linesはちょうど50本=P∪N、Sの25-line resolutionsはP,Nのみ。
  Sはnon-uniform2-fold blocking set、complement Tは200点（150でない）で
  full line不含。P/Nはspread/ovoid/hemisystem/m-ovoidでない。
- P–N bipartite graph25+25、200 simple edges、8-regular両側、connected、girth4。
  TypeA common-N hist{0:25,1:25,2:125,3:75,4:50}、4cycles650、spectrum±8 once+
  others mult2。TypeB T2 {1:50,2:150,3:50,4:50}、4cycles600、±8 once+
  12±pairs mult4。GQ incidenceでない。
- **Stab(hint P)=Stab(hint N)=D25 order50 inside PSp(4,7)**。P∪NがS内全
  full linesなのでgがP保⇒S保⇒N保。Color-preserving graph Aut全50
  （NetworkX complete30.75秒）がunique projective symplectic similitudesへ
  全件lift。Multipliers{1:15,2:22,4:13}（all squares）、projective orders
  {1:1,2:25,5:4,25:20}、P,N,全200support points上transitive、C25 regular。
  T0/T1 p5 invariant≥C5、T0/T1 Aut50はhint isoから。T2 Autはwrap停止・
  次数主張なし。
- **No100-line2cover contains any full side**：各side固定残余load系は全8 sides
  OR-Tools CP-SAT INFEASIBLE（1.51–5.06秒、conflicts≤29,864）かつ独立
  SciPy/HiGHS MILP全8 status2 INFEASIBLE（6.34–23.31秒）。Timeout0。
  ⇒これら8 sidesは如何なる2coverにも含まれず、PGSp/Sp collineation imageも
  g^-1移送で同様に含まれ得ない。P∪N cannot extend（human proof：load2 onS/
  0onT、残り全line Sと≥2点交わる→追加でload≥3、50lines incidences400<800）。
- **Near-containment**：hint_P line0除外24本固定CP-SAT INF8.93秒/conf296、
  hint_N line7除外 INF10.14秒/conf341。D25 transitivity per sideで全omitted-line
  同値⇒**如何なる2coverもhint_P/hint_Nの任意24-subsetを含めない→overlap≤23**。
  Known10080最大overlap hint_P19/hint_N17達成。60秒max-overlapはFEASIBLE19/
  bound25止まり、exact max UNKNOWN[19,23]。
- Known10080全件再load検証。Overlap maxima hintP19,hintN17,T0P18,T0N18,
  T1P17,T1N16,T2P17,T2N18。Contain whole side0、P∪N0。Union overlap ranges
  hint3–22,T0 3–22,T1 4–20,T2 3–21で全known coverがunionと交わる。
  Residual系F2,3,5,7,11,13でlinear consistent（free=augmented rank225）、
  infeasibilityはintegral/binary。Near23 probe・T2 aut optional wrap停止。
- **新2cover/new explicit cover0**。Two solver integer statuses evidenceで
  DRAT/LRAT proofなし、tracked8 sides/literal10080限定。一般の他partial
  spreadsや固定Y0非存在ではない。Tracked `w37-a25-structure-round30-20261227`
  430KB README/REPORT/results/scripts/logs。

## 5. AI・検証・容量

- AI round30両model成功：Muse exit0 **23.0秒・231語**、DeepSeek exit0
  **143.17秒・289語**、errorsなし。Muse提案: a28 subtrade extraction（K3533で
  NO_PROPER_SUBTRADE実装）、a25-seeded a35 extension（scoutがadded10+10が
  trade10を強制→capstoneで不可能と指摘）、ovoid-line2cover（candidate pool
  全400本でvacuous）、Y0-ladder。DeepSeek提案: cover-difference/triple closure、
  hemisystem splitting、a28 orbit scan、ternary incidence-code lift。
  Scout ranking: a28 subtrade extraction最有望で実装、ternary lift originalだが
  intractable、orbit scan large。未検証提案としてREADME保存。
  Tracked `w37-ai-scouting-round30`。
- K3527/K3530/K3531/K3536/K3533/K3534/K3535/K3390 validation err0/warn0、
  artifacts欠落なし。K3534 kind computation/status computed（exact integer
  solver statuses conditional、analytic overclaim撤回済み）。K3536/3533/3535
  computation/computed。
- Round30主成果：**全spread1176分類独立確定→spread-decomposable2cover・
  k-packing不存在**、**restricted a35 corrected computational排除→a≥42
  conditional computational**、a28 conformal indecomp、a25構造/包含不能。
  新非対称2cover・固定Y0 E0は依然未取得。
- 全worker停止・scratch/cache削除後commit/push。Final commit/pushは下記。
