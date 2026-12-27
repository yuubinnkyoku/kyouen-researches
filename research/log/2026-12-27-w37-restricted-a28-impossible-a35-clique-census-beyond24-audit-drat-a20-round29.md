# log: restricted S0-contained a28不存在をFourier＋exact modular rankで証明→a≥35、fixed-axis symmetric-map clique全21既知、beyond24 a25/a28既知実例再監査、DRAT a20全数へ拡張 — 2026-12-27 round29

開始時 main d75a565d02。Round29新規 **K3529**（固定軸L0,L∞を通る
symmetric-map48-clique全21既知packのみ・新exotic0）、**K3530**（restricted
S0-contained tradeのa28不存在をFourier/rankで証明、a7/14/21も排除→K3527と
合わせnonempty restricted tradeはa≥35存在未主張）。既存 **K3527** に
K3530解決を追記、**K3390** にround29 beyond24 a25/a28独立監査追記。
さらにpartial a20全16,807 tupleのDRATを完遂し新 **K3531** でa20–a23全67,228
tuple machine-verified closureを記録（詳細下記）。
Teammate/AIはcommitせずrootが検証・curate。

## 1. K3530: restricted a28 S0-contained tradeは不存在 — Fourier/exact rank rigorous proof

Round28 K3527はS0-contained extendable tradeで7|a、a28は126 b-histograms
未決だった。Worker a28-moments29が additive-character Fourier＋有限体幾何で
全126 histograms消去。独立adversarial auditor audit-a28-29が別実装・7 primes・
exact cyclotomic rankで全step再現し **VALID/no gap/no counterexample**。

- Setup K3527継承: S0 graphs y=t x、R={L_t:t∈T}|T|=a、L0,L∞∉R選択。
  A nonsingular self-adjoint graphs φ_i=a_i x+b_i x^7。Multiset (R)
  `{a_i+b_i u:i=1..a}=T for every u∈μ8`（u=x^6）。
  n0=0,n_s=7m_s(s≠0),Σm_s=a/7。a28でΣm=4、B={s:m_s>0},k=|B|≤4、
  A_s={a_i:b_i=s},|A_s|=7m_s。
- Additive characters ζ=exp2πi/7、χ_c(x)=ζ^Tr(cx)、α_c^s=Σ_{A_s}χ_c(a),
  τ_c=Σ_Tχ_c(t)。(R)のFourier変換 `Σ_{s∈B}α_c^s χ_c(su)=τ_c` 全u∈μ8 (F)。
  Matrix M(c,S) rows u∈μ8 cols1,χ_{cs}(u)。Z[ζ] entriesをq≡1 mod7で
  primitive rootにreduce、full rank modq⇒nonzero minor overC。
  - R1: 全c∈F49*,S⊂F7*,|S|≤3でrank=1+|S|。Worker4primes29,43,71,113
    **7,872 checks all full**、auditor7primes29,43,71,113,127,197,211
    **13,776 all full**独立。
  - R2: |S|=4全15 subsets: c direction I={0,∞,3,4} rank5 full（worker1,440/
    auditor2,520 checks）、D={1,2,5,6} rank4（同数）。D rank4のmod→C equalityは
    auditorがexact Q(ζ7) rankで真と確認、しかも証明はR1とI rank5のみ使用。
- **Step1 k≤3**: (F)とR1独立性→全α_c^s=0・τ=0。Additive Fourier inversionで
  各A_sのmultiplicityはF49全49点上constant |A_s|/49=m_s/7。m_s=1..4で非整数、
  矛盾。⇒k=4,m_s全1,|A_s|=7・相異なる。
- **Step2 k4 classes affine D-lines**: c direction IでR2 rank5→α_c^s=0。
  Σ_{t∈F7}N_t ζ^t=0、Φ7最小多項式よりN_t全1→Tr(c·):A_s→F7 bijection
  for all c∈I。Difference directionがIならkernel=c∈Iを選び非単射矛盾⇒全secant
  slopes D。∞,0禁止⇒A_s=graph permutation f:F7→F7、全secant slope D。
  全7! **5040 permutations**列挙で有効28個のみ、全てaffine f=m x+b
  (m∈D,b∈F7)、nonaffine0。⇒A_s=c_s+F7d_s direction d_s∈D。
