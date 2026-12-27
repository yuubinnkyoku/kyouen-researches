# log: **spread-exchange完全分類でrestricted tradeはexact a42/a49のみ、a49も実在**、known10080外のvalid非B-fixed known-orbit covers 3件をcore third-completionで取得、exchange anchored completion全negative、DRAT a18 — 2026-12-27 round32

開始時HEAD=f1b045eeca（別lane n11等がoriginを34 commits先行、統合時にmerge）。
Round32新規 **K3553**（restricted S0-contained tradeの完全分類：spread exchangeで
volume exactly42または49、両方実在・全counts）、**K3550**（literal known10080外の
valid非B-fixed 2covers 3件をcore third-completionで取得、但しknown Sp orbit
transportでnew orbit/asymmetricでない）、**K3551**（fixedS0 exchange R-sidesは
known-orbit49,069にcontained0、anchored residual全UNSAT→any2cover含まない）。
DRAT target18全16,807完遂（結果下記）。K3390/K3527/K3530/K3534/K3536/K3541を
round32知見で更新。AI両model成功。Teammateはcommitせずrootが検証・curate。

注：新規分類定理は当初K3549と仮採番したが、統合時fetchでoriginに別laneのK3549-d4-slice-lawが追加済みと判明。既存main番号は変更せず、本laneの新規分類定理を**K3553**へ再採番し自身の参照・logを更新。K3550/K3551/K3552はorigin最大3549より大きく一意。


## 1. K3553: **EXACT spread-exchange classification — restricted trades iff a=42 or a=49**

### Pure structural proof

S0をtracked50-line spread、R⊂S0 sizea>0、A partial spread sizea disjoint・
equal incidenceとする。R lines pairwise skewなのでsuppR=8a点を各1回、
equal incidence⇒suppA=suppRを各1回。D=S0\R size50−aはpairwise skewで
suppD=全400点\\suppR（8(50−a)点）。
任意L∈A,M∈D：points(L)⊂suppR、points(M)⊂complement⇒point set不交⇒
射影直線としてskew。A内部・D内部もpairwise skew。故に
**V=A∪Dは50本pairwise-skew linesが全400点を重複なく被覆するspread**。
A∩R=∅、AはD点を含めないのでA∩S0=∅⇒**V∩S0=D exactly, |V∩S0|=50−a**、
V≠S0。
K3536 global classification：全spreadはtracked1176のみ、異なる2 spreads交差は
必ず1または8 lines。よって50−a∈{1,8}⇒**a∈{42,49}**。a50ならV=A spreadが
S0と交差0でK3536 histに0なし⇒不能、a0 empty。∎

Converse：tracked spreads U,Vの共通D（k=1 or8）を除きR=U\D,A=V\D。
各点loads：D incident点ではU,Vとも同じD lines、残り8(50−k)点をR,A各1回。
よってvalid restricted trade volume a=50−k。k8→a42 hist{0:64,1:336}、
k1→**a49 hist{0:8,1:392}**。

**K3527の7|aはa49=7²も含み整合するが、L0,L∞∉Rの2軸選択を仮定するため
a49（S0\Rがsingleton）に直接適用不能だった。本定理はR⊂S0任意・軸選択不要で
a49を明示的に含む。** K3527/K3530/K3534のa<42 exclusionはこの構造定理から
直ちに従い、K3541 analytic familyはspread exchangeの特別例と判明。

### Counts（root censusとworker独立再現完全一致）

Tracked pack1176全unordered pairs690,900 hist{1:176400,8:514500}、disjoint0。
- **a42**：ordered intersection8 pairs **1,029,000**（各U875 partners）。
  Distinct oriented trades(R,A)**1,029,000**、unordered trades **514,500**、
  distinct42-line sides **411,600**。Fixed S0=index8：875 partners、
  distinct D8/R42 **350**、distinct A875、partners perD `{2:175,3:175}`
  （spreads containingD inclS0 `{3:175,4:175}`）。
- **a49**：ordered intersection1 pairs **352,800**（各U300 partners）。
  Distinct oriented352,800、unordered **176,400**、distinct49-line sides
  **58,800**。FixedS0：300 partners、50 singleton shared lines各6 partners、
  distinct R49=50、distinct A=300。
- Root `w37-spread-exchange-round32-20261227/root_exchange_census.py/json`
  全set cardinalityを直接確認。Worker exchangeも同counts全再現し、fixedS0
  all875 a42・all300 a49がdirect incidence/pairwise skew/common.verify全ok。

