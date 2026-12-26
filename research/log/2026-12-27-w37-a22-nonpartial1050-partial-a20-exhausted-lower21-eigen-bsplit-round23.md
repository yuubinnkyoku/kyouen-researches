# log: a22 nonpartial1050全解決→nonpartial下界a≥23、partial a20 exact backtracking全16,807 tuples消去→general下界a≥21 conditional、eigen B-minus84次元未踏、kernel CNF検証UNKNOWN、Y0 full global bound0 — 2026-12-27 round23

開始時 main 4402d97b19。Round23新規 **K3480**（a22 nonpartial compact
210patterns×5=1050全解決INFEASIBLE→conditional nonpartial下界a≥23）、
**K3481**（2-cover exact eigenspace/lattice同値とB-minus84次元未踏）、
**K3482**（partial-spread a20 exact crosser backtracking全16,807 tuples
found0→a20 partial computational消去・K3476 nonpartial消去と合わせ
general all-trade下界a≥21 conditional）。既存 **K3476**（round23 verified
signed-kernel CNF追記＋K3482でpartial a20 open→excludedへstatus更新）、
**K3475**（Y0 full global CP-SAT1200秒追記）、**K3390** canonical下界更新。
Part1は先にcommit/push作業、part2は本logと共に追加。Teammate/AIは
commitせずrootが検証・curate。

## 1. K3480: a22 nonpartial compact全1050解決INFEASIBLE

- 一般化a22: OTHER20、MAX_DEG=a−15=7、EDGE_SUM=a−14=8、S∈[4,a−12]=[4,10]。
  Pc `a0=r0−1,a1=r1d−1,r1=6+s1,r2=6+s2,none=a−12−S`、dual Nc同様。
  **210 patterns** Sdist4:1,5:4,6:10,7:20,8:35,9:56,10:84、×5 reps=1050。
  S10 none=0境界84 patterns両side許容。
- Audit PASS: brute=derived210、maxentry7,maxpair8、2100 class-count checks、
  1050/1050 geometry universes（nP/nN98..392,shared49..392,vars603..1184,
  cons3731..24743）、wall9.49秒。a18/a19回帰75/75・175/175 exact、wall3.19秒。
- Workerがpersistent16-process multiprocessing spawn pool実装。各workerは
  OR-Tools/geometry一度load、case毎fresh CpModel/ctx/CpSolver w1/internal120秒/
  seed2026122620/n2≤22固定せず。Case毎subprocess import overhead (~20秒)を除去。
- 初回tag c120_w1_p16: 1050 scheduled、**508.33秒（8.47分）で1049 INFEASIBLE
  ＋1 UNKNOWN**。UNKNOWNはD1111_23のみ: solve119.976秒(internal120到達)、
  build1.752、wall121.734、conflicts670、branches28,459、processwall132.01。
  他1049 solve max119.976・合計5918.5秒。pilot24/24 INF total111.1秒、
  D1111_23はpilot w1/120で99.058秒INF（flake示唆）。
- 同encoding/seed/n2upper22でD1111_23をw4/internal600秒retry tag c600_w4_p4:
  **INFEASIBLE solve84.508秒**、build2.578、wall87.093、conflicts549、
  branches38,532、pool wall112.19秒。101050/1050 resolved INFEASIBLE
  （単一pass c120全INFではなく1049+1retry）。retry archive attempt2は同flake。
- a20 350・a21 630・a22 1050全解決⇒**a20-22 nonpartial不存在conditional
  computational→nonpartial下界a≥23 conditional**。
  Partial a20/21/22は当時OPEN、a23未探索、direct full400 a22なし、DRATなし。
- tracked `w37-a22-trade-round23-20261227`3.42MB README/REPORT/run_pooled.py/
  finalize/audit/regression/protocol/1050 primary+resolution+retry archives。

## 2. K3482: partial-spread a20 exact backtracking全16,807 tuples found0

