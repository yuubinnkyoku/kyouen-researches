# log: outer PGSp M4が六PSp軌道を三対互換→known unionは三PGSp軌道、large stabilizer V4確定。c47 180,434 cores追加122 unique全既知六軌道。induced C4/C5各一PSp orbit→全2coverは二つのcycle anchorへ還元、conditional既知completions C4 37,296/C5 6,260。DRAT a13十一target184,877 — 2026-12-28 round37

開始時HEAD=671f2840aa（origin同一）。Round37はK3566六PSp軌道構造の外側
PGSp対称性・stabilizer型を確定し、known-orbit third-completionをc47へ延長。
さらに **選択100-line graphのinduced C4/C5が各々単一PSp orbit**であることを
exact全数で示し、全2-cover分類をわずか二つのanchor completionへ還元する
新たな理論的突破口を得た。DRAT a13完遂。新規 **K3569,K3570,K3571,K3572**、
既存 **K3517,K3566,K3568** 更新。Outer checkpointは途中commit/push済み
`78514a7d93`→origin merge `0ce6f5b216`。AI両model成功。Teammateはcommitせず
rootが検証・curate。

## 1. K3569: Outer PGSp M4 pairs six PSp orbits → three PGSp orbits・O4/O6 stabilizer V4

Worker outer-pgsp37（task-175）。Tracked K3290 `w37-frame-pgl-orbit`のouter
overlap4 witness M4をexplicit使用：
```
M4=[[4,0,6,1],[4,4,0,0],[4,4,6,1],[5,1,6,0]]
det=2, M4^T J M4=3J, c=3 nonsquare mod7 ⇒ outer coset GSp\PSp
g projective order14（matrix order84）, g² multiplier2 square ⇒ g²∈PSp projective order7
400-line perm SHA256 b63e5b3f66062877aa239d2dbf9b58d87257ed677b78e99fcb21d587f206a40a
```
Tracked Y0再構成一致、g(Y0) valid loads2・Y0 overlap4（O2 min4と一致）。

### Six g(Oi)完全PSp閉包 → three transpositions

```
 seed orbit   g(image)  gO closure size  matched known orbit/target rows
 O1 Y0        O2          8,643,600       O2 exact flags found7424
 O2 lit1      O1          8,643,600       O1 exact flags found7298
 O3 lit7      O5          8,643,600       O5 exact flags found7345
 O4 K3550A1   O6         34,574,400       O6 exact flags found9915
 O5 lit34     O3          8,643,600       O3 exact flags found7332
 O6 lit12     O4         34,574,400       O4 exact flags found9877
```
各gOiを五tracked transvectionsで完全BFS（complete1/aborted0/poolchecks bad0）、
size・actual-Y0 hist entry-for-entry・target flags row-identicalで同定。
BFS walls13.631/33.830/34.487/146.462/32.687/192.665秒（共有CPU負荷で変動）。
g²∈PSpなのでPSp軌道集合上のg作用はinvolution、六像全て既知partnerで固定点なし：
**(O1 O2)(O3 O5)(O4 O6)**。Outer twistから新PSp軌道/E0は生じない。
よってknown union103,723,200はPGSp-closedで **三PGSp軌道**：
```
 P1=O1∪O2 size17,287,200 (PGSp stab16, =GSp orbit ofY0)
 P2=O3∪O5 size17,287,200 (stab16)
 P3=O4∪O6 size69,148,800 (stab4)
 合計103,723,200
```
Outer raw binariesは独立NumPy actual-Y0 scan/SHA後削除、compact apply/hex/
scan_gO1–6/logs/results/REPORT/READMEをtracked
`w37-outer-pgsp-round37-20261227`約5.8MB。

### Large O4/O6 PSp stabilizer = V4=C2×C2（explicit exact words）