### Explicit a49例・fixedR全解列挙

U=tracked spread index0、V=index25、共通line0を除去：
**R49** `[57,65,73,81,89,97,105,107,115,123,131,139,147,148,157,165,173,181,189,190,198,207,215,223,231,232,240,248,257,265,273,274,282,290,298,307,315,316,324,332,340,348,357,358,366,374,382,390,398]`
**A49** `[58,66,74,82,90,98,99,108,116,124,132,140,141,149,158,166,174,182,183,191,199,208,216,224,225,233,241,249,258,266,267,275,283,291,299,308,309,317,325,333,341,349,351,359,367,375,383,391,399]`
Root tracked common.verify：a49 sizes49/49 oktrue distinct disjoint equal incidence
hist{0:8,1:392} partial_spreadtrue n20 edges392 component[49,49] indecomposable。

FixedR(D0) all solutions：Round31 analytic c0,2,5はtracked spreads
**V13→c0,V4→c2,V2→c5**の差。D0={0,57,126,188,250,263,325,387}を含む
tracked spreads **[2,4,8,13]**。Corrected direct model y=T固定を
CP-SAT SearchForAllSolutions：**COMPLETE OPTIMAL exactly3 solutions, extras0**、
seeds1..8同3 unordered sets。独立pure-Python own F49 exact-cover DFSも246→126vars,
336 exact-one rows,194nodesで同じ3解。FixedD0の全tracked completions[2,4,13]と
完全一致。一般Dでも定理が全solutionsをtracked spreads containingDと対応。

Tracked root `w37-spread-exchange-round32-20261227`（root_exchange_census.py/json,
root_a49_common_verify.json）、worker `w37-a42-classify-round32-20261227`341KB。

## 2. K3550: **Literal known10080外のvalid 100-line2cover 3件 — 非B-fixed known-orbit transports**

K3542のlex-first known10080 pair cores C=s∩t（69 overlap値）を固定し、Cを含む
任意の2cover completion U=C∪XをCP-SAT residualで探索。Known endpoints s\C,t\C
以外のthird completionsを求めた。
- Top10 overlaps c=76,72,68,67,65,64,63,62,61,60：**each exactly2 completionsのみ
  s,t**、exclude-both INFEASIBLE（.002–.006秒）。Positive controls include-known
  でexactly2 known residuals OPTIMAL、exclude-oneで他方のみ。c76は独立elementary
  proof：eligible residual48 lines connected bipartite192edges colours24+24⇒
  恰2 completions。Initial pilotは`enumerate_all_solutions=True`忘れで重複/偽INF、
  rootが指摘→diagnose・superseded pilots trackedから除外。
- All69 coresへ15秒single-worker拡張（c59..1）：statuses
  **INFEASIBLE43, OPTIMAL6, FEASIBLE2, UNKNOWN18**。Exact49/69、bounded20。
  Cores with additional completions8個 c=52,35,32,28,25,23,21,8、追加合計**12**。
  - **9件はliteral known10080内の別cover**：c52→(421,2)、c35→80、
    c32→(9,2)、c28→62、c25→2、c23→20、c21→2。
  - **3件はliteral known10080外**（下記）。残りUNKNOWN/FEASIBLEはboundedで
    不存在証明でない。
- **Outside 3件**：all valid100 distinct lines、全400点manual/matrix loads
  **{2:400}**、literal known10080 masksに不在、**B-fixed False**、profile
  skew-cn **H_A exact `{0:2356,1:1664,2:456,3:72,4:2}`**。Root自身hex decode・
  manual load・literal不在を確認。Worker clean-room `wplane.build(7)` independent
  verification **verified:true,candidates3,additional-known9,controls138 known
  residuals allchecks true**。
  - **A1** core c23 lex pair(0,68)、residual r77。Hex
    `02105219141204111112182610028233009288020a908621181014300a30182805140543220201380605241680c820d16024`
    mask SHA256 `4d8fb36941db84ec70720c5c5f3c1942592784b7150a1602b3f34c3ac6fc6a6f`。
  - **A2** core c23 lex pair(0,68)、residual r77。Hex
    `02406415048308045110982500828461209280820a9084a1120114500630182025051149204042230903c0321240b050e0c0`
    mask SHA256 `6a48c6bd7ca646c616efe5374aa55f2b3f16d275074540f88a774895005dbcd2`。
  - **A3** core c8 lex pair(0,2522)、residual r92。Hex
    `8204424a088a60021092882512020340c600a860049019811841023082a08c22004a0949822080249211c1121280a8513014`
    mask SHA256 `7505fb9be1704fcc136b3a86042be00954169b262b8592b324b5db5019b63fa4`。
    Full100-line lists / residual X / validationはtracked core artifacts。
