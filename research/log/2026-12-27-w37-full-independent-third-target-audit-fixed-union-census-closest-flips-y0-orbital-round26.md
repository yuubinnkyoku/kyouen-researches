# log: capstoneを別実装で全50,421行完全独立再現（a21/a22/a23 zero mismatches）、既知a24固定union census負、known10080全50.8M pair差connected/B-stableでcomponent flip負、Y0 orbital・kernel S40 UNKNOWN — 2026-12-27 round26

開始時 main 683ca4418b（originから10behind）。Round26新規 **K3521**（既知明示
a24 tradesのfixed-union U24/U23 exact-cover census：U24分解は既知2のみ、
全U23 subunions unique known solution、extra0）、**K3522**（known B-fixed
10080全unordered pairs50,798,160のsigned difference component exhaustive
census：全pair single connected B-stable、nonstable0/disconnected0 →
component flip新cover0）。既存 **K3517** capstoneへ別実装full独立再現
（a23/a21/a22全50,421行zero mismatches）追記、**K3484** a21/a22 full独立
再現追記、**K3475** round26 orbital branching bounded追記、**K3476** round26
kernel proof追記。Teammate/AIはcommitせずrootが検証・curate。

注: round26新規2項目は当初K3519・K3520としたがoriginが別laneの
K3519-universal-rows・K3520-pm-exact-odd-and-two-onesを既に採用していたため
重複検出。Main既存は変更せず、本lane新規を**K3521（fixed-union census）・
K3522（closest flips）**へ再採番してから統合。K3517/K3518はround25既に確定済み。

## 1. K3517/K3484更新: capstone a23/a21/a22を別実装で全数完全独立再現

- Round25独立auditはsample12 rowsだったが、round26 worker audit-full26が
  tracked `w37-audit-backtrack-round25-20261227/indep_enumerator.cpp`を
  **一切patchせず** byte copy・独立compile（source sha9bc623c7…0e22、
  exe sha63b39a45…9b25、geom sha2678e285…d88）。単一thread CLIに明示idx listを
  渡す16process poolで各target全16,807 tuplesを再列挙。
  ```
    target  rows tracked/indep  mismatches  wall(s)  independent nodes/leaves/Dleaves
    a23     16807/16807          0          326.359  16,191,092,792 /4,399,290/67,606,812
    a21     16807/16807          0          303.264  14,270,914,021 /270,018/2,050,902
    a22     16807/16807          0          311.431  15,270,782,727 /1,345,806/14,218,344
    合計    50,421/50,421        0                  45,732,789,540/6,015,114/83,876,058
  ```
  - 各targetでcrossers,nodes,leavesByK,completionsTried,Dleaves,exactCalls,
    exactNodes,found,cappedの全field一致。col0–9 normalized textも完全一致、
    tuple geometry-derived mismatch0。
  - invocations a23 70,660,296/a21 2,266,614/a22 15,294,132。found/capped/
    exactCalls/exactNodesすべて0。Extrema/row class/leaf distribution/summary
    crosscheck全true。
  - Worker logs 48本exit0/stderr空、worker-wall sum14,660.891秒。Hashes:
    tracked finals a23 ac34c4fb…、a21 7acc56b6…、a22 ce74adc2…；
    indep rows_all a23 654dde47…、a21 cf134c39…、a22 7b01a079…；
    progress_all a23 4318903e…、a21 97a9ed10…、a22 089db78c…。
  - Sample idx0 benchmark0.314s、controls a23 0/4/7/6320/7890/9219・a24 idx7890
    positive control nodes45,617/found1/exact P/N lists一致。
  - ⇒ Capstone a23否定（ひいてはa21/a22/a23全exact negatives）は単一custom
    backtracking実装依存でなく、**構造の異なる独立実装が全50,421行を完全再現**。
    依然finite exhaustive computational confirmationでDRAT/Lean/formal proof
    ではないが、信頼性は大幅に強化。Round25 logの「a22はsampleのみ」は
    round26でfull独立再現済みへ更新。
- tracked `w37-audit-full-round26-20261227`18.09MB（独立exe除外）README/REPORT/
  results_full_round26.json/3 comparison JSON/rows_all/progress_all各target/
  run_a*.json/48 worker logs/SHA256SUMS/scripts。

## 2. K3521: 既知a24 trade固定union U24/U23 exact-cover census（AI Muse提案）

- Worker trade24-dlxがtracked primary first=`a24_normalized_hint.json`、
  second=`a24_second_trade.json`、control=round22 conjugated firstを使用。
  Geometry tracked quotient/common sha12b0eff7…。両primary manual+common.verifyで
  valid：sizes24/24、disjoint、各side pairwise skew、同一192点 hist{0:208,1:192}、
  support192、incidence-connected component[24,24]ただ1つ（indecomposable）。
