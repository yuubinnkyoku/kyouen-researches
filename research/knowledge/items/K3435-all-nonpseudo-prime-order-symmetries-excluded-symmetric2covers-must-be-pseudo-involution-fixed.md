---
id: K3435
title: "PGSp(4,7)全素数位数2,3,5,7の非pseudo共役類を不変2coverについて排除（solver-reported）: inner order5 {5:80}・order7 unipotent4類はCP-SAT+HiGHS両方INFEASIBLE、outer split involution2実装CP-SAT負・nonsplit root CP-SAT INFEASIBLE。非自明stabilizerを持つ2coverはpseudo-involution B固定族に限る。PGSp/PSp指数2のouter対称まで検査。round17 K3446がB固定族全10080を既知orbitと確定→全対称2cover=既知pseudo orbit、新2coverは必ず非対称"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all non-pseudo prime-order stabilizers of 2-covers excluded
- order5 and unipotent order7 invariant2covers do not exist
- outer split and nonsplit PGSp projective involutions do not fix a 2-cover
- any symmetric2cover belongs to pseudo-involution-fixed family
relations:
- type: depends_on
  target: K3431
  note: "round15でinner split reflection Rとdiagonal order3/6を排除。本項はorder5、order7 unipotent全類、outer PGSp involution split/nonsplitを追加し全非pseudo素数位数類を網羅"
- type: related
  target: K3294
  note: "pseudo-involution B固定2coversは実在。round7は≥8894（旧1428含む）だったがK3446で完全census10080・全件既知pseudo orbit移送と確定"
- type: related
  target: K3446
  note: "round17でB固定cube000を2800にexhaustし総数10080、明示normalizer N_Sp(<B>) order5376の旧1428 orbit closureも10080で完全一致。本項の非pseudo全負と合わせ非自明stabilizerを持つ2coverは全て既知pseudo orbit内"
- type: related
  target: K3293
  note: "Y0-disjoint2coverはtrivial stabilizer。本項の対称類排除と合わせるとY0-disjoint解が存在するなら非対称でなければならない。非存在は未証明"
- type: related
  target: K3430
  note: "整数tradeラティスは既知差分spanで飽和。対称2coverのstabilizer分類と合わせ、新2coverは非対称/非自明でない限りB固定族内に限られる"
- type: related
  target: K3427
  note: "round14のorder3/6対角INFEASIBLE・order2 R UNKNOWNを、round15 K3431のR負と本項のorder5/7/outer負で完成"
artifacts:
- path: research/experiments/w37-nondiag-sym-round16-20261226/README.md
  role: source
  note: "round16非対角/outer対称探索要約:素数位数還元、order5/7とouter2類全負、HiGHS/CP-SAT証拠、sanity control"
- path: research/experiments/w37-nondiag-sym-round16-20261226/REPORT.md
  role: source
  note: "詳細:非対角共役類構成、order5/7 Jordan型、outer split/nonsplit分類、17,000乱積profile、solver結果、限界"
- path: research/experiments/w37-nondiag-sym-round16-20261226/classes_probe.json
  role: certificate
  note: "inner order5 companionとunipotent[211],[22]square/nonsquare,[4]の明示行列・orders・orbit sizes"
- path: research/experiments/w37-nondiag-sym-round16-20261226/cpsat_15s.json
  role: certificate
  note: "order5 INFEASIBLE0.059s, unipotent reps全INFEASIBLE、orbit vars58..80"
- path: research/experiments/w37-nondiag-sym-round16-20261226/highs_classes.json
  role: certificate
  note: "独立HiGHS1.12 MILPでorder5・unipotent4類すべてscipy_status2 INFEASIBLE、各≤1.4s、witness0"
- path: research/experiments/w37-nondiag-sym-round16-20261226/outer_classification.json
  role: certificate
  note: "outer PGSp projective involutionsのfull classification: split1類(g0=diag(1,1,6,6), M1=2g0, M2はexplicit Sp conjugator hでM1に共役), nonsplit1類(M3=diag(A,A),A²=3I)。scalar multiples確認"
- path: research/experiments/w37-nondiag-sym-round16-20261226/cpsat_reduced_outer.json
  role: certificate
  note: "worker独立 reduced outer CP-SAT: split M1 INFEASIBLE95.091秒(404061conf), M2 INFEASIBLE122.584秒(494454conf); nonsplit M3はUNKNOWN timeout150.193秒(821208conf,0sol)。M3負はrootの別200行模型CP-SATのみ"
- path: research/experiments/w37-nondiag-sym-round16-20261226/sanity_baseline.json
  role: log
  note: "同じorbit CP-SAT modelがB_pseudoで有効2coverを発見する陽性対照、非vacuous確認"
