---
id: K3445
title: "a=17 incidence tradeも全25正規化ケースでCP-SAT INFEASIBLE: nonpartial n2=1..5 × R-pair5代表、全400-line P/NモデルをH8対称性で正規化し残り全数25/25負（短時間21件≤45s＋残4件80–211s）。round9 partial a17 UNSATと合わせa17不存在computational。round18 K3457がa18 direct40/40＋compact75/75 INFEASIBLE→一般下界a≥19 computational（厳密下界a≥15不変、a19..23未探索）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no incidence trade of volume17 in W(3,7)
- all25 normalized a17 nonpartial CP-SAT cases infeasible
- computational general trade lower bound a>=18
relations:
- type: depends_on
  target: K3437
  note: "round16でa16不存在→a≥17computational。本項はa17 nonpartial残りを全25正規化ケース消去しa≥18computationalへ更新。a16と同様H8 symmetry certificateを使用"
- type: depends_on
  target: K3390
  note: "a≤23でk_p≤2、a17はn2≤5。partial-spread(n2=0) a17はround9既にCP-SAT UNSAT。本項はnonpartial n2=1..5を網羅"
- type: related
  target: K3436
  note: "round16 H8/幾何対称性資産を正規化に使用。a17直接モデルは全400 linesのP,N binaryで拡張可能性等の追加仮定なし"
- type: related
  target: K3435
  note: "trade下界前進は対称2cover分類とは独立。a17不存在は新2cover非存在・固定Y0非存在を意味しない"
- type: related
  target: K3457
  note: "round18がa18 direct40/40＋compact75/75 INFEASIBLE。a17不存在と合わせcomputational一般下界a≥19へ更新、open a19..23"
artifacts:
- path: research/experiments/w37-a17-trade-round17-20261226/root/a17_normalized_all.log
  role: log
  note: "root最初の45秒×25ケース実行ログ:21件INFEASIBLE、残4件UNKNOWN(rep26,46 at n2=4,5)、n2=1全5≤0.11s,n2=2全5≤0.22s,n2=3全5≤14.47s"
- path: research/experiments/w37-a17-trade-round17-20261226/root/a17_normalized_all.json
  role: certificate
  note: "最初の実行21 INFEASIBLE+4 UNKNOWNのstatus/wall/conflicts/branches全記録"
- path: research/experiments/w37-a17-trade-round17-20261226/root/a17long_n4_rep26.json
  role: certificate
  note: "残りHard n2=4 rep{2,6}: INFEASIBLE163.31s,conflicts168,branches41616,4workers300s limit内"
- path: research/experiments/w37-a17-trade-round17-20261226/root/a17long_n4_rep46.json
  role: certificate
  note: "n2=4 rep{4,6}: INFEASIBLE80.30s,conflicts709,branches41147"
- path: research/experiments/w37-a17-trade-round17-20261226/root/a17long_n5_rep26.json
  role: certificate
  note: "n2=5 rep{2,6}: INFEASIBLE108.10s,conflicts94,branches21815"
- path: research/experiments/w37-a17-trade-round17-20261226/root/a17long_n5_rep46.json
  role: certificate
  note: "n2=5 rep{4,6}: INFEASIBLE210.81s,conflicts451,branches54025"
- path: research/experiments/w37-a17-trade-round17-20261226/root/a17_n2_1.log
  role: log
  note: "n2=1独立pilot:5 reps全INFEASIBLE0.09–0.11秒0conflicts0branches"
- path: research/experiments/w37-a17-trade-round17-20261226/root/run_one_a17.py
  role: solver
  note: "1 case再現スクリプト:全400-line P,N binary、sizes17、kp=kn Int0..2、bool z↔kp=2、sumz=n2、fix P0=P1=Nr1=Nr2=1"
- path: research/experiments/w37-a17-trade-round17-20261226/README.md
  role: source
  note: "worker独立compact pattern reduction A–E×5reps=25全INFEASIBLE、normalization再監査、root direct model照合、限界"
- path: research/experiments/w37-a17-trade-round17-20261226/REPORT.md
  role: source
  note: "worker最終報告:Gamma次数パターンA–E、compact model、direct normalized再実装、CaDiCaL CNF n2=1、scope"
