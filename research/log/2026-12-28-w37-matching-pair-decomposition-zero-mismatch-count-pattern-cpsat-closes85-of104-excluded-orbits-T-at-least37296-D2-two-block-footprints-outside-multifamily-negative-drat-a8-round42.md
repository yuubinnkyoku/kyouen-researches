# log: Round42 matching-pair分解 — 24 demand1点に12 pair-lines partial spread・neutral216/singleton144、known37296は4096 pair-subsets中148のみ（8 H-orbits）。A/B blocks・X/Y色・O6/M/E分類で**全4096 subset countsをzero mismatch予測**。CP-SAT three-passでexcluded104 H-orbits中**85 INFEASIBLE・19 UNKNOWN**（重み3176/3948除外subsets、k≥6全closed）。独立CNF照合で**T≥37,296**、DPLL/SharpSAT-TD bounded。Multi-family outside-known portfolio0SAT0UNSAT0proof。DRAT a8十六target — 2026-12-28 round42

開始時HEAD2787c56deb（origin同一）。Round41でknown-six anchored partはexplicit
286 H-orbits/37296確定、残るはoutside-known。Round42新構造攻撃として**matching-pair
分解**を発見・解析。Residual demand1 24点に対し候補372はneutral216・singleton144
（各点6本）・pair-line12（各2点）、12 pair-linesは24点上perfect matchingかつ
互いにdisjointな12-line partial spread。Known censusはこの構造から全4096 subsetsの
completion countをzero mismatchで予測できる（非零148 subsets=8 H-orbits、総和37296）。
CP-SATでexcluded104 H-orbit reps中85件をINFEASIBLE、残り19件UNKNOWNまで到達。
独立CNF照合でT≥37296確認。Outside多family portfolioは0SAT/0UNSAT/0proof。
DRAT target8完遂→16target a8–a23全268,912 tuples machine-verified。
新規 **K3585,K3586,K3587**、既存 **K3582,K3584,K3517,K3580**更新。
AI両provider HTTP429で失敗（提案0）。Teammate commitせずrootが独立監査・curate。

## 1. K3585: Matching-pair／two-block colour構造・zero-mismatch count予測・CP-SAT85除外

Worker pair-decomp42（task-201）＋root独立解析。

### Residual demand pattern

Tracked cnf_meta.json（cnf_meta cand372/dem/lines）：
D0=4点 [0,2,104,360]、D1=24点
[1,3,4,5,6,7,46,99,100,101,102,103,105,135,173,204,291,329,352,368,376,384,392,393]、
D2=372点。候補D1-hit本数：**neutral216本（0 hit）・singleton144本（1 hit）・
pair-line12本（2 hit）**。各D1点の候補7本=singleton6+pair-line1。
Pair variable index(0-based)とD1 index pair：
`3=(0,6),7=(1,15),19=(2,14),22=(3,17),34=(4,16),40=(5,13),48=(7,23),
110=(8,22),171=(9,21),233=(10,20),247=(11,19),364=(12,18)`。
12 pair-linesはline point-setとして互いにdisjoint、各2 D1+6 D2→12-line partial
spreadでD1全24点＋D2中72点を覆う。Matched pairごとにpair-line採用か両端
6×6 singleton選択の36通り。k本pair-line採用でD1被覆lines=24−k、neutral=72+k。

### Hidden two-block / colour structure

Pair-lines2 blocks：A={0..5}（anchor lines0と329上のD1を接続）、B={6..11}
（anchor lines7と16）。色 X_A={0,3,5},Y_A={1,2,4},X_B={6,8,11},Y_B={7,9,10}。
- **M**：within-block same-color pairs12（A6+B6）。
- **E**：within-block cross-color pairs18。内**O6**6本
  `{(0,1),(2,5),(3,4),(6,9),(7,8),(10,11)}`、E\O6 12本。
