---
id: K3585
title: "Anchored-C4 residual exact-coverの**matching-pair分解**：demand1 24点へ候補372はneutral216（D1 hit0）・singleton144（各D1点6本）・pair-line12（各2点で24点上perfect matching）。Pair-linesは互いに点集合disjointな12-line partial spread（各2 D1+6 D2）、A/B2blocks・X/Y色・O6/M/E pair分類。Residual選択はmatched pairごとpair-line採用か両端6×6 singleton選択、k採用でD1被覆lines=24−k・neutral=72+k。Known37,296 censusはk∈{0..4}のみ、Hの12-pair action G order144に対し4096 subsetは112 orbits、**knownは僅か8 orbits**。Known全37296は(A/B,X/Y,O6,M,E)構造から全4096 subsets向けper-subset counts予測（k0 15552,k1全12×1344,k2 cross-block36×80/O6 6×132/M12×72/E∖O6 12×0,k3 M+single72×14,k4 O6×O6 9×8,k≥5 0）と**zero mismatch**。ただし任意cover非存在は未証明：LPは112中2のみinfeasible、CP-SATはk5/k12除外例infeasibleも大半UNKNOWN、naive SAT bounded timeout"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- matching pair decomposition anchored C4 demand1 24 twelve pair lines partial spread
- pair-line subset H orbits112 known8 completion counts15552 16128 etc
- residual exact cover neutral216 singleton144 pair12
relations:
- type: extends
  target: K3582
  note: "Refines constructive complete known-six anchored census37296 by pair-line selection pattern. Known census occupies exactly8 H-orbits of pair subsets; each orbit's per-subset counts constant; counts sum37296. Other104 subset orbits unobserved, arbitrary infeasibility open"
- type: depends_on
  target: K3576
  note: "Uses tracked H order144 on residual candidates372; H preserves12 pair-lines and induces permutation image G order144 on them. H subset-orbit decomposition112; known completion counts invariant under H"
- type: related
  target: K3578
  note: "Every2cover containsC4, residual anchored exact cover is sole completeness problem. Pair decomposition gives smaller orbit-level search:104 excluded pair-subset orbit reps + exact counts on8 known orbits instead of arbitrary covers"
- type: related
  target: K3584
  note: "Complementary symmetry/structure attack: K3584 lex-leader on full candidates and all286-block SAT bounded UNKNOWN;本項 structural invariants for known completions and proposed orbit-by-orbit feasibility/count proof not yet completed"
- type: related
  target: K3589
  note: "Round43 final:67/104 excluded pair orbits externally DRAT-certified(all k>=6;weight2510/3948), long CP-SAT raises solver-reported excluded closure to99/104 weight3768/3948=95.441%; remaining5 [3 k2,5/14/15 k3,32 k4] weight180. Known8 counts still not independently re-enumerated, T unknown"
- type: related
  target: K3591
  note: "Round44 final progress: external DRAT77/104 weight2870/3948, CP-SAT-reported102/104 weight3864/3948=97.872%, remaining only idx3(k2) and idx15(k3) weight84. Known8 counts: only known singleton-block internal counts DRAT-exact idx57/16/18; no-new-block open"
artifacts:
- path: research/experiments/w37-pair-decomposition-round42-20261227/structure.json
  role: data
  note: "Full structural analysis:pair_lines endpoints/D2 points,blocksA/B,colorsX/Y,pair typesO6/M/E,neutral meet sets,singleton targets,known-pattern prediction matches all4096 exactly,LP only idx56/105 infeasible,CP-SAT probes k5/k12 infeasible known k4 feasible othersUNKNOWN"
- path: research/experiments/w37-known-anchor-census-round41-20261227/pairline_orbit_census_round42.tsv
  role: data
  note: "112 H-orbits of pair subsets:orbit_idx,k,rep_mask12,rep_pairs,orbit_size,known,known_per_subset_count. Known8 rows weighted sum37296"
- path: research/experiments/w37-pair-decomposition-round42-20261227/G144_on_pairs.json
  role: certificate
  note: "Explicit G=H image on12 pair-lines order144 permutations; subset orbit structure"
- path: research/experiments/w37-pair-decomposition-round42-20261227/lp_check_results.json
  role: log
  note: "Per112 pair-subset orbit representative LP relaxation feasibility:all112 feasible(status0) in~.06–.08s each; simple LP cannot exclude104 orbits"
- path: research/experiments/w37-pair-decomposition-round42-20261227/lp_check.py
  role: solver
  note: "LP feasibility per pair-subset rep using scipy"
- path: research/experiments/w37-pair-decomposition-round42-20261227/lib_residual.py
  role: verifier
  note: "Loads tracked residual CNF/geometry,classifies D1=24,D2=372 and pair/singleton/neutral variables; validates known masks"
