---
id: K3567
title: "2-coverのexact F2 Boolean elementary-symmetric lift: x_l∈{0,1}^400、点次数d_pに対し e_k,p=C(d_p,k) mod2。重み100の下では **e2,p=1（400本のquadratic parity式）だけ**で全2-coverと同値（e2=1許容次数{2,3,6,7}は全て≥2、Σd_p=8|x|=800が全d_p=2を強制）。重みなしでは(e1,e2,e4)=(0,1,0)がexact。Tseitin CNF reduced e2+weight=12,800vars/56,050clauses、full=20,800/84,450、selftest全合格。Bounded SAT16arms＋overrun3、新規modelなし・timeoutのみ（UNSAT未取得）。Phase hintで既知2件のみ返却: literal known1428 H_AとY0（spwalk known1428へstep115,394正hit）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- exact e2 Boolean quadratic lift of 2-covers with weight100
- elementary symmetric e1 e2 e4 F2 characterization
- bounded SAT over full F2 quadratic equations returns only known covers
relations:
- type: related
  target: K3560
  note: "F7 quotient/fingerprintsはlinear dual不変量。本項はF2上degree2 parity e2とweight100で2-coverをexactに特徴付ける非線形Boolean lift。K3555のF2 kernel dim175上でweight条件付き"
- type: depends_on
  target: K3555
  note: "rank_F2(N)=225,kernel dim175を利用。x∈kerF2Nは次数偶数だが、e2=1+weight100がexact2cover条件。既知10080/1428/Y0は全fingerprint(0,1,0)"
- type: related
  target: K3566
  note: "Full PSp orbit censusにより既知seed集合は複数PSp軌道に跨る。Y0はsampled literal/orbit39000外だが既知PSp軌道の一つ;phase-hint modelは既知のみ"
artifacts:
- path: research/experiments/w37-boolean-lift-round36-20261227/README.md
  role: source
  note: "Final summary exact characterization/encoding/bounded arms/models/limits"
- path: research/experiments/w37-boolean-lift-round36-20261227/REPORT.md
  role: source
  note: "Detailed math proof truth table, encoding counts, all arms, independent validation, timeouts vs killed overrun, limits"
- path: research/experiments/w37-boolean-lift-round36-20261227/results/characterization.json
  role: certificate
  note: "Exhaustive256 local assignments truth table e1/e2/e4 vs degree; tuple_to_degrees; redundancy table; known1428/10080/Y0 fingerprints all(0,1,0); noncover witnesses incl complement d6"
- path: research/experiments/w37-boolean-lift-round36-20261227/results/encoding_selftest.json
  role: certificate
  note: "SELFTEST_OK full CNF SAT known1428_0,Y0; UNSAT zero/single/toggled; clauses verified"
- path: research/experiments/w37-boolean-lift-round36-20261227/results/structure.json
  role: data
  note: "selfest full/ reduced CNF sizes, recurrence gates"
- path: research/experiments/w37-boolean-lift-round36-20261227/results/summary.json
  role: certificate
  note: "16 logged arms statuses/model counts;3 killed overrun CaDiCaL excluded from bounded negatives;4 model occurrences2 distinct validated known; spwalk Y0 hit115394; new_orbit_candidates0"
- path: research/experiments/w37-boolean-lift-round36-20261227/scripts/lift36.py
  role: verifier
  note: "Truth table/redundancy/known fingerprints/e_k recurrence main implementation"
- path: research/experiments/w37-boolean-lift-round36-20261227/scripts/03_run_arm.py
  role: solver
  note: "Tseitin CNF + mtotalizer bounded PySAT arms with hints/blocking"
- path: research/experiments/w37-boolean-lift-round36-20261227/scripts/04_cpsat_xor.py
  role: solver
  note: "CP-SAT XOR fallback arm bounded80s UNKNOWN"
