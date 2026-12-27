# log: Round40 anchored-C4全区間 completionへH-orbit-blocking ALLSAT — baseline87 orbits raw12,132＋新4 H-orbits classified O6×3,O1×1＝**91 distinct H-orbits・12,708 raw known**（conditional37,296の34.073%）。Naive/CP-SATは遅く、4th new orbitでsat stall・UNSAT未達。DRAT a10十四target235,298 — 2026-12-28 round40

開始時HEAD=947d143d03（origin同一）。Round39 K3578でC4-free branch消滅、
残る唯一のcompleteness routeは固定C4 anchorの全completion enumeration（既知六
軌道conditional known target37,296）。Round40はH=order144 full symmetryで
**whole-orbit blocking incremental CDCL AllSAT**を実装。Baseline118→87 H-orbits
raw12,132を再構成・preblock、さらに **new H-orbits 4個（raw576）を発見・陽性
分類**：c4sat main O6×3（steps9802/22692/18436）、independent c4canon O1×1
（step3306）。合計**91 distinct H-orbits・12,708 raw completions**をexactに
accounting、全体conditional targetの**34.073%**、全て既知六軌道内。
4th new orbit発見後のCDCLは>1511秒0model、CP-SAT fleetも24 unique/~7770秒と
極めて遅く、**UNSAT・exact total37296・outside witness・completenessは未達**。
DRAT target10完遂、14target a10–a23全235,298 tuples machine-verified。
新規 **K3581,K3580**、既存 **K3517,K3571,K3576,K3577** 更新。
AI round40はprovider free usage limitでboth models失敗（提案なし、scout独自
fallback orbit-blockingを記録）。Teammate commitせずrootが検証・curate。

注：新規orbit-blocking項目は当初K3579と仮採番したがoriginに別レーンK3579-d8-slice-lawが追加済みだったため、本lane項目を**K3581**へ再採番し自身のrelation/log参照を更新。K3580は一意、既存main番号不変更。

## 1. K3581: H-orbit-blocking ALLSAT partial — 91 orbits・12,708 raw known

Workers c4-sat-enum40（task-191）＋c4-canon40（task-192）＋c4-cpsat40
（task-193）independent bounded attempts。

### Pure anchored-C4 residual exact-cover CNF

Anchor [0,7,329,16]、372 candidatesから96本、point demands `{0:4,1:24,2:372}`、
各line8points。Round39 K3578で全2coverはC4含むのでC4-free clause不要。
No symmetry-breaking clauses。
**372 variables・20,712 clauses**：demand1 24点 at-most1 pair504＋at-least1
24、demand2 372点 at-most2 triple17,376＋omission at-least2 2,808。
SHA256 `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd`、
381,906B。Round39 c4sym residual.cnfとhash一致、independent rebuild。
Y0 residual96 varsが全clause充足。

### H whole-orbit blocking algorithm（sound/complete）

K3576 explicit H order144 on372 candidates（Hcand_144x372.u16）。Model xは
ちょうど96 vars選択。全h∈Hでdistinct images h·xを生成（orbit size|144/stab|）。
各distinct imageへblocking clause `∨_{v∈h·x} ¬z_v`を追加。Any other modelも
exactly96 positive varsなので、image全部をpositiveに含むなら同一modelに限る。
⇒1 modelでH-orbit全体をexact block。Repeat until UNSATなら全H-orbit網羅、
raw total=Σorbit sizes=Σ144/|Stab_H|。途中停止では発見orbit unionのraw weightは
exactだがtotalではない。

### Baseline87 H-orbits再検証・preblock

Tracked118 baseline→per-emitted orbit sizes144:113,72:4,36:1、stabilizer orders
1:113,2:4,4:1、**87 distinct H-orbits**（63once,17twice,7thrice）、distinct
orbit sizes82×144,4×72,1×36、raw union
`82*144+4*72+36=11,808+288+36=12,132`。All12,132 members geometry-validated。
H closure全144×144 products/inverse/incidence/demand independently rechecked。
Preblock12,132 clauses~6秒。

### Plain block-one-modelは即stall・Orbit-blocking initial burst

- Plain incremental raw block：Y0 phase hint first model0.002秒。Second raw
  modelはCaDiCaL195 none/y0・Glucose42 none/y0すべて25秒hard timeoutで出ず。
  None-phase runs0models25秒。CaDiCaL300/Glucose42/MapleChrono/MergeSat3 with
  baseline preblock90秒each0newmodels。20×10k-conflict limited restarts0models。
  ⇒plain block-one不可、orbit-block必要。
