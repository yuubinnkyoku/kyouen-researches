---
id: K3394
title: "第一a24トレードはanchored2-coverに両向き拡張可能: 352変数残差CP-SATが即FEASIBLE、既知解群はH_A/Y0-typeのみで全119標本が既知pseudo1428のSp移送。逆向きX,Yは互いに素になれず（INFEASIBLE0.26秒）最小重なりはちょうど10（OPTIMAL115.5秒、union loads{4:320,3:80}）。unionは欠損80点内の外部候補が2本しかなくm4完成不能。第二a24は両向きanchored2-cover不存在（INFEASIBLE0.15秒）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- anchored residual 2-covers of the first a24 trade are instantly feasible
- second a24 trade admits no 2-cover containing either side while avoiding the other
- opposite anchored 2-covers have minimum intersection10
- union of minimum-overlap anchored pair has no direct m4 completion
- 118 anchored covers all H_A or Y0-type known transports
relations:
- type: depends_on
  target: K3390
  note: "第一・第二の明示a24トレードを使用。第一trade両辺はanchored2coverを持つが、第二tradeは両向きINFEASIBLEで差として実現不能。両tradeの性質が異なることを示す"
- type: depends_on
  target: K3350
  note: "既知pseudo1428とSp移送照合の手法をanchored解へ適用。workerの119/119標本が既知1428 maskへ到達し、root初期・最小重なり証人も一致。新anchored解は観測範囲では既知対称族の移送に留まる"
- type: related
  target: K3393
  note: "round9の自己同形tradeスイッチは既知m4 cover→新m4 cover1670を得た。本項は同じa24を2-cover段階で固定した残差多様体を解析。第一tradeは2cover差としても実現するが、anchored解は既知移送、逆向きpairは素にならない"
- type: related
  target: K3392
  note: "round8のanchored m4はUNKNOWN/LNS負だった。本項はm=2 anchored residualが即SATすることを発見し、m4との難しさの差を示す。m4拡張・非対称2cover・素pairは未解決のまま"
- type: related
  target: K3391
  note: "K3391の一般二色探索は候補0。本項のoppositely anchored二色制約はCP-SAT INFEASIBLE0.26秒で厳密に不可能、ただし片側固定を外した一般解は未決"
artifacts:
- path: research/experiments/w37-anchored2-round9-20261226/README.md
  role: source
  note: "root統合要約: anchored残差式、両trade差、既知profile、Y0最小14/15、opposite disjoint不能、最小μ10と完成不能、worker118解"
- path: research/experiments/w37-anchored2-round9-20261226/REPORT.md
  role: source
  note: "worker詳細: random-objective788記録、118 unique anchored2covers、59 twin pairs、H_A94/Y0type24、119/119既知1428 Sp移送、全表・限界"
- path: research/experiments/w37-anchored2-round9-20261226/output/final_summary.json
  role: certificate
  note: "118 unique、bad_verification[]、profile H_A94/Y0type24、twin_closed true、membership119/119 hitsと反復統計、coupled disjoint INFEASIBLE0.295"
- path: research/experiments/w37-anchored2-round9-20261226/root/first_Rin_Aout.json
  role: certificate
  note: "第一trade R includes/A avoidsのanchored2cover D=R∪free76、loads2、Y0重なり17、H_A"
- path: research/experiments/w37-anchored2-round9-20261226/root/Rin_Aout_minY0.json
  role: certificate
  note: "R anchoredでY0重なり最小14（free overlap10+固定R∩Y0=4）OPTIMAL33.6秒"
- path: research/experiments/w37-anchored2-round9-20261226/root/Ain_Rout_minY0.json
  role: certificate
  note: "A anchoredでY0重なり最小15（free10+固定A∩Y0=5）OPTIMAL36.4秒、twinは重なり14"
- path: research/experiments/w37-anchored2-round9-20261226/root/opposite_anchored_min_overlap.json
  role: certificate
  note: "X containsR avoidsA,Y containsA avoidsRの重なり最小μ10、X,Y100直線ずつ、union190 loads{4:320,3:80}、status OPTIMAL下界10"
- path: research/experiments/w37-anchored2-round9-20261226/root/coupled.log
  role: log
  note: "oppositely anchored disjoint pair CP-SAT INFEASIBLE0.26秒"
- path: research/experiments/w37-anchored2-round9-20261226/output/worker_coupled_check.json
  role: certificate
  note: "独立704変数再構築でもINFEASIBLE0.253秒・conflicts0・1364 branches、backbone forced neutral lineなし"
- path: research/experiments/w37-anchored2-round9-20261226/root/random_trials.json
  role: data
  note: "root random-objective24 trialsの20 unique anchored covers: H_A17/Y0_type3"
