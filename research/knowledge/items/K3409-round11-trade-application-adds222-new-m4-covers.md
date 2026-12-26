---
id: K3409
title: "Round11 抽出済み2,955トレードをgen2新11,524 coversへ全適用: 34,053,420検査→3,258 valid events→既知・Round9・gen2外の新m4 cover236個（118相補対）、うち222個は過去の全trade-derived coverとも異なる新規。全236個CaDiCaL分割不能、Y0重なり33..67で非包含・非素、新profile classは0。gen2相互差s≥160は全対単一連結成分・最小24、強制Y0 hybrid候補73対も全対mixedで不作"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- applying 2955 mined trades to all gen2 covers yields 236 outside covers and 222 brand-new
- round11 explicit m4 catalog outside known27480 reaches 13512 covers
- round11 adds no new graph profile beyond explicit528 classes
- all round11 trade-derived covers are unsplittable with overlapY0 33..67
- forced-Y0 binary component recombination fails for all 73 genuine noncomplement union-covering pairs
relations:
- type: depends_on
  target: K3400
  note: "round10で得たgen2新m4 11,524個をsourceへ拡張し、round10が差から抽出した2,955トレードを全適用。round10は既知+r9+base162に適用し174 outside、本項はgen2にも適用して236 outside/222 brand-new。明示profileは528類のまま増加なし"
- type: related
  target: K3408
  note: "gen2新集合のAut censusでは非対称trivial stabilizerが1646個。本項がtrade適用で得た追加222個は未Aut分類・全件分割不能。非対称m4証人は合計1810個のまま"
- type: related
  target: K3294
  note: "既知B疑似不変2cover1428個に全2955トレードを適用すると有効切替え2件、双方とも固定1428外だったがSp移送が既知1428 maskへ到達し既存orbitと確認。新しい2coverは得られず、gen2新增222も全件分割不能"
- type: related
  target: K3293
  note: "固定Y0のm4容器探索として、明示全40,910 covers中のY0和包含非相補73対の成分別hybridを全数検査したが全対mixedで容器0。新しい2cover/disjoint pairは未達"
- type: related
  target: K3390
  note: "gen2新cover同士・r9新coverとの全交差でも最大176で177超なし。s≥160の差は全対単一連結成分で最小サイズ24、a<24新trade証人は依然得られず"
artifacts:
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/README.md
  role: source
  note: "worker最終要約:全34,053,420検査、3,258events、236 outside/222 brand-new、profiles/split/Y0、独立naive検算、限界"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/REPORT.md
  role: source
  note: "詳細報告:入力監査、bitset索引、event内訳、size別、profile status、CaDiCaL、再現"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/output/apply_summary.json
  role: certificate
  note: "applicability_tests34053420,events_total3258,regions known8/r9 154/gen2 2844/outside252,outside distinct236=118 pairs, new beyond base162/extra12=222, overlapY0 33..67 none0/100"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/output/outside_masks.txt.gz
  role: certificate
  note: "outside236 masks hex、全件loads4・相補閉自己検証済み"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/output/outside_targets.jsonl.gz
  role: data
  note: "236各maskのwitness:source gen2, trade, side, target hex, flags, overlapY0"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/output/events_all.jsonl.gz
  role: data
  note: "全3,258 valid events"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/output/split_new_result.json
  role: certificate
  note: "全236 masks CaDiCaL195 direct exactly2of4 UNSAT236/SAT0/witness0、7.05秒"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/output/profile_summary.json
  role: certificate
  note: "236 masks=36 exact skew-CN profiles。brand-new222=28 profiles。known一致2,r9-profile一致48,gen2-only profile一致174,extra12-only classes12、UNSEEN beyond528=0、新class0"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/output/profiles_new.jsonl.gz
  role: data
  note: "236各maskの個別profile/status"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/output/naive_verify_summary.json
  role: log
  note: "naive per-(trade,source)再走査が3,258-event multiset/236 outside集合を完全再現、bad0"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/output/inputs_check.json
  role: log
  note: "known27480 fresh rebuild/tracked一致、全source loads4・補集合閉・互いに素、2955trades等incidence検証"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/verify_naive.py
  role: verifier
  note: "独立naive event再列挙検証器"
