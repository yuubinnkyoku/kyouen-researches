---
id: K3426
title: "完全未seed random 100直線初期化からE0 tabu/SAが直ちに有効2coverへ到達: 4 runs192 tasks→160 E0 hits→62 distinct新explicit covers（H_A44/H_B8/Y0_type10、既知1428・修復186と直接不交）。しかし62/62がSp移送walkで既知1428に命中し既存orbit移送、新profile/asymmetric0。既知1621 all no-goodのSAT列挙も8 distinctモデル全件H_A・Aut4・既知orbit命中"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- random multistart tabu reaches valid2covers at25 percent task hit rate
- 62 new explicit 2-covers from random starts all Sp-transports of known1428
- SAT enumeration outside known1621 produces seven models all in existing orbit with Aut order4
relations:
- type: depends_on
  target: K3420
  note: "round13まで既知orbit内のseed探索のみだったが、本項は完全random初期化からE062個を得た。それでも全件既知pseudo orbit移送で、K3420の1621 poolに含まれないexplicit新規maskではあるがorbitは同じ"
- type: related
  target: K3416
  note: "修復186 seedのtabuは全件既知orbitだった。random初期化でも同じ既知3 profiles・既知orbitのみで、basinがseed依存でないことを示す経験的証拠"
- type: related
  target: K3425
  note: "incidence kernel rank225/dim175を既知差分spanが全体を張る。random hitsの差分も同じkernelに属し、新規maskでも既知orbit外の新profileには至らない"
- type: related
  target: K3293
  note: "62新規は全て既知1428への正のSp移送hitがあり共役非自明stabilizer保持、非対称2coverでない。Y0重なり15..37でdisjointなし"
artifacts:
- path: research/experiments/w37-m2-random-round14-20261226/README.md
  role: source
  note: "worker最終要約:4 unseeded runs192tasks→62 distinct新explicit covers、全件既知orbit membership"
- path: research/experiments/w37-m2-random-round14-20261226/REPORT.md
  role: source
  note: "詳細報告: randwalk.c、tabu/SA設定、task hit rate、検証、Sp walk、limitations"
- path: research/experiments/w37-m2-random-round14-20261226/results_summary.json
  role: certificate
  note: "total62,profilesH_A44/H_B8/Y0type10,direct14280,inrepaired0,spwalk62/62 hits stepsmin1102 median72313 max358081,57 terminals,ovY015..37, per-run stats"
- path: research/experiments/w37-m2-random-round14-20261226/all_hits_hex.txt
  role: certificate
  note: "新規62 masks hex一覧"
- path: research/experiments/w37-m2-random-round14-20261226/spwalk_all_hits.tsv
  role: log
  note: "62各のSp walk命中stepとterminal mask生データ"
- path: research/experiments/w37-m2-random-round14-20261226/randwalk.c
  role: solver
  note: "完全random100-line初期化、tabu(I)/SA(P) over all400 lines,16 threads"
- path: research/experiments/w37-m2-random-round14-20261226/validate_hits.py
  role: verifier
  note: "E0 hits独立検証100lines/loads2/profile/membership"
- path: research/experiments/w37-m2-random-round14-20261226/root/random_hit0_aut.json
  role: log
  note: "root独立NetworkX full enumeration:最初のrandom hit `02a02056...` Aut order4（identity+非自明3）で非自明、既知orbit移送と整合"
- path: research/experiments/w37-m2-random-round14-20261226/root/random_hit0_aut.log
  role: log
  note: "同aut列挙ログ elapsed5.21秒"
- path: research/experiments/w37-m2-sat-outside-round14-20261226/results.jsonl
  role: certificate
  note: "SAT外部列挙8 distinctモデル、全件valid100linesloads2プロファイルH_A、explicit pool非member、Sp walk既知1428命中step付き"
- path: research/experiments/w37-m2-sat-outside-round14-20261226/aut_line_bip_final.jsonl
  role: certificate
  note: "8モデル各のexact graph Aut line/bip count4,complete,node101等（全件order4で非自明）"
- path: research/experiments/w37-m2-sat-outside-round14-20261226/summary.json
  role: certificate
  note: "最終集計:11 effective workers中7がモデル生成、8 distinct models、全H_A、walk hit8/8 steps15,844..240,064、Aut order4 line/bip8件complete、new orbit0"
- path: research/experiments/w37-m2-sat-outside-round14-20261226/REPORT.md
  role: source
  note: "worker最終報告:ソルバ別モデル数、逐次no-good、worker reporting bug注意、停止status、限定"
- path: research/experiments/w37-m2-sat-outside-round14-20261226/models_hex.txt
  role: data
  note: "SAT発見モデルhex"
- path: research/experiments/w37-m2-sat-outside-round14-20261226/ir_aut_m2.c
  role: verifier
  note: "2cover100頂点line/colored incidence Aut exact port、7モデル分類"
- path: research/experiments/w37-m2-sat-outside-round14-20261226/stopped.json
  role: log
  note: "14並列SAT worker最終停止時刻と各models数。inaround8分で7 distinct有効モデル"