- Round22 K3476 rigorous WLOG: P0=line0,N1,N13,N19 fixed（points0,1,2で
  line0と交差）。Partial trade kp∈{0,1}: sides各20 pairwise skew same160点。
  N crossers at points3..7: 各pointで既fixed crossersと交わる唯一lineはline0、
  他7本はskew候補。異なるpointsの候補同士はline0とtriangle不可で自動skew。
  ⇒ remaining5 crossers独立7^5=**16,807 tuples**で完全。
- 各tuple: Z0=8 crossers上のoff-line0 56点。P側はline0＋19 skewlines。
  C={P-lines meeting Z0}, k=|C|、CはZ0 exact cover pairwise skew。
  D=残り19−k P-lines、C12=line0・全8crossersにskewなlines。
  N-extra12本と共に96点Z1=NC∪Rをexact coverする。Custom C++ `pback.cpp`が
  C-covers全列挙、D subsets、N exact cover Rec検査。Early rejectsはnecessaryのみ。
  REPORTに両方向の分解同値を記載。
- Final sound counts（progress_final.tsv 16,807行 idx0..16806 contiguous、
  missing[]）:
  ```
    C-DFS nodes                  13,200,615,552  (min730,146@6278 max1,461,072@9219)
    capped tuples                0
    C-side covers/leaves         54,306 = k16:126 + k18:8,820 + k19:45,360
    completionsTried             54,306
    D-leaves                     161,532
    exactCoverN calls            0 (全行early reject済)
    found                        0
    rows with any leaves         6,342
    rows with k<19 leaves        1,890
  ```
- **Bug監査（重要）**: 5件検出。
  1 crosser列挙line56欠落→修正（run前）。2 adjacency-forbid membership bug→
  修正（run前）。3 exactCoverN Recがoriginal Z1 pointer再利用→false negative
  のみ・全行exactCalls0で未到達・pointer引数化。4 D-enumeration初期禁止bitset
  `dmask`未初期化→k<19 leavesがある場合のみD-leavesをnon-deterministicに
  過小count。`dmask.zero()`修正し、**affected1,890 tuples全部を完全fixed
  binaryで再実行**。Nodes/leaves/completions old-fixed全1,890一致（mismatch0）、
  Dleaves old111,852→new161,532（1,721増・169等・0減）、fixed nodes
  1,508,209,174、capped/exactCalls/found0。5 FOUND出力P list欠落→修正
  （main found0影響なし、controlはvalid24lines）。
- Sound certificateは単一homogeneous fixed runではない:
  ```
    prefix_exactCalls0_proven          8,294行 idx0..9364のk<19 leafなし
     fixed-exe dmask.zero affected rerun 1,890行 全affected authoritative
     resume_fixed_exactCover            6,623行 idx9365..16806のk<19 leafなし
     合計                              16,807行
  ```
  Prefix旧binaryはexactCoverN bug（exactCalls0未到達）とdmask bug（k<19
  leafなし＝D path未使用）両方到達不能を証明して保持。ResumeはexactCoverN
  修正済でdmask未使用。Raw logs progress_resume/fixed_affected/buggy_exactcover
  保持、finalize_results.pyがsound mix集約・連続性/集計監査。単一fixed-binary
  全16807再実行は未実施（約16分で再現可能とworker記載）。
- **Positive control a24**: 同一engine `pback_ctrl.cpp` TARGET24/NN16。
  tuple7890（crossers1,13,19,25,31,36,43,51）でFOUND、P/N各24、
  common.verify ok modelsizes24/24 hist{0:208,1:192} partial_spread true
  disjoint true、elapsed0.271秒、独立verify_control24.py。a20 witnessではなく
  列挙/completion engineが実際のtradeを発見できることの確認。
- 結論: **partial-spread a20不存在exhaustive computational**。K3476 nonpartial
  a20負と合わせ **a20 trade不存在conditional computational→general
  all-trade computational下界a≥21 conditional**。Custom C++ computer-assisted
  exclusionでnormalization/GQ reduction/early pruning/実装正しさに依存。
  Formal proof/DRAT/Lean/第二独立実装なし。厳密組合せ下界a≥15不変。
  Closed: nonpartial a≤22（K3476/K3478/K3480）、partial a≤20（round9+K3482）。
  Open general a21..23: a21/a22はpartial-spread型のみ残り、a23は両型未探索。
  Partial-spread open a21..23。新2cover/非対称2cover/固定Y0非存在を意味しない。