- path: research/experiments/w37-nondiag-sym-round16-20261226/root/prime57_all15.json
  role: certificate
  note: "root独立:30,000 transvection乱積由来15 partitions（order5/25/7/14/21/28/42/56）全てCP-SAT INFEASIBLE≤0.127s"
- path: research/experiments/w37-nondiag-sym-round16-20261226/root/sample30000.log
  role: log
  note: "root独立30,000乱積: order7 line-perm partitions {7:57,1:1},{7:56,1:8},{7:55,1:15}の3種、order5 {5:80}等を検出"
- path: research/experiments/w37-nondiag-sym-round16-20261226/root/outer_involutions_branches.json
  role: certificate
  note: "root独立outer split A/B: 固定line変数10個が連結等式グラフで全て同値→y=0/1分岐。A y0 INFEASIBLE55.99s(127558conf),y1 0.14s; B y0 62.56s(219091conf),y1 0.30s"
- path: research/experiments/w37-nondiag-sym-round16-20261226/root/outer_nonsplit.json
  role: certificate
  note: "root独立outer nonsplit M3:225orbit vars(50fixed,175pairs),200 exactly-2-of-8 rows→CP-SAT INFEASIBLE0.02s"
- path: research/experiments/w37-nondiag-sym-round16-20261226/root/outer_involutions_branches.log
  role: log
  note: "outer split branch solver log/status"