- path: research/experiments/w37-a17-trade-round17-20261226/output/compact_results.json
  role: certificate
  note: "独立compact pattern25/25 INFEASIBLE wall0.335–5.062s,0–204 conflicts,no timeout,all_infeasible true"
- path: research/experiments/w37-a17-trade-round17-20261226/output/direct/n1_23.json
  role: certificate
  note: "worker独立direct normalized n2=1 rep23 INFEASIBLE0.169–0.425s;他n1_24/26/27/46も同結果"
- path: research/experiments/w37-a17-trade-round17-20261226/output/cnf/n1_24.json
  role: certificate
  note: "独立PySAT CaDiCaL153 direct normalized CNF n2=1 UNSAT3.3–6.2s,45944vars/181271clauses; n1_26/27/46/pilot23も同結果"
scope: "OR-Tools CP-SAT9.15によるroot direct normalized25/25 INFEASIBLE＋worker独立compact pattern reduction25/25 INFEASIBLE、worker direct n2=1再現・独立CaDiCaL153 n2=1 UNSAT。DRAT/独立proof checkerなし。round9 partial a17 CP-SAT UNSATと合わせたa17不在はsolver exactnessとH8 normalized reductionのsoundnessに依存するcomputational結果。round18 K3457のa18消去と合わせcomputational下界a≥19。厳密組合せ下界a≥15は不変。a19..23未探索、新2cover/Y0非存在は意味しない。"
evidence: |
  **(1) 対象と必須条件**
  K3390/round9よりa≤23でk_p∈{0,1,2}、a=17ではk_p=2な点の数n2≤5。
  partial-spread型n2=0（k≤1）のa17はround9で既にCP-SAT INFEASIBLE。
  よって残るnonpartial a17はn2∈{1,2,3,4,5}。任意tradeはP=A,R=Nとも
  17直線、互いに素、各点k_p=Σ_{l∋p}P_l=Σ_{l∋p}N_l∈{0,1,2}。

  **(2) H8 symplectic対称性による全数正規化**
  Round16 tracked `w37-trade-small-round16.../output/symmetry_orbits.json`の
  明示8 transvection subgroup H8≤Sp(4,7)（canonical quotient geometry line indices）:
  - ordered intersecting A-line pair `(p;a1,a2)` orbitsはsize22,400の単一orbit。
    総ordered adjacent pairs=400 lines×56 neighbors=22,400なので全数推移的。
  - local configurations `(p,a1,a2,{r1,r2})`（pを通る異なるa1,a2と、残り6本から
    unordered R pairを選ぶ）総数400×8×7×15=336,000。H8はこれをsize67,200の
    **5 orbits**に分割し、p0=intersection(line0,line1)でa1=line0,a2=line1と
    正規化したときのR-pair代表は
    **{2,3},{2,4},{2,6},{2,7},{4,6}**（全15通りを被覆）。
  よって任意nonpartial a17 tradeは、そのk2点p0・A pair・R pairをH8移送で
  `P0=P1=1`, `N_{r0}=N_{r1}=1`（rpair上記5代表のどれか）に正規化可能。
  これは拡張可能trade等の追加仮定でなく、全a17 tradeに対する対称性WLOG。

  **(3) 全400-line直接モデル（root独立）**
  binary P_l,N_l（l=0..399）、
  - `ΣP=17`, `ΣN=17`、各l `P_l+N_l≤1`。
  - 各点pで IntVar kp,kn∈[0,2]、`kp=Σ_{l∋p}P_l`, `kn=Σ_{l∋p}N_l`, `kp=kn`。
  - Bool z_p: `kp≤1+z_p`, `kp≥2z_p` ⇔ `z_p=1 iff kp=2`。`Σ_p z_p=n2`。
  - normalization `P0=P1=1`, `N_{r0}=N_{r1}=1`。
  線形/整数制約のみで全400直線を含み、partialや拡張可能性を仮定しない。
  `(n2,Rpair)`は5×5=25ケースで全数。

  **(4) 25/25 INFEASIBLE（timeoutなし）**
  OR-Tools CP-SAT9.15。最初8workers×45秒/ケースで21件negative、残4件timeout。
  残4件は4workers×300秒上限で並列実行し全て上限前にINFEASIBLE完走:
  ```
    n2  Rpair       status       wall_s   conflicts  branches
    1   23/24/26/27/46  5×INFEAS   0.09–0.11     0          0
    2   23/24/26/27/46  5×INFEAS   0.14–0.22     0          0
    3   23           INFEASIBLE    14.47       114      17513
    3   24           INFEASIBLE    10.29       115      14473
    3   26           INFEASIBLE     6.11        31      17394
    3   27           INFEASIBLE    14.47        94      10945
    3   46           INFEASIBLE     2.11        13       4506
    4   23           INFEASIBLE    32.02       251      81154
    4   24           INFEASIBLE    14.55        49      26717
    4   26           INFEASIBLE   163.31       168      41616
    4   27           INFEASIBLE    19.71        78      15592
    4   46           INFEASIBLE    80.30       709      41147
    5   23           INFEASIBLE    24.63        91      17280
    5   24           INFEASIBLE    11.69        53      11217
    5   26           INFEASIBLE   108.10        94      21815
    5   27           INFEASIBLE    21.91        98      14902
    5   46           INFEASIBLE   210.81       451      54025
  ```
  （短時間runのwall/conflictsは`a17_normalized_all.json`、長時間4件は
  `a17long_*.json`。n2=4,5の一部はworkers数違いでconflicts数が異なる。）
  全25でstatus INFEASIBLE、solution0、timeout/UNKNOWN0。

  **(5) 帰結・限界**
  Round9 partial a17 UNSAT＋本項nonpartial n2=1..5全滅 ⇒ **a=17 trade不存在
  （有限計算・CP-SAT status）**。K3437のa16不存在と合わせ、
  **一般下界a≥18（computational）**。厳密組合せ下界a≥15は不変。
  partial-spread型はK3390のa≥20computationalのまま。
  未決一般a18..23、partial a20..23。a18未探索。
  **(round18追記)** K3457がa18 direct40/40・compact75/75 INFEASIBLE。
  a17不存在と合わせ **computational一般下界a≥19**、未決一般a19..23、
  partial a20..23、厳密a≥15不変。
  DRAT等の独立proof checker出力はなく、a17不在はCP-SAT完全性と
  H8 reductionのsoundnessに依存。新2cover・固定Y0の非存在ではない。
  **(6) worker独立compact reductionとcross-check**
  worker a17-tradeは正規化p0=0,A={line0,line1}の下で4固定直線
  (line0,line1,r1,r2)のGamma次数が{1,2}⁴かつsum≤5に入ることを
  GQ no-triangle/edge不等式から5パターンA–Eに分類し、Rpair5 repsと
  交差した25 compact casesを独立構築。OR-Tools CP-SAT **25/25 INFEASIBLE**、
  wall0.335–5.062秒、conflicts0–204、timeout0。
  加えて独立direct normalized再実装がn2=1全5 INFEASIBLE0.169–0.425秒、
  独立PySAT CaDiCaL153 CNFがn2=1全5 UNSAT3.308–6.182秒
  （45,944vars/181,271clauses）。`--no-edge` encodingでもA/B/D_23不成立。
  normalization orbit certificate（22,400 ordered adjacent pairs、5×67,200
  local configs）も独立再実行。Root direct25件とworker compact25件は全一致、
  root slow4件のstatus値をworkerがroot出力から照合。DRAT外部検証なし。
---

## 要約

W(3,7)のa=17 incidence tradeについて、H8 symplectic対称性で任意のtradeを
`P={line0,line1}+…`, R-pair5代表の25通りへ正規化し、全400直線を含む直接モデルを
OR-Tools CP-SATで全数検査しました。**nonpartial n2=1..5 ×5 R-pair=25/25ケースが
INFEASIBLE**（21件は45秒以内、残るn2=4/5のrep26,46は80.3–210.8秒で300秒上限前に
完走、timeout0）。round9のpartial a17 UNSATと合わせ**a=17 trade不存在
（有限計算）**。round18 K3457のa18消去と合わせ一般下界は**a≥19 computational**
へ前進しました。厳密下界a≥15は不変、未決は一般a19..23・partial a20..23です。CP-SAT status依存でDRAT証明なし、
新2cover・固定Y0の非存在は意味しません。
