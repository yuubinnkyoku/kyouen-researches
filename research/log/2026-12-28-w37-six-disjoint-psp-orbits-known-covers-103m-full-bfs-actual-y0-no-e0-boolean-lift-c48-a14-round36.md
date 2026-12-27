# log: PSp(4,7) known 2-coversは単一軌道でなく **六つの互いに素な完全軌道**（計103,723,200 covers、stabilizer16×4軌道＋order4×2軌道）、全6 orbit actual-Y0走査でE0なし、exact Boolean e2 lift、c48既知orbit transports117追加、DRAT a14十target168070 — 2026-12-28 round36

開始時HEAD=251146d86b（origin同一）。Round36最大の発見は **K3566**：
K3554の五transvectionsによる完全PSp軌道BFSを六つのseedから完了し、
収集済みknown coversが単一PSp軌道でも単純な2軌道でもなく、**互いに素な
6 PSp軌道のunion、合計103,723,200 covers**であることを確定。小4軌道は各
8,643,600（stabilizer order16）、大2軌道は各34,574,400（stabilizer order4）。
Tracked targets全49,191行を六軌道が過不足なく被覆。全六軌道をactual Y0と
直接走査しoverlap minima 2/4/2/4/2/3・全てzero0 → **既知六軌道内に
Y0-disjoint E0なし**。O2はK3290 outer_GSp/16 histと完全一致しY0のouter
PSp partner確認。新規 **K3566,K3567,K3568**、更新 **K3550,K3558,K3560,
K3561,K3562,K3517**。K3561へc48追加。AI両model成功。DRAT a14完遂。
Teammateはcommitせずrootが検証・curate。

注：新規項目は仮番号K3563/K3564/K3565で作業したが、統合時fetchでoriginに別レーンK3563-d6-slice-law・K3564-c-cap-all-equal-resolutionが追加済みと判明。既存main番号は変更せず、本laneの新規3項目を **K3566（PSp六軌道census）・K3567（Boolean lift）・K3568（DRAT a14）** へ再採番し、自身のrelationとlog参照を更新。


## 1. K3566: Full PSp orbit census — six disjoint orbits known union total103,723,200

Worker full-orbit36（task-173、round36の新規 ambitious exact baseline）。
K3554五symplectic transvections `v=e1,e2,e3,e4,(1,1,0,0)` line permsを
generatorsとし、100-line coversを7×uint64 bitsetでC++ hash-set BFS。
Small orbit expected8,643,600=138,297,600/16、large34,574,400=138,297,600/4。
完了した各BFSは`complete=1 aborted=0`、pool check bad_pop/bad_hi/bad_hash全0、
queue emptyまで。Seedはtracked targetsから選び、各orbit rawを独立Python byte scanで
membership再現後SHA256・削除。O4はraw削除後actual-Y0再走査のため再生成し、
BFS raw SHAが初回と同一（deterministic）。Raw一時使用最大~2GB scratch、削除済み。

### 六軌道の完全size・target membership

```
 orbit seed/identity     size       stab  lit   orbDistinct K3550 K3558 K3561 Y0  found
 O1 Y0                  8,643,600   16   1512   5781       0     4     0    1   7298
 O2 literal row1        8,643,600   16   1512   5906       0     6     0    0   7424
 O3 literal row7        8,643,600   16   1512   5820       0     0     0    0   7332
 O4 K3550 A1 row49076  34,574,400    4   2016   7810       2    10    39    0   9877
 O5 literal row34 H_B   8,643,600   16   1512   5833       0     0     0    0   7345
 O6 literal row12 H_A  34,574,400    4   2016   7846       1    10    42    0   9915
 合計                 103,723,200         10080  38996       3    30    81    1  49191
```
- `orbit_sizes_sum=4*8,643,600+2*34,574,400=103,723,200`。
- Six orbits pairwise disjoint（G-orbits partition、target membership intersections全15
  組み合せ0）。全targets49191行（unique masks49184; groups重複あり）が
  `rows_found_in_K_orbits {1:49191}`、missing0。全group完全一致：
  literal known10080全件、orbit39000 distinct全38996件、K3550 A1/A2∈O4・A3∈O6、
  K3558 O1:4,O2:6,O4:10,O6:10、K3561 O4:39,O6:42、Y0∈O1。
