---
id: K3478
title: "a=21 incidence trade nonpartial: 一般化compact Gamma-degree/class-count CP-SATが126 patterns×5 H8 reps=630/630 INFEASIBLE（solve0.169–34.146秒、driver wall1223.04秒、audit/regression合格）→a21 nonpartial不存在conditional computational・nonpartial下界a≥22 conditional。Partial-spread a20/a21ともOPENのためgeneral all-trade下界はa≥20のまま（round25 K3485 capstone: general a≥24・partial a≥24・nonpartial a≥24・minimum trade volume exactly24 conditional computational、strict a≥15不変）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all630 compact normalized a21 nonpartial trade cases infeasible
- a21 nonpartial trades excluded conditional computationally
- conditional nonpartial trade lower bound a>=22 with partial a20/a21 open
relations:
- type: depends_on
  target: K3476
  note: "round21 a20 nonpartial70×5=350負の一般化をa21へ。a21はOTHER19,maxdegree6,edgesum7,S4..9→126patterns×5=630負。a20と合わせconditional nonpartial下界a≥22"
- type: depends_on
  target: K3390
  note: "a≤23 k≤2、a21 nonpartial n2≤18 tracked pattern_bounds。partial a20/a21 n2=0はround9 UNKNOWNのままopen"
- type: related
  target: K3458
  note: "同じround22の独立進展: CEGAR8新explicitは全て既知orbit・Aut4/16、quadrics242050 forms候補0。trade下界前進は非対称2cover/Y0非存在を意味しない"
artifacts:
- path: research/experiments/w37-a21-trade-round22-20261227/README.md
  role: source
  note: "a21 compact完全負要約:126patterns×630、audit/regression/protocol、timings、scope"
- path: research/experiments/w37-a21-trade-round22-20261227/REPORT.md
  role: source
  note: "詳細報告:一般化還元、全630集計、boxed run、限界"
- path: research/experiments/w37-a21-trade-round22-20261227/output/results_summary.json
  role: certificate
  note: "集約:630/630 INFEASIBLE、summary_matches_raw true errors[] extra_json[]、driver_total_wall_s1223.04、conditional nonpartial a≥22/general a≥20"
- path: research/experiments/w37-a21-trade-round22-20261227/output/a21/cpsat/c120_w1_p16_summary.json
  role: certificate
  note: "630 cases全INFEASIBLE、driver tag c120_w1_p16、FOUND0"
- path: research/experiments/w37-a21-trade-round22-20261227/output/a21/audit_compact.json
  role: certificate
  note: "a21 audit pass:126patterns Sdist4:1,5:4,6:10,7:20,8:35,9:56、maxentry6,maxpair7、1260 class checks、630/630 geometry"
- path: research/experiments/w37-a21-trade-round22-20261227/output/a21/report_tables.txt
  role: data
  note: "worker集計表"
- path: research/experiments/w37-a21-trade-round22-20261227/output/a21/boxed_c120_w1_p16_summary.json
  role: log
  note: "boxed elapsed1227.11秒、driver正常終了return0、killed false、全630完了"
- path: research/experiments/w37-a21-trade-round22-20261227/output/regression_tracked_a18_a19.json
  role: verifier
  note: "a18 75/75・a19 175/175回帰完全一致"
- path: research/experiments/w37-a21-trade-round22-20261227/structure.py
  role: verifier
  note: "一般化a21 structure: OTHER19,MAXDEG6,EDGESUM7,Smax9,class count一般式"
- path: research/experiments/w37-a21-trade-round22-20261227/pattern_model.py
  role: solver
  note: "一般化compact CP-SAT、a21 n2≤18 fixedせず"
