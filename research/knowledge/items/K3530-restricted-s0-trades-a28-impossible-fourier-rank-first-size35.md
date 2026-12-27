---
id: K3530
title: "Rigorous restricted a28 nonexistence: S0-contained equal-incidence tradeのA-sideをmultiset {a_i+b_i u}=T（全u∈μ8）とし、additive Fourier＋exact modular rankでk=|B|≤3はFourier係数全消失→uniform contradiction、k=4は7点classesがD-slope affine F7-lines→全4本parallel→quotient F7でS1=Σs=S2=Σs²=0が必要だがF7*の4-subsetに不可能。全126 b-histograms消去。K3527 7|aと合わせ同restricted nonempty tradeはa≥35（存在未主張）。独立auditor7 primesでrank再現・論理gapなし（round30 K3534: a35全66 histogramsもcorrected CP-SAT/HiGHS両engine INFEASIBLE→restricted nonempty trade最小可能a≥42 conditional computationalへ更新。round31 K3541がsolver非依存analytic a42 explicit witnesses3件→bound sharp・restricted exact minimum42 attained、DRAT/Leanなし）（round32 K3553: 全restricted S0-contained partial-spread tradeをspread exchangeで完全分類しnonempty volumeはexact42/49のみと判明。両方実在、a49は軸2本選択仮説の外だが本分類に含まれる）"
kind: proposition
status: proved
topics: [geometry, certificates]
aliases:
- restricted a28 S0-contained trades impossible
- additive Fourier rank rules out a7 a14 a21 a28
- first possible S0-contained trade size at least35
relations:
- type: depends_on
  target: K3527
  note: "Round28 7|a theoremのn0=0,n_s=7m_s、Σm_s=a/7およびF49 self-adjoint graph parametrizationを継承。本項はa28の126 histograms全消去とa7/14/21追加排除→最小可能a≥35"
- type: related
  target: K3526
  note: "Explicit a25 valid partial-spread trade P,Nはskew completion candidate0のmaximal partial spreadsでtracked1176/S0に不含、a28 genuine実例はnonpartial。K3527/K3530はS0に片側Rを含むpartial-spread trade限定でこれらと矛盾しない"
- type: related
  target: K3529
  note: "Round29別成果。同じF49 self-adjoint mapモデルの固定軸48-clique censusは既知21のみ。本項はS0-contained trade exclusionのrigorous theory"
- type: related
  target: K3534
  note: "Round30 K3534がa35全66 histogramsをcorrected integer CP-SAT/HiGHS両engine INFEASIBLE・独立audit corrected own全252両engine再現→restricted最小可能a≥42 conditional computational。Round31 K3541がanalytic c=0,2,5×3 explicit a42 trades→bound sharp・exact restricted minimum42 attained"
- type: related
  target: K3541
  note: "Round31 analytic c=0,2,5 family yields3 explicit restricted a42 trades; a≥42 bound sharp and minimum42 attained."

- type: related
  target: K3553
  note: "Round32 exact structural classification gives only a42/a49 restricted trades, both existing; explains and strengthens earlier exclusions and includes a49 outside axis-selection hypothesis"
artifacts:
- path: research/experiments/w37-a28-impossibility-round29-20261227/REPORT.md
  role: proof
  note: "Full proof: inherited reduction、additive characters、rank lemmas R1/R2、Steps1–4、corollary a7/14/21→a≥35、scope。Paper proof+exact finite certificates"
- path: research/experiments/w37-a28-impossibility-round29-20261227/certificate.py
  role: verifier
  note: "Exact finite checks F49/mu8, self-adjoint counts, mod-q rank matrices, line lemma5040 permutations, Z sets, quotient144060 configs, moment RREF。SHA69011BAF…AA724"
- path: research/experiments/w37-a28-impossibility-round29-20261227/certificate.json
  role: certificate
  note: "R1 7872 full ranks4primes; R2 2880=1440 rank5 I+1440 rank4 D; line_lemma28 affine/5040; Z four sets size4; strip_solutions0/144060; verdict"
- path: research/experiments/w37-a28-impossibility-round29-20261227/certificate.out
  role: log
  note: "Root rerun exit0: small S7872 all full, size4 2880 etc, VERDICT restricted a28 nonexistent, a7/14/21 excluded"
