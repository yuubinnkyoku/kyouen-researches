# log: full PSp(4,7) spread single orbit・exchange trade orbits・全exchange sidesのglobal anchored pullback→任意2cover非包含、K3553独立audit VALID、exchange trade vector span probe、DRAT a17 — 2026-12-28 round33

開始時HEAD=9b943901dc（origin同一）。Round33新規 **K3554**（five explicit
transvectionsがfull PSp(4,7) order138,297,600生成、tracked1176 spreads single
orbit、ordered/unordered exchange trade orbits、全1,381,800 ordered sidesを
fixedS0 anchored UNSAT R-sidesへpullback→如何なる2coverも任意exchange tradeの
両側を含まない）。独立auditorが **K3553 VALID**・model-free direct geometry
fixedR exactly3等の補強。AI提案からexchange trade vectorのkernel span probeを
追加実行（結果下記）。DRAT target17全16,807完遂（結果下記）。
K3390/K3551/K3553/K3536等をround33知見で更新。Teammateはcommitせずrootが検証・curate。

## 1. K3554: **Full PSp(4,7) orbits of spreads/trades & global exchange-side noncontainment**

### Group order: five explicit transvections generate full PSp(4,7) line action

Worker spread-orbits33がclean-room W(3,7)をtracked wplaneとexact一致確認。
Five symplectic transvections `t_v(x)=x+B(x,v)v`, v=e1,e2,e3,e4,(1,1,0,0)：
各raw B全79,800 point pairs保存・全line-pair incidence保存・400 lines permutation
がtracked round30 transvection_tablesとentry毎一致。SymPy Schreier-Simsで
5 line permutations生成群のexact order **138,297,600**。
`|PSp(4,7)|=|Sp(4,7)|/2=276,595,200/2=138,297,600`に一致⇒**生成群=full
PSp(4,7) line action**。単なる小部分群でないので下記orbitsはfull PSp orbits。
Rootも同じgeneratorsで独立orbit計算しordered counts一致。

### Spread orbits

Each generatorが1176 tracked spreadsをbijectionとして保存。PSp作用下：
**spread orbits 1個・size1176**（index8起点BFS全到達、depth hist
0:1,1:5,2:15,3:40,4:98,5:212,6:361,7:346,8:93,9:5）。
Orbit-stabilizer：PSp stabilizer order **117,600**、Sp preimage **235,200**。
Tracked全1176 spreadsが単一対称orbit。

### Ordered/unordered exchange trade orbits

Ordered spread pair(U,V)をoriented trade `(R,A)=(U\D,V\D)`へ。
- **a42**（D8）：ordered1,029,000は**3 orbits `[411,600,411,600,205,800]`**。
  Reps `(0,2),(0,4),(0,1)`、G内stabilizers `336,336,672`。
  FixedS0 slice partner counts `350,350,175`（sum875）。
- **a49**（D1）：ordered352,800は**1 orbit352,800**、rep(0,25)、stabilizer392、
  fixedS0 slice300。
- **Unordered side-pair trades**：各ordered orbit self-transpose。
  a42 **3 orbits `[205,800,205,800,102,900]`**（sum514,500）、
  a49 **1 orbit176,400**（sum176,400）。
Root `w37-trade-orbits-round33-20261227/root_group_orbits.py/json/out`とworker
`w37-spread-orbits-round33-20261227/`（README/REPORT/results summary/orbit_results/
scripts）が一致。

### Global pullback to fixedS0 anchors

Each tracked spread Uにつきexplicit permutation `g_U` with `g_U(U)=S0=index8`を
BFS generator積の逆から構成。400 lines bijection・incidence/covers保存・全1176
で検証。全ordered exchange pairs **1,381,800**のside `U\D`を
`g_U(U\D)=S0\g_U(D)=S0∩g_U(V)`へ写像。size8or1なので必ずfixedS0の
anchored R42（350種）or R49（50種）に一致。
- a42：1,029,000/1,029,000 sides mapped、distinct anchors350/350全hit。
  Hit multiplicity `{2352:175,3528:175}`（sum1,029,000）。
- a49：352,800/352,800 sides mapped、distinct anchors50/50全hit、
  each anchor7056（sum352,800）。