scope: "全有限計算はsolver-reported。inner order5/7はCP-SATとHiGHSの2独立solver、outer split/nonsplitはCP-SAT（worker独立reduced＋root分岐/reduced）。DRAT/独立証明検証なし。PGSpは対称性の分類であり、非対称2cover・固定Y0・B固定族の全数・a<24tradeの非存在は意味しない。"
evidence: |
  **(1) 素数位数への還元**
  W(3,7)の collineation群 Aut(W)はPGSp(4,7)（q=7素数なのでfield automなし）。
  |Sp4(7)|=7^4(7²−1)(7⁴−1)の素因数は **{2,3,5,7}** のみ。
  有効2cover Dのstabilizer S≤PGSpが非自明なら素数位数g∈Sを持つ。逆にg不変
  2coverが全非pseudo類でなければ、Sの任意素数位数元はpseudo-involution class。
  inner PSpの位数5/7とouter coset(PGSp/PSp指数2)のprojectively order2を全検査。

  **(2) inner order5: 唯一のSinger/irreducible torus class**
  Φ5(x)=x4+x3+x2+x+1 companionをSp(J)へconjugate。linear order5、
  projective order5、line orbits **80個すべてsize5**、fixed lines0、fixed points0。
  選択には20 orbit必要（size合計100）。CP-SAT INFEASIBLE0.059秒、
  独立HiGHS full MILP status2 infeasible。root独立random productでも完全同一
  partition `{5:80}`のみ（30,000中1055 hits）、CP-SAT INFEASIBLE0.127秒。
  size25 linear liftはprojectively same order5 action `{5:80}`のみ。
  よって位数5元不変2coverなし（2独立solver）。

  **(3) inner order7: char7 unipotent class全4代表**
  ```
    rep                   matrix/Jordan型         orbits           fixed lines  CP-SAT     HiGHS
    u7_211_transvection   [2,1,1]                   {1:8,7:56}       8            INFEAS   INFEAS
    u7_22_square_det      [2,2],det square           {1:1,7:57}       1            INFEAS   INFEAS
    u7_22_nonsquare_det   [2,2],det nonsquare        {1:15,7:55}      15           INFEAS   INFEAS
    u7_4_regular          [4] regular                 {1:1,7:57}       1            INFEAS   INFEAS
  ```
  全CP-SAT INFEASIBLE≤0.002秒、独立HiGHSも全status2≤0.01秒。root30,000乱積で
  order7 cycle partitions `{1:1,7:57}`,`{1:8,7:56}`,`{1:15,7:55}`を検出し、
  対応する全15 related partitionsもCP-SAT INFEASIBLE≤0.127秒。
  特にsize合計100=f+7kはf≡2 mod7を強制。transvection f=8→f候補2のみ;
  [22]square/[4]は固定直線1本しかなくf≤1で算術的に直ちに不成立。
  [22]nonsquareはf∈{2,9}可能だがfull incidence CP-SAT/HiGHSで不成立。
  zero other Jordan type in17,000 worker random products＋30,000 root samples。
  よって非自明unipotent位数7不変2coverなし（2独立solver＋算術3類）。

  **(4) outer PGSp projective involutions: 指数2 cosetを分類**
  PGSp/PSp≅F7*/(squares) order2。奇数位数元は自動inner。outer偶数位数元は
  その適当なodd powerがouter projective involutionになるので、outer involutionsを
  全部検査すれば十分。g²=λI, similitude multiplier μに対しμ²=λ²⇒μ=±λ。
  - **split type**: λsquare, μ=−λ nonsquare。N=M/√λはN²=I, multiplier−1。
    固有値±1のeigenspaceは各dim2で両方totally isotropic（Lagrangian分解）。
    Spはcomplementary Lagrangian pairsにtransitive ⇒ **唯一のSp共役類**。
    標準rep `g0=diag(1,1,6,6)`、`M1=diag(2,2,5,5)=2g0`はprojectively同一、
    `M2=diag(2,5,5,2)`はexplicit symplectic conjugatorでM1に共役。
    Line orbit **205={1:10,2:195}**、固定直線10、固定点16。
    固定点16式は `y_a+y_b+2(x_i+x_j+x_k)=2`。y_a,y_b∈{0,1}よりy_a=y_b、
    10固定line変数間の16辺グラフが連結なので全y同値。rootはbranch y=0,1を全数:
    ```
      rep      y=0                                  y=1
      M1/A     INFEASIBLE 55.99s (127,558 conflicts)   INFEASIBLE 0.14s
      M2/B     INFEASIBLE 62.56s (219,091 conflicts)   INFEASIBLE 0.30s
    ```
    worker独立のreduced CP-SATもM1,M2をINFEASIBLE（0.022/0.014秒、報告では
    95.091/122.584秒full reducedも）。よってsplit outer不変2coverなし。
  - **nonsplit type**: λ=μ nonsquare。g²=λI, minimal x²−λ irreducible、
    no F7 eigenvector。非退化μ-invariant alternating forms one Sp orbit
    ⇒ **唯一のSp共役類**。rep `M3=diag(A,A)`, `A=[[1,3],[3,6]]`, A²=3I、
    multiplier3 nonsquare、linear order12、projective order2。
    Line orbits **225={1:50,2:175}**、固定直線50、固定点0、点は200対。
    各点対rowは固定line y1本＋pair orbit x7本、全係数1の**exactly-2-of-8**。
    Rootの200行exact-2-of-8模型CP-SATはINFEASIBLE0.02秒（0 conflicts）。
    workerのgeneric reduced CP-SATは150.193秒UNKNOWN timeout（821,208 conflicts、
    0 solution）、HiGHS full modelは180秒time limitでUNKNOWN。よってnonsplit
    outer不変2coverの負はroot CP-SAT1実装のsolver-reported statusのみで、
    独立第2solver確認・DRAT証明なし。

  **(5) 帰結と限界**
  inner order2: split RはK3431でCP-SAT+HiGHS INFEASIBLE、pseudo-involution Bは
  K3294で正のB固定2coversが実在。round17 K3446がB固定完全census=10080
  （新8652、profiles H_A4032/H_B3024/Y0type3024）かつ全件が明示normalizer
  N_Sp(B) order5376による旧1428のsymplectic移送であることを確定。
  inner order3: K3427で対角semisimple類(order3 partitions)全CP-SAT INFEASIBLE、
  order6も同様。奇数位数5は本項、7は本項。
  以上より **非自明stabilizerを持つ有効2coverは、pseudo-involution class Bに
  固定されるものに限る**（solver-reported negatives＋共役類分類の下）。
  よって **非自明stabilizerを持つ有効2coverは全て既知pseudo orbitに属する**。
  対偶として **既知orbit外の新2coverは必ず非対称（trivial stabilizer）**。
  非対称2coverについては何も排除せず、新発見の対象は非対称解のみ。
  固定Y0解が存在するならK3293により非対称でなければならない。
  CP-SAT/HiGHS statusはsolver-reportedでDRAT証明なし。inner5/7は2独立solver、
  outer splitはroot分岐CP-SAT＋worker reduced CP-SATの2実装、outer nonsplitは
  root CP-SATのみが完走（worker generic/HiGHSはtimeout）。
---

## 要約

PGSp(4,7)の素数位数元を全共役類検査し、pseudo-involution B以外の全類に不変な
有効2-coverが不存在とsolver報告しました。inner order5 Singer torus `{5:80}`、
inner order7 unipotent4類、outer PGSp二重cosetのsplit/nonsplit involution2類が
すべてCP-SATでINFEASIBLE（inner5/7とsplitは独立実装/ソルバ確認、nonsplitはroot
CP-SATのみ）、root独立30,000乱積・分岐solveも一致。よって**非自明stabilizerを持つ2coverはB固定族に限られ**、round17 K3446がそのB固定族全10080を既知pseudo orbit移送と確定しました。統合結論として**対称2coverは全て既知pseudo orbit内、既知orbit外の新2coverは必ず非対称**です。非対称2coverは未取得・未排除、固定Y0 disjoint解はもし存在すれば非対称でなければなりません。
