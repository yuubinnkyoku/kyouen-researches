---
id: K3437
title: "a=16 incidence tradeの完全消去（有限計算）: nonpartial n2=1..3の全15正規化ケースがcompact CP-SAT 15/15 INFEASIBLE（≤0.166s）・独立CaDiCaL153 UNSAT15/15（DRAT15本保存・未外部検証）・Glucose4 UNSAT15/15。round9 partial a16 UNSATと合わせa=16 trade不存在computational。round17 K3445 a17全25負、round18 K3457 a18 direct40/40＋compact75/75負→一般下界a≥19 computational（厳密下界a≥15不変）。開範囲一般a19..23・partial a20..23"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no incidence trade of volume16 in W(3,7)
- all a16 nonpartial n2=1..3 normalized cases UNSAT
- computational general lower bound a>=17
relations:
- type: depends_on
  target: K3390
  note: "K3390のk_p≤2,a16 matching構造,n2≤3上界,partial a16 UNSATを出発点にnonpartial残り全15正規化ケースを排除。一般a≥16computationalをa≥17へ更新。a≥15 rigorousは不変"
- type: related
  target: K3392
  note: "小さなtradeが新m4/2coverを生む可能性を探索してきたが、a16は完全消去。a17..23は未決で新2cover非存在の証明ではない"
- type: related
  target: K3435
  note: "a16trade消去は組合わせ/整数trade側、対称類排除は2cover stabilizer側の独立進展。どちらも新2cover非存在の大域証明ではない"
- type: related
  target: K3445
  note: "round17がa17 nonpartial n2=1..5 × R-pair5 reps=25正規化ケースを全400-line CP-SATでINFEASIBLE。a16不存在と合わせ一般下界a≥18 computationalへ更新、a18..23未決"
- type: related
  target: K3457
  note: "round18 a18 direct40/40＋compact75/75 INFEASIBLE、一般下界a≥19へ更新"
artifacts:
- path: research/experiments/w37-trade-small-round16-20261226/README.md
  role: source
  note: "round16 a16消去の完全要約: 15正規化ケース、symmetry orbit、98+98候補線、343点等式、matching cap、全solver結果、限界"
- path: research/experiments/w37-trade-small-round16-20261226/REPORT.md
  role: source
  note: "worker最終報告: CP-SAT/SAT statuses, reduction soundness, DRAT未外部検証注意"
- path: research/experiments/w37-trade-small-round16-20261226/output/results_summary.json
  role: certificate
  note: "all_cp_unsat true,all_sat_unsat true;15 CP-SAT INFEASIBLE0.063–0.166s;CaDiCaL153 UNSAT15 proofbytes/products;Glucose4 UNSAT15;guard selftest;symmetry counts"
- path: research/experiments/w37-trade-small-round16-20261226/output/symmetry_orbits.json
  role: certificate
  note: "8 transvection symplectic subgroupのorbit分解:points400,lines400,flags3200,ordered A-pairs22400,localconfigs336000→5 orbits×67200、R-pair reps5"
- path: research/experiments/w37-trade-small-round16-20261226/output/guard_selftest.json
  role: log
  note: "external timeout2秒で子プロセスkill、post-kill RSS0のself-test成功。round15のrunaway対策の検証"
- path: research/experiments/w37-trade-small-round16-20261226/output/suite_sat_cadical153.json
  role: certificate
  note: "CaDiCaL153 15 UNSAT詳細 CNF vars/clauses/wall/proof bytes/lines"
- path: research/experiments/w37-trade-small-round16-20261226/output/suite_sat_glucose4.json
  role: certificate
  note: "独立Glucose4 CNF encodings15/15 UNSAT詳細"
- path: research/experiments/w37-trade-small-round16-20261226/proofs/a16_n1_rep23_cadical153.drat
  role: log
  note: "15本のCaDiCaL DRAT proof logのうち代表1本（全15本合計337,207bytes）。drat-trim等による外部検証は未実施"
- path: research/experiments/w37-trade-small-round16-20261226/proofs/a16_n3_rep46_cadical153.drat
  role: log
  note: "最大proof55,566bytesの代表例。proof logsは保存のみで独立proof checker未実行"
- path: research/experiments/w37-trade-small-round16-20261226/compact_model.py
  role: solver
  note: "normalized compact CP-SAT builder:98+98候補線、343点 equality p1+p2=n1+n2、x_q二重点、matching caps、full geometry verifier"
- path: research/experiments/w37-trade-small-round16-20261226/sat_crosscheck.py
  role: verifier
  note: "独立PySAT CNF encoding builder、CaDiCaL153 proof logging、full-geometry model verifier"
- path: research/experiments/w37-trade-small-round16-20261226/symmetry_reps.py
  role: verifier
  note: "8 transvection symplectic H生成・orbit counting・5 R-pair representatives certify"