- Cross-block pairs36本（A×B）。
Neutral linesのpair-line meet：72本meet none、108本meet exactly2でそのpairは
E cross-color（各E pair6本）、36本meet exactly4でAのM-pair1本×BのM-pair1本
（各組合せ1本）。Singleton linesはown pairとD1で交わり、反対blockのpair1本と
D2で交わる（ordered cross pair各2本）。D2 candidate degree分布：
deg6 12点（neutral-only6）、deg7 144点（5N+2S）、deg8 216点
（144点=4N+4S、72点=5N+2S+1pair）。Neutral degree：216本of5、144本of4、12本of6。

### Known explicit census37296のzero-mismatch count予測

Hは12 pair-linesを保存し、像G order144。4096 subsetsは112 H-orbits
（k別orbit数[1,1,4,7,15,17,22,17,15,7,4,1,1]、size hist36:41,12:26,72:23,24:6,
6:4,4:3,144:3,1:2,9:2,2:1,18:1）。Knownは**8 H-orbits/148 subsetsのみ**。
```
 k  P分類                                    subsets数 per-subset known count 寄与
 0  empty                                       1         15,552          15,552
 1  any single pair                            12          1,344          16,128
 2  cross-block A×B                            36             80           2,880
    within-block O6 (3+3)                       6            132             792
    within-block M same-color (6+6)            12             72             864
    within-block E\O6 cross-color              12              0               0
 3  M pair in one block + single in other      72             14           1,008
 4  O6 pair in A and O6 pair in B (3×3)         9              8              72
 ≥5 any                                        —              0               0
 合計                                                       37,296
```
**全4096 subsetsでworker pattern_checkがmismatch0**、nonzero exactly known148。
Known raw k分布{0:15552,1:16128,2:4536,3:1008,4:72}・元のH-orbit重み付き内訳
（orbit0 size1×15552、orbit1 size12×1344、orbit2 size6×132、orbit4 size12×72、
orbit13 size36×80、orbit16/18 size36×14 each、orbit57 size9×8）完全一致。
Known modelsを(P,singleton-choice set)で分類した重複度hist
**{1:36,504、2:360、4:18}**。k0全15552一意、k1全1344 distinct、k2 orbit132は
132models/120sets(108×1,12×2)、orbit72は72/48(24×1,24×2)、orbit80は80unique、
k3各14unique、k4各8models=2 singleton sets×4 neutral completions。
**重要**：これはknown37296の厳密記述・zero-mismatch empirical patternであり、
任意outside coverに同じzero patternを課す証明ではない。

### LP・CP-SAT・modular bounded outcomes

- **LP HiGHS**：全112 orbit reps中**2のみINFEASIBLE** idx56(k8,mask383)、
  idx105(k8,mask1751)。他110（excluded102含む）LP feasible。Root initial
  「全112 feasible」はworker correctionで訂正、lp_check_results.json authoritative。
- **CP-SAT three-pass**（OR-Tools9.15、1worker/orbit、exact equality model、
  pair vars fixed、excluded104 orbit reps）：
  - pass1 t4秒：INFEASIBLE55/UNKNOWN49。
  - pass2 t15秒：追加21→**INFEASIBLE76/UNKNOWN28**。
  - pass3 t30秒：追加9→**FINAL INFEASIBLE85／UNKNOWN19／SAT0**。
  - INFEASIBLE k分布 `{k4:2,k5:15,k6:22,k7:17,k8:15,k9:7,k10:4,k11:1,k12:1}`、
    重み付き除外subsets **3,176/3,948**。Excluded k≥6全orbit closed、
    k5はidx34(size144)のみUNKNOWN。
  - 残り19 UNKNOWN（772 subsets）：idx
    `[3,5,6,8,9,14,15,17,19,20,21,23,27,31,32,33,34,42,43]`＝k2除外1 orbit
    (size12)、k3除外5 orbits(148 subsets)、k4除外12 orbits(468)、k5 idx34(144)。
    Hard coreはk2除外・k3/k4除外・idx34。
  - CP-SAT INFEASIBLEはsolver-reported整数statusで独立DRAT proof-log監査未実施。
    UNKNOWNはbounded negativeのみ、UNSAT proofでない。
  - Probe known idx57(k4,mask387)はOPTIMAL/FEASIBLE0.331秒、cp-sat control。