Outer workerがradius9 meet-in-middle exact PSp stabilizer wordsを取得。
- O4(K3550A1 seed)：独立nontrivial involutions h0 word length18
  `[2,4,4,3,3,1,4,2,3,3,4,4,1,3,3,3,1,1]`、h1 length19
  `[0,0,0,0,1,1,4,2,2,3,3,4,4,4,1,1,3,0,2]`、both permutation order2・seed固定。
  積h0h1はnonidentity order2でh0,h1と異なり、生成部分群order4=full stabilizer
  |PSp|/34,574,400=4 ⇒ **Stab_PSp(O4)≅V4=C2×C2**。
- O6(literal row12)：h0 word length6 `[1,3,0,2,1,0]`、h1 length19
  `[0,0,0,0,1,3,4,4,2,3,4,4,3,3,4,1,3,2,2]`、同様に2独立involutions
  product nonidentity order2→**Stab_PSp(O6)≅V4**。
- Independent out/stabilizer_verify.txt再確認。Large known orbitsは
  asymmetric/trivial stabilizerでなくV4型非自明対称性。Small O1/O2/O3/O5
  stabilizer order16の抽象型は未確定。
K3569新規、K3566 relation/evidence更新。K3569はknown六軌道外の分類・
第七PSp軌道/asymmetric/E0非存在を含意しない。

## 2. K3570: c47 exact third-completion — 180,434 cores, 追加122 unique全既知六軌道

Worker orbit-exit-c47-37（task-176、K3561/K3566 follow-up）。
Same tracked residual CP-SAT（core c47, residual53 lines, endpoints除外、
enumerate all, cap5秒）。raw scan c47 OO119,183＋OK61,401=180,584、
both-literal OK150除外→**180,434 cores solved once-only**。
- **INF180,310＋OPTIMAL124**（OO119,183=INF119,091+OPT92、OK kept61,251=INF61,219+OPT32）。
  0 errors/UNKNOWN/limit_hit、max per-core elapsed0.716秒、sum reported solver
  elapsed1,742.262秒、aggregate real solver wall1,381.1秒。各OPTIMALはちょうど1追加
  →**124 occurrences/122 unique covers**。
- Classification occurrences：
  - **literal known10080内4occ=2unique**、各duplicate：`602048…` OK[23056,7645]&
    [23056,7669]、`0460a0…` OK[33496,566]&[33496,5746]。
  - **sampled orbit39000 only 1 unique**：profile Y0_type・nonB、OO[5782,23797]、
    hex `3088c0505042501490501280449482c010c050889118094040a190d0202840950521010c40c03141482480170060c46405c0`。
    C48まで出なかったorbit-only追加。Tracked spwalk positive hit step**28,746**、
    terminal maps **O2**。既知sampled orbit memberでnew orbitでない。
  - **outside sampled/literal119 unique/119occ**：all nonB、profiles
    **H_A105＋Y0_type14＋H_B0＋unmatched0**、sources OK28＋OO91。
- Spwalk119/119 outside positive known1428 hits、steps739–674,460 median68,276、
  wall0.834秒、misses0。Six-orbit annotation hit seedで
  **O1:6,O2:8,O4:42,O6:63**（O3/O5:0）、profile一致119/119、orbit-onlyはO2。
- Independent verify_c47.py **verified=true,clean_expected_outcome=true**：
  all180,434 raw replay、scan hist/top byteidentical round34、residual/profile/
  hits/six-orbit map再確認、119hits0misses0unmatched0outsideBfixed。
- Execution（honest caveats）：初期tracked ProcessPoolExecutor launchがmanager
  wakeup stallでprogress0（CPUのみ、records0）→kill、16 independent shardで
  実solving。Tracked solver94400 cores、optimized scratch solver残り86034
  （18 sampled coresでtrackedとequivalence確認、内12 actual c47 OPTIMAL含む）。
  3 shards transient PermissionError os.replaceは新`.tmp`回収・残6031 resumeで復旧。
  全16 exit0、merge後全record independent replay。初期失敗run結果不算入。
