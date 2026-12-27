---
id: K3551
title: "Fixed S0=index8 exchange a42/a49 tradesの2cover構成negative: 全875 a42(R42 350 distinct)・全300 a49(R49 50 distinct)を検証。Tracked known-orbit covers49,069件（literal B-fixed10080 ∪ round27 explicit known-Sp-orbit transports38,996 distinct）を両orientation走査しcontains-R-&-disjoint-A/逆ともhit0、max overlap a42 29・a49 30。Anchored residual completionをCaDiCaL195 exact UNSAT: all350 R42+all50 R49→如何なる2cover（known/unknown）も固定S0のこれらR-sideを含まない。Anchored completion/single-exchange switch via them不存在。No new2cover、DRATなし・fixedS0 scope（round33 K3554: full PSpが1176 spreads single orbit→anchored UNSATを全spread basesの全exchange sidesへpullback、任意2coverが含まないことを全域化）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no 2cover contains fixed S0 a42 or a49 exchange R sides
- known orbit49069 no exchange containment hits
- anchored residual UNSAT all350 R42 all50 R49
relations:
- type: depends_on
  target: K3553
  note: "Exact spread-exchange classification supplies all fixedS0 trades:875 a42 instances collapse350 distinct R42,300 a49 collapse50 distinct R49. All passed common.verify in exchange worker"
- type: related
  target: K3550
  note: "Broad known orbit includes non-B-fixed explicit transports. Exchange scan over literal10080+orbit39000 union49069 found no contained a42/a49 side; K3550 third completions是 allowed because cores are arbitrary intersections not exchange R side"
- type: related
  target: K3536
  note: "Spread-decomposable2cover不存在とは別の一般2cover anchored incomplete negative。FixedS0 R-sidesを一つも含む2coverなし"
- type: related
  target: K3554
  note: "Round33 PSp transitivity maps every ordered exchange side to fixedS0 anchored R; K3551 UNSAT therefore globalizes to no2cover contains either side of any exchange trade"
artifacts:
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/README.md
  role: source
  note: "Final worker summary:exchange theorem reproduced all875/all300; known containment0 both orientations over49069; anchored residual all350 a42/all50 a49 UNSAT; cross-engine samples and limits"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/REPORT.md
  role: source
  note: "Full detailed report theorem/counts/known orbit sources/containment hist/residual CNF results/bounded scope"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/summary.json
  role: certificate
  note: "Consolidated results and output SHA256"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/exchange_results.json
  role: certificate
  note: "Global counts and fixedS0 all875/300 verified common ok; analytic matches; a49 example"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/partner_witness_lists.json
  role: data
  note: "All875 a42 records(T,R,A,D) and300 a49 records verified"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/known_containment_scan.json
  role: certificate
  note: "Both orientation scan over literal10080 and orbit39000 sources,union49069;hits0; overlap hists/max literal R23/A29 a42,R23/A30 a49;orbit max29/30"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/residual_a42_sat_all350.jsonl
  role: certificate
  note: "All350 distinct R42 anchored residual 100-line2cover CNF CaDiCaL195 UNSAT; walls2.22..8.34s mean3.89s,clauses11488,15proc total103.3s"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/results/residual_a49_sat.json
  role: certificate
  note: "All50 distinct R49 plus lead R=U0\\0 sat statuses UNSAT50/50, walls.93..2.25 mean1.37,clauses9136; example U0,V25 UNSAT"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/residual.py
  role: solver
  note: "Direct residual CNF builder and lean CaDiCaL195 solver"
- path: research/experiments/w37-a42-spread-exchange-round32-20261227/scan_known_full.py
  role: verifier
  note: "Both orientation containment scans literal10080 and orbit39000 all loads verified"
