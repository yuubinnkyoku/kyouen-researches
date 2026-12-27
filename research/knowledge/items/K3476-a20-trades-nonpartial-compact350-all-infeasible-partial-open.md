---
id: K3476
title: "a=20 incidence trade nonpartial: 一般化compact CP-SAT70 patterns×5=350/350 INFEASIBLE（solve0.147–64.559秒、driver740.56秒、audit合格、a18/a19回帰一致）→a20 nonpartial不存在conditional computational。Round23 K3482がnormalized exact backtrackingでpartial-spread a20も全16,807 tuples exhaustive computationalに消去→a20 trade不存在conditional computational・general all-trade下界a≥21 conditional（partial a21/a22 open、nonpartial a≤22消去済、a23未探索）（round25 K3517 capstone: general a≥24・partial a≥24・nonpartial a≥24・minimum trade volume exactly24 conditional computational、strict a≥15不変）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all350 compact normalized a20 nonpartial trade cases infeasible
- a20 nonpartial trades excluded conditional computationally
- conditional a20 trade nonexistent after exhaustive partial-spread exclusion and compact nonpartial exclusion
- conditional general all-trade lower bound a>=21 with partial a21/a22 open
relations:
- type: depends_on
  target: K3473
  note: "round19のa19 compact35×5=175負の一般化。a20はOTHER18,maxdegree5,edgesum6,S4..8→70patterns×5=350負。a19同様H8還元・audit・CP-SAT依存"
- type: depends_on
  target: K3390
  note: "a≤23 k≤2、a20 nonpartial n2≤14 tracked pattern_bounds。partial a20 n2=0はround9 UNKNOWNだったがround23 K3482 normalized exact backtracking全16,807 tuplesでexhaustive computationalに消去。本項nonpartial負と合わせa20不存在conditional computational"
- type: related
  target: K3474
  note: "同じround21の独立進展: balanced C8/C4新2cover探索は全負。trade nonpartial下界前進は非対称2cover/Y0非存在を意味しない"
- type: related
  target: K3482
  note: "round23 normalized exact backtrackingがpartial-spread a20を全16,807 tuplesで消去。本項nonpartial a20消去と合わせa20 trade不存在conditional computational、general下界a≥21 conditionalへ更新"
- type: related
  target: K3478
  note: "round22 a21 nonpartial compact126×5=630/630 INFEASIBLE。a20 nonpartial350負と合わせnonpartial下界a≥22 conditional。round23 K3482のpartial a20消去と合わせgeneral下界a≥21 conditionalへ更新（partial a21/a22 open）"
artifacts:
- path: research/experiments/w37-a20-trade-round21-20261227/output/results_summary.json
  role: certificate
  note: "全集約: a20 350/350 INFEASIBLE exact CP-SAT、audit/regression、timings、round21 artifact当時のpartial open・general lower≥20・nonpartial lower≥21 conditional（現statusはK3482でpartial a20消去済）"
- path: research/experiments/w37-a20-trade-round21-20261227/output/a20/cpsat/c120_w1_p8_summary.json
  role: certificate
  note: "350 cases全INFEASIBLE、driver wall740.56秒、FOUND0"
- path: research/experiments/w37-a20-trade-round21-20261227/output/a20/report_tables.txt
  role: data
  note: "worker集計表"
- path: research/experiments/w37-a20-trade-round21-20261227/structure.py
  role: verifier
  note: "一般化a=20 structure: A_SIZE20,OTHER18,MAXDEG5,EDGESUM6,S上限A−12=8、class counts Pc/Nc一般式"
- path: research/experiments/w37-a20-trade-round21-20261227/pattern_model.py
  role: solver
  note: "一般化compact CP-SAT。初回driverは記録dict重複keyword aで全crash→修正版を再実行し350 JSON正常保存"
- path: research/experiments/w37-a20-trade-round21-20261227/audit_compact.py
  role: verifier
  note: "独立audit: a20 70patterns/350 geometry universes全合格、a21 126patterns/630合格、zero-class境界含む"
- path: research/experiments/w37-a20-trade-round21-20261227/regress_tracked.py
  role: verifier
  note: "一般化がtracked a18 15patterns/a19 35patternsのcounts/universes/geometryと完全一致回帰"
- path: research/experiments/w37-partial-a20-norm-round22-20261227/README.md
  role: source
  note: "round22 partial normalized: 群位数でWLOG P0,N1,N13,N19固定を証明、CP-SAT/CaDiCaL正control a24受理、a20両encoding UNKNOWN/time-limit、限界"