- **Step3 all four parallel**: c directionDで線上和 α_c^sはd_s=kerTr(c·)のclass
  のみ7ζ^{Tr(c c_s)}≠0、他0。B_c={s:d_s=ker}と(F)が `7Σ_{B_c}ζ...χ_{cs}=τ_c`。
  0<|B_c|≤3ならR1独立に非零係数矛盾⇒非空ならB_c=B。任意s0∈B、direction
  d_s0∈Dのorthogonal c0 directionもD保持→s0∈B_c0非空→B_c0=B→全d_s=d_s0。
- **Step4 quotient contradiction**: c=d0^⊥∈D、π=Tr(c·)、kerπ=F7d0。
  A_s parallel d0はπ^{-1}(y_s) fibres y_s=π(c_s)。(R)⇒multiset
  `{y_s+s π(u):s∈B}`一定。Z=π(μ8)は全24 D-vectorsで|Z|4、例c=(1,1),(1,6)
  Z{2,3,4,5}; c=(1,2),(1,5) Z{1,2,5,6}。r=1 power sum一定⇒Σs=0。
  r=2 polynomial deg≤2がZ4点で一定⇒Σs²=0。しかしB4-subsetF7*で両立不能：
  complement{c1,−c1}ならΣs²=−2c1²≠0 inF7。矛盾。
  ゆえk4も不可能、**a28不存在**。
- **Corollary**: k≤3論法はa=7,14,21（Σm_s=m≤3,m_s≤3,|A_s|/49=m_s/7非整数）
  にも適用。K3527 7|aと合わせ **restricted nonempty S0-contained tradeはa≥35**。
  a35存在は主張しない。
- Finite certificates: worker certificate.py root rerun exit0、7,872 R1/
  2,880 R2/line lemma28/5040/Z sets/strip144,0600。Auditor independent:
  R1 13,776/R2 5,040/line28/5040/Z all24D/strip expanded864,3600/
  exact Z[ζ7] rankD4,I5。Exploratory full moment linear system j1..48(480)
  rank168/nullity126/forcedzero89 (independent auditor完全一致; theoremでは不使用)。
  Paper algebra/root-bound/枚举 proofでSAT/DRAT不使用。S0/partial-spread限定。
- tracked `w37-a28-impossibility-round29-20261227`48KB REPORT/certificate.py/json/
  out/exploratory、`w37-audit-a28-round29-20261227`72.3KB independent_audit/
  cyclotomic_rank/moment_rref_audit/REPORT/README。

## 2. K3529: fixed-axis symmetric-map48-cliques exhaustive census —全21既知、新exotic0

- Worker spread-cliques29。Round28 self-adjoint maps343本、nonsingular294
  （b0,a≠0:48、各b≠0:41）、singular49。L0,L∞を通るspread=残り48graphs
  pairwise disjoint。Graph294 vertices edge iff difference map nonsingular。
  Algebra rule/direct F7 determinant/tracked wplane disjointness全43,071 pairs
  一致mismatch0。Edges **37,023**、degree hist{251:168,253:126}。
  Complement Hは7-partite b-layers48,41×6、6048edges、8-direction affine
  D-lines noncentral384本のdisjointness graph。48-clique=384本を1回ずつ覆う
  exact cover384cols294rows rowdegree8。
- Bitset DLX **21 solutions、nodes25,957、dead1,627、capped0/timeout0**。
  独立Python bitset同一21 sets・同node/dead counts。
  - standard S0 b-profile[48,0^6] 1個→tracked pack index8。
  - nonstandard b-profile[6,7^6]20個→tracked indices0..7,9..20。
  - **全21が既知1176 packにexact一致、new exotic spread0**。
  - Tracked packでL0,L∞両軸を含むのもindices0..20のみ。
- Double count: total skew pairs68600×local spreads per pair21 /C(50,2)1225
  =1,176 tracked round6 exhaustive totalと一致。Pack既報disjoint_pair_count0・
  intersection hist{1:176400,8:514500}も整合。Fixed-axis slice completely
  exhausted, new spread/partner/2cover候補0。他軸・flock spreads・global分類は
  このsliceから出ない。Tracked `w37-spread-cliques-round29`568KB README/REPORT/
  results/cliques_lines/exactcover.cpp/verify.py。

