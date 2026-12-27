# log: F7商trade module dim35のPSp既約unipotent構造・35 fingerprintで既知orbit sample分離、非B-fixed known-orbit高overlap third-completion saturation、DRAT a16 — 2026-12-28 round34

開始時HEAD=cb46d2f71a（origin同一）。Round34新規 **K3560**（F7 exchange
span dual空間・constant functional・w25分解・35-coordinate fingerprints・
K/E dim35 PSp moduleのexact Jordan型/full matrix algebra）および **K3558**
（known-orbit nonB covers間高overlap pairsのthird-completion census：
全overlap≥53 exact endpoints only、c52追加37件すべて既知orbit、30件は
sampled49k外の新explicit known-orbit transports）。DRAT target16完遂
（結果下記）。AI両model成功。K3555/K3554等更新。Teammateはcommitせず
rootが検証・curate。

注：新規F7モジュール項目は当初K3557と仮採番したが、統合時fetchでoriginに別laneのK3557-d5-slice-lawが追加済みと判明。既存main番号は変更せず、本laneの項目を**K3560**へ再採番し自身のrelation・log参照を更新。K3558/K3559はorigin最大3557より大きく一意。


## 1. K3560: F7 exchange-span quotient module dim35・dual fingerprints

Worker f7-module34（AI DeepSeek round34#1等方向的F7代数follow-up）。

### Exact F7 dimensions・dual structure（初期stale値撤回済みfinal）

Tracked round33 RREF basis/incidence N再読込。Worker初期runは一部span union dimsを
real matrix_rankで計算し`E∩E⊥=0`等の誤り→**final dual_fingerprints.jsonは
全exact F7 RREF値で上書き**（SHA B33E1E2E…）。Root K3560 evidenceをfinal値へ修正。
```
  V=F7^400                       dim400
  E=exchange span                dim140
  K=ker_F7 N                     dim175
  K⊥=im N^T=rowspaceN            dim225
  E⊥=K+K⊥                        dim260
  K/E （≅dual E⊥/K⊥）            dim35
```
`E⊂K⊂E⊥`、`E⊂rowspaceN`、`E⊥=K+K⊥`。`K∩rowspaceN=K∩K⊥=E=rad(K)`
dim140。Eはstandard dotでtotally isotropic（`B B^T=0 mod7`）、EはKに直交。
`E∩E⊥=E`、`E+E⊥=E⊥`、`K+E⊥=E⊥`、`K+rowspaceN=E⊥`。K/EとE⊥/K⊥は
canonical dual。

### Constant functional c・w25非lift分解

任意w∈E⊥で全1176 spread U上`w·1_U`はconstant。`c:E⊥→F7,w↦w·1_U`は
**rank1・kernel dim259**。basis260中nonzero227、c値hist
`{0:33,1:47,2:40,3:42,4:30,5:38,6:30}`。rowspaceN basisでは`c=Σx`
（225中57 nonzero）。ComplementD basis dim35ではc全0。
`c(w25)=3`。`w∈imN^T=rowspaceN`判定：**w25は非lift**。E⊥ basis260中
imN^Tに入るのはrowspaceN225＋21、D basis35は0。
w25 = `Σ coeff_i D_i + rlift`、coeffは35 coords、rlift=N^T x∈imN^T
support158、Σx≡3。任意2cover Cで
**`w25·1_C ≡ coeff·F(C)+6 mod7`**（全集合検証）。

### 35 fingerprints・w25値

`F(C)=D_rref·1_C∈F7^35`。
- literal known10080 occurrences：**10080 distinct fingerprints**。
- orbit39000 occurrences：**38996 distinct**（mask distinctと一致）。
  Known set内7、outside-known38989。
- K3550 A1,A2,A3：3 distinct fingerprints、known/orbit sampleいずれにも不在
  （但し既知Sp-orbit transports。fingerprintはsample分離でorbit membership判定でない）。
- w25 scalar値：literal hist
  `{0:1420,1:1492,2:1423,3:1423,4:1492,5:1420,6:1410}`、orbit hist
  `{0:5468,1:5691,2:5717,3:5521,4:5635,5:5602,6:5366}`、A1/A2/A3 `[1,3,4]`。
  全7値が両集合に出現しw25単独ではliteral/orbit分離不能、非lift性と整合。