- Cumulative c52 outside30＋c51–49 outside81＋c48 outside117＋c47 outside119＝
  **347 explicit unique outside-sampled known-orbit transports**。
  H_A303＋Y0_type44、全てO1/O2/O4/O6内。New/seventh orbit/asymmetric0。
  c46以下未検査、CP-SAT exact statuses DRAT未export、E0非存在は対象外。
K3570新規、K3561 relation更新。Tracked `w37-orbit-exit-c47-round37-20261227`
約1.35MB REPORT/summary/final verification/candidates/spwalk/TSV/scripts。
raw per-core330MBはscratch集計後削除。

## 3. K3571: Induced C4/C5 each unique PSp orbit → **二つのanchorで全2coverを還元**

Worker cycle-anchor37（task-178、AI DeepSeek round37#1）。新規理論的突破口。
- **Triangle-free証明**：W(3,7) line-collinearity graph400頂点degree56。
  Exact C++ triangle総数**22,400**、全て同一pointを通る3-line pencil
  （nonconcurrent0）。2-coverは各点load2なので同一pointの3本を含めない⇒
  selected100-line induced graphは**triangle-free 8-regular**。Known literal10080
  全件・orbit39000 nonliteral distinct38,996全件でもdegree8/triangle0確認。
- **Moore bound**：girth≥6の8-regular graphは最低
  `2(1+7+49)=114`頂点。100<114⇒任意2coverはinduced **C4かC5**を含む。
- **Exact induced-cycle census＋generator `closure`**：
  ```
    C4: 960,400 induced cycles → ONE PSp orbit [960400], stabilizer144
    C5: 27,659,520 → ONE PSp orbit [27659520], stabilizer5
  ```
  C5は5軌道でなく1軌道（order5 stabilizer）。C4/C5 tuples全数C++列挙後、
  五PSp generators BFS訪問数=全数。⇒**全2coverは高々二つのPSp cycle orbit
  代表anchorで被覆可能**。
- **Per-cover cycle counts（orbit invariant）**：
  O1/O2 C4=412,C5=1488；O3/O5 C4=292,C5=1712；O4/O6 C4=342,C5=1704。
  Independent c4-anchor clean-roomがC4 counts全known samplesで一致確認。
  以前のbuggy中間値516/522等は削除済み・不使用。
- **Conditional expected known completions**：PSp transitivityより固定anchorを
  含むknown completions数`m_O=|O|c_O/|cycle orbit|`：
  ```
    anchor             O1   O2   O3   O5   O4    O6   total
    C4 [0,1,8,57]     3708 3708 2628 2628 12312 12312 37,296
    C5 [0,1,8,64,112]  465  465  535  535  2130  2130  6,260
  ```
  これらは既知六軌道のみならの**exact conditional target**、実enumeration結果でない。
  Exhaustive anchored enumerationが超過すれば六軌道外の第七orbit witness。
  一致してもC4-free/C5側の完全性が必要。
- **Bounded anchored solver pilots**：CP-SAT8workers30秒 free/hintedとも
  C4/C5 UNKNOWN0models。CaDiCaL C4>90秒modelなしkill。Valid known hintsを
  variablesに固定したpositive encoding controlのみOPTIMAL0.02秒 exactly hint1
  （C4 hint202 transvection steps、C5 hint19,535 steps）。Independent search model
  なし。CP-SAT hints不完全の可能性、UNKNOWNは非存在証明でない。
