---
id: K3390
title: "W(3,7)の初の明示a=24 incidenceトレード: CP-SATがシード付き探索で発見し、両辺24直線は同じ192点を各1回覆う部分spread、二部交差グラフ24+24・8正則・単一連結成分で既約。a25を更新、round8に第二の独立a24も発見し両方とも支持U内の24-spread分解はA,Rの2解のみでrigid。round9は一般a≥15を厳密化・a15 CP-SAT UNSAT・部分spread a15..19 UNSATでa≥20計算的。round16 a16不存在computational、round17 a17不存在computational、round18 K3457 a18不存在computational・一般下界a≥19計算的、round19 K3473 a19不存在conditional・一般下界a≥20 conditional（direct round21に14/55、厳密a≥15不変）。round21 K3476 a20 nonpartial350/350 INFEASIBLE、round22 K3478 a21 nonpartial630/630 INFEASIBLE、round23 K3480 a22 nonpartial1050/1050 resolved INFEASIBLE→nonpartial下界a≥23 conditional。round23 K3482 partial a20排除→a≥21 conditional。round24 K3483 a23 nonpartial1650全解決・K3484 partial a21/a22全各16,807 tuples排除、round25 K3517 partial a23全16,807 tuples排除→partial-spread下界a≥24・nonpartial下界a≥24・全trade a<24不存在conditional computational。既知明示a24 trade実例と合わせ **trade minimum volume = exactly24 conditional computational**（strict組合せ下界a≥15不変）。新2cover/Y0非存在は意味しない"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- new explicit incidence trade with 24 positive and 24 negative lines in W(3,7)
- smallest explicitly constructed m=4 trade is a=24 partial-spread type
- CP-SAT dual bound implies no nonzero trade with a<=13
- triple transversal count excludes partial-spread trades of size at most14
- a=28 trade with point incidence 2 shows general trades need not be partial spreads
- catalog maximum cover intersection175 yields no catalog-difference trade below25
relations:
- type: depends_on
  target: K3315
  note: "K3315がround5に構成したa=25の3既約部分spreadトレードを、round7のシード付きCP-SATがa=24へ更新。同じく両辺部分spread・二部グラフ単一成分で既約。a25はなお有効な明示例"
- type: depends_on
  target: K3296
  note: "K3296はa=3..7の全トレード不在。本項はCP-SAT下界でa≤13を除外し、a=24明示例を与える。a=14..23の非存在は未証明。a=8は別の幾何証明でも不可能"
- type: related
  target: K3314
  note: "既知m4 catalog14,162個（相補含む）の交差を全数確認し最大はp5-p5の175。a24/a25トレードはどの既知coverにも片側包含で適用できず、新しいm4 coverは未生成。catalog closed27,426の分割不能性は不変"
- type: related
  target: K3351
  note: "K3351はランダムm4局所探索が新exact解を出せない負結果。本項のa24 tradeは既知coverに適用できないため、新しいm4/非対称coverの構成には未到達。トレードは座標レベルの明示new object"
- type: related
  target: K3350
  note: "本項のトレードはm4 cover間の差・ kernelベクトル。2-coverのrepair距離壁82とは別対象だが、シード付き大域整数最適化が既知boundを破る新証人を出した点で対照的"
- type: related
  target: K3437
  note: "round16がa=16 nonpartial全15正規化ケースをCP-SAT15/15 INFEASIBLE＋独立CaDiCaL153/Glucose4 15/15 UNSATで消去。round9 partial a16 UNSATと合わせa16不存在computational、一般下界をa≥17へ更新。a17..23は未決"
- type: related
  target: K3445
  note: "round17がa17 nonpartial n2=1..5×R-pair5代表=25ケースを全400-line CP-SATでINFEASIBLE（timeout0）。partial a17は既知UNSAT。a17不存在computational、一般下界a≥18へ更新、a18..23未決"
- type: related
  target: K3457
  note: "round18がa18 nonpartial direct40/40 INFEASIBLE＋独立compact Gamma-degree pattern75/75 INFEASIBLE。partial a18はround9既知UNSAT。a18不存在computational、一般下界a≥19へ更新、open a19..23"
- type: related
  target: K3473
  note: "round19 compact a19 35patterns×5reps=175/175 INFEASIBLE、audit合格。partial a19既知UNAAT。a19不存在conditional computational→general lower a≥20 conditional; direct8/55 partial; open a20..23"
artifacts:
- path: research/experiments/w37-trades25-20261226/min_trade_cpsat.py
  role: solver
  note: "任意の非零トレードは正辺の1本を対称群のline推移性でline0へ移せるのでp0=1,n0=0に正規化。p_l,n_l binaries,p+n<=1,各点Σ(p−n)=0,目的Σ(p+n)=2aを最小化。既知a24/a25をhint可"
- path: research/experiments/w37-trades25-20261226/output/min_trade_cpsat_seeded.json
  role: certificate
  note: "a25 hint,300.841s,status FEASIBLE,a=24,objective48,best_bound25.0。A,Rの明示24直線ずつ"
- path: research/experiments/w37-trades25-20261226/output/min_trade_cpsat_seeded_a24.json
  role: certificate
  note: "a24 hint,601.711s,FEASIBLEで同じa24,objective48,best_bound27.0。整数目的は偶数なのでa≥14のソルバ双対下界"