- Inside-seed control：literal row0は実はO1内（pool index1565712）で再BFS同一
  membership7298。Accidental duplicate out_known discarded。Greedy first missing
  literal row1→O2、row7→O3。K3550 A1→O4は9M capを超え初めて大orbit発覚。
  O5はH_B literal row34（small）、O6はmissing H_A row12（large34.57M）。
- Raw SHA256：
  ```
  O1 5c9233bd266daa16ad274270235cc7f4d09070ccf8c4d1cea0f7c1b4aa7d4719
  O2 2bf067ed713f330b006fb18a5ea4377dd4b9372d92bb4d1aa287108874ec406d
  O3 6a8f97b6e3acdd90ee61bea31c2b8acb53e88eec170ee751dce2963491b19899
  O4 5b4a6cc0cb5255b168d57a84689b0385f1157df7bc8fe5987d2b29ed54743598
  O5 bd7281acebce18f9b19bd0c577ff4dce594b0e1cb10c378c1d259504865dc3d2
  O6 a0772cf8dd2f275560eda6771f4b463e33a73ea6541d68dd269f0c4fc6204000
  ```
  Raw small484,041,600B、large1,936,166,400B。Trackedにはcompact TSV/log/SHA/
  results.json/union_membershipのみ（raw削除）。
- RootもO1 rawをNumPy memmap検証：sample701 masks全weight100、index0/1/5/100/
  1565712全loads{2:400}、Y0-overlap hist sum8,643,600。Root static targets
  row49076-78がK3550 tracked hex A1/A2/A3と完全一致、row49190=tracked Y0確認。
- **Profile classes・stabilizers**：Worker profiling:
  - O1+O2は全covers **Y0_type**、literal各1512合計3024=known10080のY0_type class全件。
  - O3+O5は全covers **H_B**、literal各1512合計3024=H_B class全件。
  - O4+O6は全covers **H_A**、literal各2016合計4032=H_A class全件。
  Known10080 skew-profile分割 Y0_type3024＋H_B3024＋H_A4032=10080。
  K3558 outside30のprofile split（Y0_type10=O1/O2、H_A20=O4/O6）と完全一致。
  K3550三件・K3561全81件はH_AでO4/O6に分割。Stabilizer order小orbit16
  （O1 Y0 D16 K3518と整合）、大orbit4。Largeは非自明order4 stabilizerで
  asymmetric/trivial stabilizerでない。O1/O2 outer pairはO2 actual-Y0 histが
  K3290 outer_GSp/16と完全一致して確認。O3/O5、O4/O6のouter pairは示唆的
  （同size/profile）だがouter mapping直接未検証、主張しない。

### 全六軌道 actual-Y0 full direct scan — E0なし

各raw orbit masks全件をtracked actualY0とbitwise-popcount（NumPy vectorized、
all popcount100確認）。Root O6 scan22.64秒、worker O2–O5、O1はseed=Y0 BFS hist。
```
 orbit size       min overlap Y0  max  zero  le1  notes
 O1    8,643,600   2              100  0     0    seedY0; K3290 min2
 O2    8,643,600   4               68  0     0    hist exactly K3290 outer_GSp/16; outer partner Y0
 O3    8,643,600   2               57  0     0    ov2=2
 O4   34,574,400   4               72  0     0    ov4=56,zero/le1/2/3=0
 O5    8,643,600   2               58  0     0    ov2=2
 O6   34,574,400   3               66  0     0    ov3=16
 合計103,723,200 scanned, min overall2, total zero0, total ≤1=0
```
⇒ **既知六軌道103.7M covers全体にY0-disjoint E0は存在しない**（direct
exhaustive computational）。O1/O2 K3290 PGSp orbit min2と整合。O4/O6の
大orbitにもE0なし。六軌道外の未発見PSp orbitにE0/new orbit/asymmetricが
存在する可能性は残る。全2cover universeのE0非存在・new orbit非存在は未主張。