scope: "第一・第二a24各辺固定の直線側2-cover残差CP-SAT。anchored解118+root証人119の標本範囲でprofile/既知pseudo移送を分類。sparse random Sp membershipは確率証拠で全Aut軌道分類でない。opposite anchored disjoint不能・第一trade最小重なり10は厳密CP-SAT。片側anchorを外した素pair、anchored m4、新/asymmetric2cover、固定Y0拡張は未解決。"
evidence: |
  **(1) anchored residual 2-coverの式と両trade差**
  第一a24の辺A,Rは各24直線部分spreadで同じ192点Sを各1回覆う。第一tradeのRを
  含みAを避ける2cover Xを求める。R固定寄与load1 on S,0 outside。残る76直線を
  352自由直線（400−A−R）から選び、各点で残差loadを `2−load_R(p)`（S上1,S外2）に
  する。CP-SATは**OPTIMAL0.38秒**でD_Rを発見。A-in/R-outも **OPTIMAL0.29秒**で
  D_Aを得た。全件100相異なる直線・loads{2:400}・anchor条件検証。
  第二a24では同じ352変数残差モデルが両向きとも **INFEASIBLE**（R-in/A-out0.15秒、
  A-in/R-out0.18秒）。したがって第二tradeは2coverの差としても実現しない
  （第一tradeは下記twin D'=(D∖R)∪Aで2cover差になる）。

  **(2) 得られたanchored解は既知H_A/Y0-type移送**
  root初期:
  ```
    anchored D          contains/avoids   ovY0  twin ovY0  profile D/twin
    first R in, A out   R⊂D,A∩D=∅         17      18       H_A/H_A
    first A in, R out   A⊂D,R∩D=∅         16      15       H_A/H_A
  ```
  twinは他辺へtrade switchした2cover。4証人とも固定1428 pseudo invariant coversに
  直接は無いが、ランダムSp移送（walk12）が既知1428 masksに反復10,840/1,938/
  390,910/47,024で一致し、既知H_A族の移送と同定。
  root random-objective CP-SAT24 trialsは20 unique covers（H_A17,Y0-type3）。
  worker anchored2-diversityはrandom weights・no-good blocking等788 trial記録
  （518 FEASIBLE,3 OPTIMAL,267 UNKNOWN）、**118 unique anchored2covers=59 twin対**。
  全件100直線loads2・anchor正・twin正。profileは **H_A94・Y0_type24、H_B0、
  第4profile0**。overlapY0範囲14..31、H_Bや既知3型外なし。
  root証人を足し119 unique=60 R-anchored+59 A-anchored。全119がランダムSp移送で
  既知1428 maskへ到達（H_A95/95、Y0_type24/24、最大548,630 step）。直接一致は0。
  よって観測全体が既知pseudo族の移送で、新profile・非対称新orbitの証拠なし
  （確率的一致で全数分類ではない）。

  **(3) Y0重なり最小値（anchored条件付き）**
  CP-SATでY0重なりを最小化。固定辺のY0寄与はR側4本、A側5本。
  ```
    anchor       free overlap最小   total ovY0最小   status/wall
    R⊂D,A∩D=∅       10                 14         OPTIMAL33.61s
    A⊂D,R∩D=∅       10                 15         OPTIMAL36.39s
  ```
  各OPTIMAL下界=目的10。最適解とtwinもSp移送で既知1428に一致（各profile H_A）。
  従ってこのanchored fiberからはY0と素な解まで重なりを下げられない。
  ただし一般2coverの最小値ではない。

  **(4) 逆向きanchored pairは素になれず、最小重なりμ=10**
  XをR含みA避ける2cover、YをA含みR避ける2coverとする。固定辺は互いに素で、
  重なりは自由部分のみ。両者に `x_l+y_l≤1` を課したCP-SATは root **INFEASIBLE
  0.26秒**、worker独立704変数再構築でも **INFEASIBLE0.295秒**
  （conflicts0,branches1364; forced neutral lineなし）。よってanchored対は素でない。
  次に重なり μ=Σz_l, z_l=x_l∧y_l を最小化すると **OPTIMAL115.52秒、μ=10**
  （primal=dual10）。X,Yは各100直線、共通10、union190直線でloads
  `{4:320, 3:80}`。任意の初期解対はμ48だったので最適化で10へ低下。
  μ=10の最小性はこのanchored modelで厳密。

  **(5) 最小重なりunionのm4完成は不能**
  union190をm4200にするには欠損80点（load3）を各1回覆う10直線を加える必要。
  80点に完全に含まれる直線は12本あったが、そのうち10本は既にunion内の線で
  追加にならない。新規に使える外側候補は `[74,204]` の2本だけ。10本必要なので
  **完全被覆不能**（CP-SAT INFEASIBLE）。よってこの最小μ=10 unionは直接m4へ
  拡張できない。別μのunionや追加tradeによる完成は未探索。
  なお重なりを最小化しないanchored X,Yの和は一般にloads4でなく、これが初の
  anchored m4ではない。

  **(6) 固定D_Rからanchorを外した素な相棒**
  rootは得られたD_R1個を固定し、外側300直線だけでloads2を満たす素な相棒Yを
  CP-SAT16workers180秒で探索: **UNKNOWN**、候補なし。anchor条件A/Rを外した
  一般disjoint partner探索と同じ難しさが残る。D_Rは既知pseudo族移送なので
  そのorbitの対称性から、素な相棒が存在すれば自明stabilizer側が必要との
  K3293型制約が関係するが、非存在は未証明。
---

## 要約

第一a24トレードの片側を固定した残差2-coverは352変数CP-SATで即座に解け、両向きに
有効2coversが存在した。しかし118+root証人のanchored解はH_A/Y0-typeのみで、
全119標本が既知pseudo1428のSp移送。Y0重なりはanchored条件下で最小14/15。
逆向きanchored2coversは互いに素になれず（INFEASIBLE）、最小重なりはちょうど10。
そのunionは190直線loads{4:320,3:80}で、欠損80点を覆う新規外部直線が2本しかなく
直接m4完成不能。第二a24はanchored2cover自体が両向き不存在。新しい非対称2cover・
素な対・固定Y0拡張・新m4は本項からは得られていない。

詳細は [anchored2 README](../experiments/w37-anchored2-round9-20261226/README.md)。
