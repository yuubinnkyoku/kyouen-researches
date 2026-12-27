# log: Round39 BREAKTHROUGH — C4-free 2-cover不存在をanchored C5 exact CNF UNSAT・DRAT verified・独立second encodingで証明、全2coverは必ずC4を含み固定C4 anchor一つへ完全還元。Explicit H=Stab(C4) order144・nonfree。DRAT a11十三target — 2026-12-28 round39

開始時HEAD=2cf799ea20（origin同一）。Round39最大成果 **K3578**：
C4-free 2-coverが存在しないことを機械検証込みで証明。任意C4-free coverは
Moore boundでC5を含み、K3571のPSp C5単一軌道性からfixed C5 anchorへ帰着。
340 free vars・539,035 clauses exact CNFが **13独立SAT solvers全UNSAT**、
CaDiCaL103 DRAT proofを独立drat-trimが**exit0 `s VERIFIED`27.586秒**、
独立再構築second encoding v0–v4も**12/12 UNSAT**。⇒**任意の2-coverは
induced C4を必ず含む**。よってK3571の二anchor還元は **fixed C4 anchor一つ**へ
完全還元、C5 anchor条件付き6260はcompletenessに不要、C4 conditional known
target37,296が唯一の全数目標。H=Stab(C4) order144をexplicit構成（K3576）、
nonfree action判明。Naive anchor enum/exact countは未達だが、C4-free第七orbit
可能性を完全排除。DRAT target11完遂。新規 **K3578,K3576,K3577**、既存
**K3517,K3571,K3574**更新。AI両model成功。Teammate commitせずrootが検証・curate。

注：新規定理項目は当初K3575と仮採番したがoriginに別レーンK3575-d7-slice-oos-extensionが追加済みだったため、本lane項目を**K3578**へ再採番し自身のrelation/log参照を更新。K3576/K3577は一意、既存main番号不変更。

## 1. K3578: **No C4-free 2-covers** — anchored C5 exact CNF UNSAT・DRAT verified

Worker c5-sieve39（task-186）＋independent c4free-sat2-39（task-188）。

### Reduction

K3571 exact facts：
- Any2cover selected-line graph triangle-free8regular100。girth≥6ならMoore bound
  `2(1+7+7²)=114>100`不可能⇒induced C4またはC5を含む。
- Induced C5全27,659,520が **単一PSp orbit**（stabilizer5）。PSp不変性より
  C4-free cover Zが存在⇔Zの或るC5像がfixed anchorへ移る⇔fixed anchor
  `(0,7,301,58,8)`を含むC4-free2coverが存在。
- Known six orbits全coverのC4数はO1/O2=412、O3/O5=292、O4/O6=342>0。
  よってC4-free coverが存在すれば直ちにknown六軌道外・第七orbit候補。
  **存在しないことを証明**。

### Exact anchored CNF（340 free variables・539,035 clauses）

Cleanroom geometry400points/400lines、degree56・edges11200・triangles22400
（全てconcurrent）。Anchor cyclic(0,7,301,58,8)、saturated points **[0,103,260,8,1]**
は既にload2。Additional lines through them impossible。
- ALLOWED=anchor外かつSAT点を通らない365 lines。
- **E**：exactly one anchor vertexにadjacent155 lines。Anchor vertexごと6 groups
  （各anchor lineの非飽和6点上）に分割、group sizes5/5/5/5/5/6。各group
  exactlyone（anchor lineは既にcycle neighbor2本＋残り6点各1本必要）。
- **MULTI**：≥2 anchor verticesにadjacent25 lines、全てexplicit anchor-C4 witness
  或は飽和点通過→fixedfalse。
- **F0**：anchorにもanchor点にもadjacentしない185 lines。
- V=anchor5+E155+F0185=345 possible selected lines、**free=E+F0=340 variables**、
  anchor5 fixedtrue、その他55 fixedfalse。

CNF **539,035 clauses**：
- group_amo325+group_alo30：30 E groups exactlyone。
- Qpts=anchor線上にない点365。q_amo2 triple-neg13405＋q_alo2 omission2565で
  各Q点にfree linesからexact2。Candidate degree分布6:70,7:215,8:80。
- c4 clauses522,710：V内の全induced C4に4-negative clause、anchor true literal
  除去。fixedfalse含むquadは自動satisfiedで除外。