scope: "a21 nonpartial n2=1..18 compact CP-SAT630/630 INFEASIBLEはH8正規化・tracked k≤2/n2≤18 bounds・一般Gamma-degree/class-count必要条件還元・audit・CP-SAT exactnessに依存。Direct full400 a21未実行、DRAT/独立SAT engineなし。Partial a20/a21はround9 UNKNOWNのままOPEN。よってnonpartial下界a≥22 conditionalのみ、general all-trade computational下界はa≥20のまま。厳密組合せ下界a≥15不変。新2cover/Y0非存在は意味しない。"
evidence: |
  **(1) a21一般化とaudit/回帰**
  Round21 a20 compact scriptsをそのままa21へ。a≤23 k≤2、H8 normalization同じ。
  固定4直線Gamma次数positive、各次数≤a−15=6、隣接same-side和≤a−14=7、
  S=r0+r1d+s1+s2∈[4,a−12]=[4,9]。Class counts:
  ```
    Pc: a0=r0−1, a1=r1d−1, r1=6+s1, r2=6+s2, none=a−12−S
    Nc: a0=6+r0, a1=6+r1d, r1=s1−1, r2=s2−1, none=a−12−S
    OTHER=a−2=19
  ```
  a21 patterns **126**（Sdist S4:1,S5:4,S6:10,S7:20,S8:35,S9:56）
  × reps{23,24,26,27,46} =**630 cases**。S=9境界none=0の56 patternsを
  両side許容。Fresh audit PASS: brute degree tuples=derived126、max entry6、
  max pair sum7、1260 class-count checks、630/630 geometry universes
  （nP/nN98..392 shared49..392,vars603..1184,constraints3731..24743）。
  a18/a19回帰75/75・175/175でpatterns/counts/universes/geometry完全一致。
  common sha256 trackedと一致。Tracking済みround21 a21 auditともfield一致。

  **(2) Compact CP-SAT 630/630 INFEASIBLE**
  必要制約: equal point incidence & k≤2 all400、x_p↔k_p=2、exact class
  counts/totals、shared candidate disjoint、selected Gamma degree≤a−15=6、
  fixed-line degrees exact、adjacent same-side degree sum≤a−14=7、
  n2=Σx_p≤18（tracked pattern_bounds max18、n2固定せず）。
  OR-Tools CP-SAT9.15.6755、tag `c120_w1_p16`、16 parallel×1worker、
  internal120秒、seed2026122620。Driverはtimebox/boxing完了。
  - **630/630 INFEASIBLE、FOUND/FEASIBLE/OPTIMAL/UNKNOWN/timeout/anomaly0**
  - summary_matches_raw true、errors[]、extra_json[]、protocol metadata
    630/630 raw一致。各rep126/126、各pattern全5 reps負。
  - **driver wall1223.04秒（20.38分）**、boxed elapsed1227.11秒（20.45分）、
    normal return0・killなし・grace0、完了03:04:47。
  - solve_s min0.169/max34.146/median2.683/sum3049.539秒
  - build_s 0.222–15.634 median1.641 sum1209.319
  - worker wall_s0.395–41.546 median4.668 sum4264.942
  - driver process wall incl startup/import7.00–80.43 median26.49
  - conflicts max1306 median2 sum84,189、branches max31,349 sum2,456,109
  - slowest D2311_26 solve34.146(wall40.270)、D1111_23 33.715、
    D2221_23 32.668、D2131_27 31.287、D1111_27 31.233秒。
  初回共通 bug修正済みtracked scriptを使用、smoke a21 D1111_23も正常記録。
  Host sharedでimport/process wall inflateされたがdriver完走。Single exact
  solver engineでDRAT/独立SAT engine crosscheckなし。

  **(3) 下界とpartial a20/a21 OPEN**
  Tracked round21 a20 nonpartial350/350負＋本項a21 nonpartial630/630負
  ⇒ **a20・a21 nonpartial不存在conditional computational→nonpartial下界
  a≥22 conditional**。ただしpartial-spread a20/a21 n2=0はtracked round9
  partial_a20/partialL_a20・partial_a21/partialL_a21全てUNKNOWN90/180秒で
  OPENのまま（本項未実行）。よって
  **general all-trades computational lower boundはa≥20のまま**。
  Open: partial a20,a21,a22,a23およびnonpartial a22,a23。厳密a≥15不変。
  a22/a23 compact未実行、direct full400 a21未実行。新2cover/Y0非存在を
  意味しない。
---

## 要約

a20 compact還元をa21へ適用し、**126 patterns×5 reps=630/630 INFEASIBLE**
（solve最大34.146秒、driver wall1223.04秒、完了20.45分、timeout/FOUND0）。
独立audit・a18/a19回帰・630 raw protocol metadata全合格。これでa20 nonpartial
350負と合わせ **a21 nonpartialがconditional computationalに不存在**、
**nonpartial下界a≥22 conditional**へ前進しました。ただしpartial-spread a20/a21は
round9 UNKNOWNでOPENのため、**全trade general下界はa≥20のまま**です。
Direct full400 a21・DRAT・a22/a23は未実施で、新2cover/Y0非存在は意味しません。