- path: research/experiments/w37-trade-apply-gen2-round11-20261226/split_new.py
  role: verifier
  note: "全236 maskのdirect exactly2of4 CaDiCaL検証器"
- path: research/experiments/w37-y0-recombination-round11-20261226/README.md
  role: source
  note: "明示全40,910 coversのY0和包含pair全走査・component hybrid負・一般化均衡subtrade MILP負のworker要約"
- path: research/experiments/w37-y0-recombination-round11-20261226/REPORT.md
  role: source
  note: "同詳細報告: OR-full/complement/genuine73、全単一mixed成分、HiGHS MILP73/73 INFEASIBLE、限界"
- path: research/experiments/w37-y0-recombination-round11-20261226/output/union_scan_summary.json
  role: certificate
  note: "N40910,ORfull20528,complement20455,noncomp73のカテゴリ別全数表"
- path: research/experiments/w37-y0-recombination-round11-20261226/output/decompose_summary.json
  role: certificate
  note: "pairs73,hybrid_valid0,all_mixed73。全対ncomp1"
- path: research/experiments/w37-y0-recombination-round11-20261226/output/sub_trade_milp_summary.json
  role: certificate
  note: "一般化forced-Y0 balanced sub-trade MILP:73/73 HiGHS status2 INFEASIBLE,feasible_witnesses0（solver報告、独立CP-SAT未確認）"
- path: research/experiments/w37-y0-recombination-round11-20261226/root/y0_recomb73_results.json
  role: log
  note: "root独立全73対成分分解: components全1,mixed_conflict73,found containers0"