全400点load exactly2、V内全C4禁止。All selected vertices⊂V。Models⇔anchored
C4-free2covers。CNF SHA256
`c9e368deef95f9488952ec98c3073bf1c9dec0cbce4d44e996b7b4c57a8ba4d3`、
11,023,801 bytes。Worker encoding auditはgeometryから全ordered clause listを
独立再生成し**exact equality**、full960,400 induced C4s・522,710 candidate C4
clauses・25 MULTI anchor-C4 witnesses全て確認。Rootもbuilder/common/metaを監査。

### 13 independent solvers all UNSAT

```
 MiniSat22 32.577s / Glucose42 50.021 / MapleSat3 58.865 / Glucose4 59.953
 CaDiCaL103 70.007 / CaDiCaL300 73.725 / CaDiCaL153 75.356
 CaDiCaL195 seed17 77.692 / MapleChrono 77.807 / CaDiCaL195 seed0 85.571
 MergeSat3 114.789 / Lingeling 148.089 / MapleCM 181.218
```
全13 UNSAT、SAT0・timeout0。

### DRAT proof independently verified

PySAT CaDiCaL103 `with_proof=True`：UNSAT、proof **117,334 lines／5,034,149 bytes**、
proof logging elapsed65.99秒、restarts627/conflicts52,270/decisions57,485/
propagations2,940,964。Proof SHA256
`ead45ebbbf62d860755225558755c7a438f7ede0c169c292c21adfadba4bc6a6`。
Tracked drat-trim source compile、verify **exit0**, log `s VERIFIED`、
verification time **27.586秒**、35073/539035 clauses in core、42949/52798 lemmas
in core using1,519,034 resolution steps、RAT lemmas core0、redundant literals
27399。Proof body5.03MB tracked。Rootがtail log/exit/proof hash確認。

### Independent second encoding（c4free-sat2-39）

Separate worker geometryから再構築。v0=340vars/539,035 clauses
SHA`96779953880d…`、hardened v1 +anchor E_i sum6 totalizers890vars/540,540、
v2 per-vertex degree totalizers63,635/727,950、v3 both64,185/729,455、
v4 +global|U|95 66,649/759,905。**12/12 completed workers all UNSAT**、
times72.223–215.061秒、0timeout/SAT：CaDiCaL195×5・CaDiCaL300×3・
Glucose42 random・MergeSat3×2・MapleChrono。Independent builder/encodingで
full CNF UNSATをconfirm。No DRAT from this worker, no positive C4-free control
（known covers all haveC4）; strengthened encoding controlsはunsatのみ。

### 定理・補助S35・限界

⇒ **No C4-free2cover anywhere**。K3571の「C4 or C5」は **C4 mandatory**。
- C5 anchored completion conditional known6260はcompletenessに不要。
- 全2cover分類は **fixed induced C4 anchor一つ**のexhaustive completion列挙へ
  完全還元。既知六軌道conditional known target **37,296**（O1/O2 3708 each、
  O3/O5 2628 each、O4/O6 12,312 each）は不変。
- 六軌道外の新orbitが存在するなら必ずC4を含み、anchored enumerationで
  known37,296を超える余剰として現れる。C4-free第七orbit可能性は消滅。
- ただしoutside-six C4含有orbit・asymmetric/trivial-stabilizer cover・
  Y0-disjoint E0非存在は未証明。Exact C4 enumeration未達（後述）。
- 補助：Corrected CP-SAT level1 exhaustive **166,796 valid S35**（OPTIMAL461.33秒）。
  Static available residual max65（20件at65,20at64）。All20 availability65 forced
  all65でloads/C4違反、zeroav60/66。UNSATと整合する直接combinatorial check、
  proofはこれに依存しない。
- 注意：Root探索中に`through[line_id]`と`lines[line_id]`を取り違えinvalid S35を
  workerへ送ったが、workerが検出・記録。Root誤値/10112 countは全て不使用・破棄。
  Tracked正式解決はworker cleanroomの正しいlines incidenceのみ。
- Tracked `w37-c5-sieve-round39-20261227`（REPORT/results_summary/encoding_audit/
  exhaustive_S35_audit/valid_S35 examples/common.py/build_full_cnf.py/full_cnf_meta/
  proof_worker/proof_cadical103.drat5MB/SHA/drat_verify_tail/13 sat_results/
  suppl scripts）約5.13MB、`w37-c4free-sat2-round39-20261227`独立second encoding
  REPORT/summary/scripts/variants metadata/12 results~93KB。Original large DRAT
  verify log12.9MB/proof run scratch deleted、tail+proof tracked。

