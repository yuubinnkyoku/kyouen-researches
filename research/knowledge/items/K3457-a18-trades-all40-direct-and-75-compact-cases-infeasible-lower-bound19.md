---
id: K3457
title: "a=18 incidence tradeも完全消去computational: H8正規化direct全400-line CP-SAT 40/40 INFEASIBLE（hard2件212.88/232.32秒、全timeout0）＋独立compact Gamma次数pattern 15×5 reps=75/75 INFEASIBLE（≤13.909秒）。round9 partial a18既知UNSATと合わせa18不存在→一般下界a≥19 computational（厳密a≥15不変）。round19 K3473がa19 compact pattern175/175 INFEASIBLE→a19不存在conditional computational・一般下界a≥20 conditional（direct8/55のみ、open a20..23）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no incidence trade of volume18 in W(3,7)
- all a18 normalized nonpartial CP-SAT cases infeasible
- computational general trade lower bound a>=19
relations:
- type: depends_on
  target: K3445
  note: "round17 a17全25正規化ケースCP-SAT INFEASIBLE→a≥18comput。同一H8正規化・directモデルをa18へ拡張し40/40＋独立compact75/75負→a≥19computへ更新"
- type: depends_on
  target: K3390
  note: "a≤23でk≤2、a18はn2≤8（tracked pattern_bounds a18 allowed1..8）。partial a18 n2=0はround9 partial_a18既知INFEASIBLE35.306秒。本項はnonpartial n2=1..8を網羅"
- type: related
  target: K3446
  note: "同じround18のtrade下界a≥19computと対称2cover完全分類は独立。a18不存在は新2cover/Y0非存在を意味しない"
- type: related
  target: K3473
  note: "round19 compact a19 35 patterns×5 reps=175/175 INFEASIBLE（audit合格、direct8/55 partial）→conditional一般下界a≥20、open a20..23"
artifacts:
- path: research/experiments/w37-a18-trade-round18-20261226/output/results_summary.json
  role: certificate
  note: "全集約:direct40/40 final INFEASIBLE、compact75/75 INFEASIBLE、partial n2=0既知INF、conclusion general lower a>=19 computational"
- path: research/experiments/w37-a18-trade-round18-20261226/output/direct/quick45_w1_summary.json
  role: log
  note: "direct第1段w1/45s・並列8:40件中22 INFEASIBLE+18 UNKNOWN、FOUND0"
- path: research/experiments/w37-a18-trade-round18-20261226/output/direct/long240_w2_p6_summary.json
  role: log
  note: "UNKNOWN18件をw2/240s並列6:16 INFEASIBLE、残2 UNKNOWN n7r23,n8r23"
- path: research/experiments/w37-a18-trade-round18-20261226/output/direct/long420_w8_p2_summary.json
  role: certificate
  note: "残2件をw8/420s並列: n8r23 INFEASIBLE212.88秒conf234/br55090、n7r23 INFEASIBLE232.32秒conf294/br45701。よって40/40"
- path: research/experiments/w37-a18-trade-round18-20261226/output/cpsat/c120_w1_p4_summary.json
  role: certificate
  note: "独立compact Gamma-degree-patternモデル15patterns×5reps=75ケース全INFEASIBLE、solve_s0.178–13.909秒median.522、timeout0 FOUND0"
- path: research/experiments/w37-a18-trade-round18-20261226/run_one_a18.py
  role: solver
  note: "direct normalized full400-line CP-SATスクリプト: sizes18,disjoint,kp=kn Int0..2,z↔kp2,sumz=n2,P0=P1=N_r0=N_r1=1"
- path: research/experiments/w37-a18-trade-round18-20261226/structure18.py
  role: verifier
  note: "a18 compact pattern reduction:Gamma degree pattern derivation"
- path: research/experiments/w37-a18-trade-round18-20261226/pattern_model18.py
  role: solver
  note: "compact Gamma degree patterns {1,2,3}⁴ edge不等式/class countsのCP-SATモデル"
- path: research/experiments/w37-a18-trade-round18-20261226/run_compact_suite18.py
  role: solver
  note: "75 compact cases実行器"