## 3. K3390更新: beyond24 known実例 a25/a28の独立再監査（既知確認、新規でない）

- Worker beyond24-audit29がtracked `a25_normalized_hint.json` P,Nと
  `a28_trade.json` A,Rをquotient/wplane/common.verify/1176 spreadsで再監査。
- **a25**: 両側25 distinct pairwise-skew lines（partial spreads）、同一200点を
  各1回、hist{0:200,1:200}、disjoint/signedL1=0、P-N bipartite50vertices
  200simple edges8-reg単一成分[50]、common.verify ok/indecomposable。
  Genuine valid partial-spread volume25 trade。Round5既知a25のSp正規化hintで
  tracked round5 certificate T0/T1と独立color-preserving graph iso一致（T2でない）。
  1176 tracked spreads/S0に不含。各side completion candidate skew lines **0本**、
  remaining200点全零候補⇒延長不能maximal partial spreads。K3527のS0含有仮説を
  満たさず除外と矛盾しない。新規発見でなくK3390既知実例の strengthening audit。
- **a28**: 両側28 distinct disjoint lines、同一208点incidence
  hist{0:192,1:192,2:16}、signedL1=0、common.verify ok・partial_spread false・
  n2=16・indecomposable。各side16内部交差pair、degree hist{1:24,2:4}、
  quotient/wplane両order同結果（line-order artifactなし）。Genuine valid
  general non-partial volume28 trade。Round7 first seedless CP-SAT FEASIBLE
  objective56既知実例、round8 copy byte-identical。Min24と矛盾せず、
  K3530 restricted partial-spread modelの範囲外。新規でない。
- Other explicit >24 hintなし。K3390へround29 addendum/artifacts追記。
  Tracked `w37-beyond24-audit-round29-20261227`110KB audit.py/provenance/REPORT/
  results summary+raw/masks/hashes。New Kは作らず既知命題K3390を更新。

## 4. DRAT a20全16,807 tuples — partial a20–a23 closure

Worker drat-a20-29がtracked round28 target22 encoder/runnerをtarget20へ一般化。
Fixed K8、x_l343 Skew0=P\{line0}、y_l C12 m=N_extra。A Z0 exact-one x、
B Σx=target−1=**19**、C outside AMO/双方向含意（Yp空unit¬x）、D C12¬(x∧y)、
E Σy=target−8=**12** redundant。Controls **30 checks OK**：target23/24 byte-
identical tracked round27、target22 identical tracked round28 on5 samples。
m10値96,98,99,100,101,102,103,104,111,126でactual x block=fresh CardEnc
bound19、y block=fresh bound12。Semantic x19 SAT vs18/20 UNSAT、y12 SAT vs
11/13 UNSAT、joint(19,12)SAT他UNSAT。Base A,C,D targets20/22/23/24同一。
Target24 idx7890 SAT conflicts4,566 decoded P/N24 tracked verify_found合格、
tracked round25 witness forced projection also accepted。all16807 tuple map vs
round23/24/25 ledgers crossers mismatch0、geometry/tuples audit22.46秒。
CNF totals: variables84,698,737/base69,495,861（nv4,985..5,317,base4,131..4,161）、
clauses611,958,550/base205,193,024（36,008..38,356）。x-card aux3,692/clauses
20,722/top4,035、y-card aux854..1,156/clauses3,182..4,852 per m。m分布従来同一。
- **Single uninterrupted full run** started18:30:38→18:59:23 JST **elapsed
  1,724.4977秒（28.74分）**、12workers/chunk300/max25 tasks worker、57 fresh
  pool generations、verified16,807,bad_attempts0,bad_rows0,missing[]、
  rate9.75 rows/s、alertsなし・stderr0。Hard idx9219もclean:
  solve20.6989秒/conflicts206,370/raw18,333,297B/xz3,839,928B/drat20.712秒。
  次点xz234,604B/solve1.7855秒で残り小さい。
  ```
    a20 ledger                       16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/unknown/proof fail/missing   0/0/0/0
    solve_s sum                      2,841.9577 (mean.1691,min.0472,max20.6989@9219)
    conflicts sum                    21,360,461 (mean1270.9265,min327,max206,370@9219)
    decisions/propagations/restarts  25,265,247 /5,768,525,966 /301,689
    proof trace lines                144,815,857 (add67,671,535/del77,144,322)
    additions-only raw/xz bytes      1,552,777,605 /368,503,436
    drat-trim time sum               6,347.164秒 (mean.3777,min.167,max20.712@9219)
    drat_lemmas/core/res steps       67,688,342 /15,932,509 /631,496,892
    RAT core positive rows            0（全deletion_free additions-only）
  ```