- **U24 census**: U24=R-side24本のunion192点。完全に含まれる全直線:
  ```
    input            contained lines  partitions  unordered pairs  distinct trades  extra
    first                  48              2              1               1            0
    second                 54              2              1               1            0
    first_conj(control)    48              2              1               1            0
  ```
  2 partitionsは既知R-sideとA-sideのみ。DLX COMPLETE nodes49/rows_tried48、
  独立bitmask DFSも同じ。Prior tracked first decompositions candidate48/solutions2と一致。
  追加partitionなし→これらU上に新a24 tradeなし。
- **全24 U23 subunions**: 各R-line rを除く184点。U23内直線から23本skew exact cover全列挙。
  ```
    input     U23数  contained lines each  solutions each  total  known  extra  DLX nodes total
    first      24          39                    1            24      24     0        576 (24 each)
    second     24          43                    1            24      24     0        576
    control    24          39                    1            24      24     0        576
  ```
  各唯一解は既知R\{r}そのもの。追加partial-spread a23 trade0。独立bitmaskも同counts。
- Optional NetworkX Aut attemptは300秒超でkill、aut claimなし。
- 意味: Muse fixed-union exact censusは両既知U24・全72 subunion（primary2+control）で
  新a23/a24 tradeなし。Capstone K3517のmin volume24 conditional computationalと整合。
  固定unionのみのbounded negativeで全a24/a23 trade非存在証明でない。
- tracked `w37-trade24-census-round26-20261227`0.29MB README/REPORT/results.md/
  census.py/common/output summary+3 detailed+75 checkpoints/logs。

## 3. K3522: known10080全pair差のconnected/B-stable census — component flip完全負

- AI Muse#2提案closest-cover component flipsをworker closest-flipsが全pair検査。
  Tracked known10080（orbit_closure mask_hex）と固定B line perm。任意の異なる
  s,tについてd=t−s signed difference supportのincidence graph componentsを解析。
  各pointのsupport linesは同一component、合計signed load0から各componentは
  balanced signed trade。s,t B-fixed⇒d B-invariant、Bはcomponentsを置換。
  Component flipが非B-stableならliteral B-fixed census外へ出る可能性。
- **全unordered pairs C(10080,2)=50,798,160**をC++ uint64 bitsetで走査。
  overlap histogramは1..76の非零69値（66,69,70,71,73–75は0 pairs）、合計
  50,798,160で全pair被覆。例ov76:5712,ov72:12096,ov68:1512,ov64:10080,
  ov60:22512,ov48:126000,ov40:525840,ov24:2559984,ov8:125664,ov1:2688。
  Signed support size2(100−overlap)、trade volume100−overlap∈[24,99]。
  Nearest overlap per cover: ov76 4284 covers, ov72 1262等 mean70.1054。
- **Component census両adjacency定義**:
  ```
    definition/graph       overlap range  pairs scanned connected disconnected nonstable_pairs/components candidate flips
    all-support               45..76         全pair       全pair        0               0/0                 0
    all-support                1..44         全pair       全pair        0               0/0                 0
    cross-sign only           45..76         全pair       全pair        0               0/0                 0
    cross-sign only            1..44         全pair       全pair        0               0/0                 0
  ```
  All-support scan1.56秒(≥45)+31.61秒(<45)。Cross-signはopposite-sign間のみ
  共有点adjacencyの細かい定義、各点で同数±があるためcomponent balanced。
  それでも全pair connected。Earlier independent analyze.exe uint8 BFSでも
  overlap≥45全pair1 stable component。
  よって全既知s,t差dは**single connected B-stable signed trade**。
  Component flipはwhole dをflipしs→t/t→sの既知coverに戻るだけ。
  Nonstable pair/componentは全50.8M pairsで0、candidate flips0、spwalk不要。
- Independent Python bitset verify.py:400 uniform random pairs＋60 low-overlap
  (ov1..8 extreme)＋全5712 nearest ov76 pairsで両graph connected・B-stable・
  flip後loads{2:400}確認。Ov76 nearest5712はdistance48=volume24の既知a24 switch、
  K3517 min volume24と整合。
- 限界: literal known10080内pair差のincidence-component decompositionのみ。
  Connected signed difference内の任意conformal sub-tradeは排除せず、非B-fixed
  known transportsや10080外cover同士・他family/m4 coversは対象外。新orbit非存在
  証明でない。Component flip方式からの新explicit coverは0。
- tracked `w37-closest-flips-round26-20261227`0.18MB README/REPORT/results.json/
  histograms/fastdecomp/fastcross/pairs/verify.py/nearest/ov summaries/logs。

## 4. K3476更新: signed-kernel S40 longer portfolioもUNKNOWN、原因判明

- Worker kernel-proof26がverified builder byte copy・unit tests28checks/21,708
  solves・controls all_ok再確認（CNF counts/clause SHA trackedと一致）。
- Round23 CaDiCaL rc1原因: proof loggingでなくPySAT1.9.dev27 Cadical195/
  Kissat404 `.interrupt()`がNotImplementedError→timer armをwatchdogがkillしていた。
  Kissat404はnative0xC0000005を2度起こしunusable。Plain cadical195 solveは動作。