## 2. K3576: Explicit H=Stab(C4 anchor) order144・nonfree action

Worker c4-sym39（task-187）。Tracked five PSp generatorsで fixed anchor
[0,7,329,16]のsorted tuple BFS：exactly**960,400 states**（K3571 orbit size一致）
⇒setwise stabilizer index960400、|H|=138,297,600/960,400=**144**。Parent wordsから
Schreier elements `w_{T*s}^{−1} s w_T`、2 sampled generators closure exactly**144**、
全elementがanchor setwise固定・demand d保存をcheck。H tables lines/points/372
candidate lines u16/npy tracked。
- H action on400 lines orbit sizes **4(anchor),24,72,72,12,36,72,36,72**。
- Residual372 candidates **7 orbits** reps8:72,9:72,11:12,58:36,59:72,60:36,66:72。
- 24 load1 points one H orbit size24、Stab_H(point1) order6。
- Root branches lines8..14 split3 H orbits `{8,12,13}`、`{9,10,14}`、`{11}`。
- **Baseline118 solutions exact H-stabilizers**：per-emitted orbit sizes
  **144:113,72:4,36:1**、stabilizer orders **1:113,2:4,4:1**。118 are in
  **87 distinct H-orbits**（63 once,17 twice,7 thrice）、distinct orbit sizes
  144:82,72:4,36:1、union**12,132 raw completions**。⇒**H action nonfree**。
  `37296/144=259`はfree action仮定の場合のみ、Burnside actual orbits>259。
  Rootはworker最終message・修正済みREPORT・`base_H_orbits.txt`の整合値を採用。
- Solver prototypes bounded：raw subset~75–81k nodes/s single-thread underCPU負荷、
  ~0.4M nodes windows0sol（Y0 hint orderingなし）。Orbit-stabilizer pivot weights
  exact but loses|H|/|H_b|各pivot、generic leaf weight≤6でfactor回収不能。
  Full lex mode4 341,099nodes/5.2s pruned2,375(0.70%)0sol。Fixed-order lex mode6
  1,206,207nodes/10.1s pruned26,347(2.18%)0sol。Residual exact-cover CNF372vars/
  20,712clauses CaDiCaL195 no model12s bounded kill。No decisive count/outside。
  Full-H canonical augmentation+#DPLL/model counter等が次必要。
- Tracked `w37-c4-sym-round39-20261227`~570KB REPORT/H_144x400/Hpoint/Hcand u16/
  derive_H.cpp/log/out/analyze_base_H.py/base_H_orbits/solver.cpp/logs。
  K3576新規。

## 3. DRAT target11→十三target a11–a23

Worker drat-a11-39（task-185）。Corrected target12 encoderを下方一般化、
x sum=a−1=**10** over343 Skew0、y sum=a−8=**3** over C12 m、A–E同一。
Controls **142/142 OK**355.18秒：target11 fresh mtotalizer all10m、x10 SAT
vs9/11 UNSAT、y3 SAT vs2/4 UNSAT、joint(10,3) accept neighbors reject、
regressions target12..24 exact、target24 idx7890 SAT decoded tracked verify_found、
tracked a24 witness equal。All16807 tuple/geometry audit OK mismatch0。
- **Full run** PID30044 **05:16:53→05:47:21 JST elapsed1,828.27354秒（30.47分）**、
  12workers/chunk300/fresh pools57generations、throughput9.19/s（同時刻の
  anchored SAT/enum等CPU負荷を含むelapsed）、verified16,807,bad0,missing0,SAT0,
  prooffail0,stderr0、alerts/incomplete/retry0。