- **Modular consistency** mod2,3,5,7：最初の26 excluded repsまで全consistent
  （障害なし）、残りはkillで未実行。Naive CaDiCaL195 per-subset unitsはknown idx0
  phases hint instant SAT/0conflict、excluded idx3/idx5 phasesなし20k conflicts
  (~1.2–1.8秒)timeout。UNSAT未取得。
- → **85/104除外orbit solver-reported INFEASIBLEまで到達**したが残り19未決、
  8 known orbits countsの独立再列挙も未実施、outside witnessなし。完全性未証明。
  Matching分解は全4096ではなく112 orbit repsのfeasibility/count問題へ縮小する
  厳密な新構造。Two-block/color algebraからzero pattern theoremを証明できれば
  completenessへの道が開ける。
- Tracked `w37-pair-decomposition-round42-20261227`~100KB REPORT/structure.json/
  G144/lp_check/results/analysis scripts/cpsat_batch_t4,t15,t30 logs+results/
  unknown ids/modular log。K3585新規、K3582 relation更新。

## 2. K3586: Independent T≥37,296・D2 two-block footprints・DPLL/SharpSAT bounded

Worker exact-count42（task-203）。
- Independent prep.pyがtracked residual.cnf全20,712 clausesとexplicit census37296
  masksを照合：37,296 distinct、each exactly96 vars、**全clause充足 violations0**
  → **T≥37,296**独立確認（known lower bound solid）。
- Custom C++ exactcover DPLL（demand propagation/forced/min-combination branching/
  component split/128-bit cache）：no-cache8秒 nodes317,492/conflicts179,740/
  leaves0/components0/maxDepth30（~40k nodes/s）。cache8秒 nodes283,659/
  conflicts160,448/cacheHits0/cacheSize123,196/leaves0/maxDepth30（~35k/s）。
  8秒でleaf0、count未取得。
- SharpSAT-TD upstream clone→Windows/MinGW build成功（missing sys/resource.h,
  freeram,WIFEXITED,flow_cutter invocation patch）。15秒probeは372vars20712
  clauses parse・PP stage `PP: P 372 20712 0 0.5337588`までで未終了kill、
  count未出力。Scratch binaries `sharpSAT.exe`,`flow_cutter_pace17.exe`はnext
  round longer dedicated run可能、trackedにはしない。
- pyapproxmcはPyPI sourceのみ、MSVC CMake sbva build259秒失敗、intervalなし。
  Exact total T=37296/T>37296未決定、approximate estimateなし、outside witnessなし。
- **D2 two-block footprints**：D2点をA/B pair-line被覆本数で分類
  `A1B0=12,A1B1=144,A1B2=36,A2B1=36,A2B2=144`（合計372）、各側max2 pair-lines。
  Neutral degree hist216 lines of5,144 of4,12 of6（sum1728）。
  6+6 blocks DP/decompositionの具体的標的、未実装。T=37296ならK3578と合わせ
  完全分類だが未証明。
- Tracked `w37-exact-count-round42-20261227`~82KB REPORT/summary/prep/exactcover/
  benchmark/analysis/SharpSAT probe logs。K3586新規。

## 3. Multi-family outside-known portfolio — bounded negative（K3584追記）

Worker outside-proof42（task-202）。Full286-block CNF372vars・20,712 residual＋
37,296 blocking=**58,008 clauses**、SHA
`c612d95ab858a14d5db508ec44d467b7f79686480c8d394cf64ee20896093afe`、
audit PASS、全raw members geometry-valid。Controls：residual+Y0 assumptions SAT、
full+Y0 UNSAT1conflict、residual-only Y0 phases exactY0、**fullからY0 block1つだけ
除去した式がSATでexactY0を返す**（remaining58,007 clauses充足・removed block falsify）。
- 08:01:35→08:26:29 actual window**1,493.951秒（24.899分）**、planned08:40:35を
  root urgent CPU stopで前倒し。19 workers起動：18 main w01..w18＋fallback w19。
  **13 solver families**：CaDiCaL300/195/153/103,Glucose42/4,MapleChrono/CM/
  Maplesat,MergeSat3,Lingeling,Minisat22,Kissat404。