- path: research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json
  role: certificate
  note: "明示a24トレード。Aは0を含みRは含まない正規化。A=[0,70,90,94,143,154,158,167,169,182,191,231,240,267,287,290,307,312,343,351,371,373,382,390], R=[7,13,20,27,34,40,48,50,69,87,150,160,162,172,177,226,269,281,305,314,354,369,372,380]"
- path: research/experiments/w37-trades25-20261226/verify_a24_trade.py
  role: verifier
  note: "wplane座標からa24の非交差・両辺同incidence・部分spread・二部グラフ8正則192辺単一成分[24,24]・既知14,162 coverで適用0を独立assert"
- path: research/experiments/w37-trades25-20261226/output/a24_verification.json
  role: certificate
  note: "独立検証出力: incidence_hist{0:208,1:192}, support192, indecomposable true,catalog_applicable[]"
- path: research/experiments/w37-trades25-20261226/output/a28_trade.json
  role: data
  note: "反例: CP-SAT最初の実行が得たa=28トレード。incidence hist{0:192,1:192,2:16}で、一般トレードは部分spreadに限らないことを示す"
- path: research/experiments/w37-trades25-20261226/output/a25_normalized_hint.json
  role: data
  note: "round5 a25トレードをSp移送でline0∈正辺に正規化したhint"
- path: research/experiments/w37-small-trades-round7-20261226/REPORT.md
  role: source
  note: "workerの幾何解析（分離可能トレードの条件、三重点共通transversal分布、a8不可能）、CP-SAT追加run、主張の限定と修正履歴"
- path: research/experiments/w37-trades25-20261226/output/a24_second_trade.json
  role: certificate
  note: "round8に別の専用CP-SATが得た第二のa24トレード。A,R相異なる24直線、同じ192点を各1回、二部グラフ24+24・8正則192辺単一成分で既約。incidence {0:208,1:192}"
- path: research/experiments/w37-trades25-20261226/output/a24_first_decompositions.json
  role: certificate
  note: "第一a24のsupport Uに完全に含まれる直線は48本=A∪Rのみ、Uの24直線partial-spread分解はA,Rの2解だけ（exact cover全数）"
- path: research/experiments/w37-trades25-20261226/output/a24_second_decompositions.json
  role: certificate
  note: "第二a24ではU内候補54本だが完全分解はA,Rの2解だけ。よって両a24は支持U内でrigid"
- path: research/experiments/w37-trade-below24-round8-20261226/REPORT.md
  role: source
  note: "round8のa23固定partial-spread/general CP-SAT600秒UNKNOWN、既知差等の有界記録"
- path: research/experiments/w37-trade-round9-20261226/README.md
  role: source
  note: "round9の厳密証明: a≥8j補題、56a+42I≤2C(a,3)でa≤14不可能、a15はpartialのみ→CP-SAT UNSAT、部分spread a15..19 INFEASIBLE、次数・パターン制約・全run台帳。REPORT.mdも同様"
- path: research/experiments/w37-trade-round9-20261226/output/pattern_bounds.json
  role: data
  note: "k≤2の非partialパターン境界。n3=n4=0、n2上限 a16..23=3,5,8,11,14,18,22,26"
- path: research/experiments/w37-trade-round9-20261226/output/runs_summary.json
  role: log
  note: "28 runs集約: any_found false、partial a15..19 INFEASIBLE、partial a20..23 UNKNOWN、nonpartial a16..17 UNKNOWN"
- path: research/experiments/w37-trade-small-round16-20261226/README.md
  role: source
  note: "round16 a16消去の完全記録: symplectic H帰着15 cases、compact CP-SAT/SAT結果、DRAT logs未外部検証注意、a17..23未探索"
- path: research/experiments/w37-trade-small-round16-20261226/output/results_summary.json
  role: certificate
  note: "CP-SAT15/15 INFEASIBLE≤0.166s, CaDiCaL153/Glucose4各15/15 UNSAT、DRAT15本total337207bytesは未drat-trim検証"
- path: research/experiments/w37-a17-trade-round17-20261226/root/a17_normalized_all.log
  role: certificate
  note: "round17 a17 nonpartial正規化25ケースのうち21 INFEASIBLE≤45s（残4 UNKNOWN）ログ"
- path: research/experiments/w37-a17-trade-round17-20261226/root/a17long_n4_rep46.json
  role: certificate
  note: "残4 hardケースの一つ。n2=4 rep{4,6} INFEASIBLE80.30s。他n4rep26 163.31s,n5rep26 108.10s,n5rep46 210.81sも同dir a17long_*.json"
- path: research/experiments/w37-beyond24-audit-round29-20261227/README.md
  role: verifier
  note: "round29 independent audit: a25 P,N genuine indecomposable partial-spread trade volume25, common.verify ok; zero completion candidate lines each side, not in1176 tracked spreads/S0。a28 A,R genuine nonpartial trade volume28 hist{0:192,1:192,2:16},16 internal intersecting pairs each side, common.verify ok partial_spreadfalse。Both known tracked, not new"
- path: research/experiments/w37-beyond24-audit-round29-20261227/results/summary.json
  role: certificate
  note: "explicit arrays/masks/hashes a25 P/N matches tracked round5 T0/T1; a28 byte-identical round8 copy; provenance"