- path: research/experiments/w37-partial-a20-norm-round22-20261227/symmetry_stage1.json
  role: certificate
  note: "5 transvection generators、|G|=138,297,600、line orbit400、ordered pair22400、triple1,097,600=22400×49"
- path: research/experiments/w37-partial-a20-norm-round22-20261227/symmetry_stage2.json
  role: certificate
  note: "stabilizer orders345744→6174→126→3、K2 orbit Rstar2=42/42でN13,N19へWLOG固定"
- path: research/experiments/w37-partial-a20-norm-round22-20261227/output/a20_v2_full_norm4_w10_420.json
  role: log
  note: "normalized CP-SAT a20 UNKNOWN420.384秒・conflicts0・branches4554。負でない"
- path: research/experiments/w37-partial-a20-norm-round22-20261227/output/a20_v2_channel_norm4_w6_150.json
  role: log
  note: "channel variant a20 UNKNOWN150.111秒・conflicts513・branches582169"
- path: research/experiments/w37-partial-a20-norm-round22-20261227/output/control_a24_norm_full.json
  role: certificate
  note: "正control a24 normalized full CP-SAT OPTIMAL26.83秒・certificate_valid・verify ok hist{0:208,1:192}"
- path: research/experiments/w37-partial-a20-norm-round22-20261227/output/control_a24_cnf_cadical.json
  role: certificate
  note: "独立PySAT/CaDiCaL CNF正control a24 SAT61.41秒・certificate_valid・verify ok"
- path: research/experiments/w37-partial-backtrack-round22-20261227/REPORT.md
  role: source
  note: "round22 signed ternary kernel support≤40試行: CP-SAT v1 v2・HiGHS time limit・fixed CNF unfinished、不正SAT prototypeは反例検出で削除、新rigorous boundなし"
- path: research/experiments/w37-kernel-weight-round23-20261227/REPORT.md
  role: source
  note: "round23 verified CNF: direct shared-thresholdとtotalizer+reverseの2独立encodingをtiny hypergraphsでexhaustive equivalent test、a24 hint controls S48 SAT/S47,40 forced UNSAT、S40 portfolio4armsもUNKNOWN/NO_RESULTで証明なし"
- path: research/experiments/w37-kernel-weight-round23-20261227/unit_tests.json
  role: certificate
  note: "28 encoding-instance checks/21,708 assumption solves/zero mismatches, regular+nonregular tiny cases+degree8 count5 boundary"
- path: research/experiments/w37-kernel-weight-round23-20261227/controls.json
  role: certificate
  note: "両encodingでtracked a24 hint support48をSAT受理・decoded model independent verify Mx=0、S47/S40 forced hint UNSAT、all_ok true"
- path: research/experiments/w37-kernel-weight-round23-20261227/portfolio_summary.json
  role: log
  note: "S40 four 600s arms: glucose direct UNKNOWN602.279秒494,464 conflicts、maple totalizer UNKNOWN600.028秒232,737 conflicts、cadical2arms NO_RESULT_NATIVE_EXIT、SAT/UNSAT証拠なし"
- path: research/experiments/w37-kernel-weight-round23-20261227/cnf_model.py
  role: solver
  note: "direct shared-threshold11592vars306674clausesとtotalizer+reverse29192vars177874clausesの正しいCNF builder/decoder"
- path: research/experiments/w37-kernel-proof-round26-20261227/portfolio_final.json
  role: log
  note: "round26 verified CNF4最終arms780秒: glucose42 direct UNKNOWN780.019s/1,304,742conflicts, maplecm totalizer UNKNOWN780.003s/691,163conflicts, cadical195 direct/cadical300 totalizerは外部watchdog killでterminal resultなし。SAT/UNSAT証拠なし"
- path: research/experiments/w37-kernel-proof-round26-20261227/REPORT.md
  role: source
  note: "round26: PySAT1.9.dev27 cadical195/kissat interrupt NotImplementedでround23 rc1原因判明、kissat native crash、plain cadical watchdog kill、longer timer arms UNKNOWN、controls/unit tests全再合格、new boundなし"
- path: research/experiments/w37-kernel-proof-round26-20261227/controls.json
  role: certificate
  note: "round26 rerun controls all_ok: 両verified encoding S48 hint SAT, S47/S40 forced UNSAT"