- **Orbit membership**：tracked w37-cegar-asym-round19 spwalk.cをscratch compileし、
  tracked transvections.bin＋known1428_hex.txtへ3 masksをwalk（cap20M,seed180300,
  threads16）。Three all positive hit known1428：A1 **42,888**、A2 **82,018**、
  A3 **177,752** steps。Terminal masksもsize/distinct/load2確認。
  ⇒3件は**既知Sp orbitのtransport**、new orbit/新profile/asymmetric/trivial
  stabilizer coverの発見ではない。Literal tracked known10080が既知orbitの
  B-fixed部分集合に過ぎないことを明示。ただしliteral B-fixed list外のvalid
  explicit coversをthird-completionとして取得・独立検証した意義がある。
- Core top10 exact negatives、全69 statuses/12追加/検証・walkは
  tracked `w37-core-completion-round32-20261227`454KB README/REPORT/results/
  scripts（superseded pilot logs除外、generated exe除外）。

## 3. K3551: Exchange tradesのknown-orbit containment0・anchored residual全UNSAT

Worker a42-exchange32がK3553 exchange instancesを2coverへ応用：
- Tracked known-orbit pool：literal B-fixed known10080＋round27
  `orbit_covers_main_validation.tsv`のexplicit known Sp-orbit transports
  **39,000 rows（38,996 distinct、7件literalと重複）**、union **49,069 covers**。
  全load2再確認失敗0。各exchange pair(R,A)について両orientation
  「C⊃R & C∩A=∅」「C⊃A & C∩R=∅」を全scan：**a42全875 pairs hits0、
  a49全300 pairs＋lead(0,25) hits0**。Max overlaps：a42 literal R23/A29・
  orbit29、a49 literal R23/A30・orbit30。⇒tracked known-orbit coversの
  single exchange switchで新cover0。
- **Anchored residual completion**：FixedS0のdistinct R42 **350**（875 instancesを
  カバー）・distinct R49 **50**（300をカバー）各々に対し、Rを全包含する
  100-line2cover残余CNFを直接構築、lean PySAT CaDiCaL195 exact solve。
  **a42 all350/350 UNSAT**（11,488 clauses、wall2.22–8.34秒mean3.89、15proc
  total103.3秒）。**a49 all50/50 UNSAT**＋lead pair R=U0\{0}もUNSAT
  （9,136 clauses、wall.93–2.25秒mean1.37）。Cross-engine sample：CP-SAT
  INFEASIBLE on k=0,2,3,25（他11 samples20秒UNKNOWN）、HiGHS infeasible on k=2。
  ⇒**FixedS0のこれらR42/R49を1つでも含む2coverはknown/unknownを問わず不存在**。
  Anchored completionからも、これらのR-sides経由のsingle exchange switchからも
  新2coverは得られない。FixedS0 scope、R-sideを持たないunrelated2covers・他base
  の交換は否定せず。DRAT/LRAT未export、new orbit/asymmetric発見やY0 E0解決ではない。
- Tracked `w37-a42-spread-exchange-round32-20261227`1.69MB README/REPORT/
  summary/exchange_results/partner_witness lists/known_containment_scan/
  residual caDiCaL logs/scripts。

## 4. DRAT target18全16,807 tuples — six-target machine-verified closureへ

