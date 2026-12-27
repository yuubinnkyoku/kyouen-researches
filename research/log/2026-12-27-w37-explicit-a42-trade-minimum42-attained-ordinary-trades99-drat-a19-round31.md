# log: **explicit restricted a42 partial-spread trades 3件をsolver非依存analytic familyで構成→restricted exact minimum42 attained**、known10080 pair差由来ordinary trades69件（a24..a99 explicit catalogue）、DRAT target19全16,807 — 2026-12-27 round31

開始時 main4cf8eab1d6。Round31最大成果は **K3541: restricted S0-contained
a=42 tradeのexplicit構成・検証**。K3534のa≥42 conditional computational
boundをsharpにし、restricted最小volume exactly42が実現。さらに **K3542**
（known10080 pair差由来ordinary general trades69件 explicit catalogue・独立
再検証）、DRAT target19全16,807 machine verification（結果下記）。
K3527/K3530/K3534/K3390を「a42存在・bound sharp・exact minimum42 attained」
へ更新。Teammate/AIはcommitせずrootが検証・curate。

注: 新規3項目は当初K3537/K3538/K3539と仮採番したが、統合時fetchでoriginに別laneのK3537-upsilon-row・K3538-edge-m2-conditional・K3539-diagonal-law（さらにK3540-diagonal-master）が追加済みと判明。既存main番号は変更せず、本lane新規3項目を**K3541（a42 trade）・K3542（ordinary trades catalogue）・K3543（DRAT a19）**へ再採番し、自身のrelation・log・AI README参照を更新。K3533–K3536はround30既存main番号（origin側に後発同番号別項目あり）で当方変更なし。


## 1. K3541: **a42 restricted S0-contained trade EXISTS — analytic c=0,2,5 family、3 distinct A sides**

### Solver-independent analytic construction（existenceのunconditional proof核）

F49=F7[w]/(w²−3)。F7-linear functional **λ(x0+x1w)=x0+x1**、
**H=kerλ**={(0,0),(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)} size7、
**T=F49\H** size42（全nonzero）。μ8上 **λ(μ8)={1,3,4,6}**。
c∈**{0,2,5}**各々、s∈F7*につき **A_s={a∈F49:λ(a)=c s}**（H-coset size7）。
- c+λ(u)≠0：c0→{1,3,4,6}、c2→{3,5,6,1}、c5→{6,1,2,4}、全てF7*。
- a∈A_s,u∈μ8で `λ(a+s u)=c s+sλ(u)=s(c+λ(u))`。sがF7*を走ると
  この値もF7*を一度ずつ走る→{a+s u}は六つのnonzero cosets=F49\H=Tを
  重複なく全42元被覆。**全8uでmultiset exact**。
- Nonsingular：a=s uならλ(a)=sλ(u)⇒c=λ(u)が必要だがλ(u)∈{1,3,4,6}は
  c∈{0,2,5}と不交→矛盾。全42 graphs φ_{a,s}(x)=a x+s x^7 nonsingular。
- R=T lines graphs y=t x: size42⊂S0、L0,L∞∉R。
よって各cがrestricted trade厳密解。Solver statusesに依存しない構成的存在証明。
Tracked wplane geometryへliftし、三つともcommon.verify **ok:true,a42,
partial_spread:true,n2:0,hist{0:64,1:336},indecomposable true**。
CP-SAT witness=c2、HiGHS witness=c5、c0が第3 A。**3 distinct A line sets、
same R**（各A共通0）。Exactly3/全k6 solutions網羅は主張しない。

### Explicit line indices（rootもtracked commonで直接再検証）

**R（共通42 lines、S0 index8 subset）**:
`[67,77,80,90,93,103,106,116,129,139,142,152,155,165,175,178,191,201,204,214,224,227,237,240,253,273,276,286,289,299,302,312,322,335,338,348,351,361,371,374,384,397]`

**A(c=2=CP-SAT)42 lines**:
`[66,75,84,86,95,104,108,117,128,137,146,148,159,168,170,179,190,199,210,212,221,230,232,241,254,272,274,283,292,301,305,314,316,334,343,345,356,358,367,376,385,396]`