scope: "W(3,7)直線のincidence kernelトレード d=1_A−1_R（A,R disjoint,|A|=|R|=a,点別incidence等しい）。a=24の明示既約部分spreadトレードとその検証、厳密な一般下界a≥15、round16 a16不存在、round17 a17不存在、round18 K3457 a18不存在→一般下界a≥19 computational（symmetry reductionとsolver exactness依存、DRAT未外部検証）、部分spread型a≥20計算的を主張。一般a=20..23の存在・非存在、既知catalog外の新cover生成、2-cover/fixedY0解決は未決。"
evidence: |
  **(1) シード付き自由CP-SATがa=24を発見**
  任意の非零トレードは正辺Aに直線を持つ。Aut(W(3,7))=PGSp(4,7)は400直線上
  推移的（K3290のGSp計算）なので正辺の1本をline0へ移し、p_0=1,n_0=0と正規化
  できる。400×2 binary p_l,n_l、p_l+n_l≤1、各点Σ_{l∋p}(p_l−n_l)=0、
  目的Σ(p+n)=2aを最小化。零解はp0=1で排除。
  ```
    run/hint        time_s   status     objective  best_bound  a発見
    unseeded        180.66   FEASIBLE      56          24        28
    a25 normalized  300.84   FEASIBLE      48          25.0      24
    a24 normalized  601.71   FEASIBLE      48          27.0      24
  ```
  最初の実行はa=28(目的56)、A=[0,3,45,...28本], R=[5,7,13,...28本]を発見。
  incidence hist `{0:192,1:192,2:16}`で点に2本ずつ通る被覆点がある。
  a25 hint実行は目的50から改善しa=24を発見、a24 hint実行も同じa24を再確認し
  双対下界27.0を得た。目的は常に整数偶数なので、任意の非零トレードで
  `2a ≥ ceil_even(27)=28` ⇒ **a≥14**。a≤13の全トレードをソルバ上界/双対で除外。
  独立HiGHSは240秒time limitでprimal・boundとも得られず（証拠に不使用）。
  CP-SAT下界はソルバ報告であり独立DRAT/LRAT証明書ではない。

  **(2) 明示a=24トレードの独立検証**
  A(正辺)=[0,70,90,94,143,154,158,167,169,182,191,231,240,267,287,290,307,312,
  343,351,371,373,382,390]、R(負辺)=[7,13,20,27,34,40,48,50,69,87,150,160,162,172,
  177,226,269,281,305,314,354,369,372,380]。
  - |A|=|R|=24、A∩R=∅。
  - 点別incidenceは完全一致しヒストグラム `{0:208,1:192}`: ちょうど192点が
    両辺各1本に覆われ、残り208点はどちらにも覆われない。両辺とも点荷重0/1のみ。
  - 各辺24直線は互いに素（部分spread）で、同じ192点集合を丁度1回ずつ覆う。
  - Aの24直線とRの24直線を、共通被覆点を辺とする二部グラフにすると
    両側24頂点・8正則・192辺（単純: W(3,7)の異なる2直線は高々1点共有）。
    BFSで**連結成分は[24,24]の1個のみ**。a=25トレードの[50]と同じ議論で、
    印加可能な部分トレードは成分合併に限られるため**a=24はインデコンポーザブル**。
  - 検証器 `verify_a24_trade.py` が座標から全項目を独立assert。既知a25(round5)を
    引き継ぐが**明示最小サイズを25→24へ更新**。

  **(3) 分離可能トレードの組合せ下界（条件付きa≥15）**
  W(3,7)の任意の3本のpairwise-skew isotropic直線τについて、共通transversal
  となるisotropic直線数を全6,722,800 tripleで数え上げると `{0:2881200,2:3841600}`。
  すなわち**共通transversalは存在すればちょうど2本**。skew pairは8本の共通
  transversalを持つ（68,600対）。
  トレードA,Rが分離可能な被覆をし、全被覆点でk_p=1（A,Rが同じsupportの
  部分spread）なら、A-R交点二部グラフはa+a頂点・8正則（各直線は8点で
  各点に相手辺1本）。各R直線の8本のA隣接直線はpairwise skewでRを共通
  transversalに持つ。組(R直線,そのA隣接3本)を二重に数えると a·C(8,3)=56a。
  逆にAの任意のskew tripleは共通transversalを高々2本しか持たず、Rに属する
  ものはその中だけ。よって `56a ≤ 2·C(a,3)` ⇒ `(a−1)(a−2) ≥ 168`。
  a=14では13·12=156<168、a=15では14·13=182≥168なので **a≥15**。
  本項のa24とround5のa25は分離可能型なのでこの条件を満たし、分離可能型の
  a≤14は厳密に不可能。a15..23の分離可能型は未決。
  ※この議論を一般トレードへ適用してはならない。a28実例はk_p=2の点を持ち、
  「全トレードが部分spread」という主張は偽である（a28が明示反例）。一般トレードの
  排除範囲は(1)のCP-SAT下界a≥14のみ。a=14は分離可能型では不可能だが一般型は未決。
  a=8のみ別証明で一般にも不可能: a=8なら各A直線は被覆する8点でk_p≥1なので
  deg(l)=Σ_{p∈l}k_p≥8、かつdeg(l)≤a=8。よって全A直線が全R直線と交差し
  k_p=1、K8,8が生じ各R直線が任意のskew tripleの共通transversalとなり
  8本必要だが幾何は最大2本。矛盾。a1..7はK3296・自明。

  **(4) 既知m4 coverへの適用と新cover探索**
  既知catalog14,162個（p5 872,p3_00 2683,p3_01 10583,B closed10,C closed12,
  zero-fixed C,D）の全pairs約1.004億の交差を計算。最大交差はp5-p5の175で、
  次にp3_01-p3_01の172（a=28）。他は≤170で、175超の差トレードは0件。
  よってcatalog差からa<25は出ない。
  a24の片側を包含し他側を避ける既知coverは向きA→R/R→Aとも**0件**。したがって
  a24は既知m4 coverの差ではない独立kernel trade。
  片側を強制したm4 cover探索（R⊂C,A∩C=∅ と A⊂C,R∩C=∅、各16workers180秒）は
  両方UNKNOWNで新coverなし。a24印加から新しい/非対称m4やsplittable coverはまだ
  得られていない。catalog閉集合の分割不能性・2-cover非存在も不変。

  **(6) round8追記: 第二のa24、支持内の剛性、a23探索と拡張探索の有界負**
  - rootは部分spread型専用CP-SAT（各点ΣP≤1、p0=1、a24 hint、8workers600.15秒）で
    **別のa24トレード**を発見: objective48、best_bound30.0。
    A=[0,77,83,94,100,117,122,153,199,234,246,269,280,282,288,300,305,313,346,352,
    374,379,389,399]、R=[3,14,15,25,35,40,43,56,72,84,97,118,124,232,272,275,281,
    294,306,312,351,378,382,387]。相異なる第一a24と同様、両辺部分spread・同じ192点
    各1回・incidence `{0:208,1:192}`・二部グラフ24+24 8正則192辺**単一連結成分**
    ⇒ 既約。`a24_second_trade.json`。下界30.0は偶数目的へ丸め2a≥30→部分spread型
    a≥15で既に幾何定理と一致。
  - **a24の支持剛性（DeepSeek rank1の計算）**: U=A∪Rは192点を各2回覆う。
    Uに完全に含まれる直線を全列挙し、それを24本でUの完全被覆（各点1回）にする
    exact-coverを全数解列挙。第一a24: 候補線はちょうど48本（A∪Rのみ）、解はA,Rの
    2個だけ。第二a24: 候補線54本だが解はA,Rの2個だけ。**双方とも支持Uを別の
    24直線partial-spreadへ分解できず、支持内に第三分解・より小さいトレードはない**。
  - **既知m4 cover差の全成分分解（Muse rank3の計算）**: 14,162 coverの高交差≥170
    全2,900対を点共有二部グラフで連結成分分解。全成分サイズは25が106、28が148、
    29が2,332、30が314のみで**24未満の成分0**。高交差外も最大交差175で差の片側
    ≥25。よって既知catalogの差からa<25トレードは出ず、最小差成分は既存a25、
    次に第二a24独立証人。a24未満の新トレードはcatalog差からは得られない。
  - **a23以下の探索**: fixed a=23 partial-spread CP-SAT8workers600.3秒 UNKNOWN
    （967,755 conflicts、2,180,215 branches）、general a=23同600.3秒 UNKNOWN
    （11,222 conflicts、2,827,889 branches）、feasible witnessなし。a15..22は未実行。
    一般a14..23・部分spread型a15..23は依然未決。CP-SAT下界30は弱くUNKNOWNは非存在
    証拠でない。workerの空min-mode誤結果は隔離・不使用。
  - **a24をm4へ拡張する試み**: 既知catalogの最近接seed（p5 idx116: |C∩R|20・
    禁止A3本含有、p3_01 idx2024: |C∩A|21・禁止R3本含有）からの最小編集C0を
    作り、強制x_R=1/x_A=0のCP-SATをseed/C0 hintで各300秒16workers実行するも
    両方向ともUNKNOWN・incumbentなし。LNS部分問題も限定的なINFEASIBLE/
    未完了に留まり、新m4 coverは未発見。m4 catalogの最大重なりはR20/24,A21/24で
    完全包含0。強制側の非存在は証明されていない。

  **(7) round9追記: 一般下界a≥15厳密化・a≥16／部分spread型a≥20へ**
  worker trade-round9の証明をrootが検討; 当初の「a≥8j」証明に疑義を付けたが
  再証明は妥当（GQ公理でoutside R-neighbor集合が相異なるA_p直線間で互いに素）。
  - **局所補題** 点pでk_p=j≥2なら、pを通るj本のA直線とj本のR直線がある。
    各A直線a0はpでj本のR直線と交わり、他7点でも各少なくとも1本のR直線
    （pを通らない）と交わる。pを通らない外部R隣接集合は異なるa0間で互いに素:
    もし外部R直線mが2本のa0,a0'とp以外の異なる点x,yで交わると、xはa0'外の点で
    a0経由でpに、m経由でyにcollinearとなり、GQ公理の一意性に反する。
    よってa−j≥7j ⇒ **a≥8j**。adjacent linesのcommon neighborsがpを通る他6本
    だけであることも全11,200隣接対で計算照合（bad0）。
    従ってa≤23では **k_p∈{0,1,2}のみ**、a=15ではk2がa≥16を強制するので
    **k_p∈{0,1}（部分spread型）に限る**。
  - **一般トレードの三重点不等式（厳密）** R直線m上のincidence k_p=1+x_pとすると
    Σx_p=r_m=deg_G(m)−8。mを通るpairwise-skew A-triple数は
    e3(1+x)=56+21r_m+6e2+e3 ≥56+21r_m。R全直線で和すとΣ_m r_m=Σ_p k_p(k_p−1)=2I。
    左辺はpair(m,T)（m∈Rがskew triple Tの共通transversal）数≥56a+42I。
    各skew Tの全等方共通transversalはround7全数幾何より0か2本なので、
    Rに属する本数≤2。よって **56a+42I≤2·C(a,3)**。a=14ではLHS≥784>RHS728で
    **a=14不可能、一般a≥15が厳密**。以前のCP-SAT双対下界a≥14を幾何で更新。
  - **a=15は全滅**: k2を許すとa≥8·2=16で矛盾。よって部分spread型k≤1しかない。
    CP-SAT fixed a=15 partial（各点ΣP≤1、p0=1、完全模型）は **INFEASIBLE1.33秒**
    （別encoding pattern_trade.pyでもINFEASIBLE16.96秒）。よってa15不存在。
    **一般a≥16**（この除外はCP-SAT完全性に依存）。a≤14は幾何厳密、a8も別途。
  - **部分spread型k≤1** CP-SAT固定a: a15..19全て **INFEASIBLE**
    （1.33/2.26/19.33/35.31/46.33秒）。a20..23は90秒・180秒でUNKNOWN。
    よって部分spread型は **a≥20（計算的）**。既知明示a24/a25はこの範囲。
  - **非partial k≤2**: a16 n2=1..4、a17 n2=1..5は各150秒UNKNOWN、witnessなし。
    精緻な必要不等式・パターン境界ではn3=n4=0、n2上限 a16..23=3,5,8,11,14,18,22,26。
    これらは必要条件・計算的で非存在証明でない。
  - したがって現在の未決: **一般a=16..23（非partial k2必須）**、
    **部分spread型a=20..23**。a24は明示既約下界候補だが最小性は未証明。
    a15..23の証人は得られていない。全ログ `w37-trade-round9-20261226`。
  **(round16追記) a=16完全消去 → 一般下界a≥17 computational**
  round16 K3437が8 transvection symplectic H対称性でnonpartial a16
  n2=1..3 ×5 R-pair代表=15正規化ケースを全数化。compact CP-SAT
  **15/15 INFEASIBLE（0.063–0.166秒、conflicts0）**、独立CaDiCaL153
  **15/15 UNSAT**、独立Glucose4 **15/15 UNSAT**。CaDiCaL DRAT proof logs15本
  （337,207bytes）保存だがdrat-trim未外部検証。partial-spread a16はround9が
  既にCP-SAT UNSATなので、**a=16 trade不存在（有限計算）**。よって
  **一般下界a≥17（computational、DRAT外部検証なし）**へ更新。厳密組合せ下界
  a≥15は不変。未決範囲は一般 **a17..23**、partial-spread **a20..23**。
  a17検索は未実行。tracked `w37-trade-small-round16-20261226`。
  **(round17追記) a17全25正規化ケースINFEASIBLE → 一般下界a≥18 computational**
  round17 K3445: H8対称性で全400-line直接モデルを25正規化ケースに帰着。
  n2=1..5 × Rpair5 reps。OR-Tools CP-SATで **25/25 INFEASIBLE**（21件≤45s、
  残4件 n2=4/5のrep26,46は80.30–210.81秒で300秒上限前に完走、timeout0）。
  partial a17はround9既知UNSAT。よって **a17不存在computational**、
  **一般下界a≥18 computational**（厳密a≥15不変）。未決一般 **a18..23**、
  partial **a20..23**。a18未探索、DRAT外部検証なし。
  **(round18追記) a18 direct40/40＋compact75/75 INFEASIBLE → 一般下界a≥19 computational**
  K3457: a18 H8正規化nonpartial n2=1..8×5reps=40 direct CP-SAT全件
  INFEASIBLE（max232.32秒、timeout0）、独立compact Gamma-degree pattern
  15×5=75件も全件INFEASIBLE（max13.909秒）。partial a18はround9既知INF。
  **a18不存在computational→一般下界a≥19 computational**（厳密a≥15不変）。
  未決一般a19..23、partial a20..23。
  **(round19追記) a19 compact175/175 INFEASIBLE → 一般下界a≥20 conditional computational**
  K3473: H8正規化a19 nonpartialをGamma次数/class-count 35 patterns×5 reps=175
  compact CP-SAT casesに還元、**175/175 INFEASIBLE**（solve max12.381秒、timeout0）。
  独立演算audit合格（35 degree tuples、class counts/capacities/universes）。
  Partial a19はround9既知UNAAT。よって**a19不存在conditional computational→
  一般下界a≥20 conditional computational**（厳密a≥15不変）。Direct full400独立
  モデルは8/55 INFのみで全数確認は未完、DRATなし。未決一般a20..23、
  partial a20..23。
  **(round21追記) a20 nonpartial compact350/350 INFEASIBLE→nonpartial下界a≥21 conditional**
  K3476: a20非partialを一般class-count式 `none=a−12−S`、次数≤5、edge sum≤6、
  S=4..8で **70 patterns×5 reps=350/350 CP-SAT INFEASIBLE**（solve max64.559秒、
  driver wall740.56秒、audit/regression合格）。よって **a20 nonpartial不存在
  conditional computational→nonpartial下界a≥21 conditional**。ただし
  partial-spread a20はround9 UNKNOWNに加えround21 2 encodingsともUNKNOWNで
  **OPEN**。従って全trade general下界は **a≥20 conditional computationalのまま**。
  Direct a19 full400はround21に14/55 INF（n2≤3全15件）へ前進、残り41UNKNOWN。
  DRATなし。厳密a≥15不変。未決一般partial a20・a21..23、partial a20..23。
  **(round22追記) a21 nonpartial compact630/630 INFEASIBLE→nonpartial下界a≥22 conditional**
  K3478: a21一般class-count式 `none=a−12−S`、次数≤6、edge sum≤7、S=4..9で
  **126 patterns×5 reps=630/630 CP-SAT INFEASIBLE**（solve max34.146秒、
  driver wall1223.04秒・20.45分、audit/regression/protocol全合格、FOUND/timeout0）。
  a20 nonpartial350負と合わせ **nonpartial下界a≥22 conditional computational**。
  Partial-spread a20/a21はround9 UNKNOWNのままopen（round22 partial a20は
  群位数で証明したWLOG正規化P0,N13,N19下のCP-SATもUNKNOWN、a24正controls
  CP-SAT OPTIMAL・CaDiCaL SAT）。よって **general all-trade下界はa≥20 conditionalのまま**。
  a22/a23 nonpartial・partialとも未探索、DRATなし、厳密a≥15不変。
  **(round23追記) a22 nonpartial全1050解決INFEASIBLE→nonpartial下界a≥23 conditional**
  K3480: a22一般還元210patterns×5=1050。Persistent16-process poolで
  初回508.33秒:1049 INFEASIBLE+唯一D1111_23 UNKNOWN（w1/120秒到達）。
  同encoding/seedのretry c600_w4_p4でD1111_23 INFEASIBLE solve84.508秒
  （pool wall112.19秒）。全1050 resolved INFEASIBLE、audit210patterns・
  1050geometry・a18/a19回帰合格。よって **a22 nonpartial不存在conditional
  computational→nonpartial下界a≥23 conditional**。
  **(round23後半追記) K3482 partial-spread a20全消去→general下界a≥21 conditional**
  Round22正規化P0=line0,N1,N13,N19の下、残り5本のN交差lineは各7候補⇒
  7^5=16,807 tuples全数exhausted。Custom C++ exact backtracking:
  C-DFS nodes13,200,615,552、C-covers54,306(k16:126,k18:8820,k19:45360)、
  completion tries54,306、D-leaves161,532、exactCoverN calls0、capped0、found0。
  a24 positive controlは同一engine parameterised版でvalid trade tuple7890を発見・
  独立verify。Bug監査: exactCoverN pointer bugは全行未到達、dmask未初期化影響の
  全1,890 tuplesを完全fixed binaryで再実行しD-leaves増加を確認したsound mix。
  ⇒ **partial-spread a20不存在exhaustive computational**。本項K3476 nonpartial
  a20負と合わせ **a20 trade不存在conditional computational→general all-trade
  computational lower bound a≥21 conditional**（厳密a≥15不変）。
  Nonpartial closed a≤22（K3476/K3478/K3480）、partial closed a≤20（round9・K3482）。
  Open一般a21..23: a21/a22はpartial型のみ残り、a23はnonpartial/partial両型未探索。
  Partial-spread open a21..23。a23 solver未実行、direct full400 a22なし、
  formal proof/DRAT/第二独立実装なし。Verified signed-kernel CNF S40 UNKNOWNは
  新boundなし。
  **(round24追記) partial a21/a22も全16,807 tuples homogeneous exact消去＋a23 nonpartial全1650解決**
  - K3484: Round22 WLOG P0,N1,N13,N19の下、一般TARGET a=21 NN13・a=22 NN14で
    各7^5=16,807 tuplesを単一fully-fixed pback_general.exeで全数探索。
    a21: elapsed1008.82秒,nodes14,270,914,021,leaves270,018
    (k16:126,k18:8820,k19:45360,k20:215712),D-leaves2,050,902。
    a22: elapsed892.773秒,nodes15,270,782,727,leaves1,345,806
    (a21分＋k21:1,075,788),D-leaves14,218,344。
    両者exactCalls/exactNodes0,capped0,found0、missing0。fresh a24 control tuple7890
    FOUND valid、a20回帰・single/multi-thread determinism・audit合格。
    Partial-spread a15..19 round9＋a20 K3482＋a21/a22本項⇒partial-spread下界a≥23 conditional。
  - K3483: a23 nonpartial compact330patterns×5=1650。Persistent16 pool primary
    c120_w1_p16 wall1569.31秒で1649INF+1UNKNOWN D1111_23(w1/120秒到達)。
    Same encoding/seed w4/600秒retry c600_w4_p4でINFEASIBLE solve90.505秒
    (pool wall97.74秒)。全1650 resolved、audit330patterns/1650geometry・
    a18/a19回帰・independent raw checks合格。Nonpartial a20..23全消去⇒
    **nonpartial下界a≥24 conditional**（a24実例既知）。
  - 帰結: **general all-trade computational下界a≥23 conditional**。
    a24未満で唯一残る可能型は**partial-spread a23**（round9 partial_a23/
    partialL_a23 UNKNOWN、未探索）。nonpartial a23は消去済。a24以上は探索範囲外。
    Custom C++ exhaustiveはnormalization/pruning/実装依存・DRAT/独立第二実装なし。
    Strict combinatorial下界a≥15不変。新2cover/Y0非存在は意味しない。
  **(round25追記 CAPSTONE) K3517 partial-spread a23もhomogeneous exhaustive消去→minimum trade volume exactly24 conditional computational**
  K3517: 一般化fully-fixed pback_general.exe TARGET23 NN15、16threads、
  elapsed581.982秒で全16,807 tuples完走。nodes16,191,092,792、
  leaves4,399,290（k16:126,k18:8820,k19:45360,k20:215712,k21:1075788,
  k22:3053484）、D-leaves67,606,812、exactCalls/exactNodes0、capped0、found0。
  Fresh a24 control tuple7890 FOUND valid、a20/a21/a22 13-row回帰・
  single/multi-thread determinism・independent audit合格。
  Partial-spread a15..23：a15–19 round9 CP-SAT、a20 K3482、a21/a22 K3484、
  a23 K3517で全消去 ⇒ **partial-spread下界a≥24 conditional computational**。
  Nonpartial a20–23：K3476/K3478/K3480/K3483で全消去 ⇒
  **nonpartial下界a≥24 conditional computational**。
  よって **a<24の全trade不存在→minimum trade volume exactly24 conditional
  computational**。既知明示a24 trade（K3390本体の2種、24-spread分解rigid等）が
  下界を達成。Strict combinatorial lower a≥15は不変、custom C++ exhaustive/
  CP-SAT status依存でDRAT/Lean/独立第二実装/formal proofなし。
  New2cover/Y0非存在は意味しない。
  **(round29追記) Beyond-24既知実例の独立再監査**
  Tracked a25/a28 hintを独立geometry/common.verify/1176 spreadsで再監査。
  - **a25** (`a25_normalized_hint.json` P,N): 両側25本distinct pairwise-skew
    lines、同一200点を各1回被覆、incidence hist{0:200,1:200}、disjoint・
    signed L1=0、P-N bipartite50vertices200edges8-regular単一成分[50]、
    common.verify ok・partial_spread true・indecomposable true。Genuine
    valid partial-spread volume25 trade。Round5既知a25のSp正規化hintで
    tracked round5 certificate trade T0/T1とgraph同型一致（T2でない）。
    1176 tracked spreadsにもS0にも不含、各side skew candidate lines **0本**
    （remaining200点すべて零候補）→延長不能のmaximal partial spreads。
    K3527のS0含有仮説も当然満たさず、a25存在と矛盾しない。
  - **a28** (`a28_trade.json` A,R): 両側28本distinct disjoint lines、同一208点
    incidence hist{0:192,1:192,2:16}（load2点16）、support208/total incidences224、
    signed L1=0、common.verify ok・**partial_spread false**・n2=16・indecomposable。
    各side16本の同側交差pair（degree hist{1:24,2:4}）を持ち、quotient/wplane
    両orderで同じ結果（line-order bugでない）。Genuine valid general
    non-partial volume28 trade。Round7 first seedless CP-SAT FEASIBLE objective56
    の既知実例、round8 copyはbyte-identical、新規でない。Min a=24と整合。
  - 他の明示>24 hintなし。K3527はS0-contained partial-spread sides限定、
    a25は延長不能partial spreads、a28は非partialなので定理範囲外。
    Tracked `w37-beyond24-audit-round29-20261227`110KB audit.py/REPORT/README/
    results summary+raw。
