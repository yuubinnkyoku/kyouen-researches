# log: a20 sound-mixも別実装が全16,807行zero mismatches→partial a20–a23全67,228行独立再現、known Sp orbit nonB-fixed26,000 pair component scan負、Y0 direct HiGHS bounded、a23全tuple DRAT機械検証 — 2026-12-27 round27

開始時 main 2438b66dbc。Round27新規 **K3523**（既知Sp orbitのnonB-fixed
transportsへclosest-cover component flipを拡張した39,000 covers・26,000 sampled
pairs negative）、**K3524**（a23全16,807 tupleのproof-logged CaDiCaL→DRAT→
drat-trim+s VERIFIED機械検証。pilot/control/encoding監査/全数ledger）。
既存 **K3482**・**K3517**へfull independent a20追記（partial a20–a23全4 target
合計67,228行zero mismatches）、**K3475**へdirect HiGHS MILP bounded追記。
Teammate/AIはcommitせずrootが検証・curate。

## 1. K3482・K3517更新: 唯一のsound-mixだったa20も全数独立再現→4 target67,228行zero mismatches

- Worker audit-a20-27がtracked `indep_enumerator.cpp`（round25別実装）を
  unmodified copy・compileしmode a20で16process全16,807行を再列挙。
  Wall **292.516秒**、worker wall sum4539.460秒、全exit0/stderr空。
  - a20 independent aggregate nodes **13,200,615,552**、leaves54,306
    （k16:126,k18:8820,k19:45360）、tried54,306、Dleaves **161,532**、
    invocations206,892、exactCalls/exactNodes/found/capped0、
    rows_with_leaves6342。Tracked final/extrema/summaryと完全一致。
  - 全16,807行でcrossers,nodes,leavesByK,tried,Dleaves,exactCalls/exactNodes,
    found,capped zero mismatches。Col0–9正規化textも全行一致。
  - **Sound-mix provenanceも独立再構成一致**: prefix8,294（exactCalls0で
    dmask bug unreachable）+fixed affected rerun1,890+fixed resume6,623=16,807。
    Raw prefix9365/resume7442/affected1890連続性一致。Affected old Dleaves111,852→
    fixed161,532、increased1,721/equal169/decreased0、他fields不変。
    A20 idx4/7 Dleaves7・idx7890 nodes808,803/Dleaves588、a24 control一致。
- Round26 full independent: a23/a21/a22各16,807行 zero mismatches
  （wall326.359/303.264/311.431秒、nodes16,191,092,792/14,270,914,021/
  15,270,782,727）。Round27 a20追加で **4 target合計67,228行 fully independently
  reproduced、全体nodes58,933,405,092、Dleaves83,876,058+a20 etc**。
  構造の異なる2実装が全行完全一致し、かつて混成bug修正certificateだったa20も
  単一homogeneous独立runで全行再現された。Capstoneのtrusted single implementation
  依存は解消。Still finite exhaustive computational、DRAT全tupleは本round K3524参照、
  共有WLOG/GQ数学的前提はconditional。
- tracked `w37-audit-a20-round27-20261227`5.51MB README/REPORT/results/rows_all/
  progress_all/compare logs/run JSON/16worker logs/SHA256SUMS。

## 2. K3523: 既知Sp orbit non-B-fixed transportsへのclosest-cover flip拡張（sampled negative）

- Round26 K3522はliteral B-fixed10080 exhaustive。Round27 worker orbit-flips27が
  tracked transvection表（2400行、SHA864964…、全行symplectic/H保存確認）の
  random product g（20..100個）でknown10080 Kを移送し明示covers生成。
  - **39,000 covers**（A20,000+B10,000+C6,000+D3,000 roles、seed270127）、
    distinct **38,996**、全件size100・点loads全2（15,600,000 point loads）、valid。
    **38,993 coversがnon-B-fixedかつliteral known10080外**。7件だけ偶然B-fixed=
    literal既知内（A4/B1/D2）。既知orbit画像の大部分がliteral B-fixed census外で
    あることを大規模明示例で示す（新orbitの証拠でない）。
  - **26,000 pairs**（A independent random-orbit pairs10,000、B literal B-fixed K vs
    random gK10,000、C_same1500・C_diff1500（shared random g＋short h1..6）、
    D_same1500・D_diff1500（literal K vs short hK））。C/Dはshort h targeted。
    C++ bitset scanner wall1.95秒。
    ```
      pairs                 26,000
      nc=1 all pairs        26,000 (all-support & cross-sign both; cross_equal26000)
      proper components     0
      whole_Bstable         3 (両cover偶然B-fixedのpairのみ)
      whole_nonstable       25,997
      candidate flips       0, invalid0, balanced_bad0
      overlap ranges        A8..51,B7..48,C_same6..44,C_diff9..46,Dsame8..50,Ddiff9..50
    ```
    All-support/cross-sign両adjacencyで全pair single connected whole support。
    NonB-fixed transports同士ではwhole support B-unstableでも唯一のcomponent=
    whole supportをflipすると既知partnerへ戻るだけ。Proper componentなし→
    candidate0、spwalk未起動。Pilot900 covers/600 pairsも同じ。
  - 独立Python integer-bitset `verify.py`が**全39,000 covers・全26,000 pairs**を
    C scanとは別実装で再検証（36.46秒）：点load再計算、B-fixedness、literal
    membership、両component graph、各component signed balance、whole-diff flip
    identity、C pair_summary全field一致 **ALL PASS**。
  - Scope: full known orbit（数百万）全pairのexhaustiveでなくsampled26,000 pairs。
    Random products uniform証明なし（全covers known-orbit画像であることは構成的）。
    incidence/cross-sign component-union flipのみのnegative、conformal sub-trades・
    他orbit/m4・新2cover非存在の証明でない。Expected negativeだがnon-B-fixed
    transportで差がdisconnectしてflip可能という期待をsample範囲で否定。