scope: "Fixed tracked S0=index8のspread-exchange R-sides全350 distinct R42（875 partner instances）・全50 distinct R49（300 instances）に限定。Known-orbit scanはtracked49,069 masks（literal10080+round27 orbit39000範囲）のみ。Residual UNSATはdirect CNFへのCaDiCaL exact status、DRAT/LRAT未export。任意のunrelated 2cover・他spread basesの交換・new orbit/Y0 E0は否定せず、new2cover発見なし。"
evidence: |
  **(1) FixedS0 exchange instances全検証**
  K3553定理・root censusのworker独立再現。Tracked S0=spreads[8]。
  - a42：全875 intersection8 partners T（T\S0=A42）を収集・直接incidence、
    両側pairwise skew、tracked common.verify全件ok/partial spread/equal incidence/
    indecomposable。Distinct R42=S0\Dは**350**（D350対応）、distinct Aは875。
    Partner multiplicity perD `{2:175,3:175}`、spreads containingD inclS0
    `{3:175,4:175}`。
  - a49：全300 intersection1 partners、共通line D singleton。All300
    common.verify ok/partial spread/hist{0:8,1:392}/edges392/component[49,49]/
    indecomposable。Distinct shared lines50、distinct R49=S0\{line}50、
    distinct A300、partners per line `{6:50}`。
  - Analytic c0,2,5は875中のV13,V4,V2差、D0を含むtracked spreads[2,4,8,13]、
    root/worker/classify完全一致。
  
  **(2) Known-orbit containment scan both orientations・0 hits**
  Tracked known10080 masks literal B-fixedに加え、tracked round27
  `orbit_covers_main_validation.tsv`のknown Sp-orbit transports **39,000 rows**
  （distinct **38,996** masks、うち7はliteral10080と重複）を明示poolに。
  Union distinct covers **49,069**=10080+38996−7。全masks size100/loads
  `{2:400}`再確認失敗0。各exchange pair (R,A)について
  「CがR全包含かつAとline共通0」と逆orientation「CがA全包含かつRと共通0」を
  全Cについて走査。
  - a42全875 pairs：**literal/orbit両source・両orientationでhits0**。
    Max overlap literal `|C∩R|=23, |C∩A|=29`、orbit source max29。
  - a49全300 pairs＋lead pair(0,25)：**hits0**。Max overlap literal
    `R=23,A=30`、orbit max30。
  - よってこれらtracked49,069 known-orbit coversのsingle exchange switch
    `C−R+A`または`C−A+R`で新2coverになるものは0。Containment分布は全partner
    `{0}`。Pool外の全既知orbitや一般2coversはscan対象外。
  
  **(3) Anchored residual completion: exact UNSAT all固定的R-sides**
  FixedS0のdistinct R42 350（875 instancesをカバー、residualはRのみ依存）と
  distinct R49 50（300 instancesカバー、各S0 line除去）各々について、Rを全て
  含む100-line2coverの残余line選択CNFを直接構築（各点required load
  2−incR、他line binary、100−|R|本選択）。Lean PySAT CaDiCaL195で求解。
  - **a42 all350/350 UNSAT**：11,488 clauses。Wall2.22–8.34秒、mean3.89秒、
    15-process total wall103.3秒。
  - **a49 all50/50 UNSAT**＋lead pair R=U0\{0}もUNSAT：9,136 clauses。
    Wall0.93–2.25秒、mean1.37秒。
  - Cross-engine sample a42：CP-SAT `INFEASIBLE` on k=0,2,3,25（他11 samples
    20秒でUNKNOWN）、HiGHS `infeasible` on k=2（49.3秒）。Decided statusesは
    CaDiCaL UNSATと一致。SAT-UNSAT exact solver answersでtimeout0。
  - **Consequence**：FixedS0 exchange R-sidesのいずれをも含む100-line2coverは
    **known/unknownを問わず存在しない**。Anchored residual completionからも
    single-exchange switchからもこれらR-sides経由で新2coverは得られない。
    R-sideを持たないunrelated 2coversや他spread basesの交換は本項で否定せず、
    new2cover orbit/asymmetric discoveryは依然0。
  
  **(4) 限界・trust base**
  Residual UNSATは直接指定CNFに対するCaDiCaLのexact answerで、DRAT/LRAT
  proof-logged certificateはexportしていない。CP-SAT/HiGHSはsample cross-check。
  Containment scanはliteral10080＋orbit39000の追跡pool49069 masksに限定、
  full known Sp orbit（桁数百万以上）全体ではない。Known-orbit non-B-fixed
  explicit covers/K3550やY0 E0とは別。Tracked
  `w37-a42-spread-exchange-round32-20261227`1.69MB README/REPORT/results/
  partner lists/scripts/logs。
---

## 要約

K3553のspread-exchange tradesについて、fixed S0=index8の全instancesを検証し、
2coverへの応用がすべてnegativeであることを示しました。All875 a42 partners
（distinct R42 **350**）・all300 a49 partners（distinct R49 **50**）が
common.verify合格。Known-orbit coversはliteral B-fixed10080に加えround27の
explicit known-Sp-orbit transports38,996 distinctを合わせた**49,069 covers**を
使い、両orientationのexchange包含を全走査して**hit0**（max overlap a42 29、
a49 30）。更に固定S0の全distinct R42 350本・R49 50本をanchorとする残余2cover
CNFが**CaDiCaL195 exact UNSAT（350/350, 50/50）**。よってこれらR-sidesは
known/unknown如何なる2coverにも含まれず、anchored completionやsingle-exchange
switchで新2coverは得られません。FixedS0 scope、DRAT未export、new orbit/
asymmetric cover発見は依然0です。
