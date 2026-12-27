---
id: K3480
title: "a=22 incidence trade nonpartial: 一般化compact CP-SATが210 patterns×5 H8 reps=1050/1050 INFEASIBLE（persistent16-process poolで初回508.33秒・1049 INF+1 UNKNOWN、唯一D1111_23をw4/600秒で84.508秒INFEASIBLEに解決）→a22 nonpartial不存在conditional computational・nonpartial下界a≥23 conditional。Partial a20..22はOPENのためgeneral all-trade下界はa≥20のまま（round25 K3517 capstone: general a≥24・partial a≥24・nonpartial a≥24・minimum trade volume exactly24 conditional computational、strict a≥15不変）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all1050 compact normalized a22 nonpartial trade cases infeasible
- a22 nonpartial trades excluded conditional computationally
- conditional nonpartial trade lower bound a>=23
- persistent multiprocessing CP-SAT pool amortizes OR-Tools import
relations:
- type: depends_on
  target: K3478
  note: "round22 a21 nonpartial126×5=630負の一般化をa22へ。a22はOTHER20,maxdegree7,edgesum8,S4..10→210patterns×5=1050負。a21と合わせconditional nonpartial下界a≥23"
- type: depends_on
  target: K3390
  note: "a≤23 k≤2、a22 nonpartial n2≤22 tracked pattern_bounds。partial a20/21/22 n2=0はround9 UNKNOWNのままopen"
- type: related
  target: K3476
  note: "a20 partial-spreadは強WLOG正規化後CP-SATもUNKNOWNのまま。general all-trade下界a≥20を止めているのはpartial a20..22"
artifacts:
- path: research/experiments/w37-a22-trade-round23-20261227/README.md
  role: source
  note: "a22 persistent pool完全負要約:初回1049INF+1UNKNOWN D1111_23、retry c600_w4_p4 INF84.508秒、pool wall508.33+112.19、audit/regression/protocol、限界"
- path: research/experiments/w37-a22-trade-round23-20261227/run_pooled.py
  role: solver
  note: "16 persistent spawn worker pool: OR-Tools import/geometry load一度だけ、case毎fresh CpModel/CpSolver w1/120秒"
- path: research/experiments/w37-a22-trade-round23-20261227/output/a22/audit_compact.json
  role: certificate
  note: "a22 fresh audit PASS:210patterns Sdist4:1,5:4,6:10,7:20,8:35,9:56,10:84、maxentry7,maxpair8、S10 boundary84、1050/1050 geometry、wall9.49秒"
- path: research/experiments/w37-a22-trade-round23-20261227/output/regression_tracked_a18_a19.json
  role: verifier
  note: "tracked a18 75/75・a19 175/175 regression exact、wall3.19秒"
- path: research/experiments/w37-a22-trade-round23-20261227/output/a22/retry/attempt1/D1111_23.json
  role: log
  note: "primary c120_w1_p16唯一UNKNOWN: solve119.976秒・build1.752・wall121.734・conflicts670・branches28459・internal120。FOUND false"
- path: research/experiments/w37-a22-trade-round23-20261227/output/a22/cpsat/c600_w4_p4_summary.json
  role: certificate
  note: "retry tag c600_w4_p4 n1全INFEASIBLE、pool wall112.19秒"
- path: research/experiments/w37-a22-trade-round23-20261227/output/a22/cpsat/c600_w4_p4/D1111_23.json
  role: certificate
  note: "D1111_23 w4/600秒 INFEASIBLE solve84.508秒・wall87.093・conflicts549・branches38532・seed2026122620"
- path: research/experiments/w37-a22-trade-round23-20261227/output/results_summary.json
  role: certificate
  note: "最終worker集約（finalize後）:全1050 resolved INFEASIBLE、初回/retry/audit/protocol/scope"
- path: research/experiments/w37-a22-trade-round23-20261227/structure.py
  role: verifier
  note: "一般化a22 structure OTHER20,MAXDEG7,EDGESUM8,Smax10,class count一般式"
- path: research/experiments/w37-a22-trade-round23-20261227/pattern_model.py
  role: solver
  note: "一般化compact CP-SAT a22 n2≤22 fixedせず"
