---
id: K3541
title: "EXPLICIT a=42 restricted S0-contained partial-spread trade EXISTS analytically & computationally: F49のlinear functional λ(x0+x1w)=x0+x1、H=kerλ、T=F49\\H、A_s={a:λ(a)=cs}(s∈F7*)がc∈{0,2,5}の各々でnonsingular42 graphs・全8u multiset exact・R=T graphs⊂S0とcommon.verify valid→solver非依存に少なくとも3つのdistinct A sides/same R。Further corrected direct model全462 histogramsはCP-SAT/HiGHS両engineで唯一feasible k6 all-one m=(1,1,1,1,1,1)（他461両engine INFEASIBLE）。R/A各42 pairwise-skew partial spreads同一336点・hist{0:64,1:336}・indecomposable。K3534 a≥42 conditional computational boundはsharpでrestricted最小volume exactly42 attained（存在はunconditional analytic/explicit、no-smaller exclusionはconditional computational）（round32 K3553: c=0,2,5はtracked spreads V13,V4,V2とのspread exchangeそのもの。任意restricted partial-spread tradeはexact a42/a49のみと完全分類）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- explicit restricted S0-contained a42 trade found
- exact minimum restricted volume42 attained
- three analytic c=0,2,5 a42 partial-spread trades same R side
- trace-functional coset construction a42 trade
relations:
- type: proves
  target: K3534
  note: "K3534のa35不存在→a≥42 conditional computational boundをexplicit valid a42 witnessでsharpにした。矛盾でなく初のpossible volumeを達成"
- type: depends_on
  target: K3527
  note: "S0-contained tradeのmultiset {a_i+b_i u}=T (u∈μ8)と7|aを継承。本項a42=6×7、k6各class7点"
- type: depends_on
  target: K3530
  note: "a7/14/21/28およびk≤3 analytic obstructionを継承。本項corrected direct solverは残りhistogramsを走査"
- type: related
  target: K3390
  note: "既知explicit tradeはa24 partial-spread最小、a25 partial-spread、a28 nonpartial。本項a42は新規explicit restricted S0-contained partial-spread tradeで既知最大volume記録を更新。New orbit/asymmetric2cover発見ではない"
- type: related
  target: K3553
  note: "Round32 exact spread-exchange classification: canonical c0,2,5 are V13,V4,V2 exchanges from S0; all restricted trades volumes42 or49 only"
artifacts:
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/witness_lines.json
  role: data
  note: "canonical explicit witness: A42/R42 tracked line indices、A_pairs (s,a∈F49)42、T42、highs_A/highs_R。両A lists共通0"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/witness_hex.txt
  role: data
  note: "400-bit tracked-line bitmasks hex A,R,highs_A,highs_R。R hex両engine同一"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/common_verify_cpsat.json
  role: certificate
  note: "Tracked common.verify ok true a42 sizes42/42 disjoint equal incidence hist{0:64,1:336} partial_spreadtrue n20 indecomposable component[42,42] gamma match edges336。Root再実行でも同一"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/common_verify_highs.json
  role: certificate
  note: "Second engine witnessもoktrue同hist/partialtrue、A listはCP-SATと共通0の別42 lines、R同一"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/geom_validation_cpsat.json
  role: certificate
  note: "wplane tracked geometryでA/R各42 distinct,partial spreads,supports equal336,equal point incidence,A contains S0 lines0,class histogram各s7"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/geom_validation_highs.json
  role: certificate
  note: "HiGHS witnessの独立geometry validation、別A42 lines"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/certificate.json
  role: certificate
  note: "Full corrected scan all462 histograms: counts_by_k{1:6,2:75,3:200,4:150,5:30,6:1};CP-SAT461INF+1OPTIMAL idx461,HiGHS461status2+1status0、唯一feasible k6 all1。CP-SAT branches4882/conflicts40、HiGHS witness等、positive relaxed-u controls"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/certificate.out
  role: log
  note: "Full run stdout: progress462/462、唯一feasible idx461、461/462 both infeasible、controls relaxed u feasible full8 other hist infeasible、VERDICT a42 exists exact restricted minimum42"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/certificate.py
  role: solver
  note: "Corrected class sums7m_s,total42,y42,all8u direct model; enumeration462; CP-SAT+HiGHS; witness validation"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/witness_validate.py
  role: verifier
  note: "F49 theta3 φ_{a,s}=a x+s x^7 graph→tracked wplane line IDs、multiset全8u/R equal/partial spread/common validation"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/analytic_family.json
  role: proof
  note: "Solver-independent analytic family c=0,2,5: H,T,λ(μ8)={1,3,4,6},A_s cosets,各cでA_line_indices42,R同一42,common_verify ok true partial true hist0:64,1:336,3 A sets distinct。c2=CP-SAT A,c5=HiGHS A,c0 third A=[68,72,83,...398]"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/analytic_family.py
  role: verifier
  note: "Constructive algebra λ,H,T,c family, validate multiset/nonsingular/common.verify three c values"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/analytic_family.out
  role: log
  note: "c=0,2,5 each A42,R42,common_verify.okTrue,hist{0:64,1:336}; all_three_distinct_A_line_sets true"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/raw_k6_witness_probe.json
  role: data
  note: "Both engines raw x/y witnesses; CP-SAT and HiGHS distinct A sameT"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/README.md
  role: source
  note: "Final worker README: full462 scan one histogram feasible, explicit CP/HiGHS witnesses, analytic three-solution family, validation scope"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/REPORT.md
  role: source
  note: "Final detailed report: analytic constructive proof, geometry mapping/line lists, full solver census462, controls, trust base limits"
