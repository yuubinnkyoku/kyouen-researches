---
id: K3582
title: "**Known-six anchored-C4 completionsの完全constructive census**：六PSp軌道代表seed各1個からanchor C4 orbit960,400 statesのword w_Tを再構成し、seed内C4 hit計2,092を逆輸送。Explicit **286 distinct H-orbits・weights総和37,296・raw distinct masks37,296**（144×238,72×36,36×12；O1=29/3708,O2=29/3708,O3=23/2628,O4=91/12312,O5=23/2628,O6=91/12312）を得る。全37,296 masks独立geometry valid・H-orbit partition exact、全286 canonical reps tracked spwalk陽性既知label hits steps36–88,998・label mismatch0。Conditional known target37,296が初めてexplicit raw witness listとして構成され、既存baseline118/91 H-orbitsは完全subset。Outside-known不存在は未証明だが、全286既知orbitをSAT preblockすれば残るmodelは直ちに第七orbit候補"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- constructive complete known six anchored C4 census286 H-orbits37296 masks
- explicit all known anchored completions PSp C4 transport
- known six anchored target37296 certified raw list
relations:
- type: extends
  target: K3581
  note: "Round40 partial91 H-orbits raw12708 known were bounded enumeration.本項はsix seed PSp transportでknown-six anchored completions全286 H-orbits raw37296をconstructiveに明示;既存91は完全subset。Outside-knownは未証明のまま、SAT full blockの標的を全37296に拡張"
- type: depends_on
  target: K3576
  note: "Uses explicit H order144 on400 lines to quotient anchored completions into H-orbits; weights/stabs144×238,72×36,36×12. H derivable five generators; same anchor [0,7,329,16]"
- type: depends_on
  target: K3566
  note: "Known six pairwise-disjoint complete PSp orbits sizes8643600 forO1/O2/O3/O5,34574400 forO4/O6; one tracked labeled literal representative seed each. Per-label anchored weights 3708,3708,2628,12312,2628,12312 match C4-count double count c(C)*|orbit|/960400 exactly"
- type: related
  target: K3578
  note: "Every2cover contains C4, so fixed anchor enumeration is sole completeness route.本項 gives exact explicit known part37296; classification complete iff SAT with these37296 blocked is UNSAT (or no outside model). Not yet decided"
- type: related
  target: K3584
  note: "Round41 full-H lex-leader CNF validation over this entire census:286 canonical reps pass all143 constraints,37010 noncanonical all violate. All286 orbits preblocked outside-known SAT portfolio/lex runs bounded no model/no UNSAT; completeness open"
- type: related
  target: K3585
  note: "Round42 matching-pair decomposition of this census:12 pair-lines partial spread24 demand1 points, known completions occupy exactly8 H-orbits of112 pair-subset orbits with zero-mismatch structural count formula; excludes55 other orbit reps by CP-SAT INFEASIBLE,49UNKNOWN, completeness open"
artifacts:
- path: research/experiments/w37-known-anchor-census-round41-20261227/REPORT.md
  role: source
  note: "Final worker report: deterministic PSp C4 transport algorithm, per-label H-orbits/weights/raw, audits, CP-SAT prior104 correction, limits"
- path: research/experiments/w37-known-anchor-census-round41-20261227/census.cpp
  role: solver
  note: "BFS960400 anchor tuples under tracked5 generators,parent words w_T, test each seed100-line cover4-subset T in anchor orbit, D=w_T^{-1}(C), canonical H-orbit min; validates popcounts/anchor/seed loads/label consistency"
- path: research/experiments/w37-known-anchor-census-round41-20261227/prep_inputs.py
  role: verifier
  note: "Prepares six labeled tracked literal seeds O1 row0,O2 row1,O3 row7,O4 row9,O5 row34,O6 row12 and line/H/generator inputs with hashes"
- path: research/experiments/w37-known-anchor-census-round41-20261227/seeds.tsv
  role: data
  note: "Six labeled seed covers hex100 lines from tracked targets10080_labeled rows0,1,7,9,34,12; labelsO1..O6"
- path: research/experiments/w37-known-anchor-census-round41-20261227/generated_summary.txt
  role: certificate
  note: "anchor orbit960400,seeds6,H-orbits286,sumWeights37296,rawDistinct37296,T hitsO1 412,O2 412,O3 292,O4 342,O5 292,O6 342; orbit weight hist36:12,72:36,144:238; stab hist4:12,2:36,1:238; label orbit/raw weights O1 29/3708,O2 29/3708,O3 23/2628,O4 91/12312,O5 23/2628,O6 91/12312"
- path: research/experiments/w37-known-anchor-census-round41-20261227/generated_orbits.tsv
  role: certificate
  note: "286 rows idx,label,weight,stab,T_hits,canonical_rep_hex SHA2565976a03a…; canonical H-orbit representatives of complete known anchored completions"
- path: research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv
  role: certificate
  note: "Explicit 37,296 distinct raw anchored completion masks labeledO1..O6, SHA256a684d41d…; independent root geometry loads2/popcount100 checked all37296bad0 and reconstructed H union equals file exactly"
