---
id: K3527
title: "Rigorous restricted extendable-trade theorem: standard Desarguesian spread S0（F49^2 graphs y=t x）に一方R⊂S0を持つdisjoint equal-incidence partial-spread tradeは、選択L0,L∞∉Rのlinearized graph φ_i(x)=a_i x+b_i x^7 (b_i∈F7)でj=1..6 power-sum/Vandermondeによりn_s≡0 mod7(s≠0), n0=0⇒7|a。故にS0-extendable trade volume25,26,27,29..34,36..等は不存在、a28は126 b-histogramsまで縮約。Round29 K3530がFourier/exact modular rankでa28不存在・a7/14/21も排除→restricted nonempty tradeはa≥35（存在未主張）。Unqualified『全extendable partial spread⇒7|a』はfalse（tracked spread#231 base24 ordinary partial spreadで7∤24）、a24 trade sidesは1176 tracked spreadsに不含で本定理の仮説外（round30 K3534: a35 corrected computational排除→restricted nonempty trade最小可能a≥42 conditional computationalへ更新。round31 K3541がsolver非依存analytic a42 explicit witnesses3件→bound sharp・restricted exact minimum42 attained、DRAT/Leanなし）（round32 K3553: 全restricted S0-contained partial-spread tradeをspread exchangeで完全分類しnonempty volumeはexact42/49のみと判明。両方実在、a49は軸2本選択仮説の外だが本分類に含まれる）"
kind: proposition
status: proved
topics: [geometry, certificates]
aliases:
- extendable trade in Desarguesian spread has volume divisible by7
- moment obstruction 7 divides a for S0-contained trade side
- restricted extendable partial-spread theorem n_s multiple7
relations:
- type: related
  target: K3517
  note: "Trade最小volume24conditionalの次段。S0-contained extendable tradeは7の倍数のみ、volume24そのものは仮説外で既知a24はトラックスプレッドに不含。25..27,29..等のS0延長可能クラスを排除"
- type: related
  target: K3530
  note: "Round29 Fourier/exact modular rank proofがa28全126 histograms消去、k≤3論法でa7/14/21も排除→restricted nonempty trade最小可能a≥35（存在未主張）"
- type: related
  target: K3526
  note: "明示a24 first/second A/R sidesはfull spread completion不能（1176 tracked spreadsにも不含）。Unqualified extendability⇒7|a反例はordinary partial spread base24でありtrade sideでないと区別。Restricted theoremと整合"
- type: related
  target: K3525
  note: "Known10080は内部spread S0を持たず、その意味でS0-contained trade side hypothesisを満たさない。Known spreads/tradeの一部のみ。"
- type: related
  target: K3534
  note: "Round30 K3534がa35全66 histogramsをcorrected integer CP-SAT/HiGHS両engine INFEASIBLE→最小可能a≥42 conditional computationalへ更新。Round31 K3541がanalytic c=0,2,5のexplicit a42 trades3件→bound sharp・exact minimum42 attained"
- type: related
  target: K3541
  note: "Round31 analytic c=0,2,5 family yields3 explicit restricted a42 trades; a≥42 bound sharp and minimum42 attained."

- type: related
  target: K3553
  note: "Round32 exact structural classification gives only a42/a49 restricted trades, both existing; explains and strengthens earlier exclusions and includes a49 outside axis-selection hypothesis"
artifacts:
- path: research/experiments/w37-extendable-moments-round28-20261227/REPORT.md
  role: source
  note: "独立導出: F49 model, self-adjoint maps343/294 nonsingular, degree≤42 root bound, moments j1..6, Vandermonde, n_s≡0 mod7, n0=0⇒7|a, a28=126 histograms, unqualified false counterexample, scope"
- path: research/experiments/w37-extendable-moments-round28-20261227/certificate.json
  role: certificate
  note: "exact F49=F7[w]/(w^2-3), μ8/norm, S0=tracked spread index8 list, nonsingular294 maps hist, witness231 base24+extra26 valid spread, containment checks"
- path: research/experiments/w37-extendable-moments-round28-20261227/certificate.py
  role: verifier
  note: "exact arithmetic F49/wplane coordinate audit, matrices/determinants, spread mapping, tracked1176 spreads containment、certificate.json生成"
- path: research/experiments/w37-extendable-moments-round28-20261227/README.md
  role: source
  note: "verdict要約・scope・files"