scope: "a20 nonpartial n2=1..14 compact CP-SAT350/350 INFEASIBLEはH8正規化・k≤2/n2≤14 bounds・一般Gamma-degree/class-count必要条件還元・audit・CP-SAT exactnessに依存。Direct full400 a20未実行、DRAT/独立SAT engineなし。Partial-spread a20はround21/22 CP-SAT UNKNOWNだったが、round23 K3482がnormalized exact backtracking全16,807 tuples found0でexhaustive computationalに消去（custom C++・到達不能bug argument＋affected全再実行・a24正control、formal proof/第二実装なし）。よってa20全体不存在conditional computational→当時general all-trade下界a≥21 conditional（後続round24 K3483/K3484でgeneral a≥23・partial a≥23・nonpartial a≥24へ更新）（partial a21/a22 open、nonpartial a≤22はK3476/K3478/K3480で消去、a23未探索）。nonpartial下界はa≥23 conditional。Round23 verified signed-kernel CNF S40 UNKNOWNは新下界なし。厳密組合せ下界a≥15不変。新2cover/Y0非存在は意味しない。"
evidence: |
  **(1) a20への一般化とaudit/回帰**
  Round19 compact a19 scriptsを一般化。a≤23 k_p≤2、H8 normalization同じ。
  固定4直線Gamma次数(r0,r1d,s1,s2)は各positive、隣接和≤a−14=6、
  よって各次数≤5。S=r0+r1d+s1+s2は4≤S≤a−12=8。
  class capacities a0,a1,r1,r2=49 each,none196。
  ```
    Pc: a0=r0−1, a1=r1d−1, r1=6+s1, r2=6+s2, none=a−12−S
    Nc: a0=6+r0, a1=6+r1d, r1=s1−1, r2=s2−1, none=a−12−S
    OTHER=a−2=18 selected other lines each side
  ```
  a20 patterns **70**（Sdist S4:1,S5:4,S6:10,S7:20,S8:35）× reps{23,24,26,27,46}
  =**350 cases**。S=8境界でnone=0のpattern35個をboth sides許容。
  独立audit: patterns_brute_equal_derived true、700 class-count checks、
  350/350 geometry universes合格（nP,nN 98..392、vars603..1135、
  constraints3731..21998）。a21用一般化structure/auditも126patterns×5=630
  合格（round21時点ではa21 solver未実行、round22 K3478で630全負）。一般化をtracked a18/a19へ特殊化し
  patterns/counts/universes/geometry全一致回帰（wall7.94秒）。

  **(2) Compact CP-SAT 350/350 INFEASIBLE**
  必要制約: equal point incidence & k≤2 all400、x_p↔k_p=2、
  exact class counts/totals、shared candidate disjoint、selected Gamma degree≤a−15=5、
  fixed-line degrees exact、adjacent selected same-side degree sum≤a−14=6、
  n2=Σx_p≤14（tracked pattern_bounds max14、n2固定せず）。
  OR-Tools CP-SAT9.15.6755、tag `c120_w1_p8`、8 parallel processes×1worker、
  internal limit120秒、seed2026122620。
  - **350/350 INFEASIBLE、FOUND0、timeout0、errors0、extra JSON0**
  - driver total wall **740.56秒**（約12.3分）
  - solve_s min0.147/max64.559/median1.410/sum1453.045秒
  - build_s sum545.658、wall_s min0.323/max74.697/median2.771/sum2001.386秒
  - conflicts sum24,593、branches sum700,024
  - slowest D1111_46 solve64.559秒(wall74.697,conflicts96,br14,187)、
    D1111_23 62.843秒、D1111_26 59.800秒等。
  初回worker driverは記録辞書の重複keyword `a`で全件crashし有効JSON0だった。
  rootがTypeErrorを検知・通知、workerが修正・smoke後に全350を再実行し
  上記正常JSON350を得た。Crash attemptは結果に不使用。rootも独立一般化実装で
  抽出scriptのaudit350とsmoke D1111_23 INFEASIBLE solve15.575秒を確認。

  **(3) round21時点の帰結・partial a20は当時OPEN（後にK3482で消去）**
  Round9 partial n2=0: `partial_a20` UNKNOWN90秒、`partialL_a20` UNKNOWN180秒。
  Round21 direct `partial_a20`を2 encodingで再試行:
  - round9原encoding w8/450秒: UNKNOWN solve450.282、conflicts526,075、
    branches3,810,019。
  - round21 channel+implied Boolean coverage model w4/360秒: UNKNOWN solve360.282、
    conflicts744、branches170,451。Returned a24 partial hint positive controlは
    OPTIMAL1.86秒0conflicts・valid（hist{0:208,1:192}）。
  いずれもtime limit UNKNOWNで負証拠でない。よってround21時点で **a20 partial-spreadは未決**（後にround23 K3482で消去）。
  **(round22追記)** Worker partial-a20-satがWLOG正規化を厳密化。
  明示symplectic transvection 5本の生成群|G|=138,297,600（Sp index2）で
  line orbit400、ordered intersecting pair orbit22400=400×56。よって
  P0=line0、line0にp0で交差するN-lineをline1へ移せる。
  K1=Stab(line0,line1)位数6174、K1のline13 orbit49=7points×7lines候補全体
  →2本目のN交差lineをline13へ。K2=Stab(line0,line1,line13)位数126、
  K2のline19 orbit42=6×7候補全体→3本目をline19へ。残りStab位数3。
  従って任意partial tradeを **P0=line0、N1・N13・N19を固定**
  （P0=1,N1=N13=N19=1、P1=P13=P19=N0=0、各pencilの他line0）へWLOG正規化可能。
  Tracked a24 hintを1 transvectionで正規化し、CP-SAT full norm4 w8/60秒
  **OPTIMAL26.83秒**（conflicts49,960/br173,645,certificate_valid,
  histogram{0:208,1:192}）、独立PySAT/CaDiCaL CNF 8workers **SAT61.41秒**
  （certificate_valid,verify ok）。正control両方受理で過拘束でない。
  しかし a20 normalized:
  - full norm4 w10/420秒 **UNKNOWN** solve420.384、conflicts0、branches4,554
  - channel norm4 w6/150秒 **UNKNOWN** solve150.111、conflicts513、
    branches582,169
  - a19 norm4 w6/80秒 controlもUNKNOWN80.125（shared load）。
  Time limit UNKNOWNで負でない。Round22独立 signed-kernel support≤40試行も
  CP-SAT v1/v2・HiGHS time limit・fixed CaDiCaL unfinishedで新boundsなし。
  不正totalizer prototypeが出したsupport1のbogus SATはverifyで即棄却・削除、
  証拠不使用。よってround22時点でもpartial a20は依然OPEN、当時のgeneral下界a≥20のまま（後にround23 K3482で消去、下記追記）。
  Tracked `w37-partial-a20-norm-round22-20261227`0.12MB、
  `w37-partial-backtrack-round22-20261227`0.04MB（無効結果なし）。
  **(round23追記)** Worker kernel-weight23がsigned ternary kernel support≤40の
  CNFを正しく再実装・検証した。P_l,N_lでx_l=P_l−N_l∈{-1,0,1}、Mx=0、
  P0=1,N0=0、Σ(P+N)≤S。任意trade x=1_A−1_Bがsupport2a=Sの解になる。
  2独立encoding:
  - direct shared-threshold: 各点K=4共有unary k_{p,i}を両signのexact countsに
    強制、K+1禁止、個別ΣP,ΣN≤20とglobal atmost totalizer。
  - PySAT ITotalizer+reverse implications: forward totalizerは過大評価可能なので
    `rhs[i]→count≥i+1`を全subset clauseで追加、P/N threshold一致、K+1禁止。
  Exhaustive投影等価テスト: tiny arbitrary regular/nonregular hypergraphsで
  **28 encoding-instance checks・21,708 assumption solves・mismatch0**。
  Degree8境界count5 vs4も明示検査。Full geometry controls: 両encodingとも
  tracked a24 hint support48をS48でSAT受理（decoded exactly A/R,Mx=0独立verify）、
  S47・S40 forced hint UNSAT、all_ok true。したがってencodingは少なくとも
  制御上正しい。S40 portfolio4arms×600秒:
  - Glucose42 direct: UNKNOWN solve602.279秒・494,464 conflicts・805,183 decisions
  - MapleCM totalizer: UNKNOWN solve600.028秒・232,737 conflicts
  - CaDiCaL195 proof-enabled2arms: solve中rc1でterminal result/proofなし
    （NO_RESULT_NATIVE_EXIT、有効timeoutとして主張しない）
  SAT witnessなし・UNSAT proofなし、**S40はUNKNOWNで新rigorous lower boundなし**。
  Round23前半時点ではPartial a20未決。Encoding/controlsは今後の再挑戦資産。
  tracked `w37-kernel-weight-round23-20261227`0.07MB scripts/unit results/
  controls/portfolio summary/logs。
  **(round26追記)** Verified signed-kernel CNF S40をさらに追試。原因判明:
  PySAT1.9.dev27のCaDiCaL195/Kissat404 `.interrupt()`はNotImplementedErrorで、
  round23のrc1はproof loggingではなくtimer interrupt不能→driver watchdog kill
  だった。Kissat404はnative0xC0000005でも unusable。Verified builderをbyte copyし
  unit tests28checks/21,708 solves・controls all_ok再確認（CNF clause SHAは
  round23と一致）。最終4arms780秒:
  - glucose42 direct seed20261227: **UNKNOWN** solve780.019秒、
    conflicts1,304,742/decisions1,942,053/propagations623,394,498
  - maplecm totalizer: **UNKNOWN** solve780.003秒、conflicts691,163/
    decisions973,052
  - cadical195 direct plain・cadical300 totalizer plain: interrupt不能のため
    外部watchdogが780秒超でkill、terminal status/proofなし
    （UNKNOWN_WALL_TIMEOUT_KILLED_BY_DRIVER、正当なtimeout結果とは別扱い）
  SAT witness/UNSAT proofなし。**S40は未決で新rigorous boundなし**。
  Round25 capstoneでa20 computational消去は完了したが、strict rigorous
  no-weight≤40 theoremは依然得られていない。tracked
  `w37-kernel-proof-round26-20261227`0.09MB REPORT/README/portfolio/results/logs。
  **(round23後半追記) K3482: partial-spread a20もexhaustive backtrackingで消去**
  Worker partial-backtrack23がround22正規化P0=line0,N1,N13,N19の下、残り5本の
  N交差lineを7^5=16,807 tuples全数探索。合計C-DFS nodes13,200,615,552、
  C-covers54,306(k16:126,k18:8820,k19:45360)、completion tries54,306、
  D-leaves161,532、exactCoverN calls0、capped0、found0。Custom C++の
  exact backtrackingでearly rejectのみ到達、a24 positive controlは同一engine
  parameterised版で実valid trade tuple7890を発見・独立verify。Bug監査で
  exactCoverN pointer bug未到達(exactCalls0)・dmask未初期化影響の全1,890 tuples
  を完全fixed binaryで再実行しDleaves増加を確認したsound mix certificate。
  詳細は新K3482。これにより **partial-spread a20不存在exhaustive computational**、
  本項nonpartial a20負と合わせ **a20 trade不存在conditional computational→
  general all-trade computational lower bound a≥21 conditional**。
  Nonpartial a≤22はK3476/K3478/K3480で消去済、partial a≤20はround9・K3482で
  消去済。一般open a21..23はa21/a22はpartial型のみ・a23は両型未探索。
  Partial-spread open a21..23。厳密a≥15不変。Direct full400 a20は未実行。
  DRAT/独立SAT engine/formal proofなし。新2cover・固定Y0非存在は意味しない。
---

## 要約

a20 nonpartialを一般化compact還元（70 patterns×5=350）へ載せ、OR-Tools CP-SATは
**350/350 INFEASIBLE**（solve最大64.559秒、driver wall740.56秒、timeout0、audit合格）。
Round21時点ではpartial-spread a20がOPENでしたが、round23 K3482がround22の
厳密WLOG正規化P0,N1,N13,N19の下で残り7^5=16,807 crosser tuplesをexact C++
backtrackingで全数探索しfound0（nodes13.20B、C-covers54,306、D-leaves161,532、
capped0）。Bug影響1,890 tuplesは完全fixed binaryで再実行し、a24正controlで
engine発見能を確認しました。

これにより **partial-spread a20もexhaustive computationalに不存在**。
本項nonpartial消去と合わせ **a20 trade不存在conditional computational→
general all-trade computational下界a≥21 conditional**へ前進しました。
Nonpartial a≤22は全消去済、partial a≤20も消去済なので、openはa21/a22の
partial-spread型とa23（nonpartial/partial両方）。nonpartial限定下界はa≥23 conditional。
Custom C++ exhaustive/CP-SAT status依存でDRAT・formal proof・第二独立実装なし、
厳密a≥15不変、新2cover/Y0非存在は意味しません。