- path: research/experiments/w37-known-anchor-census-round41-20261227/audit.json
  role: certificate
  note: "Independent worker audit: raw37296 all valid2covers containinganchor,H partitionexact,multifree3024,weights/labels match expectation delta0,baseline118 labels match round38 counts,existing91 subset; input/generated SHA hashes"
- path: research/experiments/w37-known-anchor-census-round41-20261227/classify_generated_reps.tsv
  role: certificate
  note: "Tracked spwalk positive classification all286 canonical reps against literal known10080 labeled targets: all hits,steps36..88998,maxsteps3000000; label counts identical generated labels,mismatch0,miss/outside0"
- path: research/experiments/w37-known-anchor-census-round41-20261227/audit.py
  role: verifier
  note: "Independent geometry,H-orbit partition,label/baseline/existing91 checks"
- path: research/experiments/w37-known-anchor-census-round41-20261227/audit.log
  role: log
  note: "Final audit log:37296 raw valid,H partition,286 spwalk positive hits steps36..88998 mismatch0,baseline labels exact,CP-SAT prior104 accounting"
- path: research/experiments/w37-known-anchor-census-round41-20261227/prior104_vs_remaining182.tsv
  role: data
  note: "Classifies all286 census orbits:104 prior-known H-orbits(raw14580 incl CP-SAT13 extra) and182 newly constructive(raw22716); all prior-known subset census"
- path: research/experiments/w37-known-anchor-census-round41-20261227/all286_orbit_reps.tsv
  role: data
  note: "All286 orbit reps with label/weight/stabilizer/status prior-known vs newly constructive"