- **Independent c4-anchor37**（root追加task-179、別実装）：tracked Y0内の
  induced C4 [0,7,329,16]をclean-room抽出、anchor_stats/c4_per_orbitで
  O1/O2=412,O3/O5=292,O4/O6=342確認、expected completions37,296を独立算出。
  CP-SAT hint Y0でも20秒UNKNOWN。C++ propagation backtracking enumを試作：
  初期zero-solution runsはtruncated aval memcpy・forcing後のstale rem未再起動
  というworker側bugで**invalid evidence**。修正後最初のvalid solutionが
  nodes207・depth19で即座にY0 hex
  `308a1051884806446242422070280c1419820486216120282442508c0d408424825111301094848454050480104204010181`
  と一致（known valid cover）。Final stop時点nodes911,984・sol1、kill、全数
  count・orbit breakdown・outside候補なし。K3571結論には不採用、completeness
  未達を明記。Tracked `w37-c4-anchor-round37-20261227`clean-room counts・
  anchor stats・最終enum status。
- 意味：全2cover分類は二つのfixed anchor completion（C4代表・C5代表）へ厳密に
  還元。既知解conditional targetはC4 37,296・C5 6,260と有限で、完全列挙の
  具体的目的を与える。ただし全数anchor enumeration未完了、outside-six候補0、
  第七orbit/asymmetric/E0非存在は未解決。
K3571新規。Tracked `w37-cycle-anchor-round37-20261227`77KB REPORT/summary/
scripts/results。C4 independent scratchはbounded partialのみ。

## 4. K3572: DRAT target13→十一target a13–a23全184,877 tuples machine-verified

Worker drat-a13-37（task-174）。Corrected target14 encoderを下方一般化、
x sum=a−1=**12** over343 Skew0、y sum=a−8=**5** over C12 m、A–E同一。
Controls **112/112 OK**180.8秒：target13 fresh mtotalizer all10m、x12 SAT
vs11/13 UNSAT、y5 SAT vs4/6 UNSAT、joint(12,5) accept neighbors reject、
DIMACS byte regressions target14..24（50比較）exact、target14–18 semantic、
target24 idx7890 SAT decoded tracked verify_found、tracked a24 witness equal。
All16807 tuple/geometry audit OK mismatch0。
- **Full run** PID24356 **03:09:51→03:54:23 JST elapsed2,672.12405秒（44.54分）**、
  12workers/chunk300/fresh pools57generations、throughput6.29/s（同時刻
  outer/c47/cycle等CPU負荷を含むelapsed）、verified16,807,bad0,missing0,SAT0,
  prooffail0,stderr0、alerts/incomplete/retry0。
- 全16,807 **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0**、
  0SAT/0fail/0missing、全deletion_free additions-only。
  ```
    solve_s sum                 3,252.3752 (mean.1935,min.0205,max2.7027@idx8036)
    conflicts sum               16,660,407 (mean991.2779,min123,max4,419)
    decisions/propagations      20,683,036 /4,818,692,457 restarts471,893
    proof lines                 325,133,715（add136,338,120/del188,795,595）
    raw/xz bytes                2,383,911,840 /393,947,064（375.70MiB）
    drat-trim sum               8,409.559秒 (mean.5004,min.212,max3.256@idx8126)
    drat lemmas/core/res steps  136,354,927 /13,207,784 /556,916,929
    RATcore positive rows       0
  ```
  Slowest solve idx8036 solve2.7027秒/conf1,229/drat.9030/xz23,440B。
  Largest xz idx14021 xz70,752B/conf3,036/solve.5294秒。Longest drat idx8126
  3.2560秒/xz27,744B。Integrity `summarize.py`54.44秒 checked16,807 bad0。
  Fresh sample **217/217 VERIFIED bad0**21.83秒。Postaudit16,807 rows target13/
  metadata/RAT0、CNF snapshot76/76。Sorted SHA
  `bafc4ea56a1aa9b81342a258188e699638e40aa6bc9b4ea4cdda41a93accc6cc`、
  raw completion SHA `edd23da80b1a4fee299779ea82242b8c1014172f000e3a348a7fa3ebc6bd666d`。