- **w18 Kissat404はelapsed~20.36秒で0xC0000005 access violation crash**、stderr空。
  Fallback w19 CaDiCaL300 proof。他17 running workersは停止時mid-solve/chunk kill、
  **SAT outside0・UNSAT0・DRAT proof0・alerts0・solution files0**。
- 10 chunked workers（w01..09,w19）completed **52 UNKNOWN chunks**、reported
  last-checkpoint cumulative **conflicts13,200,043・decisions16,437,021・
  restarts392,962・propagations857,582,344**、completed-chunk wall12,552.039秒
  （in-flight除外のconservative lower bound）。w10..17 unboundedはconflicts未報告、
  0でない。Proof tracing w01/w05/w08/w19有効なるもUNSAT未帰還でproof出力なし。
  Tracked drat-trim compilerでtiny CaDiCaL proofsの検証controlは成功（本式proofでない）。
- ⇒outside-known model0/UNSAT0/proof0のbounded negative。Satisfiability/completeness
  未決。K3584へRound42追記。Tracked `w37-outside-portfolio-round42-20261227`~144KB
  REPORT/summary/portfolio/stop_info/controls/build scripts/logs。

## 4. K3587: DRAT target8→十六target a8–a23

Worker drat-a8-42（task-200）。Target9 encoderを下方一般化、x sum=a−1=**7**、
y sum=a−8=**0**（fresh bound0 mtotalizer=ちょうどm個のunit ¬y、aux0、
nv=base4035+m=4131..4161、clauses32905..33613）、A–E同一。x aux3692/clauses20705/top4035。
Controls **187/187 OK**740.95秒：target8 x7 SAT vs6/8 UNSAT、y0 SAT vs1 UNSAT、
joint(7,0)のみaccept neighbors reject all10m、75 DIMACS byte regressions target9
vs round41 + targets10..24、semantic regressions target9..18、a24 idx7890 SAT
decoded tracked verify_found合格、tracked a24 forced witness equal。All16807
tuple/geometry audit OK mismatch0（geometry31.22秒、zero-y-candidate11,220tuple
含む）。m分布従来同一。
Proof-log edge：CaDiCaL target8 proofsは主にunit-prop refutationで空clause`0`の
後へcleanup deletion lines（例`d -4138 0`）が続く。Runnerは全`d `行をdropし
additions-only proof（空clauseで終了）を保存、drat-trim VERIFIED。Pilot idx0
additions-only raw12,073B/xz2,576B合格。Protocolはdeletion-free additions-only維持。
- **Interrupted attempt1**：07:52:59 JST detached12workers PID33384。
  **984 rows UNSAT_VERIFIED commit後**、parentが~07:54:37にtraceback/END/summary
  なしで消失（stderr0）。Orphan workers停止・stale tmp除去・committed proofs保持。
- **Resumed attempt2**：07:58:22 JST WMI detached PID29864 `run_all.py --resume`、
  984 retained・remaining**15,823**、12workers/chunk300/fresh pools53generations。
  Ended~08:42:17 JST、resumed elapsed**2,635.21416秒（43.92分）**、平均6.00rows/s、
  xz54.25MB/raw268.34MB this segment、alerts/incomplete/retry0、stderr0。
  984+15,823=**16,807 rows全件完了**。Attempt1は独立完了runでなくresumed
  completion。Run provenance/logs tracked。
