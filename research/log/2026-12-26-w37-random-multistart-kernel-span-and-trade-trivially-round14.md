# log: 未seed random multistartで新explicit2covers 62個（全件既知orbit）、incidence kernel rank225/dim175を既知差分が全張、trade適用・triple parity・他symmetry・Y0 SAT負 — 2026-12-26 round14

開始時 main e96edebbc5 クリーン。round14新規は当初K3421–K3423としたが統合時originでK3421が他laneに使用済み・max3421まで先行していたため **K3425–K3427** へ再採番。
**K3425**（incidence kernel rank225 /
dim175・既知差分span full）、**K3426**（完全未seed random multistartの新explicit
62個全件既知orbit、SAT外モデル8個も既知orbit）、**K3427**（大trade適用端点のみ・
triple parity488 eligible全滅・他対称群order3/6 INFEASIBLE,R UNKNOWN・固定Y0 SAT
10分timeout）。teammate/AIはcommitせずrootが独立検証・curate。

## 1. K3425: 線形trade空間は既知orbit差分で尽きる

- rootがW(3,7)400×400 incidence matrix Aと明示1621有効2covers差分D(1620×400)
  をp=2,3,5,7,11,13,1000003でmodular rank計算。
- 全素数で rankA=225、kernel dim175、rankD=175、AD^T=0、stacked nullity−rankD=0。
- 厳密lift: modp rankA225→整数225 minor det≠0→rank_Q A≥225。D175整数rowsが
  modp rank175→Q上独立かつkernel→dimker_Q≥175→rank_Q=225/dim175。Dはker_Q基底。
- **既知1621差分tradeの有理spanはincidence右kernel全体**。Muse round14 isotypic
  complement K/S=0。整数ラティス指数や非線形新2cover非存在は別。
- tracked `w37-incidence-kernel-round14-20261226` 約16KB README/json/log。

## 2. K3426: 完全未seed random multistartから新explicit62個、但し全件既知orbit

- worker m2-randomがtarck `randwalk.c` を改変し、完全random100直線初期化から
  tabu/SAを16threads実行（既知cover seedなし）。
  ```
    run             tasks  E0 hit tasks  raw E0 rows  distinct valid
    tabu pilot       32        2            4             3
    tabu sweep1      96       36           59            48
    sweep2 tabu v1   32        8           92             9
    SA pilot         32        2            5             2
    total           192       48(25%)       160           62
  ```
  tabu task hit46/160=28.75%、SA2/32=6.25%。pilot tabu初hit2.087秒、sweep1
  first0.016..11.953秒median4.227、SA1.442秒。raw行は同一mask再訪含む。
- 重複除去後 **62 distinct valid2covers**（100相異なる直線・400点loads2独立検証）。
  direct known1428=0,inrepaired186=0。profiles **H_A44・H_B8・Y0type10**、新profile0、
  ovY015..37 none0/100。
- **62/62 random Sp transvection walkがfixed1428 maskに命中** budget20M、
  step min1102 median72313 mean98494 max358081、terminal masks62/62既知1428再検証、
  57 distinct terminals。全件既知pseudo-involution orbit移送、共役自明でない
  stabilizer保持→非対称2coverでない。walk-resistant/新orbit0。
- rootは途中51 hitsを独立parse profile H_A35/H_B8/Y0type8、51/51 Sp hit
  (min186..max580200)確認。NetworkX full enumerationで最初のhit `02a02056...`
  Aut order4（identity+非自明3）非自明、既知orbit移送と整合。最終62はsweep2/SA
  追加分を含む。
- 示唆: seedを全く与えなくてもE0到達は容易（25% task hit）だが観測basinは全て
  既知pseudo orbit。bounded heuristicでE0全数/新orbit非存在の証明ではない。
- **SAT outside enumeration** worker sat-outside: root round13 exact2of8 CNF+
  explicit1621全no-good、14 launch中3 build失敗、effective11 solvers
  （cadical195x?/300/153,glucose42/4）を約8分。7 workersがモデル生成、
  **8 distinct valid2covers outside1621**（全件H_A、100lines loads2、pool非member、
  root round13 model0と別mask）。全8 random Sp walk既知1428命中step
  `[90724,216126,15844,18496,240064,106011,224591,112663]` budget20M。
  exact Aut both graphs tracked ir_aut_m2.c: **8/8 order4 complete**（line/bip一致）。
  全件既知pseudo orbit移送・非自明stabilizer、非対称2cover0。timeout有界。