- c4-sat-enum40 orbit-block main run：PySAT CaDiCaL195, use_timer,Y0 phases,
  baseline87preblock、started06:09:03。
  ```
    new orbit idx solve_s elapsed_cumulative size/stab raw_cumulative overlapY0 spwalk
    0             5.0583       11.318s        144/1       12,276          66      O6 hit9,802
    1             8.6993       20.099s        144/1       12,420          54      O6 hit22,692
    2            13.1567       33.318s        144/1       12,564          54      O6 hit18,436
  ```
  All valid/distinct。At33.318s rates0.090new orbits/s,12.96 new raw/s,
  377.06 accounted raw/s。**4th new orbitは>1,511秒wall（~1,200秒CPU）>
  1M conflictsで0model**、06:35 deadline kill。Full wall~1,572秒で3orbits432 raw。
  Tracked spwalk max_steps3M：全3/3 positive known **O6**、miss0、popcount100。
  c4sat full result checkpoint `status RUNNING` kill mid solve、summary_final
  `BOUNDED_PARTIAL_STOPPED_AT_DEADLINE`、UNSAT未取得。
- Independent c4-canon40：residual/H independently validate、orbit_sat.py sound
  implementation。Emitted **3 H-orbits** all size144/stab1、solve times
  **0.000→97.245→975.073秒**、4th>15分0model kill。Finalize baseline membership：
  - emitted idx0 hex`31091180…010181`はbaseline orbit index117（baseline重複）、
    overlapY0=41。
  - emitted idx2 hex`31112180…010181`はbaseline orbit index82（重複）、overlap41。
  - **emitted idx1 hex
    `308855008842b0441a4042224192c090409280cc24068241429090a8101889248184a0134095050180a41240404081010481`
    はbaseline87外のgenuinely new H-orbit**、overlapY0=39、size144/stab1。
    Root依頼でc4sat tracked spwalk classify：**O1、hit step3,306、miss0**。
    Hexはc4sat O6×3と異なり、PSp label O1≠O6なのでdisjoint H-orbit確定。

### Combined exact partial accounting・CP-SAT negative

```
  component                       distinct H-orbits    raw completions
  baseline118 union (K3576)                  87              12,132
  c4sat main new O6 orbits                    3                 432
  c4canon new O1 orbit                        1                 144
  合計                                       91              12,708
```
**91 distinct H-orbits・12,708 raw completions**は全て既知六軌道member
（baseline known、c4sat3 O6、c4canon1 O1）。Conditional known target37,296に
対し **12,708/37,296=34.073%**。Remaining raw **24,588**、全てsize144仮定なら
最低172 H-orbits残（nonfree small orbitsあり得る）。Observed raw total決して
target超過せず、miss/outside/asymmetric witness0。Orbit-blocking algorithmの
soundnessは示されたが**UNSAT未取得なのでexhaustive count/completenessでない**。

CP-SAT alternative（c4-cpsat40）：Fix Y0 hint→OPTIMAL.013秒一致。Completed22
single-worker runs total970.417秒 yielded7 distinct models；separate8-run fleet
each~850秒kill gave17 new→combined **24 unique valid models**（Y0＋23nonY0）、
total approx7,770秒computeでunique rate~0.0031/s。Best sustained run5models/
~677秒~0.0074/s。All nonempty free runs ended FEASIBLE time limit, never OPTIMAL。
Important trap：OR-Tools `enumerate_all_solutions=True` with8workers repeated
identical Y0 six times in5.064秒, branches0→**countingにunsound**、excluded。
Variants fixed order/reverse/presolve/linearization/hint/portfolio etc全て遅い。
No excess/outside、bounded negative efficiency。

### 次の課題

Phase-seeded single incremental CDCL orbit-blockingはinitial burst後stall。
Portfolioで発見orbitを共有しblock伝播、full-H canonical augmentation、
exact #SAT/model counter、learned clauses共有、partial assignment symmetry
breaking等が考えられる。Current record exact known union12708はverified progress
だがtotal未達。Tracked `w37-c4-sat-enum-round40-20261227`~448KB REPORT/
summary_final/CNF/meta/orbit TSVs/result/classify/probes、
`w37-c4-canon-round40-20261227`~33KB REPORT/summary/orbit_solutions/logs/scripts、
`w37-c4-cpsat-round40-20261227`~71KB REPORT/results/union audit/models/scripts。
K3581新規、K3571/K3576 relation更新。

## 2. K3580: DRAT target10→十四target a10–a23全235,298 tuples machine-verified

Worker drat-a10-40（task-190）。Corrected target11 encoderを下方一般化、
x sum=a−1=**9** over343 Skew0、y sum=a−8=**2** over C12 m、A–E同一。
Controls **157/157 OK**423.46秒：target10 fresh mtotalizer all10m、x9 SAT
vs8/10 UNSAT、y2 SAT vs1/3 UNSAT、joint(9,2) accept neighbors reject、
65 DIMACS byte regressions target11 vs round39,12 round38,13..24 tracked、
semantic regressions target11..18、x blocks target10..18 pairwise differ36/36、
target24 idx7890 SAT decoded tracked verify_found、tracked a24 witness equal。
All16807 tuple/geometry audit OK mismatch0。
- **Full run** PID18044 **05:58:22→06:34:27 JST elapsed2,165.86152秒（36.10分）**、
  12workers/chunk300/fresh pools57generations、throughput7.76/s（同時刻の
  orbit-blocking/CP-SAT CPU負荷を含むelapsed）、verified16,807,bad0,missing0,
  SAT0,prooffail0,stderr0、alerts/incomplete/retry0。
