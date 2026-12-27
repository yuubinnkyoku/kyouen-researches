# log: Round41 **constructive complete known-six anchored-C4 census** — 286 H-orbits・重み総和37,296・explicit raw masks37,296（全geometry valid・全286 reps spwalk陽性）。Full-H lex-leader CNFがknown censusを286 canonical repsへ厳密還元（37,010 noncanonical全違反）。All286 preblock outside-known SATは14-worker portfolio・lex5 configsともmodel0/UNSAT0のbounded negative。DRAT a9十五target252,105 — 2026-12-28 round41

開始時origin50bdab6471（他レーン更新）、own worktree fast-forward clean。Round41最大成果
**K3582**：known six PSp軌道各1 seedからanchor C4 orbit960400のword w_Tを再構成し、
seed内C4 hit計2,092を逆輸送＋H quotientすることで、**known-six anchored completions
全37,296件を具体的raw mask listとしてconstructiveに列挙**。Exact **286 distinct
H-orbits**、weights144×238・72×36・36×12、raw distinct37,296。Conditional known
targetはもはや単なる期待値でなくexplicit verified witness list。Outside-known
不存在は未証明。All286既知orbitをpreblockしたoutside-known SATは14 diverse
CaDiCaL workersが~27.5分・報告済18.5M conflictsで新model0/UNSAT0、full-H
lex-leader CNF5 configsも~1224秒each0model0UNSAT、plain control281秒0のbounded
negative。DRAT target9完遂→15target a9–a23全252,105 machine-verified。
新規 **K3582,K3583,K3584**、既存 **K3517,K3576,K3578,K3580,K3581**更新。
AI両provider失敗（モデル提案0、scout独自メモのみ）。Teammate commitせずrootが
独立監査・curate。

## 1. K3582: Known-six anchored-C4 completionsの完全constructive census

Worker known-anchor-gen41（task-198）。

### 決定的な輸送構成

Known six PSp orbits K3566から、tracked targets10080_labeled.txtの各label代表
seed cover Cを1個ずつ取得：O1 row0、O2 row1、O3 row7、O4 row9、O5 row34、
O6 row12（seeds.tsv、各100 distinct lines・全400点load2検証）。
Tracked five PSp generatorsでanchor sorted tuple A=[0,7,329,16]のorbitをBFS、
**exactly960,400 states**（K3571/K3576一致）。Parent pointersから各TへA→Tの
word w_Tを再構成しw_T(A)=T確認。
For each seed C, track内の4-subset Tでanchor orbitに属するもの（C4）各件：
- w_T(A)=T、invw=w_T^{-1}:T→A。
- D:=w_T^{-1}(C)はPSp image of C、A⊂D、100lines valid2cover。
- Any anchored gC：T:=g^{-1}(A)⊂C is anchor-orbit tuple。
  `(g w_T)(A)=g(T)=A` ⇒ h:=g w_T∈H=Stab(A)、g=h w_T^{-1}、
  g(C)=h(w_T^{-1}C)=hD。⇒Dのfull H-orbitがgCを尽くす。
CodeはHL actionで全orbit members生成、numeric min canonical rep、重複排除、
同一H-orbitが異なるPSp labelから出たらerror。
T hits：O1 412、O2 412、O3 292、O4 342、O5 292、O6 342、合計2,092
（K3571 per-cover C4 countsと一致）。

### Census結果

```
 label  PSp orbit size  C4 count  expected anchored=size*c/960400  generated raw  H-orbits  weight-144/72/36
 O1       8,643,600      412       3708                          3708            29         23/5/1
 O2       8,643,600      412       3708                          3708            29         23/5/1
 O3       8,643,600      292       2628                          2628            23         14/8/1
 O4      34,574,400      342      12312                         12312            91         82/5/4
 O5       8,643,600      292       2628                          2628            23         14/8/1
 O6      34,574,400      342      12312                         12312            91         82/5/4
 合計                                                             37296           286        238/36/12
```
Stabilizers under H：**1×238、2×36、4×12**、weight×stab=144全件。
Nonfree raw completions（weight<144）3,024。`37296/144=259`でなくexact orbit数
**286**。Σweights=238·144+36·72+12·36=34272+2592+432=37296。
Raw label counts O1 3708,O2 3708,O3 2628,O4 12312,O5 2628,O6 12312。