scope: "round10抽出2,955トレードをgen2新11,524 sourcesへ全適用した完全決定論計算。新236/新規222はobserved exact counts、profile class増加なし。分割不能は全236のCNF UNSAT。固定Y0 hybrid73対は全mixedの全数負。gen2相互差s≥160のみ分解、s159以下未分解。gen2新增222のAut/非対称性・新しい2cover・a<24tradeは未取得。"
evidence: |
  **(1) gen2 sourcesへの全トレード適用（完全計算）**
  round10の2955検証済みtrade（サイズ24..50、うちa24 729種）を、gen2新m4
  cover全11,524へ適用。各tradeは等incidenceを保つ二辺P,Nで、CがPを含みNを
  避けるならC'=(C∖P)∪N、逆向きも可。bitset containment索引で全
  **2,955×11,524=34,053,420 tests**を実行し、独立naive再列挙と完全一致。
  ```
    valid switch events                          3,258
    target region known / round9 / gen2 / outside 8 / 154 / 2,844 / 252 events
    distinct outside masks                       236 =118 complement pairs
      12 rediscover round10 base162 masks
       2 rediscover round10 extra12 masks
    brand-new beyond known27480∪r9 1670∪gen2 11524∪base162∪extra12   222
    event multiplicity outside                   222×1,12×2,2×3
    outside first-witness trade sizes            24:188,28:10,39:4,41:2,43:2,44:4,50:26
    distinct gen2 sources with any event         2,540
    distinct sources with outside event          248 (244×1,4×2)
  ```
  全236 masksは200相異なる直線・全400点loads4、相補閉、独立検証bad0。
  明示catalog外新m4 coverは round9 1,670 + round10新11,620 + round11新222
  = **13,512個**（既知27,480外）。round10までの13,290から222増。
  既知+r9外では11,620+222=**11,842個**。

  **(2) profiles・分割・Y0**
  236 masksを個別厳密skew-CN histogramでprofile化: **36 distinct profiles**。
  既存明示528類（既知383＋新145）との比較:
  ```
    status                          all236   brand-new222
    gen2-new-only65 classes match     174        164
    round9-76 classes match            48         46
    known383 classes match              2          2
    extra12-only2 classes               12         10
    newtrades-only2 classes             0          0
    UNSEEN beyond explicit528          0          0
  ```
  brand-new222は28 profiles。**round11は新profile classを1つも追加せず**、
  明示クラス総数528・既知外145のまま。ただしextra12-only2類に新mask10個が入り、
  既知profile一致2新maskも含め新cover数は222増。
  - **全236 CaDiCaL195 direct exactly2of4 UNSAT236/SAT0/witness0**、7.05秒。
    よって新規222を含む全round11 targetが分割不能、新しい2coverなし。
  - Y0重なり236全件 min33/max67、33値、overlap0=0/overlap100=0。
    Y0を含むm4 container・Y0と素なcoverなし。

  **(3) gen2新cover相互差・周辺の小トレード探索（root）**
  gen2-gen2全66,395,526 unordered pairsとgen2-r9全19,245,080 pairsをbit_count走査。
  交差s≥140のヒストグラムを取得し、**最大s=176、s>176は0**。
  s≥166の全gen2-gen2 3,292対とgen2-r9 2,614対を差の二部交差graphで成分分解:
  全対が単一連結成分、サイズは gen2-gen2 {(24):1528,(28):40,(31):68,(32):116,(34):1540}、
  gen2-r9 {(24):2006,(28):8,(31):20,(32):32,(34):548}。s160..165も全対単一連結、
  gen2-gen2 7,776対・gen2-r9 2,412対でサイズ35..40のみ。
  よって**gen2新cover同士・r9新coverとの差でs≥160のものは全対connected、
  最小trade側24、24未満の成分なし**。s159以下は未分解。

  **(4) 既知2cover1428へのトレード適用（root）**
  round10 B_pseudo-invariant 2cover1428 masksへも2955 tradesを全適用（3.34秒）。
  有効切替えは2 eventsのみ、2相異なるtargetsとも固定1428外・Y0_type profile
  （overlapY0 21,24）。それぞれrandom Sp transvection walkで既知1428 maskへ
  103,007/35,062 stepで到達→既知pseudo orbitの移送であり新orbitではない。
  よって新しい2coverは得られず。固定1428はこのtrade集合で新規orbitを生まない。

  **(5) forced-Y0 hybrid再結合の全数負（Muse round11 rank1）**
  明示m4 covers全40,910（既知27480∪gen2 11524∪r9 1670∪round11 outside236）に
  ついて `Y0⊂P∪Q` を満たすpairを全走査。OR-full20,528対のうち20,455は相補対
  （hybridは端点自身のみ）。非相補genuine **73対**:
  k-k2、k-g45、k-r7、g-g8、g-r11。
  各対のP△Q成分を厳密分解すると**73対すべてが単一連結成分**（サイズa156..176等）、
  その唯一成分にY0のP側直線とQ側直線が両方含まれるmixed。Muse条件
  「no component meets both Y0 sides」を全73対が満たさず、**Y0を含むhybridは0個**。
  worker decomposeとroot独立計算が一致（73/73 mixed, hybrid_valid0）。
  相補・非ORfullを含めこの二親成分切替から固定Y0容器は得られない。
  さらにworkerは各73対で全成分に限定しない一般のbalanced sub-trade MILP
  （P\Qから除去するbinary x、Q\Pから追加するbinary y、全400点incidence等、
  Y0∩(P\Q)はx=0固定＝除去禁止、Y0∩(Q\P)はy=1固定＝追加強制）をHiGHSで解いた。
  **73/73 status2 INFEASIBLE、feasible witness0**（合計15.1秒）。これは二親の
  任意部分tradeでもY0を保持して容器化できないことをsolver上で示す。
  ただし独立CP-SAT再確認は未実行で、二親外の多親再結合・一般SAT探索は未証明。
---

## 要約

gen2新m4 cover11,524個へ2,955抽出トレードを全適用し、3,258 valid eventsから
既知・Round9・gen2外の**新m4 cover236個（118相補対）**を得た。うち**222個は
過去の全trade-derived coverとも異なる新規**で、明示catalog外新m4は**13,512個**。
新236は36 profilesだが既存528類を超える新classは0、全236分割不能、
Y0重なり33..67で非包含・非素。gen2新同士の高交差差はs≥160全対connected最小24で
小トレードなし。固定Y0二親hybrid73対も全mixedで容器なし。非対称2cover・新2cover・
固定Y0解決は未達。詳細は [trade-apply-gen2 README](../experiments/w37-trade-apply-gen2-round11-20261226/README.md)。
