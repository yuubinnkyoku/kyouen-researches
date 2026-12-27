---
id: K3526
title: "既知明示a24 trade first/secondのA・R全4 sidesはfull 50-line spreadへ延長不能（exact exhaustive negative）: first各side candidate16本・112/208点のみ・96点被覆不能・最大skew部分集合14本、second各side candidate2本・16/208点・192点不能。Copyright DLX/bitmask/C++/CP-SAT全一致0 completions→volume25..49 spread-difference trade0・c0 spread-pair 2cover0。一方tracked full spreadsの24-line subset4 controlは各unique completionを復元。Unqualified『extendable partial spread⇒7|a』はa24 controlで反例"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- both explicit a24 trades are not extendable to full spreads
- explicit a24 sides have16 or2 skew candidates below26
- spread completion of known a24 trades yields no larger trades or covers
relations:
- type: related
  target: K3517
  note: "既知a24 tradeは最小24conditionalを達成するが、これらexplicit A/R sidesはfull spreadに延長できない。Volume25..49 spread-difference構成からの新tradeなし。Min24と整合"
- type: related
  target: K3525
  note: "Known10080は内部spread分解不能。本項は明示a24 trade endpointsのspread completion不能。Spread-pair構成の両側からnegative evidence"
- type: depends_on
  target: K3390
  note: "Tracked明示a24 trade first=a24_normalized_hint,second=a24_second_tradeを使用"
- type: related
  target: K3527
  note: "Muse extendable moment proposalの7|a主張は一般にはfalse。本項のtracked spread #231等から24-line subsetがfull spreadへ延長するcontrol実例。Restricted hypotheses検証は別項"
artifacts:
- path: research/experiments/w37-spread-completion-round28-20261227/results/summary.json
  role: certificate
  note: "per side candidate counts/coverage/skew subset/completions、controls、cpp crosscheck"
- path: research/experiments/w37-spread-completion-round28-20261227/results/census_results.json
  role: data
  note: "first/second A/R候補list、degree hist、max skew subsets、DLX/bitmask node counts0 solutions"
- path: research/experiments/w37-spread-completion-round28-20261227/results/cpp_results.json
  role: certificate
  note: "independent C++17 DLX/bitmask/skew-subset実装が全candidates/hist/counts/subset-profile一致 crosscheck_passed true"
- path: research/experiments/w37-spread-completion-round28-20261227/results/crosscheck_results.json
  role: certificate
  note: "C++/Python照合結果"
- path: research/experiments/w37-spread-completion-round28-20261227/source/census.py
  role: solver
  note: "geometry/input検証、candidate抽出、DLX+bitmask完全列挙、skew subset profile、CP-SAT check"
- path: research/experiments/w37-spread-completion-round28-20261227/README.md
  role: source
  note: "最終要約:候補16/2、未カバー96/192点、controls unique completions、Muse caveat"
- path: research/experiments/w37-spread-completion-round28-20261227/REPORT.md
  role: source
  note: "詳細証明・表・controls・C++ crosscheck・限界"