### 独立監査（worker＋root）

- worker audit.py/audit.json/audit.log：全37,296 raw distinct masksがvalid100-line
  2covers containing anchor、H-orbit partition exact、各orbit weight/stab一致、
  label整合、expectation delta0、baseline118 labels round38 counts一致。
- **Root独立監査**：generated_raw_masks.tsvをparse→37,296 distinct ints、label
  counts上記一致。Tracked cleanroom geometryで全37,296 masks popcount100・全400点
  loads exactly2・bad0（21.71秒）。Tracked H_144x400で全286 canonical repsから
  H-orbit再構成：weight mismatch0、union37296、union==raw file set完全一致。
- Tracked spwalk positive classification全286 reps：**286/286 hits known**、
  steps36–88,998、maxsteps3M、miss/outside0。labels
  O1=29,O2=29,O3=23,O4=91,O5=23,O6=91、census label mismatch0。
  Portfolio worker独立直接classify_walkでも286/286 positive、spwalk
  known1428でも286/286 positive steps598–601,619、terminal labels match。
- **Prior-known correction**：CP-SAT Round40 union_models.tsv24 distinct modelsを
  H-orbit分類すると23 H-orbits（全weight144）。8はbaseline87内、10はstated91内、
  **13（O4:3,O5:1,O6:9）はstated91外の既知anchored models**だった。よって
  Round40時点prior-known unionは
  `87 baseline + c4sat3 + c4canon1 + CP-SAT追加13 =104 H-orbits`、
  raw `12132+432+144+1872=14580`（prior weight hist144×99,72×4,36×1）。
  All104は本census286に完全包含。Censusはprior104/14580を包含し、さらに
  **182 H-orbits・raw22,716**を新規constructive列挙。Round40 K3581の
  91orbits/12708は当時bounded accountingとして正しいが、current prior-knownは
  104/14580へ更新。K3581 evidence/relationへ追記。
- Tracked `w37-known-anchor-census-round41-20261227`~4.15MB REPORT.md/
  census.cpp/audit.py/audit.json/audit.log/prep_inputs.py/seeds.tsv/
  generated_summary/generated_orbits.tsv(33KB)/generated_raw_masks.tsv(3.9MB
  explicit37296 witness list)/classify_generated_reps.tsv/log/
  prior104_vs_remaining182.tsv/all286_orbit_reps.tsv。

### 意義・限界

Known six anchored partのexact count/censusは確定：**37,296件全件をexplicitに
列挙・検証**。Outside-six/asymmetric/E0非存在は依然未証明。Every2cover is
C4-containing（K3578）なので、全286 known orbitsをblockしたSATのmodelは
直ちにoutside-known第七orbit候補。本roundそのfull-block testを実行したが
UNSAT/modelとも得られず（下記K3584）。

## 2. K3584: Full-H lex-leader CNF検証＋all286 preblock outside-known bounded negative

Workers orbit-symbreak41（task-197）＋orbit-portfolio41（task-196）、rootも
単独CaDiCaL195 full286-block checkを~27分実行しmodel/UNSATなし（kill、logのみ）。

### Full-H lex-leader symmetry-breaking CNF

Natural candidate order0..371 bits0<1、全143 nonidentity h∈Hへ`x <=lex h·x`を
prefix-equality auxiliary chainでencode。**52,789 vars（aux52,417）・230,380
clauses（lex209,668＋residual20,712）**、4,671,906B、SHA
`5705035582ee733c0442792bcee2ddd0500ea0a2e1529aa865a9b88410714ccb`、
build+validate371.82秒。Encoding truth tests exhaustive m1..6＋random m20..372：
**5,620 tests 0 mismatches**。
Direct validation over全37,296 known masks：
- **286/286 canonical repsが143 lex constraints全件充足**（canonical aux extensions存在）。
- **37,010/37,010 noncanonical membersが少なくとも1つ違反**、noncanonical pass0。
- All37,296 residual CNF充足。
⇒Lex-breakingはknown census全体でH-orbitごとexact1 canonical repを残す。
Independent H再検証：144 rows permutations、closure/inverse、candidate orbit sizes
[12,36,36,72,72,72,72]。