scope: "標準Desarguesian spread S0={graphs y=t x,t∈F49}∪{vertical line}とそのR⊂S0（L0,L∞∉R選択）を含み、disjoint partial spread AがRと同じ点incidence vectorを持つtradeに限定したhuman-checkable algebra proof。S0-contained symmetric self-adjoint map parametrization、n0=0 genuine trade条件、a<49等を確認。任意のspread orbit/非Desarguesian spreads・S0を片側に含まない一般trade・a28存在・新2cover/Y0非存在は含まない。Finite checks補助、computer-assisted theoremではない。 Round29 K3530によりa28不在・a7/14/21不在が追加証明され、本定理と合わせrestricted nonempty tradeはa≥35（存在未主張）。 Round30 K3534がa35全66 histogramsをcorrected integer CP-SAT/HiGHS両engine INFEASIBLE→最小可能a≥42 conditional computationalへ更新。Round31 K3541がsolver非依存analytic c=0,2,5×3 distinct A sidesでa42 explicit tradeを構成→bound sharp・restricted exact minimum42 attained（存在はunconditional、no-smaller exclusionはconditional computational）。"
evidence: |
  **(1) 対象と自己随伴linearized mapsのexact parametrization**
  W(3,7) symplectic trace model V=F49²、β((x,y),(x',y'))=Tr(x y'−x' y)。
  F49=F7[w]/(w²−3)（3非平方）、Frobenius x^7=(x0,−x1)。
  F49^* cyclic48、norm-one μ8={u:u^8=1}は8要素で6乗羃集合に一致。
  Standard Desarguesian spread S0={graphs y=t x:t∈F49}∪{vertical L∞}、総50lines。
  Tracked geometry wplane.build(7)との座標照合でS0はtracked
  `w37-spread-pack-round6-20261226/exactcover_all.json` spreads[8]と同定。
  L0={y=0},L∞={x=0}にskewなisotropic lineはinvertible F7-linear self-adjoint
  map φ(x)=a x+b x^7, a∈F49,b∈F7のgraph。343 maps全件exact determinant audit:
  - b=0,a≠0:48本 nonsingular→S0\{L0,L∞}; zero map graph=L0。
  - b≠0:各b41本 nonsingular（計246）、各b8本 singular（計48）。
  - nonsingular計294本=tracked lines skew both L0,L∞と一致。
  - singular nonzero48本はL0のみと交わるtracked linesと一致。
  Line census294+48+48+8+2=400整合。
  
  **(2) 制限付き定理と紙上証明**
  Theorem: S0の標準Desarguesian spread、R⊂S0、|R|=a、L0,L∞∈S0\Rを選ぶ。
  Aを|A|=aのpartial spread（pairwise skew lines）でRとdisjointかつ同じ
  点incidence vectorを持つとする。このとき **7 | a**。
  Proof概要:
  - RはL0∪L∞上の点を持つどころかR linesはL0,L∞とskewなので、Aの各line N_iも
    L0∪L∞を避けなければincidence equalityに反する。よってN_i=graph φ_i,
    φ_i(x)=a_i x+b_i x^7, b_i∈F7、invertible。
  - x∈F49^*各々でR points above x={ (x,t x):t∈T }、A={ (x,φ_i(x)) }。
    Partial spreadなのでφ_i(x)相異、incidence equalityからmultiset equality
    `{φ_i(x):i=1..a}={t x:t∈T}` for all x≠0。
  - j乗和: Σ_i φ_i(x)^j=x^j p_j(T), p_j(T)=Σ_{t∈T}t^j。
    j≤6では展開Σ_iφ_i(x)^j=Σ_{k=0}^j C(j,k)(Σ_i a_i^{j-k}b_i^k)x^{j+6k}。
  - Q_j(x)=Σ_iφ_i(x)^j−p_j(T)x^jは次数≤max(7j,j)≤42で48個のx≠0で消える。
    F49上nonzero polynomial degree≤42はroot≤42、よってQ_j≡0。
  - 係数比較: Σ_i a_i^j=p_j(T) (j1..6)、および C(j,k)Σ_i a_i^{j-k}b_i^k=0
    (1≤k≤j≤6)。p=7でbinom(j,k)はj≤6,k≥1により非零、特にk=jで
    **Σ_i b_i^j=0 in F7, j=1..6**。
  - n_s=#{i:b_i=s}, s∈F7とするとΣ_s n_s=a、Σ_{s∈F7^*}n_s s^j=0 j1..6。
    6×6 matrix (s^j)_{j=1..6,s≠0}=diag(s)·Vandermondeはdet≠0、
    **n_s≡0 mod7 for all s≠0**、従ってn_0≡a mod7。
  - Trade genuine condition n0=0: b_i=0ならφ_i(x)=a_i xはS0-line L_{a_i}
    （a_i=0ならL0）。AはRとdisjointでL0,L∞も避けるのでN_i∈S0\R。
    S0はspreadなのでN_iはRの全lineとskew、N_i上のどの点もA incidence1,R0で
    incidence equalityに矛盾。よってb_i=0なるN_iは存在せず n0=0。
    ⇒ a≡n0≡0 mod7。∎
  完全にhuman-checkableな有限体・多項式root bound・Vandermonde代数証明。
  Mixed moments Σa_i^{j-k}b_i^k=0等も副産物。
  
  **(3) 帰結・a28・unqualified反例との区別**
  - S0-contained trade sideを持つextendable tradeはvolume **a≡0 mod7**のみ。
    従ってa=25,26,27,29,30,31,32,33,34,36,37,38,39,40,41,43,44,45,46,47,48
    等はこのクラスで不存在（a≥49はparametrization/root bound再考、本証明の
    明示範囲はa≤48かつL0,L∞選択可能を確認）。
  - a28は必要条件 n0=0, n_s=7m_s, m_s≥0, Σ_{s≠0}m_s=4 →
    C(4+6−1,6−1)=**126 b-histograms**に縮約。Mixed moments/形状制約はさらに
    可能だが存在・非存在は未決。126は最初のmoment条件を満たすhistogram数で
    trade分類完了ではない。
  - **Unqualified "extendable partial spread⇒7|a"はFALSE**。Tracked spread-pack
    witness index231(0-based)はbase24プラスextra26のvalid full spread:
    base24=`[1,16,25,52,58,70,73,82,95,104,108,199,210,228,255,271,298,303,318,340,362,371,377,388]`
    extra26=`[12,35,40,43,118,124,128,147,151,161,163,174,179,194,212,223,243,248,265,275,294,315,327,349,354,394]`。
    base24は192点partial spread・7∤24・延長可能。しかし**trade sideではない**
    （incidence一致partner不明）。よってrestricted trade theoremの反例ではない。
    Unqualified partial-spread主張の反例との区別が重要。
  - Tracked explicit genuine a24 trade sides（first/second A,R、min_trade_cpsat
    seeded等）は1176 tracked spreadsいずれにも含まれずpartial_spread falseなし、
    S0含有仮説を満たさないので定理と矛盾しない。a24は7∤24でS0含有側なしと整合。
    a25_normalized_hint P/Nもtracked spreadsに不含（参考、genuine検証は本項外）。
  - Finite audit certificate.json/certificate.py: F49 exact arithmetic, μ8/norm,
    self-adjoint matrices, counts, witness231, containment全1176。定理本体は
    SAT/DRATでなく代数証明。A28存在・他spread orbits・非Desarguesian・一般trade/
    新2cover/Y0非存在は未決・範囲外。
  - Tracked `w37-extendable-moments-round28-20261227`27.1KB REPORT/README/
    certificate.py/json。
---

## 要約

Standard Desarguesian spread S0に一方の側Rが含まれるdisjoint equal-incidence
partial-spread tradeについて、純粋な有限体algebraで **volume aは7の倍数**で
あることを独立導出・検証しました。Graphs φ_i(x)=a_i x+b_i x^7（b_i∈F7）と
置き、x≠0でのmultiset一致からj=1..6のpower sumを取ると、次数≤42の多項式が
48点で消えることからΣ_i b_i^j=0。Vandermondeでb_iの各非零値の重複度n_sが
7の倍数、trade genuine条件n0=0と合わせa≡0 mod7。これによりS0-extendable
volume25,26,27,29..34,36..等が排除され、a28は126 b-histogramsに縮約されます
（a28存在は未決）。Unqualified「全extendable partial spread⇒7|a」は
tracked spread#231のordinary base24（7∤24）でfalseですが、それはtrade sideで
ないためrestricted theoremと矛盾しません。Genuine explicit a24 trade sidesは
tracked1176 spreadsに不含で仮説外。新2cover/Y0非存在や一般trade分類ではありません。