- path: research/experiments/w37-pair-decomposition-round42-20261227/analyze_models.py
  role: verifier
  note: "Known37296 multiplicity analysis by pair subset and singleton-choice set"
- path: research/experiments/w37-pair-decomposition-round42-20261227/analyze_incidence.py
  role: verifier
  note: "Pair-lines pairwise disjoint,D2 candidate degree distribution and group counts"
- path: research/experiments/w37-pair-decomposition-round42-20261227/analyze_ha.py
  role: verifier
  note: "H action on pair-line set, G order144, subset orbits"
- path: research/experiments/w37-pair-decomposition-round42-20261227/cpsat_probe.py
  role: solver
  note: "CP-SAT per-subset feasibility probe prototype; bounded no decisive excluded-orbit proof at curation time"
scope: "Exact structural facts computed from tracked residual exact-cover instance (cnf_meta cand372/dem/lines) and tracked explicit known census37296/H tables. Known-census occupancy of8 pair-subset H-orbits and weighted counts are exact; zero-mismatch A/B/X/Y/O6/M/E count formula is exact on known37296 and predicts all4096 subsets but is not proved for arbitrary covers. For arbitrary completions only LP, bounded CP-SAT/SAT probes: LP rules out2 orbit reps; CP-SAT k5/k12 probes INFEASIBLE; no exhaustive excluded104/orbit counts proof and no outside witness yet. Not a completeness theorem."
evidence: |
  **(1) D1 demand pattern（root independent解析）**
  Residual anchored-C4 CNF cnf_meta.json：372 candidate lines、point demands
  D0=4点(0,2,104,360),D1=24点
  [1,3,4,5,6,7,46,99,100,101,102,103,105,135,173,204,291,329,352,368,
  376,384,392,393],D2=372点。各line8点。
  CandidateがD1へ当たる本数分布：**0本:216 lines、1本:144 lines、2本:12 lines**。
  - 216 neutral：D1へhitせずD2のみをcover。
  - 144 singleton：各D1点にちょうど6本、その点だけをD1でhit。
  - 12 pair-line：各1本がちょうど2 D1点をhitし、24 D1点上で**perfect matching**。
    Variable index(0-based)とD1 index pair：
    `3=(0,6),7=(1,15),19=(2,14),22=(3,17),34=(4,16),40=(5,13),
    48=(7,23),110=(8,22),171=(9,21),233=(10,20),247=(11,19),364=(12,18)`。
  各D1点のresidual candidateは7本＝singleton6＋pair-line1。Demand1より選ぶのは
  ちょうど1本。
  
  **(2) Matching分解とpartial spread**
  12 pair-linesはline point-setとして互いに**disjoint**。各pair-lineは2 D1＋6 D2を
  coverするので、12本はD1全24点＋D2中72点を覆う**12-line partial spread**。
  Matched pairごとに選択は独立に：
  - pair-lineを選ぶ⇒両端D1点covered、両端のsingleton12本は禁止。
  - pair-lineを選ばない⇒両端で各6 singletonのうち1本ずつ、36通り。
  k＝選択pair-line数とすると、D1被覆に使うselected lines= k＋(24−2k)=**24−k**、
  neutral selected lines=96−(24−k)=**72+k**。k=0..12が形式的に可能。
  
  **(3) D2候補incidence分布・A/B blocks・色・pair types（worker検証）**
  D2 372点への候補line incidence degree：
  - degree6：12点、全てneutral-only（6 neutral）。
  - degree7：144点、各5 neutral＋2 singleton。
  - degree8：216点、内訳144点=4 neutral＋4 singleton、72点=5 neutral＋2 singleton＋
    1 pair-line。
  合計neutral incidence1728・singleton1008・pair-line72=2808=372×平均7.548。
  Pair-linesがD2へ寄与する72点はdegree8の内72点（各pair-line6点）。
  Pair-linesは2 blocks：A={pair0..5}はanchor lines0と329上のD1点を結び、
  B={pair6..11}はanchor lines7と16を結ぶ。各block6 pairsに色分け
  `X_A={0,3,5},Y_A={1,2,4},X_B={6,8,11},Y_B={7,9,10}`。
  - **M**：within-block same-color pairs12本（A6,B6）。
  - **E**：within-block cross-color pairs18本。内**O6**が6本
    `{(0,1),(2,5),(3,4),(6,9),(7,8),(10,11)}`、E\O6残余12本。
  - Cross-block pairs36本（A1本×B1本）。
  Neutral linesのpair-line meet sets：72本meet none、108本meet exactly2で
  その2 pairはE cross-color pair（各pair6本）、36本meet exactly4で
  AのM-pair1本×BのM-pair1本（各組1本）。
  Singleton linesは各own pairとD1で交わり、反対blockのpair1本とD2で交わる。
  全ordered cross pairで2本ずつ（worker検証）。これらが下記zero-mismatch count
  patternを生む。
  
  **(4) Known explicit census37296のpair-subset構造（exact）**
  Hcand tracked H order144は12 pair-line variable setを保存し、その像Gはorder**144**の
  12点置換群。Gによる全4096 pair-subsetsのorbit数はk=0..12で
  `[1,1,4,7,15,17,22,17,15,7,4,1,1]`、合計**112 H-orbits**
  （orbit size hist36:41,12:26,72:23,24:6,6:4,4:3,144:3,1:2,9:2,2:1,18:1）。
  Known37,296 censusのpair-line選択：
  ```
    k    known raw count
    0        15,552
    1        16,128
    2         4,536
    3         1,008
    4            72
    5..12         0
  ```
  Knownが占めるpair-subset H-orbitは**8個のみ**（残り104 orbitsはknownに不在）：
  ```
    orbit_idx k rep_mask12 rep_pair_indices   orbit_size per-subset known count contribution=size*count
    0         0         0   {}                       1          15,552             15,552
    1         1         1   {0}                     12           1,344             16,128
    2         2         3   {0,1}                    6             132                792
    4         2         6   {1,2}                   12              72                864
    13        2        65   {0,6}                   36              80              2,880
    16        3        70   {1,2,6}                 36              14                504
    18        3        73   {0,3,6}                 36              14                504
    57        4       387   {0,1,7,8}                9               8                 72
    合計                                          148                         37,296
  ```
  Per-subset completion countは各H-orbit内で一定（H対称性と一致、全orbit memberで
  worker確認）。k2の4 orbits中3のみ、k3の7中2、k4の15中1、k5以上は0がknownに
  実現。Weighted総和は37296でK3582と一致。
  
  **(5) Known modelsのsingleton-choice multiplicity**
  Pair subset PとD1 singleton-choice setの組でknown modelsを分類すると重複度
  hist **{1:36,504、2:360、4:18}**（sum36504+720+72=37296）。多くは
  (P,singleton set)でneutral completionが一意。詳細：k0全15552がsingleton set
  一意、k1全1344 distinct、k2 orbit132は132models/120 sets（mult1 108,mult2 12）、
  orbit72は72models/48 sets（mult1 24,mult2 24）、orbit80は80unique、k3各14
  unique、k4各8modelsが2 singleton sets×4 neutral completions。
  
  **(5b) 全4096 pair-subsets向けzero-mismatch構造予測（known限定で厳密）**
  A/B,X/Y,O6,M,E分類から、known37296全件のper-P completion countが次で
  **全4096 subsetsでmismatch0**（worker analyze_models検証）：
  ```
    k   P分類                                    subsets数   per-subset count   小計
    0   empty                                    1           15,552          15,552
    1   any single pair                          12           1,344          16,128
    2   cross-block (A×B)                        36              80           2,880
        within-block O6 (3+3)                     6             132             792
        within-block M same-color (6+6)          12              72             864
        within-block E\O6 cross-color           12               0               0
    3   M pair in one block + single in other    72              14           1,008
    4   O6 pair in A and O6 pair in B (3×3)      9               8              72
    ≥5  any                                      —               0               0
    合計                                                      37,296
  ```
  Nonzero予測subsets数=1+12+36+6+12+72+9=**148**、exact known subset set。
  CP-SAT probe：excluded idx11(k5,mask31) **INFEASIBLE0.970秒**、
  excluded idx111(k12,mask4095) **INFEASIBLE0.685秒**、known idx57(k4,mask387)
  OPTIMAL/FEASIBLE0.331秒；idx0,1,2,3,5,6,13,16,18は10秒でUNKNOWN。
  **CP-SAT three-pass（excluded104 orbit reps、exact equality model,pair vars fixed）**：
  pass1 t4秒→INFEASIBLE55/UNKNOWN49、pass2 t15秒→追加21で**INFEASIBLE76/
  UNKNOWN28**、pass3 t30秒→追加9で **FINAL INFEASIBLE85／UNKNOWN19／
  SAT0**。INFEASIBLE k分布 `{k4:2,k5:15,k6:22,k7:17,k8:15,k9:7,k10:4,k11:1,k12:1}`、
  重み付き除外subset **3176/3948**。全excluded k≥6 orbitsをclosed、k5は1 orbit
  idx34(size144)のみUNKNOWN。残り19 UNKNOWN（772 subsets）：
  idx `[3,5,6,8,9,14,15,17,19,20,21,23,27,31,32,33,34,42,43]`＝
  k2 excluded1 orbit(size12)、k3 excluded5 orbits(148 subsets)、k4 excluded12
  orbits(468)、k5 idx34(size144)。Hard coreはk2除外・k3/k4除外・idx34。
  CP-SAT INFEASIBLEはsolver-reported整数statusで独立DRAT proof-log監査未実施。
  UNKNOWNはbounded negativeのみ。予測式はknown censusでexactだが任意coverへ
  同じzero patternを課す証明はまだない。
  
  **(6) 未解決部分・bounded probes**
  - LP relaxation：**112 orbit reps中2のみinfeasible**（idx56 k8 mask383、
    idx105 k8 mask1751）。他110（excluded102含む）はLP feasible（status0）。
    単純LPは大部分を排除できない。
  - Naive CaDiCaL195 per-subset units：known idx0はknown mask phasesで0conflict、
    phasesなしidx0・excluded idx3(pairs0,2)・excluded idx5(k5)は20k conflicts
    (~1.2–1.8秒)でtimeout、UNSAT未取得。CP-SAT three-pass finalはexcluded104中
    **85 INFEASIBLE・19 UNKNOWN**（SAT0、k≥6全closed）。ただしsolver-reported
    statusでDRAT proof-logなし。Curation時点で残り19 excluded orbits未決定・
    8 known orbitsのexact countsの独立照合・outside witnessいずれも未確定。
    Modular checks mod2/3/5/7は最初の26 excluded repsまでconsistent（障害なし）、
    残りはkillで未実行（bounded heuristic、proofでない）。
  - したがって本項は**既知解の厳密な構造記述**であり、任意2coverが同じ8 orbitsに
    限られる証明ではない。Completenessへの道：112 orbit代表のうち104のinfeasible
    証明と8 feasible orbitsのexact completion counts（上表）を独立に確定できれば、
    H対称性より全37296 knownでexhaustive。Matching分解は全4096 subsetではなく
    **112 orbit representatives**へ決定問題を縮小する。
  Tracked pairline table in w37-known-anchor-census-round41、analysis scripts/
  structure.json/G144/lp results in `w37-pair-decomposition-round42-20261227`。
  
  **(7) Round43 follow-up（K3589）**
  - PySAT CaDiCaL195 full raw DRAT＋tracked-source drat-trimでexcluded **67/104
    H-orbits（weight2510/3948）**を外部machine-checked UNSAT証明。All k≥6:
    k6 22/22,k7 17/17,k8 15/15,k9 7/7,k10 4/4,k11 1/1,k12 1/1。
  - CP-SAT lin1長runでRound42 hard19から追加14 orbits INFEASIBLE
    （idx6,8,9,17,19,20,21,23,27,31,33,34,42,43）→combined **99/104、
    weight3768/3948=95.441%**。残り5 idx[3(k2),5(k3),14(k3),15(k3),32(k4)]、
    weight180。CP-SAT-only32件は未DRAT監査、残り5は未証明。
  - Invalid reversed AddBoolXOr polarityによるidx3即INFEASIBLEは無効除外。
    K3589参照。