scope: "完全random初期化tabu/SAのbounded heuristic sampling。hit rate/62は観測値でE0解空間全数ではない。62/62は既知1428への正のSp移送で既存orbitと確定。SAT外モデル7は8分探索の観測で全件既知orbit、外部orbit非存在の証明ではない。新/asymmetric2cover・固定Y0解決は未取得。"
evidence: |
  **(1) 完全未seed random multistartでE0有効2cover62個**
  worker m2-randomは固定size100の完全random部分集合を初期化し、全400直線に対して
  tabu search（I=ΣC(load,2)、O(1) swap delta）およびSA（P=Σ(load−2)²、
  T0=12→T1=.2,cycles2）を16 threadsで実行。既知coverやnear-halfを一切seedにしない。
  ```
    run             tasks  tasks with E0 hit  raw E0 rows  distinct valid covers
    tabu pilot       32          2                4                3
    tabu sweep1      96         36               59               48
    sweep2 tabu v1   32          8               92                9
    SA pilot         32          2                5                2
    total           192         48 (25.0%)       160               62
  ```
  （E0 hit task計48、tabu task46/160=28.75%、SA2/32=6.25%。raw rowsは同一cover
  再訪を含む。）hitは速く、pilot tabu初hit2.087秒、sweep1初hit0.016..11.953秒
  median4.227秒、SA初hit1.442秒。
  - 重複除去後 **62 distinctな有効2-cover**。全件独立検証:100相異なる直線、
    全400点loads2。direct fixed1428=0、repaired186=0、62全て後者の外。
  - profiles **H_A44・H_B8・Y0_type10**、新profile0。Y0重なり15..37で0/100なし。
    random初期化から繰り返し既知3 profileへ収束。
  - **orbit membership**: 62各にrandom Sp transvection walk（budget20M steps）:
    **62/62がfixed1428 maskに命中**。steps min1102/median72,313/mean98,494/
    max358,081。terminal62/62を再検証し、57 distinct known masksに
    到達。walk-resistant0。よって全62はg(K),K∈fixed1428の既知pseudo-involution
    orbit移送であり、共役非自明stabilizerを持つ。新orbit・非対称2coverでない。
  - rootはsweep途中の51 hitsを独立parsしprofile H_A35/H_B8/Y0_type8・
    51/51 Sp hit min186..max580,200を確認。最終はsweep2/SA追加で62。
    root NX full enumerationで最初のhit `02a02056...` はAut order4
    （identity+非自明3）で非自明、既知orbit移送と整合。
  - 結論: seedを一切与えなくてもE0到達は容易（task hit25%）だが、観測された
    basinは全て既知pseudo orbit。ランダム初期化でも新orbitは出なかった。
    bounded heuristicであり全E0解が既知orbitという証明ではない。

  **(2) 既知全pool no-good SATの外部モデル8個も既知orbit**
  worker sat-outsideはroot round13のexact2of8 CNF25,600節にexplicit pool1621の
  no-goodを入れ、14並列solvers（cadical195/300/153, glucose42/4等）を約8分
  稼働（18:27:57..18:35:50）。逐次no-goodで異なるモデルを列挙。
  - distinct有効モデル **8個**。全件独立検証100直線loads2、profile全てH_A、
    explicit pool1621非member、root round13 model0とも別mask。
  - 全8のrandom Sp walkがfixed1428へ命中: steps
    `[90724, 216126, 15844, 18496, 240064, 106011, 224591, 112663]`（budget20M）。
    よって既知pseudo orbit移送。
  - exact Aut both graphs（tracked ir_aut_m2.c）: **8/8がorder4,complete**
    （line/bip一致、node101または105）。非自明stabilizerで非対称2coverでない。
  - 14起動中3は非incrementalソルバ不対応でbuild失敗、11 effective中7がモデル生成
    （c153が2、他1）。4 effectiveは停止時0モデル。探索は時間で停止し外部orbit
    非存在の証明ではない。root round13の単発H_B/Aut16 hitと併せ、SATが
    no-good外へ出しても既知orbit transportしか観測されなかった。
---

## 要約

既知coverを一切seedしない完全random100直線初期化から、tabu/SA multistartが
**E0有効2-coverへ高頻度で到達**し、重複除去後**62個の新explicit2covers**
（H_A44/H_B8/Y0_type10）を得た。しかしいずれも既知1428へランダムSp移送で
**62/62命中**し、既知pseudo orbitの移送に留まった。新profile・非対称2coverなし。
既知全1621 poolをno-goodしたSAT列挙も8 distinctモデル全てH_A・Aut4・既知orbit
命中だった。ランダム/汎用SATでも既知orbit basinから出ない経験的証拠が強まったが、
bounded探索であり新orbit非存在の証明ではない。
詳細は [m2 random README](../experiments/w37-m2-random-round14-20261226/README.md) と
[SAT outside results](../experiments/w37-m2-sat-outside-round14-20261226/results.jsonl)。
