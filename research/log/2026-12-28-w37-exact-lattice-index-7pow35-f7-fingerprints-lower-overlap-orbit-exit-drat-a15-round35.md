# log: 整数trade lattice exact index **[K_Z:L_ex]=7^35**, K/Z quotient (Z/7)^35・Smith 1^140,7^35、F7 fingerprints new30件、known-orbit再結合 c51–49で81新explicit H_A transports全既知orbit、DRAT a15 — 2026-12-28 round35

開始時HEAD=648a2e3180（origin同一）。Round35は **K3555の整数latticeを完全解決**：
`[K_Z:L_ex]=7^35` exactly、`K_Z/L_ex≅(Z/7)^35`、spread-difference generator
Rのnonzero Smith invariants `1^140,7^35`。F7 fingerprintsをK3558の30新transport
へ拡張（全distinct・sampledと非衝突）。Known-orbit recombinationをc51,c50,c49
へ延長し追加unique outside-known-orbit transports **81件**（全てH_A、spwalk
81/81 known1428 hits）を得たがnew orbit/asymmetric0。DRAT a15完遂（結果下記）。
新規 **K3561**、既存 **K3555/K3560/K3430** をround35知見で更新。AI両model成功。
Teammateはcommitせずrootが検証・curate。

## 1. K3555更新: exact integer lattice index7^35・Smith invariants

Worker snf-lattice35（task-165）。Tracked round33 rank/span結果にexact integer
lattice computationを追加。
- Generator R：1175×400 integer rows `R[i]=1_{spread i+1}−1_{spread0}`
  (i=0..1174)。Tracked1176 spreads size50・`N·1_U=1`確認、`N R^T=0` exact、
  R entries{-1,0,1}、rank(R mod1000003)=175⇒rank_Q175=kernel dim。
  R rowsは全signed exchange vectors L_exを生成（spread差全体）。
- `d=gcd(all175×175 minors of R)=|tors(Z^400/L_ex)|=[K_Z:L_ex]`
  （rank175 matrix determinantal divisor、K_Z primitive）。
- **Explicit sampled175-minor exact GMP Bareiss determinant**：
  `Δ=−177351916805817681374485757301340217669878940953500`
  `=−2²·3²·5³·7³⁵·13·119993·66694912729`、mod3 primes cross-check。
  よって`d|Δ`、`v7(d)≤35`、dの素因数候補は2,3,5,7,13,119993,66694912729のみ。
- **Full Rのexact modular ranks**：
  q=7→**140**、q=2,3,5,13,119993,66694912729（and1000003）→**175**。
  他primeはdを割らない（もし割れば全175-minor zero modq）。mod7 rank140は
  最低35 Smith factorsが7-divisible⇒`v7(d)≥35`。上界と合わせ**v7(d)=35**、
  **d=7^35=378818692265664781682717625943** exactly。
- Exactly35 factorsの7-valuations合計35⇒各7、remaining140は7と互いに素で
  積が7^35を割る⇒各1。**Rのnonzero Smith invariants=`1×140,7×35`（zero225）、
  `K_Z/L_ex≅(Z/7)^35`、`7·K_Z⊆L_ex`**。Round33 lower bound7^35 sharp achieved。
- Corroboration：random exact12 minorsのv7は11個35・1個36、gcd2·7^35。
  First greedy minorは7^70で上界が粗く、単一sample0 minor＋full modular ranksで
  exact確定。Elapsed~10秒。
- **K3555更新**：title/scope/evidence/artifactsをexact index/SNFへ更新。任意tradeは
  Q上exchange vectors span（full kernel）、F2ではknown10080 masks含む。整数
  latticeの差はexact `(Z/7)^35` quotient、D_row0 outside L_exは既知tracked trade。
  非負/conformal整数生成や新circuit/trade/cover非存在は引き続き主張しない。
- F7 fingerprintsも同certificate内: K3558 30 candidates **30/30 distinct**、
  literal10080/orbit39000/K3550のfingerprint・mask sets hit0。w25 hist
  `{0:6,1:7,2:3,3:1,4:4,5:4,6:5}`。Known∪orbit distinct49069、＋K3550 three
  49072、＋new30も別fingerprint。Finite sample内分離の拡張。K3560へ追記。
- Tracked `w37-snf-lattice-round35-20261227`1.9MB README/REPORT/summary/
  index_snf_certificate/c52_f7_fingerprints/12 minor txt/R_exchange_1175.txt/
  scripts（det_tool.exe等除外）。

## 2. K3561: Known-orbit recombination c51,c50,c49 — 81新explicit known-orbit H_A transports、new orbit0

