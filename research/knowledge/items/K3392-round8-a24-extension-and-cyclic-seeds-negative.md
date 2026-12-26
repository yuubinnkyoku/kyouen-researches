---
id: K3392
title: "round8の構成探索は新coverなし: a24トレード両向きの最近接m4 seedから最小編集C0を作ると負荷欠損19–26点、defect-touching LNSは厳密INFEASIBLE・全352変数はUNKNOWN・局所探索最小E32–38でE0なし。巡回群H=<g>軌道シード28本は有効2cover0（最良defect14）、その最良seedはHamming≤40 toggles内に有効2coverなしをCP-SATがINFEASIBLE証明。a24トレードは未適用・未拡張"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no m4 cover found extending the explicit a24 trade sides
- defect-touching LNS around nearest m4 seed is exactly infeasible
- constrained tabu SA for a24 trade compatible m4 best energy32 34 36 38 no zero
- cyclic Sp(4,7) orbit seeds give no valid 2-cover among28 sampled generators
- best cyclic seed defect14 has no valid 2-cover within 40 line toggles
relations:
- type: depends_on
  target: K3390
  note: "round7/8の明示a24トレードA,Rをm4 coverへ適用するため、既知catalog最近接seed p5 idx116(R20/24)・p3_01 idx2024(A21/24)から最小編集C0を作成。m4拡張は本項で有界負、trade自体とa23探索はK3390"
- type: related
  target: K3350
  note: "K3350は既知対称2cover周囲のrepair距離壁。本項はSp(4,7)の巡回群軌道シードという別種の対称near-coverを生成し、最良defect14 seedからHamming≤40に有効2coverなしをCP-SATが完全判定。両者とも局所有界で大域非存在ではない"
- type: related
  target: K3351
  note: "K3351はm4局所探索がI2412トラップ。本項はa24両辺を強制したm4探索でもLNS厳密不能・大域UNKNOWN・E0なし。新しいm4 cover構成の難しさを別制約系で確認"
- type: related
  target: K3294
  note: "既知B疑似不変2cover≥8894の3 profilesだけ。巡回群シードは有効cover自体0でprofile分類不能、新profileなし。非対称/素な新2coverは依然未発見"
- type: related
  target: K3391
  note: "K3391二色同時探索も候補0。本項の巡回群seedは単一2coverを対称シードから構成しrepairで対称性を破る試みだが有効seed0。別系統の有界負"
artifacts:
- path: research/experiments/w37-a24-extension-round8-20261226/REPORT.md
  role: source
  note: "a24拡張のsetup・C0_A/C0_R・LNS CP-SAT・constrained tabu/SA・best残差・限界"
- path: research/experiments/w37-a24-extension-round8-20261226/lns_cpsat.py
  role: solver
  note: "target固定1/forbid固定0、欠損点に触れる線だけ自由にしたLNS exact m4 CP-SAT。小さな欠損近傍はINFEASIBLE、全352変数はUNKNOWN45秒"
- path: research/experiments/w37-a24-extension-round8-20261226/setup_data.json
  role: data
  note: "既知catalog最近接seedとC0_A(p3_01 idx2024由来,size200,loads3:19,4:362,5:19,E38)、C0_R(p5 idx116由来,size201,loads3:18,4:356,5:26,E44)のデータ"
- path: research/experiments/w37-cyclic-round8-20261226/README.md
  role: source
  note: "巡回群28 generatorsのorbit分割・HiGHS MILP defect表・defect14 seedの詳細・CP-SAT bounded repair・excess再求解・限界"
- path: research/experiments/w37-cyclic-round8-20261226/output/pilot_summary.json
  role: data
  note: "orders_seen、solve_status_counts(optimal11,skipped6,timeout11)、defect_hist_optimal{14:1,52:1,100:1,140:8}、new_profile_count0、disjoint_Y0_count0"
- path: research/experiments/w37-cyclic-round8-20261226/output/supplement_excess_resolves.json
  role: data
  note: "excess form再求解: 4件のorder21をdefect126最適と証明、order25 defect100再確認。defect≤16は唯一の14 seedのみ"
- path: research/experiments/w37-cyclic-round8-20261226/repair.py
  role: solver
  note: "最良defect14 seed S0からremovals/additions tで有効2coverへexact repair。t≤8とt≤20をINFEASIBLE証明"