**A(c=5=HiGHS)42 lines**:
`[65,73,81,89,97,105,110,118,127,135,143,151,156,164,172,180,196,197,209,217,218,226,234,242,255,271,279,287,288,296,308,309,317,333,341,349,354,362,370,378,379,395]`

**A(c=0)42 lines**:
`[68,72,83,87,98,102,111,115,130,134,145,149,158,162,173,177,192,203,205,216,220,231,235,239,259,267,278,282,293,297,306,310,321,336,340,344,353,364,368,372,383,398]`

各A partial spread42 lines・nonsingular graphs・S0 lines0本含む・Rと共通0・
support336点各1回・incidence全400点でRと一致。Hex/bitmasks/witness raw:
A_c2 hex `1002010080500280400014022010080500004002014020140080400805008014020100201100805008040000000000000000`
A_c5 hex `08000c0404042020200020300101808080008004040406020030001010101080808080404202020202020000000000000000`
R hex `2001004802009004800401004802401200002001200900401200800480200900480200100480240120080000000000000000`
(400-bit,bit i=line i,100hex digits)。Rootがtracked common.verifyを正しい
lines順序で再実行し両ソルバーwitness ok/hist{0:64,1:336}/partialtrue/edges336
確認。Worker+independent audit両方VALID。

### Corrected direct model full scan all462 histograms

a42 Σm_s=6 positive histograms総数**462**：k1:6,k2:75,k3:200,k4:150,
k5:30,k6:1。Corrected model class sum **Σ_a x[s,a]=7m_s**、Σy=42、
全t,u8でΣ_s x[s,t−su]=y[t]（K3527 multiset exact）。
- OR-Tools CP-SAT9.15：**461 INFEASIBLE＋1 OPTIMAL（idx461 k6 all-one
  m=(1,1,1,1,1,1)）**、unknown/timeout0。k6 branches4882/conflicts40。
- SciPy/HiGHS MILP：**461 status2 infeasible＋1 status0 optimal idx461**、
  HiGHS wall5.95秒、integrality deviation3.9e−13。
- Disagreements0/nonstandard0/validation failures0。走査parent wall41.64秒。
- Positive controls u={1}へ緩和：k6及k2/k4/k5 profiles FEASIBLE nx42、
  full8ではk6のみ実現→非自明encoding sanity。
- **Independent audit-a42-31**：own code/own enumeration＋own CP-SAT/SciPy-
  HiGHSで全462独立再走査し **CP-SAT461INF+1OPTIMAL、HiGHS461status2+1status0、
  唯一idx461**、worker statuses全一致。Own feasible assignments全384eq/all8u
  valid、T SHA15bfaa14…。両raw witnessを別実装でF49→tracked linesへ独立再構成、
  determinant/kernel/384eq/all8u/nonsingular/incidence/common再検証。
  Raw SHA dcf7cf28…、geometry SHA53a28a6d…。Auditor codeは同じθ3表現だが
  independent implementation/enumeration、existence自体はsolver非依存analytic。
- **Interpretation**：K3527 `7|a`・K3530 a7/14/21/28不存在・K3534 a35
  corrected computational不存在と合わせ、a≤48 restricted modelで可能volumeは
  **minimum exactly42 attainable**。K3534のa≥42 boundはsharp（contradiction
  でなくattainment）。No-smaller exclusionはconditional computational
  （DRAT/Farkas/Leanなし）、existenceはunconditional analytic+explicit line lists。
  既知explicit trade最大volumeを42へ更新（K3390）。New orbit/asymmetric2cover
  発見ではない。a49/50・他spread orbits・general/nonpartial trade分類は範囲外。
- Tracked `w37-a42-restricted-trade-round31-20261227`551KB witness JSON/hex/
  common/geometry/certificate/scripts/REPORT/README、`w37-audit-a42-round31-20261227`
  545KB own audit REPORT/results/fullscan/scripts。Auditor transport failureは
  完了済みartifacts生成後で、rootが全成果をsalvage・curate・検証。

## 2. K3542: known10080 pair差由来 **explicit indecomposable ordinary trades69件、a24..a99**