Worker orbit-exit-low35（task-167、K3558のfollow-up）。Tracked round34 scriptsを
再構成、orbit39000 occurrences vs literal10080、BOTH少なくとも片側nonliteral。
CP-SAT residual third completions endpoints除外、enumerate_all_solutions、
1 solver worker per core16並列、per-core cap5秒・max100 sols。
- Recreated scan files tracked round34とbyteidentical。Solved pairsはraw histogram
  からboth-literal OK pairs（c51:72,c50:80,c49:68件）除外。Raw OO/OK/solved：
  c51 OO19234/OK10013/solved29175、c50 30531/15545/45996、c49 49334/25166/74432。
- **全c51,c50,c49完了、UNKNOWN0・limit_hitfalse**。Max elapsed c51.336秒/
  c50.112/c49.106、driver walls88.7/135.9/226.6秒。
  ```
    c   solved  INFEASIBLE  OPTIMAL(each1 extra)  extras  literal known10080  outside sampled  spwalk known1428
    51  29175   29159       16                   16      5                    11 unique/11 occ  11/11
    50  45996   45939       57                   57      3                    54 unique/54 occ  54/54
    49  74432   74413       19                   19 occ  2                    16 unique/17 occ  16/16
    合計149603 149511      92                   92occ/91unique 10                 81 unique/82 occ 81/81
  ```
  c49 same outside mask prefix400920a2…がOK[7233,649]とOO[2364,7233]の2coresから
  返り、occurrences17=unique16。
- All92 additional occurrences clean-room validation：100 distinct lines、manual
  point loads全2、residual demand exact、distinct from both endpoints。実装の
  初期assertはextraがendpoint residualsとlinewise disjointと誤仮定→failure、
  complete endpoint selection除外のみが正しいと修正（extraはendpoint lines再利用可）。
- Outside-sampled unique **81件**（c51 11+c50 54+c49 16、occurrences82）は全て
  **非B-fixed・profile H_A exact `{0:2356,1:1664,2:456,3:72,4:2}`**。
  c51–49追加にはH_B/Y0_type/unmatched 0（c52のY0_type10件は下位overlapで出現せず）。
- Tracked compiled spwalk（tracked transvections.bin/known1428_hex、cap5M,
  seed180302,16threads）：
  c51 **11/11 hit** steps331..465628 median58548 wall.932s、
  c50 **54/54 hit** steps1303..658868 median89592 wall.375s、
  c49 **16/16 hit** steps2729..291497 median102141 wall.292s。
  合計**81/81 positive known1428 hits**、terminal masks valid100-line loads2/in known。
  ⇒全て既知Sp orbit transports、new orbit/new profile/asymmetric/trivial-stabilizer
  coverではない。Positive membershipのみ主張、negative未hitなし（misses0）。
- Independent verify_low35.py **verified:true**：全149,603 raw records再play、
  clean-room geometry、scan byteidentical、counts/profiles/spwalk81/81/duplicate再確認。
- K3558 c52 outside30件（20H_A+10Y0_type）と合わせ、sampled49,069外のexplicit
  known-orbit transportsは**111 unique covers**（H_A91件+Y0_type10件）。Known orbit
  がsampledより遥かに大きいことを示すが、新orbitは見つからず。
- Lower overlapsでadditionalは非単調（c52 37→c51 16→c50 57→c49 occurrences19）。
  c48以下・other pairs未検査、CP-SAT exact statuses（DRAT未export）、new orbit/
  asymmetric/Y0 E0非存在は対象外。大容量per-core raw JSONはscratch集計後削除、
  trackedにはcompact root/worker summary/candidates81/spwalk membership/logs/
  REPORT/independent verification/scripts/TSV。K3561新規。

## 3. DRAT target15全16,807 tuples — nine-target closureへ

