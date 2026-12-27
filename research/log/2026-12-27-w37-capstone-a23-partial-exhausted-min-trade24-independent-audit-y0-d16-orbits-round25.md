# log: CAPSTONE partial a23 homogeneous exact消去→全trade a<24不存在・最小volume exactly24 conditional computational、独立実装audit36/36一致、Y0 stabilizer D16とE16 closure8/E24 images48 — 2026-12-27 round25

開始時 main 78e1b3854f。Round25新規 **K3517**（partial-spread a23を
TARGET23 NN15 homogeneous fully-fixed exact backtracking全16,807 tuples found0、
全trade a<24不存在→既知a24実例と合わせminimum trade volume exactly24
conditional computational）、**K3518**（固定Y0幾何stabilizer H≅D16 order16、
points25×16/free22 orbits、E16 H-closure8 masks新4、E24 images48、H-lex CP-SAT
300秒boundE0改善なし）。既存 **K3390** canonical capstone更新、K3473/K3476/
K3478/K3480/K3482/K3483/K3484 titleへ後続最終下界注記。K3517へround25独立
audit結果追記。Teammate/AIはcommitせずrootが検証・curate。

注: round25成果は当初K3485・K3486としてcommit/pushしたが、originが同時期に
別laneのK3485-two-token-z13-y2-boundary・K3486-two-token-z13-y3-boundaryを
既に採用していたため重複を検出。既存main番号は変更せず、本laneの新規2項目を
**K3517（capstone）・K3518（Y0 stabilizer）**へ再採番し、自身の参照・log・注記を
更新した。Origin既存K3485/K3486はそのまま保持。

## 1. K3517 CAPSTONE: partial-spread a23 homogeneous exact消去

- Tracked round24 `w37-partial-general-round24-20261227/pback_general.cpp`
  （source sha4b2c6ef3…b3dd4）を保持参照し、a23 mode/dispatch `TARGET=23,NN=15`
  とgeometry path/commentのみ限定diffで追加。MAXT24配列内。既修正の
  exactCoverN local rem2 pointer、dmask.zero()、foundP line0、crossers50..56
  inclusive、assert NN=TARGET−8・Z1pop=8*NN維持。
  Binary sha **e78bbcc624d977d7cae939c0d2aae6001ad784e9cdf9b60903666d40375cdfee**、
  final source sha **a47c4581bbea741cb91a3e9e310c3eb6a853ca130f616909aeed49fde43a7eb4**。
- 一般分解TARGET23 NN15: WLOG P0=line0,N1,N13,N19。残りpoints3..7 crossers
  各7→7^5=16,807 tuples。Z0 off-line0 56点をC-lines pairwise skew exact cover
  （k本）。D=22−k本をC12から選び、NC=8k−56とR=8dのZ1=8(a−8)=120点を
  NN15本のN-extra linesがexact partition。
- **Single process invocation、fully-fixed homogeneous 16 threads**、15:00:55開始、
  raw progress_a23.tsv→final progress_final.tsv(idx0..16806 contiguous):
  ```
    tuples completed             16,807 /16,807  missing0
    elapsed                      581.982秒 (~9.70分)
    C-DFS nodes                  16,191,092,792  min895,789@6320 max2,983,765@9219
    capped tuples                0
    leaves by k                  k16:126 + k18:8,820 + k19:45,360 + k20:215,712
                                 + k21:1,075,788 + k22:3,053,484 =4,399,290
    completionsTried             4,399,290
    D-leaves                     67,606,812
    d0 leaves k=a−1=22           3,053,484
    exactCoverN invocations      70,660,296 (early necessary checks含む)
    recursive exactCalls/Nodes   0 /0
    found                        0
    rows with leaves             16,806
    rows with k≤21 leaves        16,758 (=rows with Dleaves)
    rows with only k22 leaves    48
  ```
  all_rows_invariants_ok true、violations[]。Raw sha ca2316bb…e0962c0a、
  final sha ac34c4fb…1528e9。全exactCoverN呼出しはsound early checks
  (`nc>=NN`, every Z1 point candidate)でreject、Rec未到達。Rec自体はa24 controlで
  正にexercise。