scope: "有限計算によるa=16 nonpartial trade不存在（n2=1..3全15正規化cases）。明示symplectic orbit帰着＋compact必要条件十分条件のsoundness＋solver exactnessに依存し、手証明ではない。DRAT logsは未外部検証。round17 K3445 a17全25負、round18 K3457 a18 direct40/40＋compact75/75負と合わせcomputational下界a≥19。a19..23は未探索、a<24新trade/新2cover非存在・固定Y0非存在は意味しない。厳密組合せ下界はa≥15のまま。"
evidence: |
  **(1) 背景とa=16の形**
  K3390/round9: a≤23ならk_p∈{0,1,2}。a=16ではGamma_A,Gamma_Rが
  matching（各selected lineはr_l∈{0,1}二重点を持つ）。partial-spread型k≤1
  （n2=0）のa16はround9がCP-SATでUNSAT。n2=#double points。round9 refined
  inequalityでa16は **n2≤3**、nonpartialならn2≥1。よって残るはn2=1,2,3。

  **(2) 明示symplectic対称性による全数帰着**
  8個のtransvectionからなる検証済symplectic subgroup Hを構成。
  Hのorbit: points400、lines400、flags3,200、ordered distinct pairs
  `(p;a1,a2)`22,400、そして全336,000 local configurations
  `(p,a1,a2,{r1,r2})` が **size67,200の5 orbits**に分割。
  よって任意tradeをHで移して p0=0, A-lines{line0,line1}, R-pairを
  **{2,3},{2,4},{2,6},{2,7},{4,6}** の5代表のいずれかへ正規化可能。
  n2=1..3 ×5 reps = **15 casesで全数**。

  **(3) compact necessary-and-sufficient model**
  正規化後:
  - 各a1,a2のp0以外7点はk=1で7個のR-neighbourを生じ、互いに素かつ
    R∖{r1,r2}14本を尽くす。dualに各R-lineはa1/a2の一方のみと交わる。
  - 他のA-lineはa1/a2と交われない（交わると同一直線上の第二doublepointで
    r=1に矛盾）。dualも同様。他のA-line候補はr1/r2とp0外で交わりline0,line1
    とskewな **98 Pc lines**、dualに98 Nc lines。
  - 14 r-pointsは各々7 Pc・0 Nc →各点でselected Pcちょうど1本。
    14 a-pointsはdualにselected Ncちょうど1本。
  - **343 nonfixed points**は各々2 Pc・2 Nc →候補bool p1,p2,n1,n2で
    `p1+p2=n1+n2∈{0,1,2}`。n2≥2では `x_q=p1*p2` がdoublepointでn1=n2=1。
    28 other nonfixed pointsはk=0。
  - matching条件: 各selected candidate lineはk2点を高々1個含む。x_q=1なら
    その点を通るPc2本・Nc2本はselectedなので、各98+98 lineで
    `Σ_{q∈l} x_q≤1`。`Σ_q x_q=n2−1`（p0が既に1個）。
    n2=1はp1+p2≤1,n1+n2≤1を明示。
  これらは各正規化caseで必要十分。二つの独立builderが候補incidence数を
  assertionで確認し、full geometry verifierで元lineへ戻した検証を用意。

  **(4) 3 solver系すべて15/15 negative**
  ```
    solver                 n2=1             n2=2             n2=3
    CP-SAT 9.15(4workers)  5/5 INFEASIBLE   5/5 INFEASIBLE   5/5 INFEASIBLE
    CaDiCaL153 CNF         5/5 UNSAT        5/5 UNSAT        5/5 UNSAT
    Glucose4 CNF           5/5 UNSAT        5/5 UNSAT        5/5 UNSAT
  ```
  CP-SAT wall0.063–0.166秒、conflicts0/branches0（presolve/probingで閉じた）、
  peakRSS85–88MB、timeout/killなし。CaDiCaL153 wall0.026–0.143秒、
  15 DRAT logs合計337,207bytes（3,443–55,566bytes）。Glucose4
  wall0.012–0.036秒。CNFはn2=1で539vars/4,732clauses、n2=2で881/10,217、
  n2=3で1,903/11,919。Kissat404はWindows例外でcrashし除外。
  DRAT logsは未drat-trim検証なので独立proof certificateとは呼ばないが、
  3 solver系（2独立CNF encoder/engine＋CP-SAT）が全15一致。

  **(5) 帰結・限界**
  round9のpartial-spread a16 UNSATと合わせ **a=16 tradeは存在しない**
  （computational、symmetry reduction/solver exactness条件付き）。
  一般下界は **a≥17（computational）**、厳密組合せ下界a≥15は不変。
  partial-spread型は既にa≥20 computational。未決は一般a17..23、
  partial a20..23。a17検索は未実行。a<24tradeが新2coverを生む可能性や
  固定Y0解不存在は本項から出ない。DRAT外部検証なし。
  **(round17追記)** K3445がa17 nonpartial n2=1..5×R-pair5代表=25正規化
  全400-line CP-SATケースを全数INFEASIBLE（短時間21件≤45s＋残4件80.31–
  210.81s、timeout0）。round9 partial a17 UNSATと合わせ **a17不存在
  computational→一般下界a≥18 computational**。厳密組合せ下界a≥15は不変、
  未決一般a18..23・partial a20..23。
---

## 要約

W(3,7)のa=16 incidence tradeは、明示symplectic H対称性で全数を15正規化ケース
（n2=1..3 × R-pair5代表）へ帰着し、compact必要十分モデルを **OR-Tools CP-SAT
15/15 INFEASIBLE（0.063–0.166秒）**、独立な **CaDiCaL153 15/15 UNSAT**、
**Glucose4 15/15 UNSAT** で消去しました。round9のpartial a16 UNSATと合わせ
**a=16 trade不存在（有限計算）**。round17のK3445がa17も全25正規化ケースで
INFEASIBLEとし、一般下界は**a≥18 computational**へ前進（厳密組合せ下界a≥15は
不変）。DRAT logs15本は保存したが未外部検証です。a18..23は未探索で、
新2cover・固定Y0の非存在は意味しません。
