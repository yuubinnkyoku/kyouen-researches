# log: round38 two-anchor classificationへの直接攻撃 — naive C4 DFS 520.56M nodes/118 emitted all known、C5 independent 14 all known、C4-free direct SAT portfolio全timeout・UNKNOWN、DRAT a12十二target201,684 — 2026-12-28 round38

開始時HEAD=e4f75789d3（origin同一）。Round38はK3571の二anchor還元を直接実行：
fixed C4 anchor exhaustive enumeration、independent C5 anchor bounded enumeration、
C4-free 2-cover decistive direct SATを並行。いずれも新規outside-six候補・第七orbit・
asymmetric・E0は出ず、また網羅/completenessも未達。ただし **naive anchor DFSは
非常に硬く、C4は520.56M nodesで118 solutions（conditional target37,296の0.316%）、
C5は68.74M nodesで14（target6,260の一部）、C4-free SATは14timeout/crashで
0SAT/0UNSAT** と定量化。全emitted132 modelsはvalidかつspwalk positive known
六軌道内。DRAT target12完遂→十二target a12–a23全201,684 tuples machine-verified。
新規 **K3574**、既存 **K3517/K3571/K3572** 更新。AI両model成功。
Teammateはcommitせずrootが検証・curate。

注：新規DRAT項目は当初K3573と仮採番したがoriginに別レーンK3573-d7-slice-lawが追加済みだったため、本lane項目を**K3574**へ再採番し自身のrelation/log参照を更新。既存main番号は不変更。

## 1. K3571更新: Round38 anchor enumeration/C4-free SAT bounded outcomes

### (a) Naive C4 anchor exhaustive attempt — 520.56M nodes,118 emitted all known

Worker c4-enum38（task-181）。Tracked round37 fixed `enum_c4.cpp`を再実行・review。
Algorithm sound/complete over residual exact cover：saturated-point exclusionと
forced selection necessary、pivot pointでrem candidate subset全探索、7 root branches
がsolution setをpartition、pruning bugなし。Logging counters nNodes/nSols racyだが
emitted solutionsに影響なし。Input anchor_stats整合確認（cleanroom再導出はtimebox外）。
- Baseline command `enum_c4.exe enum_input.txt base_out.tsv 16 y0_cand_indices.txt`、
  04:12:09–04:54:01 JST、**2512秒（41.9分）**、停止時 **520,560,653 nodes・118 emitted**、
  aggregate~207k nodes/s。Root residual branches7のため実際7threadsのみ稼働（16中）。
  Yield~4.4M nodes/solution→expected37,296なら~1.6e11 nodesでnaive infeasible。
- **118/118 independently validated**：100 distinct lines、全400点load exactly2、
  anchor[0,7,329,16]含む、induced C4 chordsなし、零invalid/零duplicate、overlapY0 24..100。
  Y0 index0 depth19 nodes207再現。
- **118/118 spwalk positive known**：tracked classify_walk、max_steps3M、seed20261228、
  16threads0.765秒、max hit step70,089。Labels **O1=15,O2=13,O3=10,O4=41,O5=5,O6=34**、
  outside0/miss0。Root point1 branches counts `{8:15,9:7,10:25,11:12,12:14,13:20,14:25}`。
- **118/37,296=0.316%のみ**、残り37,178未列挙。Exhaustive countでなく既知六軌道外
  不在の証明でない。次はstabilizer order144 symmetry reduction/canonical augmentation、
  binary include-exclude＋強いpropagation/dedup、深い並列化等が必要。
- Tracked `w37-c4-enum-round38-20261227`~123KB REPORT/summary_partial/base_out/
  validation/classify/scripts/logs。Raw scratch只有。

### (b) Independent C5 anchor bounded attempt — 68.74M nodes,14 emitted all known

Worker c5-enum38（task-182）。Cleanroom `geom30`よりW(3,7)再構成・Y0 valid確認。
Y0内induced C5 **1488 distinct vertex sets**（O1 invariant一致）。Anchor cyclic
**(0,7,301,58,8)**、saturated intersection points **[0,103,260,8,1]**、
残り30点load1＋365点load2、365 candidate linesから95本必要、Y0 residual valid。
Independent propagation backtracker enum_c5.cpp（saturated banning/forced propagation/
minimum-combination complete branching）。Hint Y0 residual indices95はbranch orderingのみ。
- `test8.tsv`1thread8.026秒、163,841 nodes、**1 model=Y0 exactly**（valid control）。
- `full16.tsv`16threads **200.003秒、68,739,073 nodes、14 solutions、complete0**、
  停止はtime limitでexhaustiveでない。~4.9M nodes/sol、target6260に対しboundedのみ。