### 意味・過去表現の補正

Round27–35で「known Sp orbit transports」と表現したものは実際には単一共有
PSp軌道でなく **六つの互いに素なPSp軌道のunion**。各spwalk positive known1428 hitは
walk到達seedと同じPSp軌道所属の証明。Seed set known1428自体が複数orbitに跨る
ため、hitは「六軌道の何れか」への所属確定。Positive hitの既知性・非新規性結論は
正しいがsingular orbit含意は補正。K3550 A1–A3がknown hitsなのにO4/O6が
小orbit外だったのは、O4/O6もknown literal seedsを含む別PSp軌道だから。
「known baseline」は今後六軌道103,723,200 covers。New orbit探索は六軌道外を
狙う必要。既知10080 profile classes全件が小4+大2に完全分配された。
Tracked `w37-full-known-orbit-round36-20261227`~14MB results/logs/TSV/hashes/
actual-Y0 scans/src/REPORT/README。

## 2. K3567: Exact Boolean e2 lift（weight100でexact）・bounded SAT既知2件のみ

Worker boolean-lift36（AI DeepSeek round35#1の修正・検証）。x_l∈{0,1}400、
d_p=Σ_{l∋p}x_l、e_k,p=C(d_p,k) mod2。
- **Exact theorem**：重み条件なし `(e1,e2,e4)=(0,1,0)` ⇔全p d_p=2。
  Truth table全8 degree/256 local assignments確認。e2=1許容d{2,3,6,7}、
  e1=0で{2,6}、e4=0で6除外。
- **Weight100下より強い還元**：**e2,p=1（400本のdegree2 parity）＋Σx=100だけ**で
  exact。許容次数{2,3,6,7}は全て≥2、Σ_p d_p=8Σx=800=400×2なので全d_p=2強制。
  e1=0,e4=0はweight下でlogical redundant。AI原案のq=e2=1単独は重みなしでは
  不十分（complement known cover d6 weight300 e=(0,1,1)がe1=e2通過）だが、
  重み100と合わせexactと確定。e2はquadratic（28 pair monomials/point）。
- Known1428全件・known10080全件・Y0全fingerprint(0,1,0)。Selftest full CNF
  SAT known two、UNSAT zero/single/toggled covers。
- Tseitin recurrence e1/e2/e4 gates per point18AND+22XOR。`full`20,800 vars/
  84,450 clauses with mtotalizer weight100、reduced exact `e2_weight`
  12,800 vars/56,050 clauses。PyCryptoSAT/CryptoMiniSat unavailable CNF＋
  CP-SAT XOR fallback。
- **Bounded arms**：16 logged arms（Glucose42,CaDiCaL195,MergeSat3,CP-SAT XOR）
  ＋3 killed CaDiCaL overrun（timer無視、wall~304s、0models、bounded negativeから除外）。
  Unhinted/random/incomplete hint100–110秒0models、timeoutsのみでUNSAT未取得。
  Complete phase hints（heuristic only）で4 occurrences・2 distinctのみ：
  literal known1428 H_A cover（overlapY0=24,solve.016s）とY0（solve~.036–.056s）。
  Y0はsampled10080/39000外だがtracked spwalk known1428へstep115394でpositive hit
  （cap5M,wall60ms）。Both models size100 distinct loads2 all e=(0,1,0)・全CNF
  clause独立充足。Incremental blocking後33.7–64.2秒secondなし、hint cover block
  arms55秒0models。**新規cover/asymmetric/H_B/Y0-disjoint候補0**。
- Bounded SATは存在/非存在証明でない。Exact formulation自体が新規代数結果。
  Tracked `w37-boolean-lift-round36-20261227`~0.30MB scripts/results/runs/
  README/REPORT。K3567新規。

## 3. K3561更新: c48 third-completion — 117新outside transports全既知六軌道内