- tracked `w37-orbit-flips-round27-20261227`8.04MB README/REPORT/results/source/logs/
  validation TSV/u64 assets/verify summary。

## 3. K3475更新: fixed-Y0 direct HiGHS MILP bounded negative、elastic62はnear-solution

- SciPy1.18.0埋込HiGHS1.12.0(githash4f96ee8)、CP-SAT/custom branchとは別engine。
  Residual free300 binary x_l、400 exact-2等式Σ_{l∋p}x_l=2。Sparse400×300 CSC
  nnz2400(row degree6,col8)、rank_R(A)=225/nullity75、sum x=100 implied。
  LP relaxationはx_min0/x_max1・222 fractional variables（mean1/3,sum100、一意でない）。
- **11 direct production runs**（zero5:600/480/480/420/420秒、ones3:540/480/480、
  weights1 3:540/480/420、合計budget5,400秒）＋10秒smoke。全件SciPy status1=
  time limit、direct incumbentなし（x=None,fun=None）。Zero600 raw HiGHS nodes43,907、
  `Primal bound inf,Dual bound0,Gap inf,Solution status -`。ones dual≈100、
  weights1 final dual4229–4249。Presolve削減なし、zero/onesでsymmetry detection
  2 generators。Timeoutでinfeasibility証明でなく固定Y0 open。
- Optional elastic L1-slack variant（s±≥0で等式緩和、元モデルと別feasible set）:
  elastic_420s status1 time limit、fun **62.000000000000114**、nodes10,592、
  gap1.0、dual0。Raw_x独立検証: binary、chosen **101 lines**、loads hist
  `{1:27,2:338,3:35}`、Y0とdisjoint、E=62、**valid_E0_2cover=false**。
  Near-solutionのみでE0 witness/2coverでない。E0 witnessなし、固定Y0依然open。
- tracked `w37-y0-highs-round27-20261227`0.40MB README/REPORT/table/
  results_summary/13 raw runs/logs/scripts/validation。

## 4. K3524: a23全16,807 tupleのproof-logged DRAT機械検証

Worker lrat-pilot27がfinal optimized exact direct-selection CNFを全16,807 tuplesに
ついてproof-logged CaDiCaL195でsolve、CaDiCaL traceから`d ` deletionsを除いた
deletion-free/additions-only DRATをxz-6保存し、独立compileしたdrat-trimで
exit0かつ`s VERIFIED`を要求。**全16,807/16,807 UNSAT_VERIFIED・drat-trim
VERIFIED、SAT0・proof failure0・missing0、RAT core positive row0**。
- Encoding: fixed crossers K8、Skew0 343 x-vars(P\{line0})、C12 m y-vars
  (N_extra)。A: Z0各点ちょうど1 x-line、B: Σx=22、C: outside336点各々
  AMO(X_p),AMO(Y_p), x→OR y, y→OR x（Y_p空ならx-linesをunit false）、
  D: C12で¬(x∧y)、E: Σy=15 redundant。Decode P={line0}∪x、N=K∪y。
  REPORT §2が全model↔normalized partial-spread a23 tradeのsound/completeness
  を証明、encoderはmtotalizer純Tseitin拡張のみ。全tuple合計84,698,737 vars・
  611,657,711 clauses、base_nv4,131..4,161,total_nv4,985..5,317。
  m=|C12|分布{96:504,98:2016,99:3864,100:5292,101:3402,102:672,
  103:504,104:504,111:48,126:1}。
- **Final verified ledger totals**:
  ```
    solve_s sum                   2,873.5125秒 (mean0.171,median0.1495,min0.0436,max14.2158@9219)
    conflicts sum                 21,999,482 (mean1308.95,min304,max206135@9219)
    decisions / propagations      26,018,700 / 5,997,186,865
    restarts                      292,229
    proof trace lines             146,861,390 (additions69,140,860,deletions77,720,530)
    additions-only raw bytes      1,627,356,324 (1.5156GiB,min25,284,median75,558,max17,923,276@9219)
    xz-6 stored bytes             375,222,968 (357.84MiB,min6,520,median18,712,max3,585,236@9219)
    drat-trim time sum            6,560.811秒 (mean0.3904,min0.163,max16.044@9219)
    drat_lemmas/core lemmas       69,157,667 /16,150,729
    resolution steps              635,122,438
    RAT core positive rows        0
  ```
  Hard tuple idx9219（crossers1,13,19,25,34,42,44,50、m126唯一）が
  conflicts206,135・solve14.2158秒・raw17.923MB・xz3.585MB・drat16.044秒。
  次点xz242,484B・solve1.9394秒なので残り16,806 tupleは小さい。
  Backtrackingでnodes最大だったidx9219と一致し整合的。