---


## 要約

シード付き自由CP-SATが、**片側24直線の明示トレード**を発見した。両辺は同じ192点を
各1回ずつ覆う24直線の部分spreadで、二部交差グラフは24+24・8正則・単一連結成分。
既知a=25トレードを更新する既約な新証人である。CP-SATの双対下界27.0は
目的2aが偶数なので**一般トレードはa≥14**を与え、a≤13をソルバ上で排除。
分離可能（k_p∈{0,1}）型に限れば三重点共通transversal数え上げで**a≥15**が厳密に
成立（a28実例はk_p=2を持ち一般には適用不可）。既知14,162 m4 coverにはa24を
適用できるものが0、新しいm4 cover生成は未到達。round16でnonpartial a16全15
正規化ケースを3ソルバ系がUNSATとし、partial a16も既知UNSATなので**a=16不存在
（有限計算）**。round17 K3445がa17 all25 normalized CP-SAT INFEASIBLEで
**a17不存在computational**、round18 K3457がa18 direct40/40＋compact75/75
INFEASIBLEで**a18不存在computational**、一般下界は**a≥19 computational**へ更新。
round19 K3473がcompact a19全175負で**a19不存在conditional computational**、一般下界は**a≥20 conditional computational**へ更新。round21 K3476がa20 nonpartial compact350/350負→**nonpartial下界a≥21 conditional**、round22 K3478がa21 nonpartial compact630/630負→**nonpartial下界a≥22 conditional**、round23 K3480がa22 nonpartial1050/1050 resolved負→**nonpartial下界a≥23 conditional**へ前進したが、round23後半K3482がpartial-spread a20をexhaustive computationalに消去→一般下界a≥21 conditional。round24 K3483 a23 nonpartial1650全解決・K3484 partial a21/a22各16,807 tuples homogeneous exact found0消去→nonpartial下界a≥24・partial-spread下界a≥23・general a≥23 conditional。round25 K3517が最後のpartial-spread a23を単一fully-fixed exact backtracking全16,807 tuples（581.982秒、nodes16,191,092,792、D-leaves67,606,812、found0/capped0、control/regression/audit合格）で消去→**partial-spread下界a≥24、全trade a<24不存在、既知明示a24実例と合わせminimum trade volume exactly24 conditional computational**。Strict combinatorial下界a≥15は不変、custom C++ exhaustive/CP-SAT status依存、DRAT/Lean/第二独立実装/formal proofなし。新2cover/非対称2cover/固定Y0非存在は意味しない。