Worker orbit-exit-low36（task-171、CPU調整でc48のみ、c47未実施）。
Tracked round35 scripts/input再生、c48 raw OO77,572+OK39,931=117,503、
both-literal OK143除外→**117,360 cores**。CP-SAT exact enumerate endpoints
除外、cap5秒16workers、UNKNOWN0/limit_hit0/max core.352s/sum solver867.885s/
driver wall534.7秒。
- **INF117,262＋OPT98**（OO77,495/77、OK39,767/21）。OPT98内76 cores×1＋
  22 cores×2→**120 occurrences・120 distinct covers**。
- Classification：**3 literal known10080**（OK pairs[714,5816],[4988,9674],
  [37781,1458]）＋**117 outside sampled**（OK18＋OO99）。Outside117 unique
  全non-B-fixed、profiles **97 H_A＋20 Y0_type**、H_B/unmatched0。
- Tracked spwalk **117/117 positive hit known1428**、steps2,275–561,530、
  median70,350、wall0.670秒、misses0、terminal valid known。Independent
  verify_low36 **verified:true**全117,360 raw/120occ/117hits再play。
- Round36 K3566でknown1428は複数PSp orbit（6軌道）に跨ると判明。Thus117件は
  hit seedが属する既知 orbit（profileからH_A97はO4/O6、Y0_type20はO1/O2）
  内transports。New PSp orbit/asymmetric0の結論不変。
- c52 outside30＋c51–49 outside81＋c48 outside117＝**228 explicit unique
  outside-sampled known-orbit transports**（H_A c52 20+c51–49 81+c48 97=198、
  Y0_type c52 10+c48 20=30）。All within六known orbits O1/O2/O4/O6。
  c47以下未検査、CP-SAT exact statuses DRAT未export。K3561更新。
  Tracked `w37-orbit-exit-low36-20261227`~1.2MB compact REPORT/summary/
  candidates120/spwalk/TSV/verifier/scripts。

## 4. K3568: DRAT target14→十target a14–a23全168,070 tuples machine-verified

Worker drat-a14-36（task-169）。Corrected target15 encoderを下方一般化、
x sum=a−1=**13** over343 Skew0、y sum=a−8=**6** over C12 m、A–E同一。
Controls **97/97 OK**156.9秒：target14 fresh mtotalizer all10m、x13 SAT
vs12/14 UNSAT、y6 SAT vs5/7 UNSAT、joint(13,6) accept neighbors reject、
target15..24 byte/semantic regressions、target24 idx7890 SAT decoded valid、
tracked a24 witness equal。All16807 tuple/geometry audit OK mismatch0。
- **Full run** PID22484 **02:11:52→02:53:45 JST elapsed2,513.09894秒（41.88分）**、
  12workers/chunk300/fresh pools57generations、throughput6.69/s（同時刻他worker
  CPU競合含むelapsed）、verified16,807,bad0,missing0,SAT0,prooffail0,stderr0、
  alerts/incomplete/retry0。
- 全16,807 **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0**、
  0SAT/0fail/0missing、全deletion_free additions-only。
  ```
    solve_s sum                 3,375.8117 (mean.2009,min.0314,max1.9996@idx700)
    conflicts sum               18,720,869 (mean1113.8733,min269,max7,385@idx9219)
    decisions/propagations      23,143,085 /5,252,525,053 restarts546,028
    proof lines                 333,849,135（add144,371,701/del189,477,434）
    raw/xz bytes                2,606,036,182 /432,116,236（412.10MiB）
    drat-trim sum               8,731.552秒 (mean.5195,min.231,max3.072@idx847)
    drat lemmas/core/res steps  144,388,508 /14,688,176 /588,880,312
    RATcore positive rows       0
  ```
  Slowest solve idx700(m101) solve1.9996秒/conf2,658/drat.728/xz54,500B。
  Largest xz idx9219 xz180,524B/conf7,385/solve1.7335秒。Integrity
  `summarize.py`45.17秒 checked16,807 bad0。Fresh sample **208/208 VERIFIED
  bad0**18.02秒。Postaudit16,807 rows/target14 metadata/RAT0、CNF snapshot76/76。
  Sorted SHA `5eefa8d250ac69d66dc143e5ff81eae7d599395d400162f3d3347dd9b11d4949`、
  raw completion SHA `c51b479cebe67644645fb7cd0ab2dc79da3d1bbadbf1e4746e5b948e66a49449`。