- 14/14 independent valid distinct：anchor含む、100 distinct lines、全400点load2。
  Induced C5 per cover hist **1488×4,1712×1,1704×9**。
- Tracked classify_walk：**14/14 positive known hits、O1=3,O2=1,O3=0,O4=5,O5=1,O6=4**、
  steps2,531–41,682、miss0/outside0。C5 histとlabel完全一致。全てnonliteral known
  coversでsampled literal/orbit39000等に含まれないがspwalk hit known targets。
- 6260の全数count・orbit breakdown・outside不在は未達。Naive C5 propagationも
  costlyでsymmetry/canonical/better pruningが必要。Tracked
  `w37-c5-enum-round38-20261227`~125KB REPORT/summary/full16.tsv/verify/classify/scripts。

### (c) Direct C4-free 2-cover SAT — exact CNF構築、portfolio全timeout/UNKNOWN

Worker c4free-sat38（task-183）。Any load2/triangle-free/C4-free coverは既知六軌道
（全known cover minC4≥292）外なので第七orbit候補。Cleanroom geometry:
400points/lines、degree56、edges11200、triangles22400 nonconcurrent0、adj trackedと
bitwise equal。Induced C4 exact **960,400** tuples独立verify（K3571一致）。
- Exact CNFs：
  - `cnf_exact2.cnf`：400vars、**986,000 clauses**＝22,400 at-most2 ternary＋
    3,200 at-least2 length7＋**960,400 four-negative C4 clauses**、20,544,193B。
    point exactly2より|S|=800/8=100従う。
  - `cnf_exact2_x0.cnf`：上＋unit x0=1、986,001 clauses。
  - `cnf_card100.cnf`：7,376vars（totalizer aux6,976）、**1,149,378 clauses**＝
    22,400 AMO＋166,578 totalizer clauses for Σx=100＋960,400 C4 negatives、
    23,483,524B。