- **十一target a13–a23全184,877 tuples**：
  ```
    a13 16807 solve3252.3752 conf16,660,407 raw2,383,911,840 xz393,947,064 drat8409.559
    a14 16807       3375.8117    18,720,869   2,606,036,182   432,116,236     8731.552
    a15 16807       2976.8191    19,033,087   2,702,592,831   443,269,392     7276.851
    a16 16807       3008.1296    20,305,369   2,871,770,839   473,372,776     7230.678
    a17 16807       2758.9927    19,955,542   2,886,369,604   472,440,532     6751.352
    a18 16807       2918.7584    20,737,312   2,987,919,130   497,138,896     7031.238
    a19 16807       2652.9994    20,296,113   1,448,271,200   345,981,804     6300.942
    a20 16807       2841.9577    21,360,461   1,552,777,605   368,503,436     6347.164
    a21 16807       3517.4025    23,231,358   1,720,181,349   407,253,428     8403.383
    a22 16807       3133.0025    20,124,285   1,464,129,199   344,657,648     8551.312
    a23 16807       2873.5125    21,999,482   1,627,356,324   375,222,968     6560.811
    合計184877    33309.7613  222,424,285 24,251,316,103 4,553,904,180   81594.842
  ```
  raw22.586GiB→xz4.241GiB。十一target個別machine verification、独立C++ full
  再現＋全tuple DRAT二系統。Encoding/WLOG/checker trusted、Lean未形式化。
  Proof bodies a13約376MiB xz integrity後scratch削除、compact ledgers/hashes/
  controls/reverifyのみtracked15.48MB。K3572新規、K3568/K3517更新。
  Tracked `w37-drat-a13-round37-20261227`。

## 5. AI・検証・容量・最終commit

- AI round37両model成功：Muse exit0 **53.90秒・274語**、DeepSeek V4.1 Flash
  exit0 **229.95秒・347語**、tool calls/errorなし、4提案ずつ。Muse: canonical
  pair-fixing census、ApproxMC-style hashing model count、O4×O6 symmetric
  difference spread intersection、E0 bounded repair near-misses。DeepSeek:
  **C4/C5 seed completion（Moore-bound forced cycle）**、fixed-line7^8 star census、
  E0-specificY0-complement search、PSp-canonical partial-cover orbit tree。
  Scout assessment：DeepSeek#1 forced C4/C5 lemmaが唯一genuinely new math
  constraintでcheap pilot推奨→round37実装でC4/C5各一orbit全数同定・二anchor還元
  まで到達。Muse#3 O4×O6 symmetric differenceはintersection spreadあれば
  CΔD coverだがK3536系spread decomposition既知negativeに近く低odds。他は
  heavy canonical augmentation/old ground、hashing確率的、fixedY0 residual
  old dead。AI prompt inherited factor2 group order errata（actual PSp line action
  138,297,600; 276,595,200はSp/PGSp）scout README明記、モデルのstabilizer数値
  は未検証として不採用。Round37実成果はouter/c47/cycle/DRATから。
  Raw/answers/meta/README tracked `w37-ai-scouting-round37-20261227`。
- K3517/K3566/K3568/K3569/K3570/K3571/K3572 validation err0/warn0・artifact
  欠落0予定（最終確認）。K3569/K3570/K3571 computation/computed、K3572
  verification/verified。
- **Round37主成果**：Outer M4が(O1 O2)(O3 O5)(O4 O6)交換・known union三PGSp
  軌道、large stabilizer V4 explicit words確定。c47全180,434 cores exact・
  追加122 unique（literal2,orbit-onlyO2 1,outside119）全て既知六軌道・
  cumulative outside347。Induced C4/C5各一PSp orbit・triangle-free Moore-bound
  で全2coverを二つだけのanchorへ還元、conditional既知解37,296/6,260。
  DRAT a13完遂十一target184,877 machine-verified。
- 全finished worker停止・scratch/cache削除（c4 bounded scratchは結果確定後削除）。
  K3569 checkpointは`78514a7d93`→origin`0ce6f5b216`push済み。Final commit/push
  下記。