- Known10080 diffs from mask0：zero class差0のみ、nonzero10079 distinct
  （all10080 masks distinct）、diff w25 hist
  `{0:1423,1:1492,2:1420,3:1410,4:1420,5:1492,6:1423}`、quotient image rank
  **19**のみ。Orbit39000 diffs distinct38996、zero1、span rank35。
- Tracked K3430 D rows1620：quotient classes1620 distinct nonzero、
  image rank35、known diffs classesと**overlap0**。w25単独ではnonzero1374/
  zero246、largest bucket246。Full35 fingerprintsは1620 rows全分離。
  Coordinate support hist21..35。Ranks：D span35、known diff span19、union35。

### PSp(4,7) quotient module K/E dim35

Five transvection line perms（K3554と同じ）がEを保ち35×35 induced matrices。
全5 generators：quotient上**order7、trace0**、rank(M−I)=20/nullity15、
powers ranks `20,10,4,1,0,0,0`、Jordan blocks at eigenvalue1
**`{1:5,2:4,3:3,4:2,5:1}`**（sizes5,4,4,3,3,3,2,2,2,2,1×5、合計35）、
nilpotency index5。Invariants `V^G dim0`、coinvariants0、dual invariants0。
Cyclic span：standard basis35/35・random5/20/100・structured ones/K3430_D
first20/known diffs first20、全て35。Five matrices generateするF7 algebraは
random group words1378個（seed340034）のspan rank**1225=35²**に到達、
`M35(F7)` full matrix algebra。Computationalに既約性証明
（field extension明示計算なしだがfull End overF7; workerはabsolutely irreducible
と表現、rootはF7上full matrix algebraと記載）。Random algebra combos60中
12 singular (kernel dims1–4)は非semisimple char7で矛盾でない。

### 意味・限界

F7 rank140/codim35は単なる数でなく、PSp(4,7)のcharacteristic7既約
unipotent module（Jordan partition5,4²,3³,2⁴,1⁵, full End algebra）。
Dual側は35次元fingerprintでsampled known coversを全分離、w25はconstant part6+
35coordsに分解。Fingerprintsは有限sample上のdistinct性でglobal injectivityや
newcover非存在/構成の証拠でない。新cover/trade未取得。Exact F7 linear algebra、
Lean formal proofなし。Tracked `w37-f7-module-round34-20261227`229KB
README/REPORT/results(summary,dual,psp,bases,logs)/scripts。

## 2. K3558: Known-orbit nonB covers間third-completion saturation

Worker orbit-exit34（AI Muse round34#4の非B-fixed known covers recombination案を
高overlap pair third-completionとして直接実行）。Tracked round27
`orbit_covers_main_validation.tsv`39000 occurrence covers（38,996 distinct;4重複;
38993 nonliteral,7literal）＋literal known10080。
- **Full overlap scan** C++uint64全走査1.23秒。Orbit-orbit occurrences全
  **760,324,510** pairs、max overlap**76（7 pairs）**、次72:25,70:18,68:10,
  67:26,66:45,65:33,64:52,63:43,62:25,61:13,60:152,...。Orbit-literal全
  **393,079,680** pairs、identical literal hits7、nonidentical max**76（8 pairs）**。
  Independent NumPy verifier：ge48 OO206,921件・OK106,289件の全pair再計算が
  C++hist一致、top500 OO/OK再計算、clean-room wplane loads全orbit/literal確認、
  **verified:true**85.805秒。Verifier初期にassert mismatch→原因修正後最終成功。
- **Residual third-completion exact CP-SAT**（endpoints2 residuals除外、
  1worker enumeration、対象cores BOTHで少なくとも片側nonliteral）。
  Positive controls include-known c61..76全433 OPTIMAL exactly2 endpoints
  （literal/orbit classes）。All records **45,622**=INF45,591+OPTIMAL31、
  max elapsed0.402秒、0UNKNOWN/timeout。
  **Overlap≥53全26,762 coresが全件exact INFEASIBLE＝追加completion0**：
  c76:9、c61-72:424（c61:24,62:37,63:65,64:74,65:50,66:70,67:40,68:15,70:24,
  72:25;69/71等0pairs）、c60:221、59:727、58:924、57:1943、56:2607、55:4424、
  54:6205、53:9278。Sum=26,762、all INFEASIBLE。これらknown-orbit高overlap
  pairsは元の2 endpoints以外のcompletionを持たない。