scope: "OR-Tools CP-SAT9.15によるround18有限計算: direct full400-line normalized40/40 INFEASIBLE＋独立compact pattern75/75 INFEASIBLE。timeoutなし、FOUND0。DRAT/独立SAT solver crosscheckなし。a18不存在→a≥19computationalはH8 normalized reduction・tracked k≤2/n2≤8 bounds・CP-SAT完全性に依存。厳密組合せ下界a≥15は不変。round19 K3473のcompact a19全175負によりconditional一般下界a≥20（direct全数未確認）、open a20..23。新2cover/Y0非存在は意味しない。"
evidence: |
  **(1) a18の必須条件と正規化**
  K3390/round9よりa≤23でk_p≤2。tracked
  `w37-trade-round9-20261226/output/pattern_bounds.json`のa18は
  allowed_n2_nonpartial=[1,2,3,4,5,6,7,8]、max_n2=8。partial-spread型
  n2=0はround9 `partial_a18`として既にCP-SAT INFEASIBLE35.306秒。
  残るnonpartial a18はn2∈1..8。H8 symplectic symmetric certificateは
  round16/17 tracked `w37-a17-trade.../output/symmetry_orbits.json`と同一:
  ordered intersecting A pairは単一orbit22,400、local configs336,000は
  size67,200の5 orbits、R-pair reps {2,3},{2,4},{2,6},{2,7},{4,6}。
  よって任意tradeを `P0=P1=1`, `N_{r0}=N_{r1}=1`へWLOG正規化可能。

  **(2) Direct full400-line CP-SAT: 40/40 INFEASIBLE, timeout0**
  モデル: 全400直線binary P_l,N_l、ΣP=ΣN=18、P_l+N_l≤1、
  normalization P0=P1=N_{r0}=N_{r1}=1、各点IntVar kp,kn∈[0,2]が
  P/N incidence sumsに等しくkp=kn、Bool z_pでkp≤1+z_pかつkp≥2z_p
  （z=1 iff kp=2）、Σz=n2。n2=1..8 ×5 reps=40ケース。追加の
  fiber-zero制約なし、全解を含む。
  ```
    stage            per-case limit  workers  parallel  result
    quick45_w1       45s              1        8         22 INFEASIBLE +18 UNKNOWN
    long240_w2_p6    240s             2        6         16 INFEASIBLE +2 UNKNOWN
    long420_w8_p2    420s             8        2         2 INFEASIBLE
    合計                                                  40/40 INFEASIBLE, FOUND0, UNKNOWN0
  ```
  Direct wall range0.25–232.32秒、median37.605秒、sum2423.9秒。
  最長: n7_r23 INFEASIBLE232.32秒(conflicts294,branches45,701)、
  n8_r23 INFEASIBLE212.88秒(conf234,br55,090)、n7_r26 201.51秒、
  n7_r27 154.06秒、n5_r24 125.59秒、n4_r27 124.49秒。いずれも
  設定420秒上限前に完走。全40でFOUNDなし・残UNKNOWN0。

  **(3) 独立compact Gamma-degree-pattern CP-SAT: 75/75 INFEASIBLE**
  workerが別に、正規化tradeの4固定直線周りのGamma次数パターンを導出。
  r∈{1,2,3}、和≤6、隣接same-side辺 r_u+r_v≤4、exact class countsを
  満たす15 patterns（D1111等）×5 H8 reps=75 compact cases。
  n2≤8はモデル内制約でn2固定なし。OR-Tools CP-SATで
  **75/75 INFEASIBLE、FOUND0、timeout0**。solve_s min0.178/max13.909/
  median0.522/sum123.05秒。direct40件とは異なるencoding/reductionで
  全件一致し、compact側は非常に速く閉じた。両者ともOR-Tools CP-SATで
  独立SAT engine crosscheckは未実施、DRAT外部検証なし。

  **(4) 帰結・限界**
  round9 partial a18 INF＋本項nonpartial a18全40/75負 ⇒ **a=18 trade
  不存在（有限計算・CP-SAT status）**。K3445 a17不存在・K3437 a16不存在と
  合わせ **一般下界a≥19 computational**。厳密組合せ下界a≥15は不変。
  Partial-spread型はround9でa15..19 INFなのでpartial openはa20..23のみ。
  未決一般 **a19..23**。a19未探索。新2cover・固定Y0の非存在は意味しない。
  **(round19追記)** K3473 compact a19全35patterns×5reps=175/175 INFEASIBLE、partial a19既知UNSAT→a19不存在conditional computational、**一般下界a≥20 conditional computational**。Direct full400は8/55 INFのみで独立全数確認なし、厳密a≥15不変、open a20..23。
---

## 要約

W(3,7)のa=18 incidence tradeについて、H8対称性で任意tradeを
n2=1..8×R-pair5代表=40通りへ正規化し、全400直線を含むdirect CP-SATモデルが
**40/40 INFEASIBLE**（最長232.32秒、全件420秒上限内、timeout0）。
独立なGamma-degree-pattern compactモデルも**75/75 INFEASIBLE**（最大13.909秒）
で一致しました。round9 partial a18 UNSATと合わせ**a18 trade不存在computational**、
一般下界は**a≥19 computational**。round19 K3473のcompact a19全175負で**a≥20 conditional computational**へ更新（厳密a≥15不変）。open一般a20..23、
partial a20..23。新2cover・固定Y0の非存在を意味しません。