K3551のanchored residual result filesをcrosscheck：350 R42 sets=全anchors
statusUNSAT、50 R49 sets=全anchors UNSAT、一致。

### Corollary: **No 2cover contains either side of ANY restricted a42/a49 trade**

任意の100-line2cover C（literal known、known-orbit nonB、unknown問わず）が
exchange tradeの側Lを含むと仮定。Lは或るtracked spread U'の`U'\D'`。
g_{U'}で移すとg(C)はsymplectic collineation像でvalid2cover、かつanchored R side
g(L)を含む。K3551 anchored residual CaDiCaL195 exact UNSATと矛盾。
Ordered pairs全iterateしているので逆向き・両side同様。
⇒ **如何なる100-line2coverも、任意のtracked-spread pair由来restricted a42/a49
exchange tradeのどちら側も含まない**。Exchange sideを含むcoverからの
single trade switch `C−R+A`/逆、Rをanchorとするcompletionは全2coversについて
不可能。FixedS0 all875/300 common.verify indecomposable＋PSp transitivity pullback
で全exchange trades conformal indecomposableも従う。
Known-orbit containment0（K3551）は当然subsumed。Unrelated2coversでexchange
sideを含まないものは否定せず、新2cover発見なし。Trust base：group/orbits/pullback
はfinite exact computation、最終noncontainmentはK3551 solver exact UNSAT statuses
（DRAT未export）に依拠、Lean formal proofなし。

## 2. K3553 independent adversarial audit: **VALID**, model-free fixedR exactly3等

Worker audit-exchange33がK3553 line-by-line精査・独立clean-room census・
fixedR model-free exact cover等を実施し **VALID, no gap/counterexample**。
- Proof sound：R⊂S0⇒incR∈{0,1},supp8a。Equal incidence⇒suppA=suppRかつ
  Aの任意line交差は点load≥2で不可能→**Aは自動的にpartial spread**（仮定より強い）。
  D=S0\Rがcomplement被覆、A-D skew、V=A∪D50-line isotropic spread、
  V∩S0=D、V≠S0。K3536より|D|=1or8⇒a49/42、a50はdisjoint pair0で不能。
  Converse valid。
- Independent census：clean-room wplane（=quotient geometry）でpack1176
  再検証、全1,029,000 a42＋352,800 a49 ordered exchangesを直接構築し
  partial/equal-incidence確認。All counts/root JSON field-by-field一致。
  Explicit a49 U0,V25,line0 tracked common.verify再実行 ok/hist{0:8,1:392}/
  edges392/component[49,49]/indecomposable。
- Fixed R=T42 canonical：
  1. **model-free/histogram-free direct geometry exact cover**：336点support内に
     完全に含まれる126候補isotropic linesからのexact coverを150 DFS nodesで
     全列挙し**exactly3 solutions**、tracked `V\S0` for V=2,4,13と一致、
     common.verify valid。
  2. Own direct point-line-incidence CP-SAT second engine：OPTIMAL same3。
  3. Tracked fixed-y=T CP-SAT artifact：OPTIMAL,total3,extras0、seeds1..8
     same、fresh seed37 rerun verbatim staged script same3/1852branches、
     own F49 revalidation all384eq×8dirs。
  4. Extra boundary direct-geometry CP-SAT no extras：a42 fixedR multiplicity2
     class → exactly2 predicted tracked sides、explicit a49 R→exactly6
     predicted V∈{25,49,75,100,125,126}。
- Non-blocking packaging caveat：tracked round32 worker scripts
  `cpsat_enum.py`等は旧scratch深さを仮定し直接trackedから実行するとROOT解決
  失敗。Auditorがverbatim copyを正しい深さに置き再実行成功。Root
  `root_exchange_census.py`は直接実行成功。数学的gapでない。
- Tracked `w37-audit-exchange-round33-20261227`133KB README/REPORT/results/
  scripts。K3553 artifacts/evidence更新。

## 3. Exchange trade vectorのkernel/lattice span probe

Worker kernel-circuits33（AI DeepSeek round33#1のcheap first step）。
Tracked N.npy/H.npy sha、H=N^T N exact、shape400×400 row/col sums8 nonzeros3200。
- Incidence rank：p=2,3,5,7,11,13,1000003,1000033,1000037,998244353
  **全て225**、kernel dim175。SVD rank225 gap3.7417 vs1.285×10−14。
- Signed exchange vector `v=1_R−1_A=1_U−1_V∈{−1,0,1}^400,Nv=0`。
  **F2** tracked partner exchanges1175 pairs/oriented2350 scalar bitset：
  rank**175=kernel dim175 full**、oriented2058で到達（rootもglobal
  oriented1,381,800でrank175独立確認）。**F3,F5,F13,F257**：unoriented1030
  pairs/oriented2060で各prime rank**175 full**、pair1029到達。Modular rank
  lower175⇒Q上rank≥175、kernel_Q dim175⇒**span_Q full kernel175**。
  F2ではN1_C=2·1=0よりknown10080 masks全てkernel、よって全てexchange span内
  （rootも実確認）。
- **F7例外**：全690,900 unordered pairs/oriented1,381,800を完全stream。
  First5000 pairs scalar RREF basis rank**140**（checkpoints
  100:72,250:114,500:133,1000:139,1029:140以降plateau）。全stream residual
  nonzero **0**、float err0→**rank_F7 exactly140**、kernel175にcodim**35**。
- **F7 dual w**：saved RREF140×400のnull functional、support**25**、
  `B w=0 mod7`。全tracked spread Uで`w·1_U≡3 mod7`、exchange vectorは差なので
  直交。Tracked K3430 `D[0]`（+1:77,−1:77,0:246）に対し`w·D[0]≡4 mod7`。
  Known10080 first-mask diffs **10079/10080がF7 exchange span外**（差0のみin）。
  Tracked K3430 D rows1620件もF7 rank175だが**1620/1620全てspan外**。
- **整数lattice**：`L_ex=row_Z(V_ex)⊊K_Z=ker_Z(N)` strict、rank175。
  mod7 codim35より`dim_F7((K_Z/L_ex)⊗F7)=35`⇒**7^35|[K_Z:L_ex]**。
  Mod2,3,5,13,257 full ranks⇒これらprimeはindexを割らない。Exact SNF/indexは
  未計算。Tracked D[0]はexchange tradesの整数線形結合でないexplicit integer
  trade（既知tracked tradeで新規ではない）。Linear/lattice spanの結果であり
  非負/conformal生成、新circuit/trade/cover、F7 invariantによるcover非存在は
  主張しない。Tracked `w37-kernel-circuits-round33-20261227`104KB
  REPORT/README/results(summary,f2,odd,p7,rank,dual)/scripts。**K3555**新規。

## 4. DRAT target17全16,807 tuples — seven-target closureへ

Worker drat-a17-33（task-158）がcorrected target18 encoder/runnerをtarget17へ
下方一般化。FixedK8,x343 Skew0,y C12 m。A Z0 exact-one、B Σx=target−1=**16**、
C outside AMO/双方向含意、D C12¬(x∧y)、E redundant Σy=target−8=**9**。
**Controls52/52 OK**（75.8秒）：target17 fresh mtotalizer bounds全10m、x16 SAT
vs15/17 UNSAT、y9 SAT vs8/10 UNSAT、joint accept(16,9) reject neighbors。
Target18 DIMACS tracked round32、target19 round31、target23/24 round27、target22
round28、target20 round29 exact regressions、base A,C,D targets17–24同一。
Target24 idx7890 SAT decoded valid tracked verify_found、tracked a24 witness
forced projection equal。All16807 tuple/geometry audit OK mismatch0。
CNF totals vars84,698,737/base69,495,861、clauses611,688,613/base205,193,024、
x-card aux3692/clauses20722/top4035、y-card bound9 aux854..1156。
- **Full run** 23:49:39→00:20:48 JST **elapsed1,868.62982秒（31.14分）**、
  12workers/chunk300/fresh pool57generations、rate8.99/s、verified16,807,bad0,
  missing0,SAT0,prooffail0,stderr0,alerts/retry0。Hard idx9219:
  solve12.1595秒/conf106,658/raw8,167,652B/xz1,716,544B/drat7.123秒。
  ```
    a17 ledger                       16,807 UNSAT_VERIFIED,drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      2,758.9927 (mean.1642,min.032,max12.1595@9219)
    conflicts sum                    19,955,542 (mean1187.3352,min272,max106,658@9219)
    decisions/propagations/restarts  24,404,261 /5,400,031,995 /441,697
    proof trace lines                317,739,361 (add149,563,109/del168,176,252)
    raw/xz bytes                     2,886,369,604 /472,440,532
    drat-trim time sum               6,751.352秒 (mean.4017,min.153,max7.123@9219)
    drat_lemmas/core/res steps       149,579,916 /15,183,142 /601,817,552
    RAT core positive rows            0（全deletion_free additions-only）
  ```
- Integrity `summarize.py`33.13秒 checked16,807 bad0。Fresh deterministic
  sample**205/205 VERIFIED bad0**22.05秒。Postaudit rows16807 target17
  metadata/paths/RAT0、CNF snapshot76/76一致、sorted SHA1a8746cc…f2ccb7、
  raw785c8695…a83282。Render templateの`%05d`書式bug一度発生→escape修正後
  00:23:27にREADME/REPORT再生成・errlog0。No proof failure。
- **Seven-target closure normalized partial a17–a23全117,649 tuple DRAT VERIFIED**：
  ```
    target  tuples  solve_s    conflicts   raw proof B       xz proof B      drat_s
    a17     16807   2758.9927  19,955,542  2,886,369,604     472,440,532     6751.352
    a18     16807   2918.7584  20,737,312  2,987,919,130     497,138,896     7031.238
    a19     16807   2652.9994  20,296,113  1,448,271,200     345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605     368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349     407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199     344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324     375,222,968     6560.811
    合計   117649   20696.6257 147,704,553 13,687,004,411  2,811,198,712   49946.202
  ```
  xz合計2,811,198,712B=2.618GiB、raw13,687,004,411B=12.747GiB。七target全row
  UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、0SAT/prooffail/missing。
  別実装C++ full再現＋全tuple独立DRAT二系統。Encoding/WLOG/checker trusted、
  Lean未形式化。Proof bodies a17約451MiB xzはintegrity後scratch削除、compact
  ledgers/hashes/sources/controls/reverifyのみtracked15.17MB。新 **K3556**、
  K3552/K3517更新。

## 5. AI・検証・容量

- AI round33両model成功：Muse exit0 **31.16秒・288語**、DeepSeek V4.1 Flash
  exit0 **70.42秒・283語**、raw tool callsなし・error0。Muse提案:
  intersection-graph partition of49,069 covers、stabilizer audit exceptional
  covers、R–A incidence/perp-D classification of trades、DRAT-core mining a17。
  DeepSeek提案: general line-trade circuits ker_Z(A) span probe（本roundで
  一部実行）、Schreier closure from3 nonB
  completions（原理的に既知orbit内、新coverなし）、mod-p dual fixedY0
  absence（既存modular consistencyと同方向）、MUS templates a17。
  Scout ranking：DeepSeek#2 Schreier closure+Muse#2 stabilizerは既知orbitの
  飽和確認でorbit-exit witnessでない、DeepSeek#1 kernel circuitsが最も新規、
  Muse#3 R–A type census、mod-p dualはsoundだが弱い。Round33実成果K3554は
  spread-orbits workerから、AI提案のkernel probeを追加起動。
  Tracked `w37-ai-scouting-round33-20261227` raw/answers/meta/README全て保存。
- K3390/K3430/K3517/K3536/K3551/K3552/K3553/K3554/K3555/K3556 validation
  err0/warn0・artifacts欠落0。K3554 kind computation/computed、K3555
  computation/computed、K3556 verification/verified、K3553 proposition/proved
  independent audit VALID。
- Round33主成果：**full PSp group order138,297,600・spreads single orbit1176・
  trade orbits（ordered a42 3/a49 1、unordered a42 3/a49 1）・全1,381,800 sides
  anchored pullback→global exchange-side noncontainment**、K3553独立VALID
  audit、exchange vector span F2/F3/F5/F13/F257/Q full vs F7 rank140 codim35
  & strict lattice7^35 index divisor、DRAT a17完遂で七target117,649 tuples
  machine-verified closure。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