- **Controls/regressions/determinism/audit**:
  - Fresh a24 positive control同exe TARGET24 NN16 tuple7890: FOUND valid P/N24/24、
    hist{0:208,1:192}、nodes45,617,k20:4,k21:14,k22:47,k23:75,completions140,
    Dleaves8,593,exactCalls1/exactNodes16、round23/24 refと全一致、common.verify ok。
  - Same binary single-thread rows0..11,7890: a20がround23 progress_final、
    a21/a22がround24 progress_final/a22_finalと13/13 exact一致。
    a23自身もprefix12+hintのsingle-thread vs16-thread full13/13全field一致。
  - Audit ok=true: geometry==common.get_geom、全16807 tuples skew/cross、raw==final、
    log totals==summary、control以外FOUND0。
- **Independent audit別worker audit-backtrack25**:
  - No soundness bug/numeric discrepancy/mislabeled row/hidden capped-found missing。
  - F7 symplectic formからgeometry独立再生成、tracked/a23 geomとhash一致。
  - Explicit transvections+sympyで|G|138,297,600、stabilizers345,744→6,174→126→3、
    K1 orbit13=C1(49)・K2 orbit19=C2(42)・line400/pair22400再確認。WLOG normalization
    を独立再現。
  - C/D/N分解を両方向検査。early `nc<NN`・uncovered Z1 rejectはnecessary、
    Rec local rem2 skew enforcement、dmask.zero、foundP line0、counters/OpenMP/
    overflow/output labelsをsource audit、raceなし。
  - **独立single-thread C++ enumerator（別実装std::bitset）がa21/a22/a23各12 rows
    ＝36/36 rowsで全8 fields exact一致、mismatch0**。Sample idx0,4,7,6278,6320,
    7890,9219＋seed random4079,2264,12042,3917,7323。a24 control counts/exact P,N
    lists、a20 idx4/7/7890も一致。Early reject bypass sampleでa21 8,298・
    a22 54,292 rejected invocationsを追加探索しsolution0（necessityとconsistent）。
  - Independent raw aggregationがa21/a22/a23 totals/log/summaryと一致、全hash一致。
    a21/a22/a23各complete16807 rows、capped=found=exactCalls=exactNodes0。
  - Warnings: scopeはdisjoint-side partial-spread trade。Overlap-allowed一般tradeは
    共通line cancellationでより小さいdisjoint subtradeに帰着し、global boundは
    prior a≤20 exclusions併用。Full16,807全行の独立再列挙ではなくsample12＋
    controls/source audit/hashes。Formal proof/DRAT/LEAN/byte-identical recompileなし。
- **Capstone conclusion**:
  Partial-spread: a15..19 round9 CP-SAT、a20 K3482 exhaustive、a21/a22 K3484
  homogeneous exhaustive、a23本項homogeneous exhaustive ⇒ **partial-spread下界
  a≥24 conditional computational**。
  Nonpartial: a20 K3476 compact350、a21 K3478 630、a22 K3480 1050、a23 K3483
  1650全解決 ⇒ **nonpartial下界a≥24 conditional computational**。
  ⇒ **全trade a<24不存在conditional computational**。Tracked K3390の明示valid
  a24 trades（部分spread型、両辺24直線同じ192点を各1回be、24-spread分解rigid等）
  が下界を達成 ⇒ **trade minimum volume = exactly24 conditional computational**。
  Strict combinatorial lower bound a≥15は不変、formal proofでなくcomputer-assisted
  computational classification。新2cover/Y0非存在を意味しない。
- tracked `w37-partial-a23-round25-20261227`3.96MB README/REPORT/results_summary/
  a23 summary/progress raw+final/audit/source/ref/diff/controls/regressions/logs、
  `w37-audit-backtrack-round25-20261227`0.05MB independent enumerator/audit/report。

## 2. K3518: 固定Y0 stabilizer D16、orbit landscape、E16 closure8・E24 images48、H-lex CP-SAT

- Worker y0-orbits25がY0を集合として保つ幾何自己同型
  `H=Aut_geom(Y0)=Stab_PGSp(4,7)(Y0)` を明示列挙。 **order16、全員PSp内、
  abstract D16** `<r,s|r^8=s^2=1,srs=r^-1>` orders{1:1,2:9,4:2,8:4}。
  Explicit16 matricesがframe points/isotropic linesを置換しY0 setwise固定を直接検証。
  Orbit-stabilizer: tracked exhaustive GSp histogram tool再compile/rerun。
  276,595,200 projective elements、hist[100]=16（PSp16/outer0）、min overlap2、
  outer min4、sum overlap6,914,880,000、PGSp orbit17,287,200 images。
  K3290の完全分布と一致（wallのみ差）。再現は既知の確認。