- **Audit/controls**: results.tsv全16,807 distinct indices0..16806。
  summarize.py integrity再監査209.42秒で全xz file存在・xz size/SHA・decompress
  raw size/SHA・deletion-free trace末尾0/additions line count・unexpected file0：
  **checked16,807 bad0**。独立deterministic sample209（every100th+boundary+
  heavy-tail top10）を保存proofから再decompress・CNF再生成sha一致・fresh
  drat-trim：**209/209 VERIFIED bad0、90.84秒**、idx9219含む。
  all-tuple mapping audit14.4秒：geometry==tracked geom、crossers vs tracked
  progress_final mismatch0、C12=r0 identity全合格、11220 tuples outside zero-y
  candidatesをunit falseで正しく処理。a24 idx7890 optimized SAT decode P/N24が
  tracked verify_found合格（partial/disjoint/equal incidence/skew）、
  tracked round25 witness強制projectionもSATでdecoded sets完全一致。
  Snapshot vs final encoder target23 clausesはidx0,1,100,7890,16806で同一。
  Pilot idx0 original layout text DRAT165,078B/7,137linesをdrat-trim VERIFIED、
  binary76,741B、LRAT core396,058Bをlrat-check VERIFIED、additions-onlyも
  VERIFIED。drat-trim sourceはtracked parabola vendor upstream commit2e3b2dc…、
  SHA780268…、lrat-check source SHA628383…、binary hashes provenance JSON。
- **実行障害と回復**: Attempt1 16workers idx0..7874周辺**7,873 verified**まで
  進み、同一process約490証明後CaDiCaL `Cannot create proof file pointer!`
  例外→PySAT destructorがworkerを落としBrokenProcessPool。Infrastructure
  failureでありSAT/proof failureでない。Retained proofs削除せずresume。
  Attempt2 max_tasks_per_child40はWindows spawn recycle stallで480追加後停止。
  Attempt3 parent-managed fresh12worker pool per300tuple chunk
  （max25 tasks/worker lifetime）で**8,454 new rowsを853.78秒、29 pool
  generations、bad0・chunk retry0**。7,873+8,454=16,807。Exception JSONは
  provenanceとして保持、最終欠落0。
- Scope: 各tuple CNFのUNSATをDRAT checkerが機械検証した強力なcomputational
  verification。Lean/Coqによるend-to-end formal proofでなく、WLOG正規化・
  encoding↔trade数学的完全性・tuple生成・drat-trim実装はtrusted/conditional。
  a20/a21/a22 DRAT、nonpartial CP-SAT、新2cover/Y0非存在は対象外。
  Capacity管理のため357.84MiB xz proofs本体はscratch-onlyで削除、trackedには
  compact ledger results.tsv/results_sorted.tsv（raw/xz SHA・drat stats）・
  results_summary_all/integrity・source/provenance・pilot proofs・control logs・
  reverify sample log/JSONを保持。最終結果は新K3524へ記載。
- tracked `w37-lrat-a23-round27-20261227`20.9MB（proofs本体除く）。

## 5. AI・検証・容量

- AI round27両モデル成功: Muse exit0 **64.09秒・263語**、DeepSeek V4.1 Flash
  exit0 **135.93秒・253語**、errorsなし・各1text。Muse提案: second involution class、
  E_- short vectors/BKZ、matrix-fibre trade census、Terwilliger SDP bound。
  DeepSeek提案: binary-support sieve、disjoint-spread pair census、
  B-antisymmetric trade completion、abstract trade-template embedding。
  Scout ranking: disjoint-spread pair census最有望（だがまだ実装せず）、
  Terwilliger SDPはd=0正規化欠落注意、second involution classは既存involution
  classesと重複、binary sieve非現実的等。未検証提案として保存。
  tracked `w37-ai-scouting-round27-20261227`34.3KB。
- K3390/K3458/K3473/K3475/K3476/K3478/K3480/K3481/K3482/K3483/K3484/
  K3517/K3518/K3521/K3522/K3523/K3524 validation err0/warn0、artifacts欠落なし。
- Round27主成果: a20 sound-mix含むpartial a20–a23全67,228行を別実装完全独立再現、
  a23全16,807 tupleが独立drat-trimでVERIFIED（RAT core0・integrity/sample合格）、
  nonB-fixed known orbit component flip
  sampled negative、HiGHS別engine bounded。新2cover非対称・固定Y0 E0は依然未取得。
- 全worker停止・scratch/cache削除後commit/push。Round27 final commit/pushは下記。
