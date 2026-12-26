# log: a18 trade全消去→一般下界a≥19 computational、非対称のみ標的のrandom297＋SAT11も全件既知orbit、固定Y0局所探索はE0なし・床E16構造 — 2026-12-26 round18

開始時 main 1e0554f676。round18新規は当初K3447–K3449としたが統合時originでK3447–K3449が他lane使用済み・max3453まで先行していたため **K3457–K3459** へ再採番。
**K3457**（a18 direct40/40＋compact75/75
INFEASIBLE→a18不存在computational・一般下界a≥19）、**K3458**（非対称のみを
標的としたrandom297 distinct・SAT11 distinct新explicit covers全件既知orbit/
非自明Aut）、**K3459**（固定Y0残差局所探索E0なし・観測最低E16 structured basin）。
既存 K3390・K3437・K3445 をa≥19で更新。teammate/AIはcommitせずrootが検証・curate。

## 1. K3457: a18 trade全40 direct＋75 compact INFEASIBLE→general lower a≥19

- tracked round9 pattern_bounds a18 allowed n2 nonpartial1..8 max8、partial n2=0
  a18既知INFEASIBLE35.306秒。K3445 H8正規化 P0=P1=N_r0=N_r1=1 five reps。
- worker a18-trade direct full400-line CP-SAT sizes18 disjoint kp=kn Int0..2、
  zp iffkp2、sumz=n2。40 cases:
  quick w1/45s parallel8→22 INF+18 UNKNOWN; long w2/240s parallel6 on18→
  16 INF+残2 UNKNOWN n7r23,n8r23; long w8/420s parallel2→両方INFEASIBLE
  n8r23 solve212.88秒conf234/br55090、n7r23 solve232.32秒conf294/br45701。
  **40/40 INFEASIBLE、timeout0、FOUND0**。wall range0.25–232.32秒median37.605。
- 独立compact Gamma-degree pattern: r∈{1,2,3}⁴ sum≤6 edge r_u+r_v≤4
  exact class counts、15 patterns×5reps=75 cases、n2≤8モデル内制約。
  **75/75 INFEASIBLE、solve_s0.178–13.909 median.522 sum123.05、timeout0**。
  両encoding全一致。独立SAT engine crosscheck/DRATなし。
- round9 partial a18 INF＋nonpartial全滅⇒**a18 trade不存在computational→一般下界
  a≥19 computational**（厳密組合せ下界a≥15不変）。未決一般a19..23、partial
  a20..23。a19未探索。新2cover/Y0非存在は意味しない。
- tracked `w37-a18-trade-round18-20261226`0.32MB README/REPORT/scripts/
  output results_summary/direct3 summaries/compact75 JSONs。

## 2. K3458: 非対称解のみを標的としたround18探索も既知orbitのみ

- K3446で新2coverは必然非対称と確定。worker asym-random18:
  randwalk2 rt/restart付き16threads完全未seed random100-line初期化。
  全生E0 rows298→**297 distinct valid2covers**（重複1のみ、cross-run0）。
  全件100lines/loads2/8-reg edges400。profiles **HA206/HB50/Y0type41**のみ、
  新profile0、Y0重なり12..40。direct literal known10080=0/known1428=0。
  spwalk target known10080 cap2M seed180300: **297/297 hit、0 miss**、
  steps min12 median9224 mean14078.1 p90 35942 max103407、terminal literal
  297/297 known10080（37はold1428にも）。Aut個別不要。
  主batch3×1536tasks×1s tenure8–12 cap.25 seeds190001/190501/190777で
  75+67+57=199 distinct。全21完了rtabu runs20,691 restarts中278 hit(1.34%)、
  43.64M accepted steps。bounded sample、既知orbit basinがrandomからも優勢。
- worker asym-sat18: randomized PySAT列挙 cadical153/glucose42/maplesat/
  maplecm等、既知pool block/phases/perm/shuffle。**11 distinct valid models**、
  profiles H_A8/H_B1/Y0type2、direct literal known1428/1621/10080=0。
  exact Aut line/coloured bip C complete: **order16×3、order4×8**、trivialAut0。
  walk known1428 hits **11/11** steps[4855,25699,31416,36477,37522,42732,
  81405,105252,126770,141829,150162]、overlapY0 21..35、terminal literal検証。
  CP-SAT random objective/feasibility48 attempts全UNKNOWN、XOR worker crashで
  未実行（non-evidence）。その他一部PySAT6 runs zero-model forced stop。
- Round14 random62→round18 random297＋SAT11、全て既知pseudo orbit移送・
  非自明Aut。非対称2cover非存在の証明ではなくbounded multi-method evidence。
- tracked `w37-asym-random-round18`3.44MB src/logs/out final_classified+
  results_summary/spwalk; `w37-asym-sat-round18`0.16MB src/logs/out/models/
  summary/results_summary/results.jsonl。

## 3. K3459: 固定Y0残差の未seed局所探索 E0なし・最低E16のstructured basin

- worker y0-new18: C/OpenMP固定100-of-300 free lines、E=Σ(load−2)²、
  O(1)swap delta、tabu tenure+aspiration/SA/greedy descent。selftest400k swaps
  full recompute一致、全best masks独立再検証（100distinct free/Y0非共有）。
- **tabu400tasks16threads約190秒**、25,847,104 accepted swaps、2599 taskCPU-s、
  **hits0 E=0 0、minE16**（6tasks）。best-E hist16:6,24:27,32:18,40:53等。
  tenure8–12/10–14 min16、他tenure min32..56、独立128×8s sweepも再現。
  SA64tasks×5s minE32 343M swaps、greedy descent4096 restarts minE64
  mean98.75（random starts mean523.9）。
- **全6 E16 states** loads{1:8,2:384,3:8}。load1点8個=tracked Y0 line103
  L103=[14,85,140,188,236,284,332,380]、load3点8個=Y0 line117
  H117=[16,86,143,200,208,265,322,372]、または逆（4 normal2 reversed）。
  D=L103∪H117は既知overlap2 free seed Zfree=M2(Y0)\Y0のdeficit support。
  6状態すべてstrict single-swap local minima bestΔE+10、Zfreeとのoverlap
  16,16,16,22,22,50（欠損support共有、Hamming近傍でない）。
- E24 27states loads{1:12,2:376,3:12}、2つはZfreeと98本共有=Zfree+2本の
  literal superset E24。tracked best-superset L1=24と整合。
- 未seed残差tabuはY0 lines103/117に沿うstructured low-energy basinへ吸引、
  観測floorE16。no-repair≤40 editsと整合仮説だが大域下限・非存在証明でない。
  round18 SAT再実行なし、固定Y0未解決。tracked `w37-y0-local-round18`1.15MB
  README/REPORT/results/ls.c/analyze/raw TSV。

## 4. AI・副次probe・容量

- AI round18: Muse成功77.23秒307語、DeepSeek plainは240秒でlength/retry
  ECONNRESET出力なし。提案: balanced semiregular SAT、cross-split、CEGAR等。
- balanced18: random transvection productsからC8点semiregular1989/47285元素
  全てline cycle1^2 2^3 8^49で両側free0、C4点semireg253元素line types
  1^8 4^98 or2^4 4^98で両側free0。50orbit C8/100orbit C4 balanced CP-SAT
  は前提不成立で未実行、calibrationなし。仮説slice未検証のhonest prerequisite
  negative。tracked化せずsmall scratchのみ。
- 新非対称2cover・固定Y0 disjoint解は未取得。a19..23 trade未探索。
- K3390/K3437/K3445/K3457/K3458/K3459 validate後commit/push、scratch/cache削除。