- path: research/experiments/w37-a42-restricted-trade-round31-20261227/results_summary.json
  role: data
  note: "Compact hashes/status summary all462"
- path: research/experiments/w37-audit-a42-round31-20261227/README.md
  role: verifier
  note: "Independent audit-a42-31 verdict VALID/CONFIRMED: both raw witnesses own reconstruction to same explicit line sets, own model384eq/all8u/nonsingularity, common.verify rerun; own full462 rerun CP/HiGHS461INF+1feasible matching worker"
- path: research/experiments/w37-audit-a42-round31-20261227/REPORT.md
  role: verifier
  note: "Full independent witness+full-scan audit: sorted A/R/hex/hashes, field θ3 own implementation, raw SHA dcf7cf28…, geometry SHA53a28a6d…, only positive histogram k6all1, witness A distinct"
- path: research/experiments/w37-audit-a42-round31-20261227/results.json
  role: certificate
  note: "Machine-readable own witness audit both engines: model statuses, per-u multisets, parameter→tracked line maps, support/common.verify status"
- path: research/experiments/w37-audit-a42-round31-20261227/own_full_scan_results.json
  role: certificate
  note: "Own independent all462 rerun CP-SAT/HiGHS statuses 461INF+1feasible onlyidx461, structural summary recompute, own feasible assignments valid;0disagreements"
- path: research/experiments/w37-audit-a42-round31-20261227/audit_witness.py
  role: verifier
  note: "Independent F49 determinant/kernel/model checks and brute graph→tracked line mapping, explicit incidence/common.verify"
- path: research/experiments/w37-audit-a42-round31-20261227/audit_full_scan.py
  role: verifier
  note: "Independent enumeration/summary audit and own CP-SAT/SciPy-HiGHS full462 rerun"