scope: "Exact algebraic characterization of line-side binary2covers overF2 and finite bounded SAT/QUBO-XOR experiments. Returned models only two known covers, no UNSAT obtained for general system, timeout arms are bounded negatives only and do not prove nonexistence/neworbit. No asymmetric/H_B/Y0-disjoint candidate found. Y0 positive known membership uses tracked spwalk to known1428 step115394 only heuristic positive transport; full PSp orbit facts in K3566. Not Lean/DRAT."
evidence: |
  **(1) Local exact characterization（全256 assignments）**
  For one point p incident8 lines, d_p=Σ_{l∋p}x_l、e_k=C(d_p,k) mod2
  （Lucas定理でincident bitsのelementary symmetric sum）。
  ```
    d_p   e1 e2 e4     (e1,e2,e4)=(0,1,0)?
     0     0  0  0     no
     1     1  0  0     no
     2     0  1  0     YES
     3     1  1  0     no
     4     0  0  1     no
     5     1  0  1     no
     6     0  1  1     no
     7     1  1  1     no
     8     0  0  0     no
  ```
  e1=0∧e2=1∧e4=0 ⇔ d_p=2 pointwise, **cardinality constraint不要**。
  Proof：e2=1⇒d∈{2,3,6,7}、e1=0で偶数{2,6}、e4=0でd6除外。
  **Weight100下のより強い還元**：e2=1のみ許容d∈{2,3,6,7}は全て≥2。
  全点和 `Σ_p d_p=8·Σ_l x_l=8·100=800=400×2`。各d_p≥2で
  和がmin800に等しい⇒**全点d_p=2**。よって
  **x∈{0,1}^400, Σx=100, e2,p(x)=1（p=0..399）が2-coverのexact
  Boolean quadratic formulation**。e2はdegree2（28 pair monomials/point）、
  e4はdegree4（70 four-monomials/point）。
  Without weight e2=1だけでは不十分：known coverのcomplementはd6 pattern
   weight300でe=(0,1,1)、e1,e2通過。既知1428全件・10080全件・Y0は
  全400点e=(0,1,0)。Zero/single/toggled known coversは非cover。
  
  **(2) Exact CNF encoding・selftest**
  PyCryptoSAT/CryptoMiniSat unavailable。Tseitin recurrenceでe1,e2,e4を
  XOR/AND gates化：per point full18 AND+22 XOR。`full`20,800 vars/84,450 clauses
  with mtotalizer weight100、reduced exact `e2_weight`12,800 vars/56,050 clauses。
  Canonical structures。Self-test full CNF SAT for known1428_0,Y0；UNSAT for
  zero/single line/known cover−line/+line/2-line toggle；clauses all satisfied
  independently。Tseitin encoding exact not relaxation。
  
  **(3) Bounded SAT/search results**
  16 logged arms（Glucose42,CaDiCaL195,MergeSat3＋CP-SAT XOR fallback）
  +3 manually killed CaDiCaL overrun。Unhinted/random-phase/incomplete-hint arms
  (100–110秒 CNF;CP-SAT80.6秒UNKNOWN) 0 models。CaDiCaL非incremental3本は
  timer interruptを無視したため02:28:40頃kill（wall~304秒、CPU~172–173秒各）、
  0 models、`killed_overrun`としてbounded negative主張から除外。
  **Complete phase hints（formula unchanged, heuristic only）で4 model
  occurrences・2 distinct valid known models**：
  - literal known1428 H_A cover hex
    `020d84849406402825450421824882c10980c2061260160e00320c05c0909045050491858041451809058302040808024005`、
    overlap Y0=24、solve0.016秒、known1428/literal10080内。
  - **Y0** hex
    `308a1051884806446242422070280c1419820486216120282442508c0d408424825111301094848454050480104204010181`、
    solve~0.036–0.056秒、overlapY0=100。Y0はliteral known1428/10080/orbit39000
    samples外だが、tracked spwalkがknown1428へ**step115,394**でpositive hit
    （cap5,000,000, wall60ms）。既知seed集合の別PSp orbit member。
  - Both models100 distinct lines・loads{2:400}・e=(0,1,0) all points・
    全rebuilt CNF clause充足を独立検証。Incremental blocking後remaining
    33.7–64.2秒でsecond modelなし。Hinted cover1428/10080をblockしたarms
    55秒0 models。
  
  **(4) 意味・限界**
  DeepSeek round35#1のquadratic liftはe2=1だけではd6/7が通るが、
  **weight100と合わせるとexact**と判明（AI原案のweight条件が本質的）。
  これはF2係数full kernel上の新しい非線形exact formulationであり、
  2-cover多様体を400 binary variables＋400 quadratic parity＋1 cardinalityで
  記述する。ただしbounded solverは既知2件のみ返し、一般解探索で新coverなし。
  一般systemのUNSATは得ておらず、timeoutは存在/非存在の証明でない。
  新orbit/asymmetric/H_B/Y0-disjoint候補0。F7 fingerprintやfull orbitとは
  別の代数model。Tracked `w37-boolean-lift-round36-20261227`~0.30MB
  scripts/results/runs/README/REPORT。
---

## 要約

Line-side 2-coverをF2上のelementary symmetric parityで厳密に特徴付けました。
点次数d_pに対し`e_k=C(d_p,k) mod2`。`(e1,e2,e4)=(0,1,0)`は重み制約なしで
d_p=2と同値。さらに**weight100の下では`e2,p=1`（degree2 parity 400本）だけでexact**：
許容次数{2,3,6,7}が全て≥2、全次数和800=400×2なので全点2が強制されます。
Known1428/10080/Y0全てfingerprint(0,1,0)、selftestで完全CNFのSAT/UNSAT正解。
Reduced exact系は12,800 vars/56,050 clauses。Bounded SAT16arms＋overrun3は
新coverを返さず、timeoutのみ（UNSAT未取得）。Phase hintで既知2件のみ返却：
literal known1428 H_AとY0（spwalk known1428へstep115,394 positive hit）。
新orbit/asymmetric/H_B/Y0-disjoint候補は0、bounded negativeのみで不存在証明でない。
