---
id: K3584
title: "Full-H lex-leader symmetry-breaking CNF for anchored-C4 completions：52,789vars（aux52,417）・230,380clauses。Known census37,296に対し**286 canonical reps全件が143 lex constraints全て充足、37,010 noncanonical全件が少なくとも1つ違反**（0すり抜け）、encoding truth tests5,620件0mismatch。All286 known H-orbits（37,296 raw）preblock後のoutside-known SATは14-worker多seed portfolioが~27.4分・18.5M reported conflictsで新model0・UNSAT0、lex-leader5 solversも各~1224秒0model0UNSAT、plain control281秒0。Bounded negative・outside非存在/completeness未証明。Round42 broader multi-family portfolio：13 families19workers（CaDiCaL/Glucose/Maple/MergeSat/Lingeling/Minisat/Kissat）08:01:35→08:26:29 1,493.951秒、52 UNKNOWN chunks・13.20M conflicts、Kissat404 access violation1crash、他は停止時UNKNOWN、SAToutside0/UNSAT0/proof0。Bounded negative継続"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- full H lex leader CNF anchored C4 286 canonical37010 rejected
- outside-known all286 preblock portfolio zero models no UNSAT
- symmetry breaking bounded negative completeness open
relations:
- type: depends_on
  target: K3582
  note: "Independent validation of census286 H-orbits/37296 raw; canonical reps used as preblock target. Lex validation uses all37296 known masks:286 pass all143 constraints,37010 violate≥1"
- type: extends
  target: K3581
  note: "Round40 partial orbit-blocking stalls after3 new O6. Round41 portfolio pivoted from91 to full286 explicit known orbits=37296 member blocks; 14 diverse CaDiCaL workers all no model/UNSAT; lex symmetry-breaking alternative also bounded UNKNOWN"
- type: related
  target: K3578
  note: "Every2cover containsC4=>anchored completion exhaustive census decides classification. Outside-known SAT with all known census blocked is decisive in principle, but neither SAT witness nor UNSAT proof obtained; no completeness claim"
artifacts:
- path: research/experiments/w37-orbit-symbreak-round41-20261227/REPORT.md
  role: source
  note: "Final bounded report: full-H lex-leader construction/proof/truth tests, direct validation286 canonical/37010 noncanonical, five lex solver configs no result, plain control no result, limits"
- path: research/experiments/w37-orbit-symbreak-round41-20261227/summary.json
  role: certificate
  note: "Machine summary:BOUNDED/UNKNOWN,no outside model,no UNSAT; lex CNF52789vars230380clauses209668lex SHA5705035582ee733c…; validation results; solver wall/CPU"
- path: research/experiments/w37-orbit-symbreak-round41-20261227/build_lex.log
  role: log
  note: "census loaded22.05s; lex clauses209668 aux52417 totalvars52789 totalclauses230380; canonical286 satisfy all143, noncanonical37010 violate≥1,pass0; built sha5705035582ee733c"
- path: research/experiments/w37-orbit-symbreak-round41-20261227/lex_meta.json
  role: data
  note: "Lex CNF metadata,SHA,row stats,encoding construction"
- path: research/experiments/w37-orbit-symbreak-round41-20261227/verify_encoding.log
  role: certificate
  note: "Encoding truth-table exhaustive m1..6 + random larger5620tests allOK,0 mismatches"
- path: research/experiments/w37-orbit-symbreak-round41-20261227/lexcnf.py
  role: solver
  note: "Per-row prefix-equality compressed lex-leader encoding x <=lex h·x for143 nonidentity H rows"
- path: research/experiments/w37-outside-portfolio-round42-20261227/REPORT.md
  role: source
  note: "Round42 broader multi-family outside-known portfolio:58,008-clause CNF audit/controls incl removed-Y0-block SAT,19 workers13 families,1,493.951s24.899min,52 UNKNOWN chunks13.2M conflicts,Kissat crash,0SAT/0UNSAT/0proof,honest stop"
