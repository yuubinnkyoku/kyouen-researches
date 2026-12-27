---
id: K3483
title: "a=23 incidence trade nonpartial: 一般化compact CP-SATが330 patterns×5 H8 reps=1650全解決INFEASIBLE（persistent16 pool初回1569.31秒・1649 INF+1 UNKNOWN D1111_23、同encoding w4/600秒retry90.505秒で解決）→a23 nonpartial不存在conditional computational・nonpartial下界a≥24 conditional（全nonpartial a<24消去、a24実例あり）。Partial a23はopenのためgeneral下界はK3484でa≥23 conditional（round25 K3485 capstone: general a≥24・partial a≥24・nonpartial a≥24・minimum trade volume exactly24 conditional computational、strict a≥15不変）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all1650 compact normalized a23 nonpartial trade cases infeasible
- a23 nonpartial trades excluded conditional computationally
- conditional nonpartial trade lower bound a>=24
relations:
- type: depends_on
  target: K3480
  note: "round23 a22 nonpartial210patterns×5=1050負の一般化をa23へ。a23は330patterns×5=1650。a≤23 nonpartial全消去→conditional nonpartial下界a≥24"
- type: depends_on
  target: K3390
  note: "a≤23 k≤2、a23 nonpartial n2≤26 tracked pattern_bounds。partial a23 n2=0はround9 UNKNOWNでopen"
- type: related
  target: K3484
  note: "round24 partial-spread a21/a22 exhaustive消去→general all-trade下界a≥23 conditional。a23 partialだけがa24未満の残る型"
artifacts:
- path: research/experiments/w37-a23-trade-round24-20261227/README.md
  role: source
  note: "a23完全負要約:330patterns、primary1649INF+1UNKNOWN D1111_23、retry c600_w4_p4 INF90.505秒、pool walls1569.31+97.74、audit/regression/independent checks、scope"
- path: research/experiments/w37-a23-trade-round24-20261227/REPORT.md
  role: source
  note: "詳細報告:一般化還元、persistent pool、raw/summary provenance、独立性checks、限界"
- path: research/experiments/w37-a23-trade-round24-20261227/output/results_summary.json
  role: certificate
  note: "最終集約:1650/1650 resolved INFEASIBLE、1649 primary+1 resolution、no FOUND/FEASIBLE/OPTIMAL/WORKER_ERROR"
- path: research/experiments/w37-a23-trade-round24-20261227/output/a23/audit_compact.json
  role: certificate
  note: "fresh audit PASS:330patterns Sdist4:1,5:4,6:10,7:20,8:35,9:56,10:84,11:120、maxentry8,maxpair9、120 boundary、3300 count checks、1650/1650 geometry、wall10.33秒"
- path: research/experiments/w37-a23-trade-round24-20261227/output/a23/cpsat/c120_w1_p16_summary.json
  role: certificate
  note: "primary1650 cases:1649 INFEASIBLE+1 UNKNOWN D1111_(2,3)、pool wall1569.31秒、n2≤26"
- path: research/experiments/w37-a23-trade-round24-20261227/output/a23/cpsat/c120_w1_p16/D1111_23.json
  role: log
  note: "sole UNKNOWN primary detail solve120.018秒/internal120、build1.609、wall121.632、conflicts1452、branches13060"
- path: research/experiments/w37-a23-trade-round24-20261227/output/a23/cpsat/c600_w4_p4/D1111_23.json
  role: certificate
  note: "same encoding/seed/n2upper26 retry w4/internal600: INFEASIBLE solve90.505秒、build1.366、wall91.877、conflicts1513、branches21461"
- path: research/experiments/w37-a23-trade-round24-20261227/output/a23/cpsat/c600_w4_p4_summary.json
  role: certificate
  note: "resolution1/1 INFEASIBLE pool wall97.74秒"
- path: research/experiments/w37-a23-trade-round24-20261227/output/independent_checks.json
  role: verifier
  note: "ok=true errors[] warnings[]: brute recompute/audit/regression/8 core scripts byte-identical to tracked round23/raw-summary metadata/16 pids/combined1649+1=1650"
- path: research/experiments/w37-a23-trade-round24-20261227/output/regression_tracked_a18_a19.json
  role: verifier
  note: "a18 75/75・a19 175/175 exact"
- path: research/experiments/w37-a23-trade-round24-20261227/run_pooled.py
  role: solver
  note: "persistent16 spawn pool、case毎fresh model w1/internal120/seed2026122620/n2upper26"
- path: research/experiments/w37-a23-trade-round24-20261227/structure.py
  role: verifier
  note: "一般化a23 structure OTHER21,MAXDEG8,EDGESUM9,Smax11,class count一般式"