- 全16,807 **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0**、
  0SAT/0fail/0missing、全deletion_free additions-only。
  ```
    solve_s sum                 336.8719 (mean.0200,median.0157,max.3707@idx11907)
    conflicts sum               814,353 (mean48.4532,max196@idx5926)
    decisions/propagations      942,605 /282,543,319 restarts1,097
    proof lines                 39,661,406（add29,617,633/del10,043,773）
    raw/xz bytes                289,170,662 /59,546,956（56.79MiB）
    drat-trim sum               8,804.1744秒 (mean.5238,max1.799@idx8718)
    drat lemmas/core/res steps  29,634,440 /678,772 /44,030,612
    RATcore positive rows       0
  ```
  Slowest solve idx11907(m104) .3707秒/conf95/drat.4360秒/xz3040B。
  Largest xz idx12953 7924B/conf95/solve.0199秒。Longest drat idx8718
  1.7990秒/xz3056B。Integrity summarize76.14秒 checked16,807 bad0。
  Fresh sample **219/219 VERIFIED bad0**18.39秒。Postaudit16,807 rows target10/
  metadata/RAT0、CNF snapshot76/76。Sorted SHA
  `8bcef837e90b4d7ac9428871d3073873caed01c80c979124a10d775002a635d8`、
  completion order SHA `87244f2b6c06d9a720de702bffbd279aa889379b320f3c6ed6a0d5dc875320ce`。
- **十四target a10–a23全235,298 tuples**：
  ```
    a10 16807 solve336.8719 conf814,353 raw289,170,662 xz59,546,956 drat8804.174
    a11 16807      636.8149   2,716,196   424,711,988   88,012,780     7541.403
    a12 16807     1695.9703   8,563,295 1,573,749,803  252,320,120     8863.923
    a13 16807     3252.3752  16,660,407 2,383,911,840  393,947,064     8409.559
    a14 16807     3375.8117  18,720,869 2,606,036,182  432,116,236     8731.552
    a15 16807     2976.8191  19,033,087 2,702,592,831  443,269,392     7276.851
    a16 16807     3008.1296  20,305,369 2,871,770,839  473,372,776     7230.678
    a17 16807     2758.9927  19,955,542 2,886,369,604  472,440,532     6751.352
    a18 16807     2918.7584  20,737,312 2,987,919,130  497,138,896     7031.238
    a19 16807     2652.9994  20,296,113 1,448,271,200  345,981,804     6300.942
    a20 16807     2841.9577  21,360,461 1,552,777,605  368,503,436     6347.164
    a21 16807     3517.4025  23,231,358 1,720,181,349  407,253,428     8403.383
    a22 16807     3133.0025  20,124,285 1,464,129,199  344,657,648     8551.312
    a23 16807     2873.5125  21,999,482 1,627,356,324  375,222,968     6560.811
    合計235298  35979.4184 234,518,129 26,538,948,556 4,953,784,036  106804.342
  ```
  raw24.716GiB→xz4.614GiB。十四target個別machine verification、独立C++ full
  再現＋全tuple DRAT二系統。Encoding/WLOG/checker trusted、Lean未形式化。
  Proof bodies a10約57MiB xz integrity後scratch削除、compact ledgers/hashes/
  controls/reverifyのみtracked15.24MB。新 **K3580**、K3577/K3517更新。
  Tracked `w37-drat-a10-round40-20261227`。

## 3. AI・検証・容量・最終commit

- AI round40は**両model provider free usage limitで失敗**。Muse・DeepSeek各
  attempt1→retry1とも約8.3–8.7秒でHTTP429 exit_code1、text events0、answer0B。
  retryAfterMs約60–71分で即時再試行不能。Task完了・失敗raw/meta/README/zero
  answers tracked `w37-ai-scouting-round40-20261227`~26KB。**モデル提案は0件**。
  Scout自身の未検証fallbackメモ（model outputでない）として
  incremental orbit-blocking AllSAT（本round c4sat/c4canonが実装・実証）と
  fixed-subgroup Burnside cross-checkをREADME記載。Burnside未実行。
- K3517/K3571/K3576/K3577/K3581/K3580 validation等最終確認。K3581 computation/
  computed（bounded partialを明記）、K3580 verification/verified。
- **Round40主成果**：H-orbit-blocking ALLSATでbaseline87 H-orbits raw12,132
  再構成＋new H-orbits4（O6×3・O1×1）発見・spwalk陽性分類＝**91 distinct
  H-orbits・12,708 raw known accounting（conditional37,296の34.073%）**。
  Plain raw block/CP-SAT fleetの遅さ・multiworker counting unsound trap・
  CDCL stallを定量的に記録。UNSAT/exact total/outside witnessは未達。
  DRAT a10完遂、十四target a10–a23全235,298 tuples machine-verified。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