Worker drat-a18-32（task-153）がtarget19 corrected encoder/runnerをtarget18へ
下方一般化。Fixed K8、x343 Skew0、y C12 m。A Z0 exact-one、B Σx=target−1=**17**、
C outside AMO/双方向含意、D C12¬(x∧y)、E redundant Σy=target−8=**10**。
**Controls37/37 OK**（52.26秒）：target18 fresh CardEnc bounds全10m、
x17 SAT vs16/18 UNSAT、y10 SAT vs9/11 UNSAT、joint accept(17,10) reject neighbors。
Target19/20/22/23/24 DIMACS byte regressions each5 samples一致、base A,C,D
targets18–24同一。Target24 idx7890 SAT decoded valid tracked verify_found、
tracked a24 witness forced projection equal。All16807 tuple/geometry audit OK
mismatch0。CNF totals vars84,698,737/base69,495,861、clauses611,751,499/
base205,193,024、x-card aux3692/clauses20722/top4035、y-card bound10
aux854..1156/clauses3182..4842。
- **Full run** 23:04:45→23:37:53 JST **elapsed1,988.18664秒（33.14分）**、
  12workers/chunk300/fresh pool57generations、rate8.45/s、verified16,807,bad0,
  missing0,SAT0,prooffail0,stderr0、no alerts/retry。Hard idx9219:
  solve17.2346秒/conf162,863/raw12,561,707B/xz2,647,160B/drat12.791秒。
  ```
    a18 ledger                       16,807 UNSAT_VERIFIED,drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      2,918.7584 (mean.1737,min.0322,max17.2346@9219)
    conflicts sum                    20,737,312 (mean1233.8497,min265,max162,863@9219)
    decisions/propagations/restarts  24,997,656 /5,620,365,868 /332,601
    proof trace lines                309,646,079 (add149,853,179/del159,792,900)
    raw/xz bytes                     2,987,919,130 /497,138,896
    drat-trim time sum               7,031.238秒 (mean.4184,min.181,max12.791@9219)
    drat_lemmas/core/res steps       149,869,986 /15,758,028 /622,050,065
    RAT core positive rows            0（全deletion_free additions-only）
  ```
- Integrity `summarize.py`31.07秒 checked16,807 bad0（全xz/raw SHA/size・
  deletion-free・additions・unexpected0）。Fresh deterministic sample**209/209
  VERIFIED bad0**25.1秒。Postaudit rows16807 all target18 metadata/paths/RAT0、
  CNF snapshot76/76一致、sorted ledger SHA2ad2a1e1…dedff8、raw5dc79c46…5b6407。
- **Six-target closure normalized partial a18–a23全100,842 tuple DRAT VERIFIED**：
  ```
    target  tuples  solve_s    conflicts   raw proof B       xz proof B      drat_s
    a18     16807   2918.7584  20,737,312  2,987,919,130     497,138,896     7031.238
    a19     16807   2652.9994  20,296,113  1,448,271,200     345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605     368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349     407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199     344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324     375,222,968     6560.811
    合計   100842   17937.6330 127,749,011 10,800,634,807  2,338,758,180   43194.850
  ```
  xz合計2,338,758,180B=2.178GiB、raw10,800,634,807B=10.059GiB。六target全row
  UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、0SAT/prooffail/missing。
  別実装C++ full再現＋全tuple独立DRAT二系統。Encoding/WLOG/checker trusted、
  Lean未形式化。Proof bodies a18約474MiB xzはintegrity後scratch削除、compact
  ledgers/hashes/sources/controls/reverifyのみtracked15.09MB。新 **K3552**、
  K3543/K3517更新。

## 5. AI・検証・容量

- AI round32両model成功：Muse exit0 **33.22秒・315語**、DeepSeek V4.1 Flash
  exit0 **69.30秒・235語**、raw tool callsなし・errorなし。Muse提案:
  orbit-exit a42 switches（まさにK3551のknown-orbit交換scan）、max-overlap
  third completions（K3550で実装）、fixedY0 trade-branching、DRAT a18
  canonical reuse。DeepSeek提案: trade-switch breaking containment scan、
  a42 trade orbit/containment atlas、8-line cores全completions third cores、
  orbit-cubed a18 DRAT。Scout verdict highest direct upside trade-switch、
  fresh structural twist intersection8 cores census—いずれも本roundで部分的に
  実行し、actual positiveはknown-orbit外3件・exact classification。新orbit/
  asymmetric/E0案は得られず。Tracked `w37-ai-scouting-round32-20261227`
  raw/answers/meta/READMEすべて保存（round31反省でcleanup前curate）。
- K3390/K3527/K3530/K3534/K3536/K3541/K3553/K3550/K3551 validation
  err0/warn0・artifacts欠落0。K3553 kind proposition/status proved、trust baseは
  K3536 computational global spread census。K3550/3551 kind computation/computed。
- Round32主成果：**restricted S0-contained trade完全分類 exact volumes42/49、
  a42 oriented1,029,000/unordered514,500・a49 oriented352,800/unordered176,400**、
  literal known10080外のvalid非B-fixed known-orbit covers3件取得・independent
  verify・known1428 walk hits、exchange R-sides anchored completion全UNSAT、
  DRAT a18完遂で六target100,842 tuples machine-verified closure。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