- tracked `w37-partial-exhaustive-round23-20261227`2.54MB README/REPORT/
  pback.cpp/pback_ctrl.cpp/finalize/verify/progress_final/raw logs/control24/
  results_summary。Binariesは追跡せずsourceから再現。Root誤って生成された
  作業ツリー直下`.FOUND.json`（control24のa24 witness、a20証拠でない）は
  確認後削除、control evidenceはscratch/tracked内のみ保持。

## 3. K3481: exact eigenspace/latticeとB-anti84次元未踏

- Worker eigen23がH line-intersection srg(400,56,6,8)、H²=48I+8J−2H、
  spectrum56^1,6^224,(−8)^175を検証。N point×line incidenceでN^T N=H+8I=:A、
  spectrumA64^1,14^224,0^175、rank_R(N)=rank_R(A)=225。
  L=E_−8∩Z^400=ker_Z(A)=ker_Z(N) saturated primitive rank175。
- 100-line sについてw=4s−1、l=Ns、Nw=4(l−2⋅1)、e(S)=ΣC(l_p,2)、
  E=Σ(l_p−2)²=2e(S)−800。exact identity `w^T A w=16E=14||w_6||²`、
  E=(7/8)||w_6||²≥0。Therefore 2cover⇔E0⇔e(S)=400(Hoffman equality)⇔
  Nw=0⇔Aw=0⇔Hw=−8w。Integer cover: w∈E_−8∩Z^400 entries∈{−1,3}、
  norm²1200。既知tracked10080全件 distinct10080でall100lines/load2、
  Nw=0,Hw=−8w entries{−1,3},norm1200,sum0をint64 exact検証、
  inner product formula wS·wT=16|S∩T|−400 sampled exact。
- Modp ranks: rankN225 for p2,3,5,7,11,13,17,19,23,31等。
  rankA p2=50(null350,175 nonzero SNF factors even)、p7=141(null259,
  84 factors divisible7)、他225。rank既知差分R=91 over全mod・実SVDでも91
  （singular gap158.39 vs2e-12）。既知差分は整数格子L全体をspanしない。
  Full SNF/p-adic valuations未計算。
- B split: explicit tracked pseudo-involution B（point fixed0・200 2-cycles、
  line fixed8・196 2-cycles）、PB H=H PB、PP N=N PB、B²=I。E_−8上orthogonalに
  **E_+=+1 dim91、E_-=−1 dim84**。**全既知10080 WはB-fixedでE_+に属し、
  known W span=差分span=E_+全体dim91**、E_-射影max1.496e-14。84次元B-anti
  方向は既知censusから完全未踏。
- Reduced系: e:=s−Bs=(w−Bw)/4∈L∩E_-、B-line-pair mixedのみ±1・pure/fixed0、
  Be=−e、k=mixed pairs、||e||²=2k。w_+=(w+Bw)/2=2(s+Bs)−1∈L∩E_+整数、
  w=w_++2e orthogonal、||w_+||²=1200−8k、||2e||²=8k。k=0⇔B-fixed既知orbit。
  既知外coverは必ずe≠0。196三元変数×400点eq（200独立signed point-pair eq）
  の未探索系に還元。LLL/min-support/Z-basis/CP-SAT未実行、新cover0・非存在
  証明なし。E_+がSp部分加群という主張なし。
- tracked `w37-eigen-round23-20261227`REPORT/README/results/scripts/out JSON
  （raw npy大は容量配慮で追跡せず）。

## 4. K3476更新: verified signed-kernel CNF S40 UNKNOWN

