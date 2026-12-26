---
id: K3476
title: "a=20 incidence trade nonpartial: 一般化Gamma-degree/class-count compact CP-SATが70 patterns×5 H8 reps=350/350 INFEASIBLE（solve0.147–64.559秒、driver wall740.56秒、audit合格、a18/a19回帰一致）→a20 nonpartial不存在conditional computational・nonpartial下界a≥21 conditional。但しpartial-spread a20はUNKNOWN open（round22にP0,N1,N13,N19のWLOG正規化を群位数で厳密化しCP-SAT/CaDiCaL a24正control合格もa20はUNKNOWN、round22 K3478でa21 nonpartial630負→nonpartial下界a≥22 conditional）のためgeneral all-trade下界はa≥20のまま"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all350 compact normalized a20 nonpartial trade cases infeasible
- a20 nonpartial trades excluded conditional computationally
- conditional nonpartial trade lower bound a>=21 but partial a20 open
relations:
- type: depends_on
  target: K3473
  note: "round19のa19 compact35×5=175負の一般化。a20はOTHER18,maxdegree5,edgesum6,S4..8→70patterns×5=350負。a19同様H8還元・audit・CP-SAT依存"
- type: depends_on
  target: K3390
  note: "a≤23 k≤2、a20 nonpartial n2≤14 tracked pattern_bounds。partial a20 n2=0はround9 partial_a20/partialL_a20両UNKNOWNで本項も未解決"
- type: related
  target: K3474
  note: "同じround21の独立進展: balanced C8/C4新2cover探索は全負。trade nonpartial下界前進は非対称2cover/Y0非存在を意味しない"
- type: related
  target: K3478
  note: "round22 a21 nonpartial compact126×5=630/630 INFEASIBLE。a20 nonpartial350負と合わせnonpartial下界a≥22 conditional、partial a20/a21 openのためgeneralはa≥20のまま"
artifacts:
- path: research/experiments/w37-a20-trade-round21-20261227/output/results_summary.json
  role: certificate
  note: "全集約: a20 350/350 INFEASIBLE exact CP-SAT、audit/regression、timings、partial open・general lower≥20・nonpartial lower≥21 conditional"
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
scope: "a20 nonpartial n2=1..14 compact CP-SAT350/350 INFEASIBLEはH8正規化・k≤2/n2≤14 bounds・一般Gamma-degree/class-count必要条件還元・audit・CP-SAT exactnessに依存。Direct full400 a20未実行、DRAT/独立SAT engineなし。Partial-spread a20はround21/round22ともUNKNOWN（4 encodings/flag-normalized含む）でOPEN。Round23 verified signed-kernel CNFもS40 UNKNOWNで新下界なし。よってnonpartial a≥21（round22 K3478 a21負・round23 K3480 a22負と合わせnonpartial a≥23）conditional、general all-trade下界はa≥20のまま。厳密組合せ下界a≥15不変。新2cover/Y0非存在は意味しない。"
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

  **(3) 帰結・partial a20はOPEN**
  Round9 partial n2=0: `partial_a20` UNKNOWN90秒、`partialL_a20` UNKNOWN180秒。
  Round21 direct `partial_a20`を2 encodingで再試行:
  - round9原encoding w8/450秒: UNKNOWN solve450.282、conflicts526,075、
    branches3,810,019。
  - round21 channel+implied Boolean coverage model w4/360秒: UNKNOWN solve360.282、
    conflicts744、branches170,451。Returned a24 partial hint positive controlは
    OPTIMAL1.86秒0conflicts・valid（hist{0:208,1:192}）。
  いずれもtime limit UNKNOWNで負証拠でない。よって **a20 partial-spreadは未決**。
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
  証拠不使用。よってpartial a20は依然OPEN、general下界a≥20のまま。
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
  Partial a20の存在・非存在は未決のまま。Encoding/controlsは今後の再挑戦資産。
  tracked `w37-kernel-weight-round23-20261227`0.07MB scripts/unit results/
  controls/portfolio summary/logs。
  A20 nonpartial350負 ⇒ **a20 nonpartial不存在conditional computational**、
  **nonpartial trade下界a≥21 conditional**。しかし
  **全trade lower bound computationalはa≥20のまま**（partial a20が残る）。
  一般open a20（partialのみ）・a21..23、partial open a20..23。厳密a≥15不変。
  a21 compactはauditのみでsolver未実行。Direct full400 a20は未実行。
  DRAT/独立SAT engine crosscheckなし。新2cover・固定Y0非存在を意味しない。
---

## 要約

a19のcompact pattern還元をa20へ一般化しました。一般class-count式
`none=a−12−S`、次数≤5、隣接和≤6、S=4..8から **70 patterns×5 reps=350ケース**。
独立audit・a18/a19回帰一致を経て、OR-Tools CP-SATは **350/350 INFEASIBLE**
（solve最大64.559秒、driver wall740.56秒、timeout0）。round9 partial a20既知UNKNOWNに
加えround21も2 encodingsでUNKNOWN、round22は群位数で証明した強いWLOG正規化
P0,N1,N13,N19の下でもnormalized CP-SAT full/channel両方UNKNOWNだったため
partial-spread a20は依然OPENです。Round22 K3478ではa21 nonpartial630/630負により
nonpartial下界はa≥22 conditionalへ前進しましたが、general all-trade下界は
partial a20/a21のためa≥20のままです。不正なsigned-kernel SAT prototypeは
独立検証で棄却・証拠不使用です。
したがって **a20 nonpartial tradeはconditional computationalに不存在**、
**nonpartial下界a≥21 conditional**ですが、**全trade下界はa≥20のまま**です。
DRAT・direct full400 a20・a21 solverは未実施で、新2cover/Y0非存在は意味しません。