- Portfolio **0 SAT/0 UNSAT/0 proof**：
  - Wave1 launch14 concurrently timeout420s：TIMEOUT12 (`Cadical195` exact2 seed0、
    exact2_x0 seed3、exact2 positive phase seed7、exact2 random50 seed13、
    card100 seed5；Cadical300 exact2；Glucose42 exact2/exact2_x0 random；
    Mergesat3 exact2/card100；MapleChrono exact2；Maplesat exact2）。
    **Kissat404 exact2/card100は5.53秒/3.13秒でcrash、答なし**（原因未診断）。
  - Wave2 timeout150s：Cadical300 exact2_x0、MapleCM exact2→TIMEOUT。
  - Post diagnostic CaDiCaL195 exact2 seed42、conf_budget50000→**UNKNOWN44.433秒**、
    restarts268/conflicts50,000/decisions55,832/propagations2,783,380。
    外部timeout killのためfinal statsなし。Nontrivialだがdecisionなし。
- ⇒ 非存在（UNSAT）も存在（SAT model）も証明せず、C4-free 2coverが無いとは
  主張しない。Strong native solver/long runs/proof logging/symmetry encoding、
  C5-exclusive-neighbour sieve等が今後の課題。
- Tracked `w37-c4free-sat-round38-20261227`~48KB REPORT/summary/CNF build record/
  portfolio logs/results JSON/scripts（大CNF binariesはscratchのみ）。

### まとめ：Round38で得た定量的事実

- Known conditional targets C4 37,296・C5 6,260に対し、bounded emittedはC4118・
  C514、合計132すべてvalid・distinct・spwalk known positives、outside0。
- **completeness・第七orbit/asymmetric/E0非存在は依然未解決**。Naive DFSの
  非現実性とdirect SATの難しさを定量的に示した。次roundはsymmetry reduction/
  canonical augmentationまたはSAT reinforcementが自然な継続方向。
- K3571へRound38 subsection/artifacts追記。Exact cycle census・conditional
  targets・C4/C5 single orbit等のRound37結論は不変。

## 2. K3574: DRAT target12→十二target a12–a23全201,684 tuples machine-verified

Worker drat-a12-38（task-180）。Corrected target13 encoderを下方一般化、
x sum=a−1=**11** over343 Skew0、y sum=a−8=**4** over C12 m、A–E同一。
Controls **127/127 OK**385.23秒：target12 fresh mtotalizer all10m、x11 SAT
vs10/12 UNSAT、y4 SAT vs3/5 UNSAT、joint(11,4) accept neighbors reject、
DIMACS byte regressions target13..24（55比較）exact、target13..18 semantic、
target24 idx7890 SAT decoded tracked verify_found、tracked a24 witness equal。
All16807 tuple/geometry audit OK mismatch0。
- **Full run** PID2620 **04:11:00→04:51:30 JST elapsed2,429.74565秒（40.50分）**、
  12workers/chunk300/fresh pools57generations、throughput6.92/s（同時刻の
  anchored enum/C4-free SAT CPU負荷を含むelapsed）、verified16,807,bad0,missing0,
  SAT0,prooffail0,stderr0、alerts/incomplete/retry0。
- 全16,807 **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0**、
  0SAT/0fail/0missing、全deletion_free additions-only。
  ```
    solve_s sum                 1,695.9703 (mean.1009,min.0119,max.6733@idx16386)
    conflicts sum               8,563,295 (mean509.5076,min40,max2,804@idx8533)
    decisions/propagations      10,620,321 /2,645,456,116 restarts207,145
    proof lines                 238,436,898（add99,021,404/del139,415,494）
    raw/xz bytes                1,573,749,803 /252,320,120（240.63MiB）
    drat-trim sum               8,863.923秒 (mean.5274,min.223,max1.921@idx16376)
    drat lemmas/core/res steps  99,038,211 /6,441,511 /337,002,090
    RATcore positive rows       0
  ```
  Slowest solve idx16386(m101): .6733秒/conf1,074/drat1.1300秒/xz22,724B。
  Largest xz idx8533 70,764B/conf2,804/solve.3594秒。Longest drat idx16376
  1.9210秒/xz18,252B。Integrity summarize87.05秒 checked16,807 bad0。
  Fresh sample **219/219 VERIFIED bad0**67.55秒。Postaudit16,807 rows target12/
  metadata/RAT0、CNF snapshot76/76。Sorted SHA
  `bfac7720f22771e149194470ae37c5888debea56d44a22c8417b992574b01213`、
  completion SHA `28a67cad09466c2dba7154a75aae94957d0f34aa83066320162eaca718af3e79`。
- **十二target a12–a23全201,684 tuples**：
  ```
    a12 16807 solve1695.9703 conf8,563,295 raw1,573,749,803 xz252,320,120 drat8863.923
    a13 16807       3252.3752    16,660,407   2,383,911,840   393,947,064     8409.559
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
    合計201684    35005.7316   230,987,580 25,825,065,906 4,806,224,300   90458.765
  ```
  raw24.051GiB→xz4.476GiB。十二target個別machine verification、独立C++ full
  再現＋全tuple DRAT二系統。Encoding/WLOG/checker trusted、Lean未形式化。
  Proof bodies a12約241MiB xz integrity後scratch削除、compact ledgers/hashes/
  controls/reverifyのみtracked15.44MB。K3574新規、K3572/K3517更新。
  Tracked `w37-drat-a12-round38-20261227`。

## 3. AI・検証・容量・最終commit

- AI round38両model成功：Muse exit0 **71.16秒・285語**、DeepSeek V4.1 Flash
  exit0 **140.27秒・277語**、tool calls/errorなし、4提案ずつ。Muse: mass-formula
  certificate、**Moore-layer Hall sieve**（fixed C5 external exclusive neighbors
  各cycle vertex6必要、short listならC4-free cover即不可能）、common-neighbor AMO
  corrected（adjacent pair0/nonadjacent≤1）、outer-involution quotient。DeepSeek:
  voltage code（representation errorでreject）、**stabilizer-anchor incidence/orbit
  table**、C5–C5 double-coset compatibility、C5-neighbor constraints ILP underspec。
  Scout assessment：Muse#2 exclusive-neighbour sieveが最高価値・数分で試せる新規
  こと、Muse#3 redundant propagationはaux blowup注意、DeepSeek#3 weak/partial。
  Round38実成果はc4enum/c5enum/c4freeSAT/DRATから。AI提案sieveは未実行・
  未検証としてREADMEへ。Tracked `w37-ai-scouting-round38-20261227`raw/answers/meta/
  README保存済み。
- K3517/K3571/K3572/K3574 validation等最終確認。K3574 verification/verified、
  K3571 updated computation/computed。
- **Round38主成果**：anchored C4 naive DFS520.56M nodes/118 emitted allvalid known
  （0.316% conditional target）、independent anchored C5 bounded68.74M nodes/14
  allvalid known、C4-free direct SAT exact986k/1.149M-clause CNFs portfolio
  14timeout/2crashes/0SAT0UNSAT、DRAT a12完遂十二target201,684 machine-verified。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