- Worker covertrades31（完了artifacts生成後transport failure、root salvage）。
  Tracked `orbit_closure.json` known10080を再読込全B-fixed/loads2。全unordered
  distinct pairs **50,798,160**走査、overlap histogram tracked round26 exact一致。
  Nonzero overlap値1..76中**69**（欠落66,69,70,71,73,74,75）。
- 各nonzero overlap値のlex-first pair(s<t)1件を選びexplicit witness69件。
  `d=t−s,P=t\s,N=s\t, a=|P|=|N|=100−overlap`。Available volumes
  **{24,28,32,33,35..99}**（69値）、missing24..99の{25,26,27,29,30,31,34}。
  overlap1→a99 pair(9,2251),count2688。overlap76→a24 pair(0,2),count5712。
- **Overlap≤65⇔a≥35**：65 volumes・**50,776,152pairs=99.9566756%**。
  Overlap>65⇔a≤34：4 volumes(67,68,72,76)・22,008pairs=0.0433244%。
- 69/69 common.verify ok・equal incidence・P,N disjoint、hash/hex/lists TSV↔JSON。
  All-support graph・cross-sign incidence graph両方**69/69 single connected**
  ⇒支援分割conformal decomposition不能=indecomposable。B-stable69/69。
- **Partial-spread両側は2件のみ**：volume32(overlap68,pairs1512)とvolume24
  (overlap76,pairs5712)。残り**67件general nonpartial**：volumes28,33,35..99。
  Chosen witnesses中tracked explicit a24/a25/a28とのexact match0、a25は
  overlap75 count0でwitnessなし。既知countsのexplicit具現化・分類・独立検証で
  新orbit/cover/trade family discoveryではない。一般最小24・新2cover/Y0不変。
- Independent clean-room `verify_witnesses.py`: wplane.build7/quotient/common/
  tracked N,H三経路一致、manual point incidence/全pair intersections、NetworkX
  connectivity、hash再計算、TSV↔JSON、**verified true,witnesses_verified69**。
  Build13.7秒、verify15.5秒。Tracked
  `w37-covertrade-catalogue-round31-20261227`703KB README/REPORT/witnesses.tsv/
  json/results/verification/scripts/logs。

## 3. DRAT target19全16,807 tuples — partial-spread machine-checked前線拡張

Worker drat-a19-31（task-148）がcorrected round29 encoder/runnerをtarget19へ
下方一般化。Fixed K8、x343 Skew0、y C12 m。A Z0 exact-one、B Σx=target−1=**18**、
C outside AMO(Xp),AMO(Yp)・双方向含意、D C12¬(x∧y)、E Σy=target−8=**11** redundant。
**Controls32/32 OK**（44.78秒）：target19 fresh CardEnc bounds全10m、x18 SAT vs
17/19 UNSAT、y11 SAT vs10/12 UNSAT、joint accept(18,11) reject neighbors。
Target23/24 DIMACS bytes tracked round27、target22 round28、corrected target20
round29各5 samples一致、base A,C,D targets19–24同一。Target24 idx7890 SAT
decoded valid tracked verify_found、tracked a24 witness forced projection equal。
All16807 tuple map/geometry audit OK mismatch0。CNF totals vars84,698,737/
base69,495,861、clauses611,989,600/base205,193,024、nv/base same a20、x-card
aux3692/clauses20722/top4035、y-card bound11 aux854..1156/clauses3182..4852。
- **Full run** 19:46:32→20:14:57 JST **elapsed1,705.43634秒（28.42分）**、
  12workers/chunk300/fresh pool57generations、rate9.86/s、
  verified16,807,bad0,missing0,SAT0,prooffail0,stderr0、no alerts/retry。
  Hard idx9219: solve19.8361秒/conf195,737/raw16,671,795B/xz3,511,484B/
  drat18.897秒。次点xz238,216B/solve1.8787秒。
  ```
    a19 ledger                       16,807 UNSAT_VERIFIED,drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      2,652.9994 (mean.1579,min.0298,max19.8361@9219)
    conflicts sum                    20,296,113 (mean1207.5988,min276,max195,737@9219)
    decisions/propagations/restarts  24,380,699 /5,374,224,388 /399,615
    proof trace lines                141,636,503 (add65,643,206/del75,993,297)
    raw/xz bytes                     1,448,271,200 /345,981,804
    drat-trim time sum               6,300.942秒 (mean.3749,min.154,max18.897@9219)
    drat_lemmas/core/res steps       65,660,013 /15,771,797 /625,325,738
    RAT core positive rows            0（全deletion_free additions-only）
  ```
