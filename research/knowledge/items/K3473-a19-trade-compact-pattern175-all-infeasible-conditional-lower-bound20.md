---
id: K3473
title: "a=19 incidence trade: compact Gamma-degree/class-count pattern CP-SATが35 patterns×5 H8 reps=175/175 INFEASIBLE（≤12.381秒、監査合格）→a19不存在computational・一般下界a≥20 conditional（厳密a≥15不変）。Round21 direct full400-line CP-SATはn2≤3全15件を含む14/55 INFEASIBLEへ前進、残り41 UNKNOWNで独立direct全数確認は未完。partial a20はround21もUNKNOWN open（round25 K3517 capstone: general a≥24・partial a≥24・nonpartial a≥24・minimum trade volume exactly24 conditional computational、strict a≥15不変）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all175 compact normalized a19 trade cases infeasible
- a19 trade nonexistent conditional on Gamma-degree pattern reduction
- conditional computational lower bound a>=20
relations:
- type: depends_on
  target: K3457
  note: "round18 a18不存在→一般下界a≥19computational。本項はa19 nonpartialをcompact pattern reductionで全数負としconditional a≥20へ更新。direct full400独立確認は8/55のみで未完"
- type: depends_on
  target: K3390
  note: "a≤23 k≤2、a19 nonpartial n2≤11（tracked pattern_bounds）。partial a19 n2=0はround9 partial_a19既知INFEASIBLE46.326秒"
- type: related
  target: K3446
  note: "trade下界と対称2cover完全分類は独立。a19不存在conditionalは非対称2cover/Y0非存在を意味しない"
artifacts:
- path: research/experiments/w37-a19-trade-round19-20261226/output/results_summary.json
  role: certificate
  note: "worker集約: compact175/175 INFEASIBLE、direct8/55 INF＋UNKNOWN/timeout、conditional lower a≥20、open a20..23"
- path: research/experiments/w37-a19-trade-round19-20261226/output/audit_compact19.json
  role: certificate
  note: "独立演算監査: brute degree tuples=derived35,S dist4:1/5:4/6:10/7:20、class counts/capacities全合格、各rep universe/class sizes一致"
- path: research/experiments/w37-a19-trade-round19-20261226/output/cpsat/c120_w1_p8_summary.json
  role: certificate
  note: "compact CP-SAT全175 cases INFEASIBLE、solve_s min0.165/max12.381/median0.579/sum355.86、wall sum541.32、FOUND0、timeout0"
- path: research/experiments/w37-a19-trade-round19-20261226/structure19.py
  role: verifier
  note: "a19 normalized Gamma degree/class count reduction: 35 patterns, S=4..7 and edge sums≤5, class capacities49×4+196"
- path: research/experiments/w37-a19-trade-round19-20261226/pattern_model19.py
  role: solver
  note: "compact CP-SAT: equal incidence/k≤2 all400, x iffk2, exact class counts, Gamma degree exact/bounds edge inequality sum≤5, n2≤11"
- path: research/experiments/w37-a19-trade-round19-20261226/output/structure19.log
  role: log
  note: "35 patterns×5 repsのclass/requirements/universe統計全ログ"
- path: research/experiments/w37-a19-trade-round19-20261226/output/direct/quick45_w1_summary.json
  role: log
  note: "direct full400 quick w1/45s parallel8:55ケース中44UNKNOWN,1INF,10EXTERNAL_TIMEOUT。後続rep180 w8でn1全5等を追加解決"
- path: research/experiments/w37-a19-trade-round19-20261226/run_one_a19.py
  role: solver
  note: "direct normalized full400-line CP-SAT再現スクリプト"
- path: research/experiments/w37-a19-trade-round19-20261226/output/report_tables.txt
  role: data
  note: "compact/direct集計表（worker生成）"
- path: research/experiments/w37-direct-trade-round21-20261227/output/direct_round21_summary.json
  role: certificate
  note: "round21 direct a19追試: 最終14/55 INFEASIBLE・41UNKNOWN・FOUND0。n2≤3全15件INF、n4..11全40件とn3r27がUNKNOWN"
- path: research/experiments/w37-direct-trade-round21-20261227/REPORT.md
  role: source
  note: "direct a19追加6件の内訳・時間、partial a20 2encodings UNKNOWNと正control、限界"