- **Overlap52：18,860 cores =18,829 INFEASIBLE＋31 OPTIMAL**。
  By source OO12,531 solved中18 OPTIMAL、OK非literal-literal6,329中13 OPTIMAL。
  31 OPTIMAL cores内25 cores1追加・6 cores2追加→**endpoints超え追加37 covers**。
  - **7件はliteral known10080内の別cover**（OK cores7）。
  - **30件はsampled orbit39000にもliteralにも不在**のexplicit valid covers
    （OO18 coresから24件＋OK6 coresから6件）。
- **30 outside-sampled candidates全validation**：clean-room/manual loads
  **{2:400}**、size100 distinct、raw popcount100、not sampled/literal true、
  all non-B-fixed。Profiles **20件 H_A** `{0:2356,1:1664,2:456,3:72,4:2}`、
  **10件 Y0_type** `{0:2422,1:1592,2:416,3:104,4:16}`。Candidate masks SHA/
  residual/full hexは`c52_outside_candidates.json`30件。
- **Orbit membership**：tracked spwalkをscratch compile、tracked transvections＋
  known1428へ30 masks入力。`SPWALK_DONE covers=30 wall0.338s`、
  **30/30正hit known1428**、steps**4,106〜435,179**（cap5,000,000、terminal
  loads2/size100確認）。⇒30件全て**既知Sp orbit transports**、new orbit/
  新profile/asymmetric/trivial-stabilizer coverでない。K3550の3件（全てH_A）に
  加え、nonB known-orbit coversがsampled49,069外にも多数あることを明示
  （Y0_type型10件も取得）。
- 限界：c51以下・other pairs未検査、CP-SAT exact statuses（DRAT未export）、
  spwalk positive hitsでknown membership、negative未hit主張なし。New2cover
  orbit/asymmetric発見0、fixedY0 E0未解決。大容量raw per-pair JSONはscratch
  集計後削除、trackedにはcompact root/worker summary、hist、top TSV、c52
  candidates/spwalk、independent_verification、scripts。K3558新規。

## 3. DRAT target16全16,807 tuples — eight-target closureへ

Worker drat-a16-34（task-162）がcorrected target17 encoder/runnerをtarget16へ
下方一般化。FixedK8,x343 Skew0,y C12 m。A Z0 exact-one、B Σx=target−1=**15**、
C outside AMO/双方向含意、D C12¬(x∧y)、E redundant Σy=target−8=**8**。
**Controls67/67 OK**（106.12秒）：target16 fresh mtotalizer bounds全10m、x15 SAT
vs14/16 UNSAT、y8 SAT vs7/9 UNSAT、joint accept(15,8) reject neighbors。
Target17 vs round33、18 round32、19 round31、20 round29、22 round28、23/24
round27 DIMACS byte regressions each5 idx（35比較）exact、base A,C,D targets16–24
同一、fresh x blocks bound15/16/17 pairwise differ。Target24 idx7890 SAT decoded
valid tracked verify_found、tracked a24 witness forced projection equal。All16807
tuple/geometry audit OK mismatch0（22.84秒）。CNF totals vars84,698,737/base
69,495,861、clauses611,653,669/base205,193,024、x-card aux3692/clauses20,705/
top4035、y-card bound8 aux854..1156/clauses3174..4842。
- **Full run** PID29284 **00:31:56→01:06:09 JST elapsed2,053.34255秒（34.22分）**、
12workers/chunk300/fresh pool57generations、rate8.19/s、verified16,807,bad0,
missing0,SAT0,prooffail0,stderr0、alerts/incomplete/retry0。Hard idx9219:
solve5.5121秒/conf39,249/raw3,694,717B/xz764,048B/drat3.511秒。
```
  a16 ledger                       16,807 UNSAT_VERIFIED,drat VERIFIED16,807 exit0
  SAT/unknown/proof fail/missing   0/0/0/0
  solve_s sum                      3,008.1296 (mean.1790,min.0581,max5.5121@9219)
  conflicts sum                    20,305,369 (mean1208.1495,min344,max39,249@9219)
  decisions/propagations/restarts  24,476,726 /5,614,372,572 /429,025
  proof trace lines                329,729,053 (add151,285,526/del178,443,527)
  raw/xz bytes                     2,871,770,839 /473,372,776
  drat-trim time sum               7,230.678秒 (mean.4302,min.198,max3.511@9219)
  drat_lemmas/core/res steps       151,302,333 /15,018,206 /595,348,798
  RAT core positive rows            0（全deletion_free additions-only）
```
- Integrity `summarize.py`28.6秒 checked16,807 bad0。Fresh deterministic sample
  **203/203 VERIFIED bad0**17.40秒。Postaudit rows16807 target16 metadata/paths/
  RAT0、CNF snapshot76/76一致、sorted SHA37e8f1bf…7dcb25、raw033a96e4…8b2a24a。
  No proof failure。