**Round26–29最終検証状況**：partial-spread a20–a23全4 target各16,807 tuples（合計**67,228 tuples**）は、①構造の異なる別C++ enumeratorが全行完全独立再現（zero mismatches、Round26–27）、②各tuple exact direct-selection CNFをproof-logged CaDiCaL195→deletion-free DRAT→独立drat-trimで全件VERIFIED（RAT core0、Round27–29 K3524/K3528/K3531）の二系統で確認済み。A20 sound mixの8294+1890+6623やD-leaves増加も独立再現。DRATは符号化/WLOG/checkerにconditionalなmachine-checked UNSATでLean end-to-end formalizationではない。Rigorous理論側ではRound28 K3527がS0-contained tradeに7|a、Round29 K3530がFourier/exact modular rankでa28・a7/14/21を排除し、同restricted nonempty tradeは**a≥35**（存在未主張）。Round30 K3534がa35全66 histogramsをcorrected integer CP-SAT/HiGHS両engine INFEASIBLE（独立auditor corrected own modelはk1..5全252 histograms両engine INFEASIBLE）でcomputationalに排除→**最小可能a≥42 conditional computational**。Round31 **K3541**がlinear functional λ coset family `c=0,2,5`でsolver非依存にexplicit restricted **a42 partial-spread trades 3件**を構成・tracked common.verify valid→**bound sharp・restricted exact minimum volume42 attained**（既知explicit最大volume42へ更新）。存在はunconditional analytic、no-smaller exclusionはconditional computational（DRAT/Farkas/Leanなし）。**Round32 K3553**: spread-exchange完全分類によりrestricted S0-contained partial-spread tradeは**exact a42またはa49のみ**。Tracked spread pair共通D8除去でa42 oriented1,029,000/unordered514,500、共通singleton除去で**a49 oriented352,800/unordered176,400**が実在（explicit common.verify済み）。Round31 analytic familyはspread exchange V13,V4,V2の特別例。一般trade最小24は不変。**Round32 K3550**: known10080 pair coresのthird-completion探索でliteral B-fixed known10080外のvalid 100-line2covers **3件**をexplicit取得（c23 pair(0,68)の2件,c8 pair(0,2522)の1件）。全て非B-fixed・profile H_A・loads2検証済みだがtracked Sp-walkがknown1428へsteps42888/82018/177752で到達→既知Sp orbit transports、new orbit/asymmetric発見ではない。Literal known10080は既知orbitのB-fixed部分集合。Top10 cores c76..60はexactly2のみ、全69 cores49exact/20bounded。**Round33 K3554**: five explicit transvections generate full PSp(4,7) line action order138,297,600; tracked1176 spreads single orbit (PSp stabilizer117,600). Ordered a42 trades3 orbits411,600×2+205,800 (fixedS0 slices350,350,175), a49 one352,800; unordered a42[205,800,205,800,102,900],a49[176,400]. All1,381,800 ordered exchange sides explicitly pull back to fixedS0 anchored350 R42/50 R49; K3551 anchored UNSAT→**no100-line2cover whatsoever contains either side of any restricted a42/a49 exchange trade**. Exchange→2cover switching/completion route globally closed. Independent audit K3553 VALID (model-free direct geometry fixedR exactly3; boundary m2→2,a49R→6).**Round34**: K3560がF7 exchange-span quotient K/E dim35をPSp既約unipotent module（Jordan 5+4²+3³+2⁴+1⁵、generated algebra=M35 dim1225）として特定、dual fingerprints35はsampled既知coversを全分離。K3558はknown-orbit非B transports間高overlap全≥53 cores26762 exact endpoints only、c52追加37件全既知orbit（literal7＋sampled外explicit known-orbit transports30、20H_A+10Y0_type、spwalk all30 hit known1428）。New orbit/asymmetric cover依然0、fixedY0 E0 open。一般tradeの既知実例はa24 minimum、a25 partial-spread、a28 nonpartial。Round31 K3542はknown10080 pair差からordinary general trades 69件（volume {24,28,32,33,35..99}、partial-spread両側はa24/a32の2件、他67件nonpartial、全てconnected indecomposable）をexplicit catalogue・独立clean-room検証済みで、既知explicit最大volume99。これらは既知pair countsの具現化で新発見でなく、K3527/K3530のS0-restricted仮説とは別。**Minimum trade volume exactly24 conditional computationalは不変**。Round29 K3529は固定軸spread clique全21既知、a25/a28既知実例の独立監査はK3390本文へ追記。
詳細・検証・座標は [trades25 README](../experiments/w37-trades25-20261226/README.md)、
[small-trades記録](../experiments/w37-small-trades-round7-20261226/REPORT.md)。