scope: "compact175/175 INFEASIBLEはOR-Tools CP-SAT statusとGamma-degree/class-count還元・演算監査に依存。Direct full400独立モデルはround21で14/55 INF（n2≤3全15件）へ前進したが残り41 UNKNOWN、全数direct確認ではない。DRAT/独立SAT engine crosscheckなし。a19不存在→a≥20はconditional computational、厳密a≥15不変、open a20..23。partial a20はround21もUNKNOWNでopen、新2cover/Y0非存在は意味しない。"
evidence: |
  **(1) 対象とH8正規化**
  K3390/round9: a≤23でk_p≤2、tracked pattern_bounds a19 nonpartial
  n2=1..11 max11。partial n2=0 a19はround9 partial_a19既知INFEASIBLE
  (wall46.326秒)。H8 certificate: ordered intersecting A pair22400単一orbit、
  336000 local configs=5 orbits×67200、Rpair reps {23,24,26,27,46}。
  任意nonpartial a19 tradeをp0=0,A={line0,line1}, N_rpair=1へWLOG正規化。

  **(2) compact Gamma-degree/class-count還元**
  4固定直線(0,1,r1,r2)のGamma次数(r0,r1d,s1,s2)を考える。
  a19、p0以外392直線を固定4直線との交差でclasses a0,a1,r1,r2,noneに分類
  (capacities49,49,49,49,196)。その他のselected A-lines17本のclass counts:
  `Pc a0=r0−1,a1=r1d−1,r1=6+s1,r2=6+s2,none=7−S`、
  dual R counts `Nc a0=6+r0,a1=6+r1d,r1=s1−1,r2=s2−1,none=7−S`、
  但しS=r0+r1d+s1+s2。固定P line i has degree8+r_i=8+# k2 points on it。
  各k2点でA/R load2が等しく、GQ triangleなし、edge inequality
  r_u+r_v≤a−14=5（same-side adjacent at double point）。
  正次数∈{1,2,3,4}、r0+r1d≤5,s1+s2≤5、4≤S≤7。
  Enumerated degree patternsは **35**（S=4:1,S=5:4,S=6:10,S=7:20）。
  ×Rpair reps5 = **175 cases**。
  独立audit `audit_compact19.py`（zero-class assertionをnone許容へ修正後）:
  brute degree tuple set=derived35、class counts/capacity全合格、
  各repで候補universe/class sizes/fixed loads/no candidate throughp0一致、
  wall1.54秒・all_patterns_pass_counts_capacity true。

  **(3) Compact CP-SAT 175/175 INFEASIBLE**
  pattern_model19: 各class候補binary P,N、class exact counts、
  equal point incidence & k≤2 all400、x_p↔k_p=2（constant forcing含む）、
  shared candidate disjoint、selected line Gamma degree exact/bounds≤4、
  隣接same-side edge sum≤5、n2=Σx≤11（固定せず）。Worker再開run
  `c120_w1_p8`: 8並列・worker1・internal120秒。
  - **175/175 INFEASIBLE、FOUND0、timeout0**
  - solve_s min0.165/max12.381/median0.579/sum355.86秒
  - wall_s min0.393/max13.974/median1.163/sum541.32秒（parallel総wall117.95秒）
  35 patterns全covered（D1111..D3211等、full list audit JSON）。
  よって **a19 tradeはこのcompact必要条件還元の下でcomputationalに不存在**。
  Γ次数・class counts導出と符号化に論理的依存。DRAT/独立SAT engine確認なし。

  **(4) Direct full400-line CP-SATは部分確認のみ**
  別モデルrun_one_a19: 全400直線P,N、sizes19、disjoint、P0=P1=Nr=1、
  kp=kn Int0..2、zp↔kp2、sumz=n2、2000vars2407cons。
  Quick45 w1 parallel8で55ケース中1INF(n1r27)・44UNKNOWN・10EXTERNAL_TIMEOUT
  （CPU飽和で結果なし）。後続rep180_w8でn1全5 reps INFEASIBLE
  （wall r23 36.67,r24 4.08,r26 2.18,r27 17.89,r46 32.41秒）と
  n2 r24 132.15,r26 126.86,r27 154.05秒等を追加。集約時点で
  **direct8/55 INFEASIBLE、残りUNKNOWN/timeout**、FOUND0。
  Direct full400全数確認は未完だが、compact全175負と矛盾しない。
  **(round21追記)** Direct full400を追加確認: w8/300秒中心に6件追加解決
  （n2r23 INF168.46秒,n2r46 INF151.26秒,n3r23 INF126.72秒,
  n3r24 INF243.42秒,n3r26 INF121.74秒,n3r46 INF288.50秒）。
  最終 **14/55 INFEASIBLE、41 UNKNOWN、FOUND0**。**n2≤3の全15件が
  direct INFEASIBLE**（n2全5＋n3のr27以外4）。残りはn3r27 UNKNOWN300.59秒と
  n4..n11の40件。Direct全数確認は依然未完でcompact結論への依存は変わらない。
  Partial a20 n2=0はround9 UNKNOWNに加えround21原encoding w8/450秒UNKNOWN
  （526,075 conflicts/3,810,019 branches）、channel+implied w4/360秒UNKNOWN
  （744/170,451）、a24 partial hint正control OPTIMAL1.86秒valid。
  Time limit UNKNOWNは負でなく、partial a20はopen。全trade一般下界a≥20のまま。

  **(5) 帰結・限界**
  partial a19既知UNSAT＋compact nonpartial175/175負 ⇒ **a19不存在
  computational（compact reduction依存）**、K3457 a18不存在と合わせ
  **一般下界a≥20 conditional computational**。厳密組合せ下界a≥15不変。
  partial-spread a15..19既知UNSATなのでopenは一般 **a20..23**、
  partial **a20..23**。DRATなし、direct全数未確認、
  新2cover・固定Y0非存在は意味しない。round21 directは14/55 INFへ前進、
  partial a20は2encodingsともUNKNOWNでopenのまま。round21 K3476は
  a20 nonpartial compact350/350負→nonpartial下界a≥21 conditionalだが
  general all-trade下界はpartial a20残留のためa≥20のまま。
---

## 要約

a=19 nonpartial tradeをH8正規化し、Gamma次数/class-countから35パターン×5 reps
=175 compact CP-SATケースを全数検査しました。**175/175 INFEASIBLE**（最大12.381秒、
timeout0）、独立演算監査も合格。partial a17/a18/a19既知UNSATと合わせ、
**a19トレード不存在computational→一般下界a≥20 conditional computational**
（厳密a≥15不変、open一般/partialともa20..23）。ただし独立なdirect full400-line
モデルはround21で14/55 INFEASIBLE（n2≤3全15件）へ前進しましたが全数確認は
未完で、結論はcompact還元とCP-SAT statusに依存します。Round21 K3476は
a20 nonpartial compact350/350負でしたがpartial a20はUNKNOWNのため、
general all-trade下界はa≥20のままです。DRAT証明なし、新2cover/Y0非存在は
意味しません。