- tracked `w37-m2-random-round14-20261226`184KB＋root aut/satY0log、
  `w37-m2-sat-outside-round14-20261226`106KB results/aut/summary/REPORT。

## 3. K3427: trade適用・triple parity・他対称群・固定Y0 SATの有限負

- **282,813大trade×1621pool適用** worker m2-tradeapply:
  282,813 tradesはA-A17,205＋A-B265,608差から再生成bijection重複0、sizes44..95。
  916,879,746 directed binary checks→**forward hits282,813・reverse282,813・
  total565,626=各tradeちょうど2 endpointsのみ**、outside0、E7へ0、他cover適用0。
  transitions A→A34,410,A→B265,608,B→A265,608。独立direct400bit bruteが同一
  event集合再現。pairwise-difference tradeは既知pool内で自明端点以外に一切使えない。
  tracked `w37-m2-tradeapply-round14-20261226`4.48MB。
- **triple parity non対称m4** worker triple-parity:
  explicit trivial-stabilizer m4 covers1962（164+1646+136+16検証）を使用。
  r_p=|A∩B atp|、r=0/r4不適格。asym-asym C(1962,2)=1,923,741 pairs→eligible
  **28のみ**（全gen2 trivial内）。28全件CモデルCP-SAT INFEASIBLE≤0.006s、
  CaDiCaL153/Glucose42 28/28 UNSAT、HiGHS LP28/28 infeasible。
  optional asym×other explicit40992-1962=39,030→76,576,860 pairs、eligible **460**、
  CP-SAT460/460 INFEASIBLE≤0.028s、2SAT/LPも460全滅。
  合計78,500,601 pairs with≥1 asym、eligible488、positives0。H=A△B△C新2cover0。
  tracked `w37-triple-parity-m4-round14-20261226`1.83MB final_summary等。
- **他のsymplectic対角元不変2covers** worker other-sym:
  D(a,b)=diag(a,b,a^-1,b^-1)全36→projective18→line-orbit partitions identity+9。
  order4対角なし(-1非平方)。order3 4 partitions・order6 4 partitionsのexact
  feasibility CP-SAT8workersは**全8 INFEASIBLE**（0.002..0.44秒、独立DRAT未確認）。
  R=diag(1,-1,1,-1) order2、232 orbits={1:64,2:168}, fixed points16→
  10/45/120秒UNKNOWN0sol、defect incumbent62 bound0。R SAT totalizer22712vars
  77772clausesはwrap時中断。baseline known1428全件B_pseudo不変、9非自明対角元の
  いずれにも不変でないcoverは1428中0。Rは未決、新有効witnessなし。
  tracked `w37-other-sym-round14-20261226`86KB。
- **固定Y0残差SAT（root）**: Y0除外300vars、各点6本からexact2本=10,400節を
  CaDiCaL195で直接solve。約10分モデルなしで停止（UNKNOWN、非存在証明でない）。
  root log tracked m2-random/root/sat_y0.log。固定Y0未解決。
- AI round14: Muse58.04秒287語、DeepSeek plain192.87秒251語、両方初回回答。
  提案:他の対称群/hemisystem、isotypic complement、固定Y0 SAT with DRAT、
  integer trade lattice/coding、Y0-disjoint SAT。K3425でisotypic complement0、
  K3427で他対称群部分的負、Y0 SAT timeout、kernel span判明。整数ラティスSNF/LLL
  未実行。tracked `w37-ai-scouting-round14-20261226`。

## 4. 状態・次

- 正の新規: 完全未seed random起点から62個の新explicit有効2coversを構成、SATも
  8個の外部explicit existing-orbit covers。しかしどちらも新orbit/非対称2cover0。
  incidence kernel rank225/dim175を既知差分spanが全張する線形構造を確定。
- 未決: 新しい2cover orbit・非対称2cover・固定Y0・a16..23trade。非対称m4 1962個は不変。
  random多起点でも既知orbit海のみという経験的証拠が蓄積。次は整数trade lattice
  指数/低weight整数kernelや別群・非線形構成が候補。
- K3425,K3426,K3427新規、targeted validate後commit/push。scratch/cache削除。