scope: "round8の2つのヒューリスティック/有界探索。(a)a24トレード両向きを強制したm4 cover探索は最近接seed/C0 warm CP-SAT・限定LNS・局所tabu/SAの範囲。(b)Sp(4,7) cyclic subgroup28 sampleのorbit-invariant2coverシードと最良seed周囲のexact repair。非存在の一般証明ではなく、新m4/2cover/asymmetric/disjointは得ていない。"
evidence: |
  **(1) a24トレードをm4 coverへ拡張する試み**
  既知14,162 m4 catalogとの最大重なりは|C∩R|≤20/24（p5の5 cover）、
  |C∩A|≤21/24（p5 2,p3_01 5）。完全包含は両向き0。
  最近接seedから強制sideを満たすよう最小編集したnear-m4:
  ```
    orientation   seed                 C0 size  C0 loads            E=Σ(load−4)^2
    A target      p3_01 idx2024          200    {3:19,4:362,5:19}       38
    R target      p5 idx116              201    {3:18,4:356,5:26}       44
  ```
  C0_AはAを全て含みRを全て避ける。C0_RはRを全て含みAを避けるがsize201、
  1本除いた全候補はE48でexact m4なし。
  - CP-SAT LNS（A orientation、4workers）: target=1,forbid=0固定、自由変数を
    load-5点を通るselected69本＋load-3点を通るallowed66本に限定→4/4 trial
    **INFEASIBLE** 各≤0.01秒。全38欠損点に触れるselected98本＋allowed85本→
    3/3 **INFEASIBLE** 0.00秒。すなわち**欠損点に触れる線だけではrepair不能**で、
    どの両立coverも全欠損点を避ける線を少なくとも1本変更する必要がある。
  - 全可動352変数（selected176+unselected176）は45.04秒 **UNKNOWN**、incumbentなし。
  - constrained tabu/SA（size200固定、target⊂C、forbid∩C=∅、全保存出力を独立検証）:
    ```
      run          orient   iterations   best E   best loads
      SA seed1     A        3,000,000       38      {3:19,4:362,5:19}
      tabu seed11  A          250,000       34      {3:17,4:366,5:17}
      tabu seed12  A          250,000       36      {3:18,4:364,5:18}
      tabu seed21  R          250,000       36      {3:18,4:364,5:18}
      SA seed31    R        4,000,000       32      {3:16,4:368,5:16}
    ```
    全出力200相異なる直線・target24/24包含・forbid0/24。E0なし、最良残差は
    load3×16とload5×16。新m4カバーなしなのでswitch/split対象なし。
  - rootのwarm CP-SAT: seed hint/最小編集C0 hint各向き300秒16workers、
    forced constraints付きmax-overlap探索は全てUNKNOWN・incumbentなし。
    強制sideを満たすm4の不存在は証明されていない。

  **(2) 巡回群H=<g>軌道シード+exact bounded repair（単一2cover）**
  Sp(4,7)のtransvection2400個からrandom productsで28 generatorsを標本。
  6本はorbit長の部分和で100を作れずMILP前にskip。22本をHiGHS/scipy milp:
  orbit binaries x_o、size100、各点偏差d_p≥|load_p−2|のL1最小化、3秒/sample。
  - 11 optimal、11 time-limit。optimal defectヒストグラム `{14:1,52:1,100:1,140:8}`。
    excess form追加再求解はorder21の4本をdefect126 optimalと証明、order25の100を再確認。
  - **defect0のorbit union0、有効2-cover0**、よってprofile/new/asymmetric/disjoint all0。
    28本は小標本でcyclic subgroups全数ではない。見えたorders3,4,6,7,8,14,21,24,25,28,56。
  - 最良seed idx11: random pair transvections、order7、軌道 `{1:15,7:55}`（70軌道）、
    一意optimum defect14（primal=dual14）、size100、loads `{1:7,2:386,3:7}`、
    H不変、Y0重なり26、SHA256 sorted CSV
    `96c7844890b5ac104c6cb0324666eddfb16f30d8bdb7f6fea8c8eaf9b557d22c`。
    overloaded点O={32,119,185,209,275,348,365}、underloaded U={30,117,188,210,274,345,367}。
    t=1不可能は手解析。CP-SAT exact repair（400 binaries r_l removals,a_l additions、
    loads2、Σr=Σa=tを最小化）は **tmax=8（Hamming≤16）INFEASIBLE0.169秒**、
    **tmax=20（Hamming≤40）INFEASIBLE8.438秒**。よって最良cyclic seedの40 toggles以内に
    有効2-coverは存在しない。他defect52以上はrepair未実行。
  - これは最良seedの局所下限で、cyclic全体・一般2cover非存在の証明ではない。

  **(3) その他round8** 既知cover差の全高交差ペア分解・a24支持の剛性・第二a24はK3390(6)。
  a=23 partial/general CP-SAT600秒は両方UNKNOWN。AI Muse/DeepSeekは両方回答したが、
  提案の実行可能な一部は本項/K3390で検証し、新coverは得られなかった。
---

## 要約

round8は新しいm4/2coverを生まなかったが、境界を精密化した。a24トレード両向きに
ついて既知catalog最近接m4 seedから最小編集near-m4を作ると、欠損点に触れる線だけの
LNSは厳密INFEASIBLE、全352変数はUNKNOWN、制約付きtabu/SAも最小E32–38でE0なし。
巡回群H=<g>シードは28本中0本が有効2coverで最良defect14、そのseedからHamming≤40
togglesに有効2coverなしをCP-SATがINFEASIBLE証明した。いずれも非存在の一般証明ではなく、
a24トレードはまだどの既知m4にも適用されていない。

詳細は [a24 extension REPORT](../experiments/w37-a24-extension-round8-20261226/REPORT.md) と
[cyclic README](../experiments/w37-cyclic-round8-20261226/README.md)。