- path: research/experiments/w37-extendable-moments-round28-20261227/REPORT.md
  role: proof
  note: "依存K3527 restricted theorem: n0=0,n_s multiples7,7|a、a28 126 histograms"
- path: research/experiments/w37-audit-a28-round29-20261227/README.md
  role: verifier
  note: "独立adversarial audit verdict: restricted a28 impossible, a7/14/21 impossible, a≥35, no gap/counterexample。Reproduced countsとD-rank nuance"
- path: research/experiments/w37-audit-a28-round29-20261227/REPORT.md
  role: verifier
  note: "独立line-by-line logic/finite audit。別実装fresh field7primes13776 R1,5040 R2; exact Q(zeta7) ranks; 28/5040; Z24 vectors; strip864360; residual assumptions"
- path: research/experiments/w37-audit-a28-round29-20261227/independent_results.json
  role: certificate
  note: "independent_audit.py exit0: R1 13776 full,R2 D ranks[4] I ranks[5], line28, Zsize4 all24D, power rows no both zero, strip864360 solutions0"
- path: research/experiments/w37-audit-a28-round29-20261227/cyclotomic_rank_results.json
  role: certificate
  note: "exact Q(zeta7) rank computation D=4,I=5 for120 representative matrices; modular rank4 only lower bound nuance repaired independently"
- path: research/experiments/w37-a28-impossibility-round29-20261227/rref_linear.txt
  role: data
  note: "Exploratory exact moment RREF rank168 nullity126 forcedzero89。Main proof uses Fourier/geometry not linear relaxation; kept for audit"