Worker drat-a15-35（task-166）がcorrected target16 encoder/runnerをtarget15へ
下方一般化。FixedK8,x343 Skew0,y C12 m。A Z0 exact-one、B Σx=target−1=**14**、
C outside AMO/双方向含意、D C12¬(x∧y)、E redundant Σy=target−8=**7**。
**Controls82/82 OK**（144.09秒）：target15 fresh mtotalizer bounds全10m、x14 SAT
vs13/15 UNSAT、y7 SAT vs6/8 UNSAT、joint accept(14,7) reject neighbors。
Target16 vs round34、17 round33、18 round32、19 round31、20 round29、22 round28、
23/24 round27 DIMACS byte regressions exact（40比較含む）、base A,C,D targets15–24
同一。Target24 idx7890 SAT decoded valid tracked verify_found、tracked a24 witness
forced projection equal。All16807 tuple/geometry audit OK mismatch0。CNF totals
vars84,698,737/base69,495,861、clauses611,653,669/base205,193,024、x-card
aux3692/clauses20705/top4035、y-card bound7 per m。
- **Full run** PID24900 **01:24:36→01:58:09 JST elapsed2,013.34474秒（33.56分）**、
  12workers/chunk300/fresh pool57generations、rate8.35/s、verified16,807,bad0,
  missing0,SAT0,prooffail0,stderr0、alerts/incomplete/retry0。Hard idx9219:
  solve3.5437秒/conf19,109/raw2,001,397B/xz389,892B/drat2.264秒。
  ```
    a15 ledger                       16,807 UNSAT_VERIFIED,drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      2,976.8191 (mean.1771,min.0551,max3.5437@9219)
    conflicts sum                    19,033,087 (mean1132.45,min302,max19,109@9219)
    decisions/propagations/restarts  23,630,116 /5,326,570,821 /625,530
    proof trace lines                333,419,857 (add148,120,662/del185,299,195)
    raw/xz bytes                     2,702,592,831 /443,269,392
    drat-trim time sum               7,276.851秒 (mean.433,min.195,max2.264@9219)
    drat_lemmas/core/res steps       148,137,469 /14,890,790 /590,378,681
    RAT core positive rows            0（全deletion_free additions-only）
  ```
- Integrity `summarize.py`31.38秒 checked16,807 bad0。Fresh deterministic sample
  **200/200 VERIFIED bad0**17.14秒。Postaudit rows16807 all target15 metadata/
  paths/RAT0、CNF snapshot76/76一致、sorted SHAddd6c147…a40e89、raw55d3c29…c3d95c。
  No proof failure。
- **Nine-target closure normalized partial a15–a23全151,263 tuple DRAT VERIFIED**：
  ```
    target  tuples  solve_s    conflicts   raw proof B       xz proof B      drat_s
    a15     16807   2976.8191  19,033,087  2,702,592,831     443,269,392     7276.851
    a16     16807   3008.1296  20,305,369  2,871,770,839     473,372,776     7230.678
    a17     16807   2758.9927  19,955,542  2,886,369,604     472,440,532     6751.352
    a18     16807   2918.7584  20,737,312  2,987,919,130     497,138,896     7031.238
    a19     16807   2652.9994  20,296,113  1,448,271,200     345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605     368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349     407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199     344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324     375,222,968     6560.811
    合計   151263   26681.5744 187,043,009 19,261,368,081  3,727,840,880   64453.731
  ```
  xz合計3,727,840,880B=3.472GiB、raw19,261,368,081B=17.939GiB。九target全row
  UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、0SAT/prooffail/missing。
  別実装C++ full再現＋全tuple独立DRAT二系統。Encoding/WLOG/checker trusted、
  Lean未形式化。Proof bodies a15約423MiB xzはintegrity後scratch削除、compact
  ledgers/hashes/sources/controls/reverifyのみtracked15.36MB。新 **K3562**、
  K3559/K3517更新。

## 4. AI・検証・容量

- AI round35両model成功：Muse exit0 **118.21秒・253語**、DeepSeek V4.1 Flash
  exit0 **170.73秒・254語**、raw tool calls/errorなし。8 round34提案を除外した
  fresh proposals。Muse: F7^35 fingerprints上の低次PSp不変量/MQ lift、H不変covers
  （order6/SL2型; order7不在等）、F2 syndrome、Pluckér quadric section。
  DeepSeek: F2 kernel上mod4 quadratic lift（degree=2強制の新しいBoolean quadratic
  formulation）、m4 cover split→E0、involution quotient、incidence-code
  automorphism group。Scout assessment：fresh liveはDeepSeek#1 mod4 quadratic
  lift（新規代数modelだがnew odds低）、Muse#1低次F7 invariant orbit screen、
  Muse#4 quadric 14変数過剰決定。残りは既存対称性分類・m4 splitting・F2 span
  fullと重複/弱くreject。Round35実成果はexact SNF/pair/probeから。未検証提案は
  tracked READMEへ保存。Tracked `w37-ai-scouting-round35-20261227` raw/answers/
  meta/README保存済み。
- K3430/K3517/K3555/K3559/K3560/K3561/K3562 validation err0/warn0・artifacts
  欠落0。K3555/K3560/K3561 computation/computed、K3562 verification/verified。
- Round35主成果：**exact integer lattice [K_Z:L_ex]=7^35・Smith1^140,7^35・
  quotient(Z/7)^35**、F7 fingerprints new30 distinct、known-orbit recombination
  lower-overlap81新explicit H_A known-orbit transports（all81 spwalk hits）、
  DRAT a15完遂で九target151,263 tuples machine-verified closure。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