- Integrity `summarize.py`193.83秒 checked16,807 bad0（全xz/raw SHA/size・
  termination・additions・unexpected0）。Fresh deterministic sample**200/200
  VERIFIED bad0**80.78秒。Postaudit rows16807 all target19 metadata/paths/RAT0、
  CNF snapshot76/76一致、sorted ledger SHA8dbaf276…770551、raw61e012cc…1fac79。
  `summarize` reported elapsed193.83 versus worker message194.28はwall/field差、
  JSON值を正本。No proof failure。
- **Five-target closure normalized partial a19–a23全84,035 tuple DRAT VERIFIED**：
  ```
    target  tuples  solve_s    conflicts   raw proof B     xz proof B      drat_s
    a19     16807   2652.9994  20,296,113  1,448,271,200   345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605   368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349   407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199   344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324   375,222,968     6560.811
    合計    84035   15018.8746 107,011,699 7,812,715,677  1,841,619,284   36163.612
  ```
  xz合計1,841,619,284B=1.715GiB、raw7,812,715,677B=7.276GiB。五target全row
  UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、0 SAT/prooffail/missing。
  Round26–28独立C++ enumerator full再現と合わせnormalized partial a19–a23は
  **別実装full再現＋全tuple独立DRAT**の二系統。DRATはencoding/WLOG/checker
  にconditionalなmachine-checked UNSAT、Lean end-to-end formalizationでない。
  Proof bodies a19約330MiB xzはintegrity後scratch削除、compact ledgers/hashes/
  sources/controls/reverifyのみtracked15.01MB。新 **K3543**、K3531/K3517更新。

## 4. AI・検証・容量

- AI round31両model成功：Muse exit0 **49.25秒・274語**、DeepSeek V4.1 Flash
  exit0 **179.01秒・225語**、raw tool callsなし・errorなし。Muse提案:
  a28+a20 cross-cancelling amalgam（回答に48−3=45≠42の算術誤り、scoutが指摘）、
  3-cover Venn switch（under-specified）、4-block complement extension
  （size4 tradeはmin24 boundでvacuousとscout）、C5/C7 invariant covers。
  DeepSeek提案: asymmetric orbit census（sound高cost）、fixedY0 boxed
  Graver/E0 extraction（中間cover常にY0とoverlap、absenceを示さない）、
  overlap recombination third completions（active ordinary trade catalogueと
  関連）、a25+a25 cancellation sizes29..41（conditional min24で新なら
  indecomposable、orbit large）。Round31実際の発見はworker a42 corrected
  model探索からanalytic familyへ昇格、AI提案外。未検証提案README保存。
  Tracked `w37-ai-scouting-round31`はroot-curated最終answer2件＋記録READMEのみ
  （raw stdout/metaはscratch cleanup前に複製し損ねたため保持せず、raw hash非主張。
  exit/wall/語数はscout completion reportのsession記録）。
- K3390/K3527/K3530/K3534/K3541/K3542等 validation err0/warn0・artifacts欠落0。
  K3541はkind computation/status computedだがexistence部分はsolver非依存
  analytic proof+explicit common verification、下界・461infのみconditional
  computationalとtrust base明示。
- Round31主成果：**restricted S0-contained explicit a42 trades3件→exact
  minimum42 attained・bound sharp**、ordinary indecomposable general trades
  69件a24..a99 explicit catalogue、DRAT target19完遂で五target84,035 tuples
  machine-verified closure。
- 全worker停止（transport failure2件は完了artifacts salvaged）・scratch/cache
  削除後commit/push。Final commit/pushは下記。