- 任意trade x=1_A−1_B∈{−1,0,1}^400 Mx0 support2a。support≤40排除なら
  a≤20全trade（partial a20含む）を証明可能。Actual partial a20はその後
  K3482 exact backtrackingでcomputational消去。
- Worker kernel-weight23が2独立CNFを正しく実装:
  direct shared-threshold（各点K4共有unary両sign exact counts、11,592vars
  306,674clauses）、PySAT ITotalizer+reverse implications（29,192vars
  177,874clauses）、各K+1禁止、individualΣP,ΣN≤20,global atmost。
  Tiny arbitrary regular/nonregular hypergraphsで**28 encoding-instance checks・
  21,708 assumption solves・projection mismatch0**、degree8 count5境界も検査。
- Full geometry controls: tracked a24 hint support48両encoding S48 SAT受理
  decoded exactly A/R・independent verify Mx0、S47・S40 forced hint UNSAT、
  all_ok true。開発中direct threshold sign/shared-k bugもexhaustive harnessが
  検出修正済。
- S40 portfolio4arms×600秒: Glucose42 direct UNKNOWN solve602.279秒・
  494,464 conflicts・805,183 decisions、MapleCM totalizer UNKNOWN600.028秒・
  232,737 conflicts。CaDiCaL195 proof-enabled2arms solve中rc1 terminal/proof
  なしNO_RESULT（有効timeoutと主張しない）。SAT witness/UNSAT proofなし、
  **S40 UNKNOWNで新rigorous boundなし**。Encoding/controlsは今後の資産。
- tracked `w37-kernel-weight-round23-20261227`0.07MB REPORT/README/
  cnf_model/unit_tests.json/controls.json/portfolio_summary/results/logs。

## 5. K3475更新: fixed-Y0 full global CP-SAT1200秒・LP integrality gap

- Worker y0-global23がfull residual compact chord model: 自由300 Bool x_l、
  Σx=100、load_p∈0..6、I=ΣC(load_p,2)、E=2(I−400)=Σ(load−2)²最少化。
  OR-Tools CP-SAT w16 seed1 E16:0 hint max_time1200秒。
  **FEASIBLE（time limit gap未閉）objective I408,Q8,E16**、hexは供給E16:0と
  byte-identical、独立audit loads{1:8,2:384,3:8}・100free lines・roundtrip ok。
  **raw best bound400→I≥400,Q≥0,E≥0の自明Cauchy boundのみ**、1.43秒以降
  改善なし。workers合計約38.0M branches・3.89M conflicts消費も1200.561秒で
  OPTIMAL証明至らず。新E16 mask/E0/E<16なし、global E<16不存在未証明。
- LP relaxation probes: root LP minI400(Q0)、uniform x_l=1/3達成。chord+pair
  AND補強・Q≥0cutでもminI400。整数最適16との全ギャップはintegrality gapで
  LP Farkas/relaxationではE0排除不可。Pilots w16/8秒 UNKNOWN setupのみ不使用。
- tracked `w37-y0-global-round23-20261227`0.15MB REPORT/README/results/
  solve_full.py/audit/logs。固定Y0は依然open、E0 witnessなし。

## 6. AI・検証・容量

- AI round23両モデル再度失敗、提案0。Muse attempt1 3.25秒ETIMEDOUT・retry
  17.08秒HTTP429 free-limit retryAfter4,096,000ms。DeepSeek attempt1 3.18秒
  ETIMEDOUT・retry17.10秒HTTP429 free-limit retryAfter4,426,000ms。text0、
  数学的負でない。tracked `w37-ai-scouting-round23-20261227`。
- K3390/K3475/K3476/K3480/K3481/K3482 validation err0/warn0、artifact欠落なし。
- 新非対称2cover・固定Y0 witnessは依然未取得。Trade: **general a≥21
  conditional computational**へ前進、非partial下界a≥23 conditional、open
  a21/a22 partial型とa23両型。Partial a21/22未実行。
- 全worker停止・scratch/cache削除後commit/push。Part1 commitは
  `f9d2a1d3f1`、最終統合commit/pushは下記実行で確定。