- Orbit分解:
  ```
    points          25 orbits  16×25 (semiregular)
    all400 lines    31 orbits  16:21,8:7,4:1,2:2
    Y0 100 lines     9 orbits  16:5,8:2,2:2
    free300 lines   22 orbits  16:16,8:5,4:1
  ```
  Lines103/117はsize2 orbit `[103,117]`、8 elementsがswap、各D8 order8固定。
  D=points(103∪117)は単一regular H-orbit16点。Y0 lines137はregular trivial
  stabilizer、302はsize2 orbit `[146,302]` C8 stabilizer。Overlap-3 lines
  {117,137,302}は全てY0内。
- **E16 closure**: tracked E16:0..3 seedsはH不変でない。H-closureは
  **8 distinct valid E16 masks、2 orbits×4**。
  OrbitA: tracked E16:0,E16:2＋新規N4=`410541…`,N5=`4204a1…`。
  OrbitB: tracked E16:1,E16:3＋新規N0=`02102c…`,N1=`034022…`。
  全件E16,I408,hist{1:8,2:384,3:8}, defects exactlyD, stabilizer V4 order4
  （2 conjugate subgroups）。4新masks N0,N1,N4,N5は既存tracked168 w37-y0 text
  outputsに不在。Canonical lex-min reps orbitA=N4 `4105…`、orbitB=tracked E16:3
  `840462…`（global E16 min）。以前の「E16旧4 masksのみ」は観測sampleについて
  正しかったが、H閉包では8 distinctに拡張。
- **E24 closure**: tracked3 seeds各trivial stabilizer・disjoint free H-orbits
  size16→**48 valid E24 images**、tracked3以外45新（20は既存tracked raw outputsに
  存在、25はtracked未出現）。Defects D外。
- **H-lex-leader full300 CP-SAT**: Hの15非identity全員につき300-bit lex-minを
  線形化（aux Bool4,500/linear constraints26,940）、direct lex比較4,912テストで
  encoding audit。16workers seed1 300秒: **FEASIBLE canonical E16 E16,I408,Q8**、
  raw bound400→E≥0のまま、2nd solutionなし、bound改善なし、OPTIMAL proofなし。
  Canonical global E16 min hex
  `8404620065241110882410d2050242228440aa00c402189488208a01c03050904908448661001150028a89042e0c09282860`。
  Symmetry breaking factor16でもbound改善なし。固定Y0依然open、E0/E<16 witnessなし。
- tracked `w37-y0-orbits-round25-20261227`0.44MB README/REPORT/results/stab JSON/
  scripts/logs/GSp histogram/sb outputs。

## 3. AI・検証・容量

- AI round25: Muse **成功53.90秒・306語**（exit0, one text event）。Quota回復。
  DeepSeekは242.10秒でtimed_out=true exit1、raw stdout305B one step_startのみ・
  text0・error eventなし・answer空。Generation timeoutで数学的負でない。
  Muse提案: (1) known a24 pairの192点union U24と24個のU23 sub-unionsで
  partial a23/a24 fixed-union exact-cover census、(2) Y0 orbital DLX（active K3518が
  stabilizer/orbits/lexを実施）、(3) B-minus short codewords ISD（ただしnonB-fixed
  completionは新orbit証拠でないとscout校正、k82はsupport size）、(4) spwalk
  move-difference lattice/cosets。未検証提案として保存、追加実装なし。
  tracked `w37-ai-scouting-round25-20261227`。
- K3390/K3458/K3473/K3475/K3476/K3478/K3480/K3481/K3482/K3483/K3484/K3517/
  K3518 validation err0/warn0、artifact欠落なし。
- Round25の主成果: **trade minimum volume exactly24 conditional computational**
  （strict rigorous a≥15不変）、独立実装audit36/36一致。固定Y0はH対称性詳細化も
  E0未取得・global bound未改善。新非対称2cover候補依然0。
- 全worker停止・scratch/cache削除後commit/push。Round25 final commit/pushは下記。