- **Final verified aggregate（16,807 rows）**：
  ```
    UNSAT_VERIFIED / drat VERIFIED exit0   16,807/16,807
    SAT/nonUNSAT/proof fail/missing        0/0/0/0
    solve_s sum                            110.0241 (mean.0065,min.0015,max.2912@idx5374)
    conflicts sum                          16,498 (mean.9816,min0,max1)
    decisions/propagations/restarts        0 /27,695,727 /0
    proof trace lines                      43,129,191（add32,011,011/del11,118,180 cleanup dropped）
    stored additions-only raw/xz            284,763,604 /57,573,800（271.57/54.91MiB）
    drat-trim sum                          11,527.111秒（mean.6859,min.187,max4.223@idx5241）
    drat_lemmas/core/res steps             32,027,818 /16,807 /419,003
    RAT core positive rows                 0
  ```
  Largest xz idx8394 7180B/conf1/solve.0031秒。Integrity summarize92.26秒 checked
  16,807 bad0、unexpected none。Fresh sample **214/214 VERIFIED bad0**17.0秒。
  Postaudit16,807 rows target8 metadata/RAT0、nv distribution exact、CNF snapshot
  76/76一致。Sorted SHA
  `b45d9b9126f29f6c3ac064e83a150850ecb8ccee804be681ce901d4c0a4314ec`。
- **十六target a8–a23全268,912 tuples**：
  ```
    a8  16807 solve110.0241 conf16,498 raw284,763,604 xz57,573,800 drat11527.111
    a9  16807      303.1040    227,275   249,891,965   45,664,436    12197.460
    a10 16807      336.8719    814,353   289,170,662   59,546,956     8804.174
    a11 16807      636.8149  2,716,196   424,711,988   88,012,780     7541.403
    a12 16807     1695.9703  8,563,295 1,573,749,803  252,320,120     8863.923
    a13 16807     3252.3752 16,660,407 2,383,911,840  393,947,064     8409.559
    a14 16807     3375.8117 18,720,869 2,606,036,182  432,116,236     8731.552
    a15 16807     2976.8191 19,033,087 2,702,592,831  443,269,392     7276.851
    a16 16807     3008.1296 20,305,369 2,871,770,839  473,372,776     7230.678
    a17 16807     2758.9927 19,955,542 2,886,369,604  472,440,532     6751.352
    a18 16807     2918.7584 20,737,312 2,987,919,130  497,138,896     7031.238
    a19 16807     2652.9994 20,296,113 1,448,271,200  345,981,804     6300.942
    a20 16807     2841.9577 21,360,461 1,552,777,605  368,503,436     6347.164
    a21 16807     3517.4025 23,231,358 1,720,181,349  407,253,428     8403.383
    a22 16807     3133.0025 20,124,285 1,464,129,199  344,657,648     8551.312
    a23 16807     2873.5125 21,999,482 1,627,356,324  375,222,968     6560.811
    合計268912    36392.5465 234,761,902 27,073,604,125 5,057,022,272  130528.913
  ```
  raw25.214GiB→xz4.710GiB。十六target個別machine verification、独立C++ full
  再現＋全tuple DRAT二系統。Encoding/WLOG/checker trusted、Lean未形式化。
  Proof bodies a8約54.91MiB xz integrity後scratch削除、compact ledgers/hashes/
  controls/reverifyのみtracked14.97MB。新 **K3587**、K3583/K3517更新。
  Tracked `w37-drat-a8-round42-20261227`。

## 5. AI・検証・容量・最終commit

- AI round42：Muse・DeepSeek attempt1→retry1の4 calls全てHTTP429
  `provider.free-limit`・FreeUsageLimitError、exit1・wall8.2–9.8秒・text events0・
  answer0B。retryAfterMs3.865M–4.441M（~64.4–74.0分）。Round41 transport ETIMEDOUT
  からHTTP429へ戻り、**モデル提案0件**。raw/meta/zero answers/README/file_hashes
  tracked `w37-ai-scouting-round42-20261227`~26KB。
- K3517/K3580/K3582/K3584/K3585/K3586/K3587 validation等最終確認。K3585/K3586は
  computation/computed（bounded・未証明明記）、K3587 verification/verified。
- **Round42主成果**：matching-pair/two-block/color構造発見、known37296の全4096
  pair-subset count zero-mismatch予測、CP-SAT three-passでexcluded104 H-orbits中
  **85 INFEASIBLE・19 UNKNOWN**（重み3176/3948除外subsets、k≥6 closed）、
  independent T≥37296・D2 footprints/6+6 DP標的、broader outside portfolio
  13 families0SAT0UNSAT0proof。Outside存在/非存在・完全性は未証明。
  DRAT a8完遂十六target。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