scope: "a23 nonpartial n2=1..26 compact CP-SATは二段構え: primary c120_w1_p16で1649 INF+1 UNKNOWN D1111_23、同一encoding/seed/n2upper26のretry c600_w4_p4 w4/600秒でINFEASIBLE solve90.505秒→全1650 resolved。H8正規化・tracked k≤2/n2≤26 bounds・一般Gamma-degree/class-count必要条件還元・audit・CP-SAT exactnessに依存。Single exact solver engineでDRAT/独立SAT engine/direct full400 a23なし。Partial a23はOPEN。nonpartial下界a≥24 conditionalのみ、general all-trade下界はK3484のpartial a21/a22消去と合わせa≥23 conditional。厳密a≥15不変。新2cover/Y0非存在は意味しない。"
evidence: |
  **(1) a23一般化とaudit**
  a≤23 k_p≤2、H8正規化同じ。固定4直線Gamma次数positive、
  各≤a−15=8、隣接same-side和≤a−14=9、S∈[4,a−12]=[4,11]。
  ```
    Pc: a0=r0−1, a1=r1d−1, r1=6+s1, r2=6+s2, none=a−12−S
    Nc: a0=6+r0, a1=6+r1d, r1=s1−1, r2=s2−1, none=a−12−S
    OTHER=a−2=21
  ```
  a23 patterns **330**（Sdist S4:1,S5:4,S6:10,S7:20,S8:35,S9:56,S10:84,S11:120）
  ×5 reps=**1650 cases**。S11 none=0境界120 patterns両side許容。
  Fresh audit PASS: brute=derived330、max entry8/max pair9、120 boundary、
  3300 class-count checks、1650/1650 geometry universes、wall10.33秒。
  a18/a19回帰75/75・175/175 exact。Core scripts tracked round23とbyte-identical。
  Independent checks ok=true errors[] warnings[]: brute recompute、audit/regression、
  8 core scripts hash、primary/resolution raw+summary row-level metadata、
  16 primary worker PIDs、resolution target、combined1649+1=1650、found0。

  **(2) Primary persistent pool:1649 INF+1 UNKNOWN**
  OR-Tools CP-SAT9.15.6755 tag c120_w1_p16、persistent16 spawn pool、
  case毎fresh CpModel/ctx/CpSolver w1/internal120秒/seed2026122620/n2≤26固定せず。
  - pool total wall **1569.31秒（26.16分）**、scheduled1650完了。
  - **1649 INFEASIBLE＋1 UNKNOWN**、FOUND/FEASIBLE/OPTIMAL/WORKER_ERROR/timebox0。
  - 16 worker PIDs各85–127 cases。Sole UNKNOWN `D1111` rep(2,3):
    solve120.018秒(internal limit)、build1.609、wall121.632、conflicts1,452、
    branches13,060。a22と同様のwall-limit flake。

  **(3) Resolution:全1650解決INFEASIBLE**
  同一encoding/seed/n2upper26のまま唯一D1111_23をtag c600_w4_p4
  （workers4/internal600秒）で再実行。 **INFEASIBLE solve90.505秒**、
  build1.366、wall91.877、conflicts1,513、branches21,461、pool wall97.74秒。
  よって **1649 primary INF＋1 resolution INF＝1650/1650 resolved INFEASIBLE**、
  0 unresolved、0 FOUND。単一passでなく二段構えcombined。
  Driver walls合計1569.31+97.74=1667.05秒（約27.78分）。

  **(4) 下界と限界**
  a20 350・a21 630・a22 1050・a23 1650全解決⇒
  **nonpartial trade a<24全消去conditional computational→nonpartial下界
  a≥24 conditional**（a24実例はtracked既知）。ただし全trade general下界は
  partial a23がOPENなのでa≥24にはならない。Round24 K3484がpartial a20/21/22を
  exhaustive computationalに消去したので **general all-trade下界a≥23 conditional**。
  未決はa24未満では**partial-spread a23のみ**（nonpartial a≤23 all excluded）、
  およびa24以上は本探索対象外。DRAT/独立SAT engine/direct full400 a23なし。
  厳密a≥15不変。新2cover/Y0非存在を意味しない。
  tracked `w37-a23-trade-round24-20261227`3.23MB scripts/reports/1650 raw/
  resolution/audit/regression/independent checks/finalize logs。
---

## 要約

a23 nonpartial compact還元 **330 patterns×5=1650ケース**をpersistent16 poolで
全数検査しました。Primaryは1569.31秒で **1649 INFEASIBLE＋1 UNKNOWN**
（D1111_23がw1/120秒に到達、conflicts1452）。同encoding/seedのままw4/600秒で
再実行し **90.505秒でINFEASIBLE**。よって **1650/1650 resolved INFEASIBLE**。
Fresh audit330patterns/1650geometry・a18/a19回帰・独立provenance/row checks合格。
これでa20–a23 nonpartial全消去 ⇒ **nonpartial下界a≥24 conditional**。
ただしpartial a23はOPENで、round24 K3484のpartial a20–22 exhaustive消去と
合わせた **general all-trade下界はa≥23 conditional**（a24未満で残るのはpartial a23
のみ）。DRAT・direct full400 a23なし、厳密a≥15不変、新2cover/Y0非存在は意味しません。