### All286 explicit blocks outside-known SAT — bounded UNKNOWN

Residual CNF372vars/20,712clauses＋全37,296 known raw member blocking clauses
（286 orbit blocks, total58,008clauses）。
- **14-worker多seed portfolio**：07:06:53→07:34:20 actual wall**1651.41秒
  （27.52分）**、各worker all286 preloaded。6 unbounded workers（y0/random
  p.2/.35/inverse/random_sign etc）first solve戻らずkill。8 chunked workers
  (conflict budgets30k..300k、seeds17,29,43,59,71,89,131,173、random/inverse/
  y0/sign/shuffle/walk/rephase) completed **167 UNKNOWN chunks**。Reported
  cumulative maxima合計**18,530,124 conflicts・23,218,515 decisions**（in-flight
  と6unbounded除外でactual CPUは更に大）。**SAT models0・valid new orbits0・
  UNSATfull0・alerts/anomalies0・duplicates0**。Registry finalは286 known rowsのまま。
- **Lex-leader solvers**：CaDiCaL195 none/y0/canonical_known、CaDiCaL300 none、
  Glucose42 noneの5 configs、all286 canonical reps preblock、07:19:25–26→
  07:39:49 kill。各~1223–1224秒wall・~716–771秒CPU、first solve戻らず、
  **0 models/0 UNSAT**。中途conflict stats PySAT非公開。
- **Plain control** CaDiCaL195 y0 residual CNF all286 blocks：07:35:08→
  07:39:49 281秒wall/224秒CPU、**0 models/no UNSAT**。
- Heavy CPU oversubscription（portfolio14＋lex5＋DRAT12＋root等）はwallのみ
  影響、正しさに影響なし。
⇒outside-known model0・UNSAT proof0。**Outside-six/asymmetric/E0非存在は
未証明**、bounded negative evidence。Canonical lex encodingとfull census blockは
将来の決定版UNSAT/outsideテストとして再利用可能。
Tracked `w37-orbit-symbreak-round41-20261227`~90KB REPORT/summary/lex_meta/
build_lex.log/verify_encoding.log/scripts/logs（lex CNF4.67MB bodyはscratch削除、
hash/meta tracked）、`w37-orbit-portfolio-round41-20261227`~242KB REPORT/summary/
registry_final/timeline/scripts/logs。K3584新規、K3581/K3582 relation更新。

## 3. K3583: DRAT target9→十五target a9–a23全252,105 tuples machine-verified

Worker drat-a9-41（task-195）。Target10 encoderを下方一般化、x sum=a−1=**8**、
y sum=a−8=**1**、A–E同一。Controls **172/172 OK**474.22秒：target9 fresh
mtotalizer all10m、x8 SAT vs7/9 UNSAT、y1 SAT vs0/2 UNSAT、joint(8,1) accept
neighbors reject、70 DIMACS byte regressions target10 vs round40,11 round39,
12 round38,13..24 tracked、semantic regressions、target24 idx7890 SAT decoded
verify_found合格、tracked a24 witness equal。All16807 tuple/geometry audit OK
mismatch0。CNF totals variables84,698,737/base69,495,861、clauses582,581,921/
base205,193,024（34,408..35,921）。y bound1 aux427..578/clauses1599..2434。
- **Full run** PID34544 **06:50:31→07:39:14 JST elapsed2,923.29827秒（48.72分）**、
  12workers/chunk300/fresh pools57generations、throughput5.75/s（重CPU負荷で
  初期10.2/s→後半2–3/s低下後recover、alerts/incomplete/retry0、stderr0）、
  verified16,807,bad0,missing0,SAT0,prooffail0。Preflight76snapshotは06:53に
  別途生成され全件worker CNF一致（README chronology disclosed）。