---

## 要約

Fixed C4 anchor residual exact coverのdemand1 24点を調べると、372候補は
**neutral216・singleton144（各D1点6本）・pair-line12（各2 D1点）**に分かれ、
12 pair-linesは24 D1点上のperfect matchingを作り、しかもline point-setとして
互いにdisjointな**12-line partial spread**（各2 D1＋6 D2）でした。Matched pair
ごとにpair-line採用か両端6×6 singleton選択。k本採用時はD1被覆24−k本＋neutral
72+k本。Known explicit census37296はk=0,1,2,3,4のみ
`15552,16128,4536,1008,72`。Hは12 pair-linesにorder144の置換群Gとして作用し、
4096 subsetsは**112 H-orbits**に縮小。Knownはそのうち**8 orbits（148 subsets）**
だけを占め、per-subset completion countsはorbit内一定、重み付き総和は37296。
さらにA/B blocks・X/Y色・O6/M/E pair分類から、全4096 subsetsのknown completion
countをzero mismatchで説明する組合せ予測式（k0 15552,k1全12×1344,
k2 cross-block36×80/O6 6×132/M12×72/E\O6 12×0,k3 72×14,k4 9×8,k≥5 0）を
得ました。ただしこれはknown censusの厳密記述で任意coverへの適用は未証明。
LPは112中2のみinfeasible、CP-SAT three-pass finalはexcluded104中
**85 INFEASIBLE・19 UNKNOWN**（SAT0、重み3176/3948除外subsets）。K3585は既知解の
zero-mismatch構造予測と大規模な除外進捗を与えるが、完全性証明は未達。
Matching分解は決定問題を112 orbit repsのfeasibility/countへ縮小する新構造です。