- **十target a14–a23全168,070 tuples**：
  ```
    a14  16807 solve3375.8117 conf18,720,869 raw2,606,036,182 xz432,116,236 drat8731.552
    a15  16807       2976.8191     19,033,087     2,702,592,831   443,269,392     7276.851
    a16  16807       3008.1296     20,305,369     2,871,770,839   473,372,776     7230.678
    a17  16807       2758.9927     19,955,542     2,886,369,604   472,440,532     6751.352
    a18  16807       2918.7584     20,737,312     2,987,919,130   497,138,896     7031.238
    a19  16807       2652.9994     20,296,113     1,448,271,200   345,981,804     6300.942
    a20  16807       2841.9577     21,360,461     1,552,777,605   368,503,436     6347.164
    a21  16807       3517.4025     23,231,358     1,720,181,349   407,253,428     8403.383
    a22  16807       3133.0025     20,124,285     1,464,129,199   344,657,648     8551.312
    a23  16807       2873.5125     21,999,482     1,627,356,324   375,222,968     6560.811
    合計 168070      30057.3861    205,763,878   21,867,404,263 4,159,957,116   73185.283
  ```
  raw合計20.366GiB→xz3.874GiB。Ten targets個別machine verification、
  独立C++ full再現＋全tuple DRAT二系統。Encoding/WLOG/checker trusted、
  Lean未形式化。Proof bodies a14約412MiB xz integrity後scratch削除、compact
  ledgers/hashes/controls/reverifyのみtracked15.41MB。新 **K3568**、
  K3562/K3517更新。Tracked `w37-drat-a14-round36-20261227`。

## 5. AI・検証・容量

- AI round36両model成功：Muse exit0 **54.89秒・250語**、DeepSeek V4.1 Flash
  exit0 **171.75秒・217語**、tool calls/errorなし、4提案ずつ。Muse: lazy
  symmetry-blocking SAT、Plücker moment M2 target、C25 torus eigenspace
  projections on F7^35 quotient、pathwidth DP for E0。DeepSeek: PGSp outer twist、
  non-bipartite2cover odd-cycle screen、hypercube eigenspace enumeration、
  Y0 disjoint double cosets。Scout assessment：Muse#3 torus-weight restrictionが
  唯一fresh algebraic use（odds3–5%）；DeepSeek#2 odd-cycleはdegree誤り修正
  （実graph56-regular）でbipartite⇔2spread union、K3536で既に否定済みの
  分解だがshort screen低優先；Muse#4 pathwidth gateほぼ失敗；Plücker M2は
  group-equivariantでunseen target論理不健全（既知orbit image attained）。
  lazy blocking soundness gap/symmetric sector既知除外、PGSp outer twistは
  K3518既知、hypercube eigenspaceはK3481 ker_Z(A)既知、double-cosetsはK3290
  minoverlap2で既知negative。Round36実成果はBFS/lift/c48/DRATから。
  Raw/answers/meta/README tracked `w37-ai-scouting-round36-20261227`保存済み。
- K3517/K3550/K3558/K3560/K3561/K3562/K3566/K3567/K3568 validation
  err0/warn0・artifacts欠落0。K3566/K3567 computation/computed、
  K3568 verification/verified。
- **Round36主成果**：PSp known covers六互いに素軌道完全census計103,723,200
  （stab16×4＋stab4×2）、全六軌道actual-Y0走査E0なし・O2 outer partner確認、
  exact Boolean e2 weight100 characterization＋bounded既知のみ、c48新117
  outside transports合計228既知orbit内、DRAT target14十target168,070
  machine-verified。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