- Final4arms780秒（driver elapsed825.943=780+45grace）:
  - glucose42 direct seed20261227: graceful **UNKNOWN** solve780.019秒、
    conflicts1,304,742/decisions1,942,053/restarts2,590/propagations623,394,498
  - maplecm totalizer: graceful **UNKNOWN** solve780.003秒、conflicts691,163/
    decisions973,052/restarts1,534
  - cadical195 direct plain・cadical300 totalizer plain: interrupt不能で外部
    watchdogがcutoff kill、rc1/status json solvingのまま・stats/proofなし
    （externally stopped bounded UNKNOWN、正当terminal timeoutとは別扱い）
- SAT witness/UNSAT proofなし、S40未決・新rigorous boundなし。Capstoneで
  computational min24は成立したがstrict rigorous a≥15のまま、S40 theorem未取得。
- tracked `w37-kernel-proof-round26-20261227`0.09MB README/REPORT/
  portfolio_final/results/logs/units/controls/source。

## 5. K3475更新: Y0 H=D16 orbital branching C++ bounded実行

- Worker y0-orbital26がcapacity2 propagation＋stabilizer-aware orbital branching
  `orbital_cover.cpp`実装。State(S,F,G≤H)、G-orbit O free lines、rep r=min(O):
  A=forbid all O(G same)、B=select r and G←Stab_G(r)=G&FIXMASK[r]、
  |G|<2で通常point branchingへfallback。Soundness proof: propagation H-equivariant、
  G' exact setwise stabilizer、各G-orbit completionsはA or Bのtranslateを持つ
  inductionで全H-orbit被覆、feasible Z除外せず。
- Validation: Python reference orbital DFS vs brute synthetic12 instances、
  orbital leaves/orbits==brute solutions/orbits全一致（例36 sols/8orbit→18leaves/
  8orbit、UNSAT0）。Parameterized C++ SAT instance18 leaves/8orbits=brute36/8、
  UNSAT EXHAUSTED_UNSAT。Real H E16 trace:8 masks=2 orbits size4を両方被覆。
  Standard orbital branchingはlex-leaderでなくlex-min repsがdirect leafとは
  主張しない。全run --checkでinvariant violations0。
- Final18 runs（p1 10×360秒＋p2 8×240秒、合計5,520 CPU-run-s、16 threads?各single-thread）:
  total nodes **422,805,504**（orbital_nodes85=G16:82,G2:3; point nodes422,805,401）、
  max selected depth **50/100**、found false・all18 TIMEOUT、stderr空。
  P1 depths38,35,38,40,38,39,39,49,38,50、p2 best45。
  Orbital nodes85のみ：free300中256linesがsize16 orbitsで代表選択後stabilizer縮小、
  通常exact coverに戻るため削減は限定的。Round24 capacity2 58.28M nodesから
  約7.25倍探索したがE0 witnessなし。Time-truncated非網羅でUNSAT証明なし。
  K3518 stabilizer/orbit構造の実探索応用。固定Y0依然open。
- tracked `w37-y0-orbital-round26-20261227`0.57MB README/REPORT/results_summary/
  table/source/validate/runs18/logs。

## 6. AI・検証・容量

- **AI round26両モデル成功**。Muse exit0 52.87秒・275語。DeepSeek V4.1 Flash
  exit0 182.28秒・266語。両方timeout内・errorなし・raw text event1。
  Muse提案: (1)a24 sum-switch catalogue d_i±d_j、(2)closest-cover component
  flips、(3)E_- stabilizer screening、(4)proof-logged a23 crosser。
  DeepSeek提案: (1)known partial-spread a24の26-line spread completion census、
  (2)LRAT-certified a23 crosser refutation、(3)B-minus binary[196,84] code
  Aut/low-weight orbit census、(4)B-pair MITM for Y0。
  Scout ranking: closest flips最上位（round26で全pair exhaustive negative実装済）、
  sum-switch/ spread-completionはbounded secondary候補、proof-logged a23も
  proof blowup risk、B-minus MITM弱。E_- stabilizer screeningはB非可換で
  unsoundとの注記。未検証提案として保存。tracked `w37-ai-scouting-round26-20261227`。
- K3390/K3473/K3475/K3476/K3478/K3480/K3482/K3483/K3484/K3517/K3518/
  K3521/K3522 validation err0/warn0 artifact欠落なし。
- Round26主成果: capstone a23/a21/a22を別実装が全50,421行完全独立再現、
  known a24 fixed unionsとknown10080全pair differenceの2つの新exhaustive
  negative census、Y0 orbital/solverとkernel longer proofのbounded続行。
- 全worker停止・scratch/cache削除後commit/push。K-ID collision K3519/3520は
  K3521/3522へ再採番済み。Round26 final commit/pushは下記。