scope: "Exact constructive finite computation from tracked W(3,7) geometry, five PSp generators, explicit H order144, six tracked labeled PSp-orbit seed representatives. All37,296 generated raw masks are verified valid anchored2covers and exactly partition into286 H-orbits; all286 reps positively spwalk-classified known six. Thus known-six anchored completions are explicitly certified to be at least all37,296 target and their exact census is37296 known masks. Does NOT by itself prove there is no outside-six anchored completion; completeness requires additional SAT/UNSAT outside-known check still open. Seeds labels rely tracked K3566 orbit membership/targets10080 labeled; independent spwalk labels match."
evidence: |
  **(1) Constructive method（PSp C4 transport quotient H）**
  Known six PSp orbits K3566から代表seed cover Cを1個ずつ、tracked
  targets10080_labeled.txtのlabels対応row0(O1),row1(O2),row7(O3),row9(O4),
  row34(O5),row12(O6)から取得。Each seed100 distinct lines,全400点load2を
  census code検証。
  Tracked five PSp generatorsでanchor sorted tuple A=[0,7,329,16]のorbitをBFS。
  Exactly **960,400 states**、K3576/K3571 anchor orbit size一致。Parent pointersから
  各TへA→Tのword w_T（400-line permutation）を再構成しw_T(A)=Tを確認。
  For each seed C and each C4 tuple T∈anchor orbit with all4 lines inC：
  - w_T(A)=T、invw=w_T^{-1}: T→A。
  - D:=w_T^{-1}(C)はPSp image of C、A⊂D、100 lines、valid2cover。
  - Any PSp image gC containingA：T:=g^{-1}(A)⊂C is anchor-orbit tuple。
    Then `(g w_T)(A)=g(T)=A` so h:=g w_T∈H=Stab(A)、g=h w_T^{-1}、
    g(C)=h(w_T^{-1}(C))=hD。故Dのfull H-orbitがgCを尽くす。
  Code outputs all H-orbit members via tracked HL action, canonical numeric min,
  dedupes orbit reps and raw masks;同一H-orbitが異なるPSp labelから出たらerror。
  
  **(2) Exact enumeration result**
  T hits per seed：O1=412、O2=412、O3=292、O4=342、O5=292、O6=342、
  合計2,092 transport hits。TheseもK3571 per-cover C4 counts O1/O2 412、
  O3/O5 292、O4/O6 342と一致。
  ```
    label  anchored PSp orbit size  C4 count  expected anchored =size*c/960400  generated raw weight  H-orbit count
    O1        8,643,600             412       3708                         3708                   29
    O2        8,643,600             412       3708                         3708                   29
    O3        8,643,600             292       2628                         2628                   23
    O4       34,574,400             342      12312                        12312                   91
    O5        8,643,600             292       2628                         2628                   23
    O6       34,574,400             342      12312                        12312                   91
    合計                                                                   37296                  286
  ```
  H-orbit weights：**144×238、72×36、36×12**。Stabilizers：
  **1×238、2×36、4×12**。Weight×stab=144全件、144%weight=0。
  Σweights=238·144＋36·72＋12·36=34,272＋2,592＋432=**37,296**。
  Raw distinct masks=**37,296**、each label raw count equals above weights、
  orbit partition exact、no overlap between labels/orbits。
  
  **(3) Independent audits（worker audit.py＋root）**
  - Worker audit.json：all37,296 raw valid anchored2covers、H partition exact、
    raw matches generated file、delta expectation37296=0、multifree raw3024。
    Existing baseline118→87 H-orbits raw12132 labelsO1 15,O2 13,O3 10,O4 41,
    O5 5,O6 34 matches round38 classification exactly。
    Round40 c4sat3 newO6・c4canon newO1もincluded、existing91 H-orbits raw12708
    91/91 subset。
  - Root independent check：parsed generated_raw_masks.tsv→37296 distinct ints,
    label counts exact、tracked cleanroom geometryで全37,296 masks popcount100・
    all400 point loads exactly2、bad0（21.71秒）。Reconstructed all286 H-orbits
    from canonical reps with tracked H_144x400→each weight exact・badweights0・
    union size37296・union exactly equals raw file set。
  - Tracked spwalk positive classification all286 reps（targets literal known10080
    labeled、maxsteps3M）：**286/286 hits known**、steps36–88,998、0miss/outside。
    Label countsO4=91,O6=91,O1=29,O2=29,O3=23,O5=23、census label mismatch**0**。
  従ってこれら37296 masksが実在する既知六軌道anchored completions全体の
  explicit complete known-six censusであることは構成法と独立検査で確立。
  
  **(3b) Per-label orbit weights・CP-SAT prior104 correction**
  Worker final per-label H-orbit breakdown：
  ```
    label H-orbits  weight-144 / 72 / 36   raw anchored
    O1       29         23 / 5 / 1              3708
    O2       29         23 / 5 / 1              3708
    O3       23         14 / 8 / 1              2628
    O4       91         82 / 5 / 4             12312
    O5       23         14 / 8 / 1              2628
    O6       91         82 / 5 / 4             12312
    合計    286        238 /36 /12             37296
  ```
  Nonfree raw completions（weight<144）は3,024。`37296/144=259`でなくexact
  orbit数**286**。CP-SAT Round40 `union_models.tsv`の24 distinct valid modelsを
  K3582 auditでH-orbit分類すると**23 H-orbits**（全weight144）。8 orbitsは
  baseline87内、10はstated91内、残り**13 H-orbits（O4:3,O5:1,O6:9）はstated91外**
  の既知anchored modelsだった。したがってRound40時点のprior-known unionは
  `87 baseline + c4sat3 + c4canon1 + CP-SAT追加13 =104 H-orbits`、
  raw `12132+432+144+1872=14580`。All104は本286 censusに完全包含。Censusは
  prior104(raw14580)を包含し、さらに**182 H-orbits・raw22,716**を新たに
  constructive列挙。Round40 K3581の「91 orbits/12708」は当時のbounded
  enumeration accountingとして正しいが、CP-SAT追加13 orbitsを未分類だった
  ため、現在のprior-known unionは104/14580へ更新する。Label別prior raw counts
  O1 1512,O2 1512,O3 900,O4 4464,O5 432,O6 5760。
  
  **(4) 意義・限界・next**
  - Round40まで既知contributions37296はorbit-size/C4-countからのconditional
    expectationだった。本項は**全37,296件の具体的raw mask list・286 H-orbit reps・
    各label attribution・weights**をconstructiveに提示。Known six anchored partの
    exact count/censusは確定。Round40 prior-known actual witness union104 orbits/
    raw14580→本censusが182 orbits/raw22716を追加で明示し全286/37296を被覆。
  - Outside-six/asymmetric/E0非存在は依然未証明。Every2cover containsC4
    （K3578）なので、固定anchor residual CNFに全286 H-orbits（37,296 raw models）
    をpreblockしたSATを解けば、残るmodelは直ちにoutside-known第七orbit候補、
    UNSATなら分類complete。Round41 portfolio/symmetry-breaking/root checkがこの
    full-block decisive testを実行中（結果未確定、本Kはcensus自体のみ）。
  - Tracked `w37-known-anchor-census-round41-20261227`~4.2MB census.cpp/audit.py/
    prep_inputs.py/seeds.tsv/generated_summary/orbits/raw_masks/audit.json/
    classify_generated_reps.tsv/logs。Raw list3.9MB有用compact data。
---

## 要約

Known six PSp orbits各1個のtracked seed coverから、anchor C4 orbit960,400 statesの
輸送word w_Tを再構成し、seed内のanchor-orbit C4（合計2,092 hits）を逆輸送して
H-orbit全体を展開しました。結果は**286 distinct H-orbits、weights総和37,296、
raw distinct masks37,296**。Weightsは144×238・72×36・36×12、stabilizersは
1×238・2×36・4×12。Label別ではO1=29 orbits/3708 raw、O2=29/3708、
O3=23/2628、O4=91/12312、O5=23/2628、O6=91/12312で、PSp orbit size×C4数/960400
の期待値と完全一致。全37,296 masksを独立にgeometry検証（popcount100・全400点load2・
H-orbit partition exact）、全286 repsをtracked spwalkで陽性既知分類（steps36–88,998、
label mismatch0）。既存baseline118（87 H-orbits/12,132 raw）とRound40の91 H-orbits
は完全subsetです。**Conditional known target37,296が初めて具体的な全raw witness
listとして構成されました。** Outside-six非存在は未証明で、全286 known orbitsを
preblockしたSATのUNSAT/model判定が残る最終課題です。