- 全16,807 **UNSAT_VERIFIED・drat-trim VERIFIED exit0・RATcore0**、
  0SAT/0fail/0missing、全deletion_free additions-only。
  ```
    solve_s sum                 636.8149 (mean.0379,min.0097,max.5759@idx5273)
    conflicts sum               2,716,196 (mean161.611,min20,max665)
    decisions/propagations      3,397,015 /899,472,456 restarts44,403
    proof lines                 56,471,087（add35,315,378/del21,155,709）
    raw/xz bytes                424,711,988 /88,012,780（83.94MiB）
    drat-trim sum               7,541.403秒 (mean.4487,min.209,max3.021@idx5162)
    drat lemmas/core/res steps  35,332,185 /1,848,824 /117,569,525
    RATcore positive rows       0
  ```
  Slowest solve idx5273(m102) solve.5759秒/conf372/drat1.2120/xz13,228B。
  Largest xz idx7699 24,008B/conf308/solve.0866秒。Longest drat idx5162
  3.0210秒/xz4,144B。Integrity summarize59.74秒 checked16,807 bad0。
  Fresh sample **221/221 VERIFIED bad0**18.02秒。Postaudit16,807 rows target11/
  metadata/RAT0、CNF snapshot76/76。Sorted SHA
  `758b0357a5bcf7b98058928c855604a335dc7e863d696f47e979d2b51acb4862`、
  completion order SHA `2d965b96122c431f11ee289d5af9080c888cae89f30f747d5b627e5884666f0b`。
- **十三target a11–a23全218,491 tuples**：
  ```
    a11 16807 solve636.8149 conf2,716,196 raw424,711,988 xz88,012,780 drat7541.403
    a12 16807      1695.9703    8,563,295 1,573,749,803   252,320,120     8863.923
    a13 16807      3252.3752   16,660,407 2,383,911,840   393,947,064     8409.559
    a14 16807      3375.8117   18,720,869 2,606,036,182   432,116,236     8731.552
    a15 16807      2976.8191   19,033,087 2,702,592,831   443,269,392     7276.851
    a16 16807      3008.1296   20,305,369 2,871,770,839   473,372,776     7230.678
    a17 16807      2758.9927   19,955,542 2,886,369,604   472,440,532     6751.352
    a18 16807      2918.7584   20,737,312 2,987,919,130   497,138,896     7031.238
    a19 16807      2652.9994   20,296,113 1,448,271,200   345,981,804     6300.942
    a20 16807      2841.9577   21,360,461 1,552,777,605   368,503,436     6347.164
    a21 16807      3517.4025   23,231,358 1,720,181,349   407,253,428     8403.383
    a22 16807      3133.0025   20,124,285 1,464,129,199   344,657,648     8551.312
    a23 16807      2873.5125   21,999,482 1,627,356,324   375,222,968     6560.811
    合計218491     35642.5465  233,703,776 26,249,777,894 4,894,237,080   98000.168
  ```
  raw24.447GiB→xz4.558GiB。十三target個別machine verification、独立C++ full
  再現＋全tuple DRAT二系統。Encoding/WLOG/checker trusted、Lean未形式化。
  Proof bodies a11約84MiB xz integrity後scratch削除、compact ledgers/hashes/
  controls/reverifyのみtracked15.28MB。新 **K3577**、K3574/K3517更新。
  Tracked `w37-drat-a11-round39-20261227`。

## 4. AI・検証・容量・最終commit

- AI round39両model成功：Muse exit0 **59.34秒・280語**、DeepSeek V4.1 Flash
  exit0 **239.16秒・280語**、tool calls/errorなし、4提案ずつ。Muse: signed-graph
  propagation on exclusive-neighbour level1、lazy forbidden-configuration row
  generation、frontier ZDD/DP、radius-2 Moore-ball Bonferroni。DeepSeek:
  neighborhood-star pair packing、**C5-shell bipartite identities**、layer1
  transfer-matrix count、Benders/ZDD certificate。Scout assessment: DeepSeek#2
  exact C5-shell identitiesがstrong layer2 pruning/cuts（algebra検算済みだが
  contradiction単独でない）、Muse#4 Moore-ball Bonferroni cheap probeだがlikely
  loose、DeepSeek#3 huge、voltage/sheet/cutting-plane等reject。Round39実成果は
  c5-sieve/c4free-sat2/c4sym/DRATから。AI提案未実行としてREADME保存。
  Tracked `w37-ai-scouting-round39-20261227`raw/answers/meta/README。
- K3517/K3571/K3574/K3578/K3576 validation等最終確認。K3578 proposition/proved、
  K3576 computation/computed。
- **Round39主成果**：**No C4-free2cover theorem proved**: anchored C5 exact CNF
  13 solvers UNSAT・CaDiCaL DRAT independently exit0 VERIFIED・independent second
  encoding12/12 UNSAT→every2cover containsC4、単一fixed C4 anchorへ完全還元、
  conditional known target37,296。Explicit H=Stab(C4) order144・nonfree87
  baseline H-orbits。DRAT a11完了十三target。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