- Integrity `summarize.py`201.75秒：全16,807 xz/raw SHA/size・末尾0・additions
  count・unexpected0 **checked16,807 bad0**。Fresh deterministic sample
  **203/203 VERIFIED bad0**86.21秒（CNF再生成SHA/xz/raw一致、idx9219/7890含む）。
  Postaudit rows16,807 all target20 metadata/proof paths/RAT0、preflight CNF
  snapshot76/76一致、ledger sorted SHA eecfa0d1…fd1856・raw66b26c0a…af7e。
- **Four-target closure partial a20–a23全67,228 tuple DRAT VERIFIED**:
  ```
    target  tuples  solve_s   conflicts  raw proof B    xz proof B     drat_s
    a20     16807   2841.9577 21,360,461 1,552,777,605   368,503,436    6347.164
    a21     16807   3517.4025 23,231,358 1,720,181,349   407,253,428    8403.383
    a22     16807   3133.0025 20,124,285 1,464,129,199   344,657,648    8551.312
    a23     16807   2873.5125 21,999,482 1,627,356,324   375,222,968    6560.811
    合計    67228   12365.8752 86,715,586 6,364,444,477 1,495,637,480 29,862.670
  ```
  xz合計1.393GiB、raw5.927GiB。4 target全row UNSAT_VERIFIED・drat-trim
  VERIFIED exit0・RATcore0、0 SAT/proof failure/missing。Round26–28の独立
  C++ enumerator full再現と合わせnormalized partial a20–a23は **別実装full
  再現＋全tuple独立DRAT** の二系統。DRATはencoding correspondence/WLOG/
  checkerにconditionalなmachine-checked UNSAT、Lean end-to-end formal proofでない。
  Proof bodies約1.393GiB xzはintegrity後scratch削除、compact ledgers/hashes/
  sources/controls/reverifyのみtracked。追記: 新 **K3531** にa20 closure記載。
- tracked `w37-drat-a20-round29-20261227`15.0MB README11KB/REPORT21.8KB/full
  ledger+summary+reverify/controls/pre-postaudit/scripts。

## 5. AI・検証・容量

- AI round29: **両model成功**。Muse attempt1 exit0 **52.16秒・287語**。
  DeepSeek V4.1 Flash exit0 **224.67秒・331語**（内部reasoning budget後
  同一CLI呼出内でtext event; errorなし）。Muse提案: a28 pair-spread moments、
  flock-derived exotic spreads、P0 meet-count filter、farthest known pair。
  DeepSeek提案: exotic-spread disjoint union、fixedY0 diagonal-LMI（scoutが
  既知coverで矛盾するためreject）、two-spread joint-profile a28、
  near-spread triple a25–28。Scout ranking: exotic isotropic spread pairsが
  最有望、joint/pair momentsはa28用（active worker別証明で解決）、
  P0 filter/ LMI/ farthest pairは不成立・弱。未検証提案としてREADME保存。
  Tracked `w37-ai-scouting-round29`~33KB。
- K3527/K3529/K3530/K3390 validation err0/warn0 artifacts欠落0。
- Round29主成果: **restricted S0-contained a28不存在をFourier＋exact modular
  rankで完全証明（独立audit合格）→最小可能a≥35**、fixed-axis clique全21既知、
  beyond24 known a25 partial-spread/a28 nonpartial実例確認、DRAT a20全数完遂で
  **partial a20–a23全67,228 tuple machine-checked closure**。
- 全worker停止・scratch/cache削除後commit/push。Round29 final commit/pushは下記。