scope: "a22 nonpartial n2=1..22 compact CP-SATは初回c120_w1_p16で1049 INF+1 UNKNOWN、唯一D1111_23を同encodingのw4/600秒retryでINFEASIBLEに解決した二段構え。全1050 resolved INFEASIBLEはH8正規化・tracked k≤2/n2≤22 bounds・一般Gamma-degree/class-count必要条件還元・audit・CP-SAT exactnessに依存。Single exact solver engineでDRAT/独立SAT engine/direct full400 a22なし。Partial a20/a21/a22はOPEN。よってnonpartial下界a≥23 conditionalのみ、general all-trade computational下界はa≥20のまま。厳密a≥15不変。新2cover/Y0非存在は意味しない。"
evidence: |
  **(1) a22一般化とaudit/回帰**
  a≤23 k≤2、H8 normalization同じ。固定4直線Gamma次数positive、
  各≤a−15=7、隣接same-side和≤a−14=8、S∈[4,a−12]=[4,10]。
  ```
    Pc: a0=r0−1, a1=r1d−1, r1=6+s1, r2=6+s2, none=a−12−S
    Nc: a0=6+r0, a1=6+r1d, r1=s1−1, r2=s2−1, none=a−12−S
    OTHER=a−2=20
  ```
  a22 patterns **210**（Sdist S4:1,S5:4,S6:10,S7:20,S8:35,S9:56,S10:84）
  ×reps{23,24,26,27,46}=**1050 cases**。S10 none=0境界84 patterns両side許容。
  Fresh audit PASS: brute=derived210、max entry7/max pair sum8、1050/1050
  geometry universes、wall9.49秒。a18/a19回帰75/75・175/175 exact、wall3.19秒。
  Common/general scripts tracked round22 copiesとbyte-identical。

  **(2) Persistent16-process poolで初回508.33秒**
  従来driverはcase毎subprocessで毎回OR-Tools import (~20秒) していた。
  Round23 workerはmultiprocessing spawn pool16を実装、各workerはOR-Toolsと
  幾何を一度loadし、case毎にfresh CpModel/ctx/CpSolver（w1/internal120秒/
  seed2026122620/n2≤22固定せず）を作成。tag c120_w1_p16。
  - 1050ケース全scheduled、pool total wall **508.33秒（8.47分）**。
  - **1049 INFEASIBLE＋1 UNKNOWN**、FOUND/FEASIBLE/OPTIMAL/WORKER_ERROR0。
  - UNKNOWNは `D1111_23` のみ: solve119.976秒（internal120秒到達）、build1.752、
    wall121.734、conflicts670、branches28,459、process wall132.01秒。
  - 他1049のsolve max119.976秒・solve合計5,918.5秒。pilot24ケースは24/24
    INFEASIBLE total111.1秒、同じD1111_23はpilot w1/120秒で99.058秒INFEASIBLE。
  - a21 driver1223.04秒と比べ、1.67倍ケースを508秒で処理しpersistent poolが
    import overheadを大幅削減。

  **(3) 唯一UNKNOWNのretryで全1050解決**
  同encoding/seed/n2_upper=22のまま唯一D1111_23をworkers4・internal600秒で
  retry（tag c600_w4_p4）。 **INFEASIBLE solve84.508秒**、build2.578、
  wall87.093、conflicts549、branches38,532、pool wall112.19秒。
  初回のunresolvedは時間制限flakeで、モデルは充足不能。
  よって **1050/1050 resolved INFEASIBLE**（単一pass c120全INFではなく
  1049 c120 INF＋1 c600_w4 INF）。
  a20 350/350・a21 630/630・a22 1050/1050 ⇒ **a20・a21・a22 nonpartial
  不存在conditional computational→nonpartial下界a≥23 conditional**。

  **(4) 限界とgeneral下界**
  H8正規化/tracked k≤2/n2≤22/還元/audit/CP-SAT exactness依存。
  DRAT・独立SAT engine・direct full400 a22なし。Partial-spread a20,a21,a22
  n2=0はround9 UNKNOWNのままOPEN。よって **general all-trades computational
  lower boundはa≥20のまま**。Open partial a20..23・nonpartial a23。
  a23 solver未実行。厳密a≥15不変。新2cover/Y0非存在を意味しない。
---

## 要約

a22 nonpartialを一般化compact還元へ載せ、**210 patterns×5 reps=1050ケース**を
persistent16-worker poolで検査しました。初回は508.33秒で1049 INFEASIBLE＋
唯一D1111_23 UNKNOWN（120秒到達）。同モデルをw4/600秒で再実行し84.508秒で
INFEASIBLE、全1050解決です。独立audit210 patterns/1050 geometry・a18/a19回帰・
raw protocol合格。**a22 nonpartialはconditional computationalに不存在**、
a20/a21と合わせ **nonpartial下界a≥23 conditional**へ前進しました。
ただしpartial-spread a20..22はOPENなので **全trade一般下界はa≥20のまま**。
DRAT・direct full400 a22・a23は未実施で、新2cover/Y0非存在を意味しません。