scope: "K3527と同一のrestricted model: standard Desarguesian S0={graphs y=t x}に片側R⊂S0を持つnonempty disjoint equal-incidence partial-spread tradeのみ。a=28全126 histograms不存在、a=7,14,21不存在、7|aと合わせ最小可能a≥35（a35存在未主張）。F49 additive-character Fourierとexact modular-rank finite lemmas+5040 permutation enumeration+quotient power-sum contradiction。他spread orbits・非Desarguesian・非partial/general trades・a≥35・新2cover/Y0非存在は対象外。 Round30 K3534がa35全66 histogramsをcorrected integer CP-SAT/HiGHS両engine INFEASIBLE・独立audit corrected own全252両engine再現→restricted最小可能a≥42 conditional computational。Round31 K3541がanalytic c=0,2,5×3 explicit a42 trades→bound sharp・exact restricted minimum42 attained。"
evidence: |
  **(1) Inherited reduction (K3527)**
  S0 standard Desarguesian graphs y=t x。R={L_t:t∈T}⊂S0、|T|=a、
  L0,L∞∉R選択。A partial spread disjoint R equal incidence⇒各A-lineは
  nonsingular self-adjoint graph φ_i(x)=a_i x+b_i x^7 (a_i∈F49,b_i∈F7)、
  全てのx≠0でmultiset `{φ_i(x)}={t x:t∈T}`。u=x^6∈μ8（F49*→μ8）と
  割れば **`{a_i+b_i u:i=1..a}=T` for every u∈μ8** (R)。
  K3527: n_s=#{i:b_i=s}、n0=0、nonzero sでn_s=7m_s、Σm_s=a/7。
  a28ではΣm_s=4、B={s∈F7*:m_s>0}, k=|B|∈{1,2,3,4}、
  A_s={a_i:b_i=s}, |A_s|=7m_s。
  
  **(2) Additive-character Fourier and exact rank lemmas**
  ζ=exp(2πi/7), χ_c(x)=ζ^{Tr(c x)}、
  α_c^s=Σ_{a∈A_s}χ_c(a), τ_c=Σ_{t∈T}χ_c(t)。
  (R)のadditive Fourier変換: 全c∈F49, u∈μ8で
  **`Σ_{s∈B} α_c^s χ_{c s}(u)=τ_c`** (F)。
  Character matrix M(c,S): rows u∈μ8（8行）、columns `[1,(χ_{c s}(u))_{s∈S}]`。
  Entries in Z[ζ]。q≡1 mod7 rational primeでζをprimitive7th root inFqに
  reduceしrank modqがfullならそのminorはZ[ζ]でnonzero→C上rank full。
  Exact modular rank finite certificates（浮動小数点なし）:
  - (R1) 全c∈F49*・全S⊆F7* |S|≤3でrank M(c,S)=1+|S|。
    Worker4 primes q=29,43,71,113で **7,872 checks all full rank**
    （48 c×41 subsets×4=7872）。Independent auditorは7 primes
    q=29,43,71,113,127,197,211で13,776 checks full rankを独立再現。
  - (R2) |S|=4全15 subsets・全48 c・4primes=2,880 checks:
    cのprojective directionがI={0,∞,3,4}ならrank5（full、1,440 checks）、
    D={±1,±2}={1,2,5,6}ならrank4（1,440 checks）。Independent auditor7 primes
    5,040 checksでI rank5・D rank4再現。Note Dのrank4はmodでのlower boundに
    過ぎずC上equalityは本証明で不使用、必要なI rank5とR1のみ使用。
  
  **(3) Step1: k=|B|≤3 impossible**
  Fで固定c≠0に対しcolumns `1, χ_{c s}(s∈B)`のlinear relation。|B|≤3なので
  R1により独立⇒α_c^s=0 all s,c≠0・τ_c=0。Additive Fourier inversion on F49で
  各A_sのadditive multiplicity functionは定数|A_s|/49=7m_s/49=m_s/7。
  Multiplicityは整数だがm_s∈{1,2,3,4}でm_s/7非整数→矛盾。よってk=4、
  従って全m_s=1、|A_s|=7、各classの7個のa_iは相異なる（(R)のTがdistinct multiset）。
  
  **(4) Step2: 7点classesはD-direction affine F7-line**
  k4。Fixed c≠0 with direction∈I、S=BでR2 full rank5⇒Fの全α_c^s=0。
  N_t=#{a∈A_s:Tr(c a)=t}とするとΣ_{t=0}^6 N_t ζ^t=0。Φ7(x)=1+…+x^6がζの
  Q上最小多項式、deg≤6の整数係数多項式はΦ7の有理数倍⇒N_t全相等、sum7
  ⇒N_t=1。よって **Tr(c·):A_s→F7 bijection for every c direction∈I** (U)。
  Ker Tr(c·)のprojective directionはcにorthogonal。Orthogonality table
  0↔∞,1↔2,5↔6,3↔3,4↔4でI,D各々保存。A_sの2点差directionがℓ∈Iなら
  ker=c direction ℓなるc∈Iを選べばTr(c·)非単射で(U)矛盾。ゆえに全secant
  slopesはD={1,2,5,6}のみ。方向∞,0とも禁止⇒A_sはgraph {(x,f(x)):x∈F7}で
  fはpermutation、全secant slope∈D。7! = **5040 permutations全列挙**、
  全21 secantsチェックで条件を満たすのは **28個**のみ、全てaffine maps
  f(x)=m x+b (m∈D,b∈F7)。Non-affine0。従って各A_sはdirection Dの
  affine F7-line `A_s=c_s+F7 d_s`。
  
  **(5) Step3: 4 classesは全てparallel**
  Fixed c≠0 direction∈D、S=BでFを評価。A_s=c_s+F7d_s上の和
  α_c^s=ζ^{Tr(c c_s)}Σ_{t∈F7}ζ^{t Tr(c d_s)}。
  もしd_s≠kerTr(c·)ならTr(c d_s)≠0なのでΣζ^t=0。d_s=kerなら
  α_c^s=7ζ^{Tr(c c_s)}≠0。B_c={s∈B:d_s=kerTr(c·)}とすると(F)は
  `7Σ_{s∈B_c}ζ^{Tr(c c_s)}χ_{c s}(u)=τ_c`。0<|B_c|≤3ならR1で
  `1`とχ_{c s}(s∈B_c)独立なのに非零係数7ζ^{...}が消えねばならず矛盾。
  よってB_c非空ならB_c=B。任意s0∈B選択、d_s0 direction∈D、そのorthogonal
  c0のdirectionもD保存でDに属す。s0∈B_c0⇒B_c0非空⇒B_c0=B⇒全sで
  d_s=kerTr(c0·)=d_s0。**4本のaffine linesは共通direction d0∈Dにparallel**。
  
  **(6) Step4: quotient power-sum contradiction**
  d0∈Dのorthogonal direction c∈Dを選びπ(x)=Tr(c x)。kerπ=F7 d0。
  各A_s parallel d0なのでfibre `A_s=c_s+F7d0=π^{-1}(y_s)`、y_s=π(c_s)∈F7。
  s∈F7 scalarで `A_s+s u=c_s+s u+F7d0=π^{-1}(y_s+s π(u))`。
  (R)より全u∈μ8でmultiset `{y_s+s π(u):s∈B}`一定（fibre multiplicity）。
  `Z=π(μ8)`はc∈D全4 directionsで **|Z|=4**。Explicit c=(1,1),(1,6)で
  Z={2,3,4,5}; c=(1,2),(1,5)でZ={1,2,5,6}（他scalar倍も同size）。
  P_r(z)=Σ_{s∈B}(y_s+s z)^r。
  - r=1: P1(z)=Σy_s+zΣs定数、|Z|=4>1⇒ **Σ_{s∈B}s=0**。
  - r=2: P2(z)=Σy_s²+2zΣs y_s+z²Σs²、deg≤2。P2(z)−P2(z0)が4 distinct zで
    消える⇒恒等0⇒ **Σ_{s∈B}s²=0**。
  しかし4-subset B⊂F7*にこの両立はない：Σ_{F7*}s=Σ_{F7*}s²=0。Complement
  {c1,c2}=F7*\B。Σ_B s=0⇒c1+c2=0⇒c2=−c1≠0。このとき
  Σ_B s²=−Σ_C s²=−2c1²。F7で2≠0,c1²≠0なので非零、矛盾。
  よってk4も不可能。k≤3と合わせ **a=28 restricted trade不存在**。
  
  **(7) Corollary・独立audit・scope**
  - k≤3 Fourier argumentはa=7m, m≤3にも適用：Σm_s=m≤3⇒|B|≤3、各m_s≤3、
    |A_s|/49=m_s/7非整数矛盾。よってa=7,14,21も不存在。K3527の7|aと
    合わせ、restricted S0-contained nonempty tradeは **a≥35**。a=35の存在は
    主張しない。
  - Exploratory full moment linear system j1..48 reduce u8=1:294 unknowns
    M_{r,c}=Σa_i^r b_i^c, rank168/nullity126/forcedzero89 including M1c=M7c0。
    Linear relaxation単独では矛盾せず、上記Fourier/geometry proofが本質。
    rref_linear.txt/moments_linear3.py kept as supplementary exact audit。
  - Independent adversarial auditor audit-a28-29が別実装7primesでR1/R2全再現、
    line lemma/orthogonality/Z/power sums/strip144060→自実装expanded864,360等
    検証し「proof steps1–4 logically sound、no gap/counterexample」。D rank4の
    mod→C equality未使用のnuanceも確認。
  - Finite mod-rankはprime ideal reductionのnonvanishingでC上rankをcertifyする
    厳密computational lemma。Paper proof本体は有限体・Delsarte/additive Fourier・
    多項式root bound・5040全列挙・F7二次power sum。SAT/DRAT不使用。
    他spread orbits・非Desarguesian・nonpartial/general trades・a≥35・
    explicit a25/a28 tracked実例には範囲外。
  - Tracked `w37-a28-impossibility-round29-20261227`47.4KB REPORT/certificate/
    scripts/exploratory RREF、audit tracked別dir。
---

## 要約

K3527のrestricted model（標準Desarguesian S0に片側Rを含むequal-incidence
partial-spread trade）で、残されていた **a=28全126 b-histogramsが不存在**で
あることをrigorousに証明しました。Multiset `{a_i+b_i u}=T`（全u∈μ8）の
additive Fourier変換でsupport k≤3ならexact modular rank R1から全係数消失→
Fourier inversionでA_sが49点上uniformを要求し7m_s/49非整数矛盾。k=4なら
各class7点がD-slope affine F7-line（rank R2＋5040 permutation全列挙で28 affine
のみ）、rank R1で4本が並行、quotient F7で4-element multiset一定の第1・2
power sumがΣs=Σs²=0を要求するがF7*の4-subsetに不可能—という矛盾。
同k≤3論法でa=7,14,21も排除され、K3527の7|aと合わせ **restricted nonempty
tradeはa≥35**（a35存在は未主張）。独立adversarial auditorが7 primesで全rank・
全論理stepを再現しgapなし。S0/partial-spread限定で、一般trade・他spread orbits・
a25 explicit partial-spread・a28 nonpartial実例・新2cover非存在は対象外です。