- path: research/experiments/w37-outside-portfolio-round42-20261227/summary.json
  role: certificate
  note: "Formula SHA c612d95a…,controls pass,totals0sat0unsat0proof,18unknown incl crash1,reported conflicts13,200,043 decisions16,437,021,wall1493.951s"
- path: research/experiments/w37-orbit-portfolio-round41-20261227/REPORT.md
  role: source
  note: "14-worker seeded/phased incremental CaDiCaL195, each preloaded286 orbits37296 blocks;27.4min,167UNKNOWN chunks,0new models/UNSAT/alerts/anomalies; bounded negative"
- path: research/experiments/w37-orbit-portfolio-round41-20261227/summary.json
  role: certificate
  note: "BOUNDED_TIME_NO_NEW_ORBIT_NO_UNSAT;start07:06:53 stop07:34:20 wall1651.41s;14 launched/loaded,0SAT/0UNSATfull,167chunks unknown,reported conflicts18,530,124 decisions23,218,515,0 anomalies"
- path: research/experiments/w37-orbit-portfolio-round41-20261227/registry_final.tsv
  role: data
  note: "Registry remained286 known census rows;no new orbit appended. SHA06084a02… / final6921d27c…"
scope: "Exact CNF symmetry-breaking validation over all37,296 constructive known masks and bounded solver runs. Lex-leader soundness established for listed census; arbitrary outside completions also have unique canonical rep under group action (standard lex-min) but no outside tested. Portfolio/lex/plain solve returns none before deadline; absence of model is NOT proof of no outside orbit and no UNSAT proof was produced. Heavy shared CPU contention affects wall only. Not Lean-formalized."
evidence: |
  **(1) Full-H lex-leader CNF**
  Natural candidate order0..371 bits0<1. For all143 nonidentity h∈H impose
  `x <=lex h·x` via compressed prefix-equality auxiliary chains。Result：
  **52,789 variables（aux52,417）・230,380 clauses（lex209,668＋residual20,712）**、
  4,671,906 bytes SHA256
  `5705035582ee733c0442792bcee2ddd0500ea0a2e1529aa865a9b88410714ccb`、
  build+validation371.82秒。Per-row moved-bit stats min310,max372,mean367.55。
  Encoding truth tests exhaustive m1..6 plus random m20..372：**5,620 tests
  0 mismatches**。Independent H checks：144 rows permutations,closed under
  144×144 products/inverses,candidate orbit sizes[12,36,36,72,72,72,72]。
  
  **(2) Direct validation over all37,296 constructive known completions**
  Independent census load/validation：286 H-orbits raw37296,weights/stabs match,
  known91 subset。
  - **286/286 canonical reps satisfy all143 H-lex constraints**、canonical aux
    extensions exist。
  - **37,010/37,010 noncanonical members violate at least one constraint**、
    pass noncanonical0。
  - All37,296 satisfy residual CNF。
  Thus lex-breaking retains exactly one canonical rep per H-orbit on entire known
  census；no known solution erroneously removed and no noncanonical surfer。
  
  **(3) Outside-known SAT with all286 grown orbits preblocked**
  Decisive formula is tracked residual CNF372vars20,712clauses plus blocks for
  all37,296 known raw completions（286 orbits）。If any SAT model→outside-known
  seventh orbit candidate; if UNSAT→classification complete。
  - **Multi-seed portfolio**：14 independent incremental PySAT CaDiCaL195
    workers launched07:06:53, all loaded286 orbits/37,296 member clauses,
    stopped07:34:20; actual wall**1651.41秒（27.52分）**。
    6 unbounded workers first solve never returned before kill。8 chunked workers
    with per-chunk conflict budgets30k/100k/120k/150k/180k/200k/250k/300k
    completed **167 UNKNOWN chunks**。Sum per-worker reported cumulative maxima
    **18,530,124 conflicts・23,218,515 decisions**（conservative; excludes
    in-flight and6 unbounded actual CPU higher）。**SAT models0, valid new
    orbits0, UNSATfull0, anomalies0, duplicates0, alerts0**。Configs varied
    seeds0/3/7/11/23/101/17/29/43/59/71/89/131/173,polarity phases
    y0/random p.1-.35/inverse/random_sign/shuffle/forcephase/walk/rephase。
    Registry final remains286 known rows。
  - **Lex-leader solvers**：five configs CaDiCaL195 none/y0/canonical_known,
    CaDiCaL300 none,Glucose42 none on lex_natural.cnf with all286 canonical
    reps preblocked, started07:19:25–26 killed07:39:49; each~1223–1224秒wall、
    ~716–771秒CPU,first solve never returned。**0 models/0 UNSAT**。No conflict
    stats exposed by PySAT mid-call。Plain control CaDiCaL195 y0 residual.cnf
    all286 preblocked ran07:35:08→07:39:49,281秒wall/224秒CPU,**0 models/no UNSAT**。
  - Shared host oversubscribed（portfolio14＋lex5＋root1＋DRAT12等）affects wall
    only,not correctness。
  
  **(3b) Round42 broader multi-family portfolio — bounded negative**
  Full286-block58,008-clause formula SHA c612d95a…auditPASS、controls：fullから
  Y0 block1つだけ除去でSAT returning exactY0。Round42 19 workers（18main＋
  fallback w19）を起動、**13 families** CaDiCaL300/195/153/103,Glucose42/4,
  MapleChrono/CM/Maplesat,MergeSat3,Lingeling,Minisat22,Kissat404。
  08:01:35→08:26:29 actual wall**1,493.951秒（24.899分）**root urgent CPU stop。
  w18 Kissat404は~20.36秒で0xC0000005 access violation crash。他17 runningは
  停止時mid-solve/chunk unknown。10 chunked workers52 UNKNOWN chunks、reported
  cumulative conflicts**13,200,043**・decisions16,437,021・restarts392,962、
  completed-chunk wall12,552.039秒（in-flight/unbounded除外lower bound）。
  Proof tracing w01/w05/w08/w19有効なるもproof出力0。**SAToutside0・UNSAT0・
  DRAT proof0・alerts0・solutions0**。Bounded negativeでcompleteness未証明。

  **(4) Honest interpretation**
  全286 known completionsを明示blockしたにもかかわらず、いずれのSAT runも
  outside-known modelもUNSAT proofも返さず、期限kill/UNKNOWN。したがって
  - outside-six/anchor外の新orbit・asymmetric cover・E0非存在は**未証明**。
  - 結果はbounded negative evidence（0 witness across many seeds/budgets）で
    completeness claimでない。
  - ただし lex encodingは全known censusに対してexactに286 canonical repsを
    残し37010 noncanonicalを全排除。Canonical代表のみの列挙・all286 blocked
    UNSATは将来の決定版テストとして再利用可能。
  Tracked `w37-orbit-symbreak-round41-20261227`~90KB report/summary/meta/logs/
  scripts（large lex CNF4.67MB body scratch削除、SHA/meta tracked）、
  `w37-orbit-portfolio-round41-20261227`~242KB report/summary/registry/scripts。
---

## 要約

Full-H lex-leader対称性破壊CNF（52,789vars・230,380clauses）を構築し、
encoding truth tests5,620件0mismatch、既知census全37,296 masksに対し
**286 canonical reps全件が143 lex constraints全て充足、37,010 noncanonical全件が
少なくとも1つ違反**を直接確認しました。All286 known H-orbits（37,296 raw）を
preblockしたoutside-known SATは、14-worker多seed portfolioが27.5分・報告済み
18.53M conflictsで新model0・UNSAT0、lex-leader5 solversも各~1224秒0model0UNSAT、
plain control281秒0。Bounded negativeであり、outside-six非存在・completenessは
未証明です。Known census K3582とlex encodingの厳密検証がRound41の成果です。