scope: "Tracked explicit a24 first/second tradesの各A,R sides計4つのみのfull spread completion exact negative。Sp/GSp collineation imageは全単射で同じ。他のa24 support/全a24 tradeの延長不能を意味しない。Extended partial spreads自体はa24 control等に実在し、Museのunqualified7|aは一般にfalse。新2cover/newtrade非存在の一般証明でない。"
evidence: |
  **(1) 問題と入力**
  Full spread=50本pairwise skew linesが400点を各1回partition。Explicit a24
  partial-spread trade (A,R)は各side24本pairwise skewが同一192点を各1回被覆。
  A side24をfull spreadへ延長するには残り208点を覆う26本をAの全24本とskewな
  candidatesから選ぶ必要。R側も同様。AとRは同じ192点supportを持つので
  candidate setsは同一になる。
  Tracked first (`a24_normalized_hint.json`)・second (`a24_second_trade.json`)を
  geometry `wplane.build(7)`/`quotient.geometry(7)`とorder-sensitive一致確認、
  400lines pair intersection hist{0:68600,1:11200}。各入力を再検証:
  両side24本disjoint/partial spread、incidence hist{0:208,1:192}、同一support、
  signed incidence L1=0、bipartite graph8-regular/192edges/single component[24,24]。
  
  **(2) Completion obstruction**
  ```
    side                  candidates skew to all24   remaining208 points covered   uncovered points   completions   max pairwise-skew subset
    first_A                        16                     112                         96                 0                14 lines(≤112 points)
    first_R                        16                     112                         96                 0                14 lines
    second_A                        2                      16                        192                 0                 2 lines(≤16 points)
    second_R                        2                      16                        192                 0                 2 lines
  ```
  - First candidates（両side同一16本）:
    `61,72,74,81,114,127,204,206,214,246,261,279,317,327,360,398`。
    Remaining208点のcandidate degree hist `{0:96,1:96,2:16}`、
    candidate intersection graph16vertices/16edges/degree hist{0:6,2:8,8:2}。
    Candidate skew subsets全16,576通りを列挙し最大skew subset size14（unique）
    でも112点しか被覆できず、26本必要なので不可能。96点はどのcandidateも
    通らず独立した被覆不能証拠。
  - Second candidates `{257,263}`のみ2本、remaining points degree
    `{0:192,1:16}`、192点未カバー、最大skew subset2本≤16点。Candidate数2<26で
    即不可能。
  - DLXとbitmask exact-coverの両方が**solutions0・complete=true・root only nodes1**。
    CP-SATもdegree-zero columnでINFEASIBLE。独立C++17
    DLX/bitmask/skew-subset実装が全candidate list・hist・counts・node counts・
    subset profile一致。**first/second全4 sidesともcompletion0**。
  
  **(3) 帰結・controls・Muse caveat**
  従ってR-completion0,A-completion0→pair0、c-distribution空、volume25..49
  spread-difference trades0、c=0 spread-pair2covers0。Conditionally pairsが
  あればopposite-side lineはgiven-side24本と各8回交わる（全4 sidesで{8:24}確認）
  のでcandidateになれず、c=|T_R∩T_A|≤26、volume=50−c≥24。既知min24と整合。
  - Positive controls: tracked explicit full spreads host indices231,816,327,1089
    からdeterministically sampled 24-line subsetをbaseとする。Candidate counts
    26,28,30,32、各々**ちょうど1 completion**でseeded host spreadをDLX・bitmask・
    C++三者が復元。よって列挙器は延長可能instanceを正しく発見できる。
    例host#231のbase24
    `[1,16,25,52,58,70,73,82,95,104,108,199,210,228,255,271,298,303,318,340,362,371,377,388]`
    ＋remainder26
    `[12,35,40,43,118,124,128,147,151,161,163,174,179,194,212,223,243,248,265,275,294,315,327,349,354,394]`
    がvalid full spread。
  - **Important caveat**: これらcontrolはa=24で7∤24のextendable partial spreads。
    従って「extendable partial spread⇒7|a」はunqualifiedには**FALSE**。
    Muse round28 item1の7|aはDesarguesian S0・graph b_i∈F7・genuine trade forces
    n0=0等のrestricted hypotheses下でのみ検証すべき主張（別途K3527参照）。
    本項exact negativeは7|aに依存しない。
  - Tracked `w37-spread-completion-round28-20261227`132.6KB README/REPORT/results/
    source（crosscheck含む）。
---

## 要約

Known explicit a24 trades first/secondの両side A,R計4つについて、50-line full
spreadへの延長可能性をexact exact-coverで検査しました。Full spread completion
candidatesはfirst各side16本のみで残り208点のうち112点しか被覆できず96点は
candidate自体が存在せず、最大skew subset14本。second各sideはcandidate2本のみ、
16点しか被覆できず192点未カバー。全4 sidesでcompletion0（DLX/bitmask/C++/CP-SAT
一致）でした。よってこれらa24 tradesからspread completion経由のvolume25..49
tradeやc=0のspread-pair 2coverは得られません。Tracked full spreadsの24-line
subset control4件は各unique completionを復元し、unqualified「extendable⇒7|a」の
反例にもなります。Scopeは明示4 sidesのみで一般のa24延長不能・新2cover非存在の
証明ではありません。