- **Eight-target closure normalized partial a16–a23全134,456 tuple DRAT VERIFIED**：
  ```
    target  tuples  solve_s    conflicts   raw proof B       xz proof B      drat_s
    a16     16807   3008.1296  20,305,369  2,871,770,839     473,372,776     7230.678
    a17     16807   2758.9927  19,955,542  2,886,369,604     472,440,532     6751.352
    a18     16807   2918.7584  20,737,312  2,987,919,130     497,138,896     7031.238
    a19     16807   2652.9994  20,296,113  1,448,271,200     345,981,804     6300.942
    a20     16807   2841.9577  21,360,461  1,552,777,605     368,503,436     6347.164
    a21     16807   3517.4025  23,231,358  1,720,181,349     407,253,428     8403.383
    a22     16807   3133.0025  20,124,285  1,464,129,199     344,657,648     8551.312
    a23     16807   2873.5125  21,999,482  1,627,356,324     375,222,968     6560.811
    合計   134456   23704.7553 168,009,922 16,558,775,250  3,284,571,488   57176.880
  ```
  xz合計3,284,571,488B=3.059GiB、raw16,558,775,250B=15.422GiB。八target全row
  UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0、0SAT/prooffail/missing。
  別実装C++ full再現＋全tuple独立DRAT二系統。Encoding/WLOG/checker trusted、
  Lean未形式化。Proof bodies a16約451MiB xzはintegrity後scratch削除、compact
  ledgers/hashes/sources/controls/reverifyのみtracked15.26MB。新 **K3559**、
  K3556/K3517更新。

## 4. AI・検証・容量

- AI round34両model成功：Muse exit0 **104.35秒・288語**、DeepSeek V4.1 Flash
  exit0 **24.56秒・293語**、raw tool callsなし・error0。Muse提案:
  g-invariant covers under order7 Stab(Y0)（scout/既存D16 order16でorder7なし→reject）、
  K_Z/L_exのHNF/SNF＋spread differences（Muse#2は全spread diffs既にexchange
  vector collectionなのでL_exを enlargeしないとscout指摘）、Y0-disjoint coverを
  k disjoint linesでanchorするE0探索（k12必要だが×16 onlyでnonrealistic）、
  **非B-fixed known cover上のcross-fed pair of distinct a42/a49 exchanges**
  （single exchangeはK3554で不可能だが2つならgapsを補い合う可能性、scoutが
  new-cover upside最も高いと評価）。DeepSeek提案: incidence-functional lifting
  of F7 duals（**K3560でw25非lift・rowspaceN lift constantを明示**）、
  7-adic SNF/index、Y0⊕Z trade min non-exchange vector、known-orbit flag表。
  Actual K3560はAI#1提案とworkerのF7 follow-upが一致。K3558はMuse#4の
  高overlap非B known covers recombinationを直接探索し、new orbitなしを確認。
  Tracked `w37-ai-scouting-round34-20261227` raw/answers/meta/README保存済み。
- K3390/K3517/K3550/K3554/K3555/K3556/K3560/K3558/K3559
  validation err0/warn0・artifacts欠落0。K3560/K3558 computation/computed、
  K3559 verification/verified。
- Round34主成果：**F7商dim35のPSp既約unipotent module構造・35 fingerprints**、
  **known-orbit高overlap nonB pairs全≥53 exact endpoints only（26,762 cores）、
  c52追加37件全て既知orbit（30件sampled外explicit known-orbit transports、
  20 H_A+10 Y0_type、spwalk30/30 known1428 hits）**、DRAT a16完遂で
  八target134,456 tuples machine-verified closure。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