scope: "Standard S0-contained restricted model、nonempty R⊂S0 equal-incidence partial-spread A、L0,L∞∉R・S0 graphs hypothesis。Existence a42はsolver非依存analytic family c=0,2,5＋explicit line listsでunconditionalに検証済み（conditional computationalではない）。全462 histogram走査でfeasible histogram唯一k6 all-oneと下界a≥42はexact integer solver statuses＋K3527/K3530/K3534 conditional computational。a35以前のexclusionは前記trust base。Restricted minimum exactly42 attained。At least3 distinct A sides proven, not claiming exactly3 or orbit novelty。New orbit/asymmetry/new2cover/Y0/non-S0 trade classificationは対象外。"
evidence: |
  **(1) Corrected direct model and full histogram scan a42**
  K3527/K3530/K3534 restricted hypotheses。a42 Σm_s=6、positive histograms nonempty
  B⊂F7*,Σm_s=6総数462：k1:6,k2:75,k3:200,k4:150,k5:30,k6:1。
  Corrected direct model: x[s,a] binary nonsingular cells a∈F49\sμ8、
  class sum **Σ_a x[s,a]=7m_s**、y[t] binary t∈F49*,Σy=42、
  全t∈F49*,u∈μ8で `Σ_{s∈B}x[s,t−s u]=y[t]`（multiset (R) exact同値）。
  - OR-Tools CP-SAT9.15:465? Total462中 **461 INFEASIBLE＋1 OPTIMAL**
    idx461 k6 B={1..6},m_s=1 each。Feasible CP-SAT wall0.3963秒、
    branches4882/conflicts40、witness validation ok。
  - SciPy/HiGHS MILP statuses:461 status2 infeasible＋1 status0 optimal idx461。
    HiGHS witness wall5.95秒、integrality deviation3.9e−13、validation ok。
  - Disagreements0、nonstandard0、validation failures0、both infeasible461/462。
    Other histograms both engines agree infeasible。Positive controls u directionsを
    {1}に緩めたk6及k2/k4/k5 profilesはOPTIMAL/0 feasible nx42,full8 modelでは
    corresponding hist infeasible→非自明model sanity。Total parent wall41.64秒。
  - よってrestricted a42でfeasible histogramは少なくともsolver statuses上
    **k6 all-one唯一**。K3527/K3530/K3534の全下界exclusionsと合わせ、
    a≤48 restricted modelで可能volume最小は42、かつ実現。
  - **Independent audit-a42-31 (VALID/CONFIRMED)**：raw両witnessを別実装で
    F49 parameter→tracked linesへ再構成、全42 maps determinant/kernel・384
    equations・全8u multiset・nonsingularをown検証、own incidence/common.verify
    rerun。更にown enumeration＋own CP-SAT/SciPy-HiGHSで全462 histogramsを
    独立再走査し **CP-SAT461INF+1OPTIMAL、HiGHS461status2+1status0、唯一
    idx461 k6all1**、worker statusesと全462一致・disagreement0。Own feasible
    assignments全384eq/all8u valid、T SHA15bfaa14…。Raw SHA dcf7cf28…、
    geometry SHA53a28a6d…。Auditor自身のCP/HiGHS実装は同じθ3表現だが
    independent code/enumeration、analytic familyはsolver非依存。
  
  **(2) Explicit witness A1/R and independent geometry validation**
  Fields F49=F7[w]/(w²−3)、φ_{a,s}(x)=a x+s x^7。CP-SAT x:
  各s=1..6に7個のa、合計42 nonsingular maps。T=y42 subsetF49*。
  wplane tracked geometryでnonsingular graph→isotropic line indices。
  **R line indices(42)**：
  `[67,77,80,90,93,103,106,116,129,139,142,152,155,165,175,178,191,201,204,214,224,227,237,240,253,273,276,286,289,299,302,312,322,335,338,348,351,361,371,374,384,397]`
  これはstandard Desarguesian spread S0（tracked pack index8, L0=57,L∞=0）の
  subset42。L0,L∞∉R、S0\Rは8lines。
  **A1 CP-SAT line indices(42)**：
  `[66,75,84,86,95,104,108,117,128,137,146,148,159,168,170,179,190,199,210,212,221,230,232,241,254,272,274,283,292,301,305,314,316,334,343,345,356,358,367,376,385,396]`
  **A2 HiGHS line indices(42)**（別解）：
  `[65,73,81,89,97,105,110,118,127,135,143,151,156,164,172,180,196,197,209,217,218,226,234,242,255,271,279,287,288,296,308,309,317,333,341,349,354,362,370,378,379,395]`
  A hex/R hex/highs_A hexはwitness_hex.txt。400-bit bit i=line i整列、hexは
  100桁zero-padded。
  - A1,A2ともRと共通line0、各42 distinct lines pairwise skew partial spreads。
  - A側42本はS0 linesを1本も含まず（A_contains_S0_lines0）、nonsingular。
  - R,A各support336点を各1回被覆、incidence全400点で一致、hist
    `{0:64,1:336}`、disjoint true。
  - Tracked common.verify(A,R,lines) root再実行含め両witness **ok:true,
    a42, sizes[42,42], partial_spread:true, n2:0, gamma_A/R matching true,
    bipartite edges336, component[42,42], indecomposable true**。
  - Multiset全8 u∈μ8で直接validate：各class7 points nonsingular distinct、
    {a+s u}=T 42 distinct exact equal、zero hits0。A1とA2は互いに共通line0
    （symmetric difference84）で、同じRに対し異なるA解。少なくとも2 explicit
    restricted a42 trades (R,A1),(R,A2)が存在。Also raw both engine witnesses
    in raw_k6_witness_probe.json。
  
  **(3) Solver-independent analytic construction: c=0,2,5 three distinct A sides**
  F49=F7[w]/(w²−3)。F7-linear functional **λ(x0+x1 w)=x0+x1**、
  **H=kerλ**={(0,0),(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)} size7、
  **T=F49\H** size42（全nonzero）。μ8上の値 **λ(μ8)={1,3,4,6}**。
  c∈**{0,2,5}**各々、s∈F7*につき
  **A_s={a=(a0,a1)∈F49:λ(a)=c s}**（Hのcoset size7）とする。
  - c+λ(u)≠0：λ(u)∈{1,3,4,6}、c∈{0,2,5}より各和は
    c0→{1,3,4,6}、c2→{3,5,6,1}、c5→{6,1,2,4}、全てF7*。
  - 任意u∈μ8,a∈A_sで `λ(a+s u)=c s+s λ(u)=s(c+λ(u))`。
    sがF7*を走るとs(c+λ(u))もF7*を一度ずつ走る。従ってF49の元
    a+s uのλ値は全F7*を各1回ずつ取り、unionは六つのnonzero cosets
    =F49\H=**T**。s∈F7*六class各7点・計42で、{a+s u}はT全42元と
    重複なく一致（s,u固定でλ値が一意にa+s uを決める）。**全8uでmultiset exact**。
  - Nonsingular：a=s uならλ(a)=sλ(u)だがa∈A_sはλ(a)=cs、
    s≠0よりc=λ(u)が必要。c∈{0,2,5}はλ(μ8)={1,3,4,6}に属さず矛盾。
    よって全42 graphs φ_{a,s}(x)=a x+s x^7 nonsingular・partial spread。
  - R=T lines graphs y=t x: size42 subset S0、L0,L∞∉R。
  - 各cはrestricted tradeの厳密解、solver statusに依存しない構成的存在証明。
    `analytic_family.py/json/out`で3 c全てtracked wplane geometryにliftし
    common_verify ok true・hist{0:64,1:336}・partial spreads確認。
    **all_three_distinct_A_line_sets true**、CP-SAT A=c2、HiGHS A=c5と一致、
    c=0の第3 A line set：
    `[68,72,83,87,98,102,111,115,130,134,145,149,158,162,173,177,192,203,205,216,220,231,235,239,259,267,278,282,293,297,306,310,321,336,340,344,353,364,368,372,383,398]`
    Rは三つとも同じ42 lines（上記）。少なくとも**3 distinct A sides with same R**
    が陽に存在。Exactly3/全k6 solutions網羅は主張しない。
  
  **(4) 意味・限界**
  - **K3534のa≥42 conditional computational boundはsharp**：a42 explicit witnessが
    達成。Contradictionでなく、restricted modelのexact minimum volumeは
    **42**（existenceはunconditional explicit line-list verification、
    no-smaller exclusionはK3527/K3530/K3534 conditional computational）。
  - K3390既知explicit trade（a24最小partial-spread、a25 maximal partial spreads、
    a28 nonpartial general）に新しいexplicit **a42 restricted S0-contained
    partial-spread trade**を追加。Known explicit最大volume42。2 A sidesは新規
    explicit witnessだが、Sp orbit/new2cover/asymmetric orbit発見やnon-S0
    一般trade分類ではない。A42 tradeはpartial spreadなので2coverではない。
  - a49/50や他spread orbits/nonpartial/general tradeは本restricted model外。
    Solver statuses/Direct model conditional computational、DRAT/Farkas/Leanなし。
    Existence witness geometry/commonはexact line listsで検証可能。
  - Tracked `w37-a42-restricted-trade-round31-20261227`r∼500KB witness JSON/hex/
    common/geometry validation/certificate/scripts、independent audit tracked別dir。
---

## 要約

Restricted S0-contained modelで **a=42のexplicit partial-spread tradeを発見・
unconditionalに検証**しました。Corrected direct model全462 histogramsを
CP-SAT/HiGHS両engineで走査し、両者一致で**k6 all-one m_s=(1,1,1,1,1,1)のみ
feasible**、残り461は両engine infeasible。CP-SAT witness A1とHiGHS witness A2は
異なる42直線集合（共通0）で同じR42⊂S0を共有。各Aはnonsingular self-adjoint
graphs、Rはstandard S0 subset。Tracked common.verifyで両方
ok・partial_spreadtrue・loads support336点各1回・incidence hist{0:64,1:336}・
disjoint・indecomposable、rootも再検証。K3534のa≥42 boundをsharpにし、
restricted最小volume exactly42が実現。既知explicit最大volumeを42へ更新します。
New orbit/new2cover発見ではなく、下界exclusionは従来通りconditional computational
（existenceのみexplicit witnessで無条件）です。