- 全16,807 **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0**、
  0SAT/0fail/0missing、全deletion_free additions-only。
  ```
    solve_s sum                 303.1040 (mean.0180,min.0056,max.4161@idx11921)
    conflicts sum               227,275 (mean13.5226,min2,max30)
    decisions/propagations      270,227 /81,266,361 restarts80
    proof lines                 35,484,810（add25,589,384/del9,895,426）
    raw/xz bytes                249,891,965 /45,664,436（43.55MiB）
    drat-trim sum               12,197.46秒（mean.7257,max3.199@idx12291）
    drat lemmas/core/res steps  25,606,191 /206,299 /12,288,811
    RATcore positive rows       0
  ```
  Slowest solve idx11921(m102) .4161秒/conf15/drat1.4120/xz2488B。Largest xz
  idx13133 6796B/conf20/solve.2177。Longest drat idx12291 3.1990秒/xz2252B。
  Integrity summarize83.47秒 checked16,807 bad0。Fresh sample **220/220 VERIFIED
  bad0**18.8秒。Postaudit16,807 rows target9 metadata/RAT0、CNF snapshot76/76。
  Sorted SHA `23d7ed81f2e4bca9058373b44c786c9a78c866a3c5b2d8bf9eca9675e8938936`、
  completion order SHA `ac25725d02f2ed938cd2cc84308fa4dbe3556c52f5bebde7fd479733d804f7b8`。
- **十五target a9–a23全252,105 tuples**：
  ```
    a9  16807 solve303.104 conf227,275 raw249,891,965 xz45,664,436 drat12197.460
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
    合計252105  36282.5224 234,745,404 26,788,840,521 4,999,448,472 119001.802
  ```
  raw24.949GiB→xz4.656GiB。十五target個別machine verification、独立C++ full
  再現＋全tuple DRAT二系統。Encoding/WLOG/checker trusted、Lean未形式化。
  Proof bodies a9約43.55MiB xz integrity後scratch削除、compact ledgers/hashes/
  controls/reverifyのみtracked15.18MB。Root curation snapshotのinternal
  `_post_pipeline.ps1`/`pipeline_status.json`はtrackedから除去。新 **K3583**、
  K3580/K3517更新。Tracked `w37-drat-a9-round41-20261227`。

## 4. AI・検証・容量・最終commit

- AI round41は両providerともtransport失敗。Muse・DeepSeek各attempt1→retry1の
  4 calls全て `Transport: ETIMEDOUT`、exit1、text events0、answer0B、wall8–9.7秒。
  Round40のHTTP429 free limitと異なり今回はHTTP429/retryAfterなし。別HTTP probe
  site200は確認されたがCLI transportは失敗。**モデル提案0件**、raw/meta/zero
  answers/README/network probe tracked `w37-ai-scouting-round41-20261227`~22KB。
  追加モデル出力はなく、scout独自fallback等も今回なし。
- K3517/K3571/K3576/K3578/K3580/K3581/K3582/K3583/K3584 validation等最終確認。
  K3582 computation/computed、K3583 verification/verified、K3584 computation/
  computed（bounded negative明記）。
- **Round41主成果**：known-six anchored-C4 completionsの**constructive complete
  census**＝286 distinct H-orbits・weights総和37,296・explicit raw masks37,296。
  Root独立geometry loads2/popcount100全件bad0、H-orbit partition exact、spwalk
  286/286 positive labels一致。Prior-known actual witness union104 H-orbits/
  raw14,580へ修正、censusが182 H-orbits/raw22,716を追加被覆。Full-H lex-leader
  CNFが全37,296 known modelsを286 canonical repsへ厳密還元（37,010 all rejected）。
  All286 preblock outside-known SATはportfolio/lex bounded UNKNOWN、model0/
  UNSAT0でcompletenessは未証明。DRAT a9完遂十五target252,105。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
