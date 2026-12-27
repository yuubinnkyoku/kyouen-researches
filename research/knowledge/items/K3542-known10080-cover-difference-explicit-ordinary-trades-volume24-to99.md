---
id: K3542
title: "Known10080 B-fixed2coversの全50,798,160 pair差からexplicitなindecomposable ordinary general trades 69件（利用可能な全nonzero overlap値1..76中69値・volume a=100−overlap）を構築・独立再検証: volumes {24,28,32,33,35..99}。Overlap≤65→a≥35が65値・50,776,152 pairs（99.9567%）、a≤34は4値22,008pairsのみ。Partial-spread両側はa24・a32の2件、他67件general nonpartial。69/69 equal incidence/disjoint/common ok・all-support/cross-sign connected→incidence/conformal indecomposable・B-stable。既知count済みpair差のexplicit catalogueであり新orbit/cover discoveryではない"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- explicit ordinary trades a99 from known cover differences
- cover difference catalogue69 witnesses
- large indecomposable general trades from known10080 pairs
relations:
- type: depends_on
  target: K3522
  note: "Known10080 pair overlap hist{1..76一部欠落}・B-stable pair差・connected supportのround26 exhaustive censusをexplicit witnesses69件で具現化。Countsは既知、本項はexplicit trade lists/classification/independent re-verification"
- type: related
  target: K3390
  note: "既知explicit trade a24最小,a25,a28,a42 restricted等に加え、known pair差由来のordinary general trades最大a99までexplicit catalogue。最小24は不変、新発見でなく既知pair countsの明示化"
- type: related
  target: K3541
  note: "Round31並行の新規restricted a42 partial-spread trade3件と別。本catalogueは既知2covers差の一般tradeで、a42 witnessesはnonpartial general（partial-spreadはa24,a32の2件のみ）"
artifacts:
- path: research/experiments/w37-covertrade-catalogue-round31-20261227/README.md
  role: source
  note: "Headlines:69 nonzero overlap values, volumes available/missing, pair counts≥35,2partial(a24,a32)+67general,connected69,coincidence known0,conventions"
- path: research/experiments/w37-covertrade-catalogue-round31-20261227/REPORT.md
  role: source
  note: "Full narrative definitions, validation,69-row compact table, coincidences,limits"
- path: research/experiments/w37-covertrade-catalogue-round31-20261227/witnesses.tsv
  role: data
  note: "69-row flat catalogue: overlap,volume,pair_count,endpoints s,t,P/N hex/lists/hashes,load hist,partial/general,internal/cross intersections,connectivity,gamma degrees,checks"
- path: research/experiments/w37-covertrade-catalogue-round31-20261227/witnesses.json
  role: data
  note: "Structured69 witnesses incl full conventions,hashes,common.verify fields"
- path: research/experiments/w37-covertrade-catalogue-round31-20261227/results.json
  role: certificate
  note: "Full pair overlap/volume hist50,798,160,pair counts by volume, classification,asset checks,input hashes,known trade comparison,timing,witnesses"
- path: research/experiments/w37-covertrade-catalogue-round31-20261227/verification.json
  role: certificate
  note: "Independent clean-room verification verifiedtrue witnesses69; geometry3 routes,manual incidence/intersection,common ok69,networkx all-support/cross-sign connected69,B-stable69,hashes recomputed,known exact matches0;output hashes"
- path: research/experiments/w37-covertrade-catalogue-round31-20261227/build_catalogue.py
  role: solver
  note: "Full10080 load check,50,798,160 pair Gram/overlap census,lex-first witness per overlap,P/N,trade validation,catalogue writer"
- path: research/experiments/w37-covertrade-catalogue-round31-20261227/verify_witnesses.py
  role: verifier
  note: "Independent clean-room wplane.build7 vs quotient/common vs tracked N/H,manual incidence and allpair intersections,NetworkX connectivity,hashes,TSV↔JSON sync"
scope: "Literal tracked known10080 B-fixed2coversのunordered distinct pairs全50,798,160の差d=t−s由来ordinary equal-incidence tradesのみ。各nonzero overlap値につきlex-first代表1件計69件のexplicit catalogue/classification/independent verification。New orbit/cover/trade family discoveryではなく、counts/connected/BstableはK3522既知。Missing overlaps66,69..75等はknown pair差ではそのvolumeがないだけ。他のordinary trades・restricted/new2cover/Y0非存在とは別。"
evidence: |
  **(1) Pair census・explicit witness convention**
  Tracked `orbit_closure.json` known10080 masksを再読込：全件distinct size100、
  loads{2:400}、全てB={180,186,223,241,272,290,327,333} fixed。
  Unordered distinct pairs **C(10080,2)=50,798,160**を全走査、 overlap
  histogramはtracked round26 histogramとexact一致。Nonzero overlap値は
  1..76中**69値**（欠落66,69,70,71,73,74,75）。各nonzero overlap値につき
  lexicographically first unordered pair(s_index<t_index)を1件選び、計69
  distinct endpoints。d=t−s、**P=t\s**（plus）、**N=s\t**（minus）、
  volume a=|P|=|N|=100−overlap。
  - Available volumes：**24,28,32,33,35..99**（69値）。
    Missing in24..99：25,26,27,29,30,31,34（overlaps75,74,73,71,70,69,66がcount0）。
  - overlap1→a99 pair(9,2251)、count2688pairs。
    overlap76→a24 pair(0,2)、count5712pairs。
  - **overlap≤65⇔a≥35**：65 overlap/volume values、**50,776,152 pairs
    =99.9566756%**。overlap>65⇔a≤34：4 values（67,68,72,76）、
    22,008pairs=0.0433244%。
  
  **(2) Validation・classification**
  - 69/69でP,N disjoint subsets、equal 400-point incidence vector、
    tracked common.verify ok。Hashes/masks/lists TSV↔JSON整合。
  - Support/cross-sign intersection graph（positive/negative lines nodes、
    intersect at a pointでedge）両方とも**69/69 single connected component**。
    All-support connected⇒支援を互いに素な部分に分けるconformal decomposition
    不可能＝incidence/conformal indecomposable。B-stabilityも69/69。
  - **Partial-spread両側**（各side pairwise skew,m2=0）：**2件のみ**、
    volumes **32**（overlap68,pairs1512）と**24**（overlap76,pairs5712）。
  - 残り**67件**はgeneral nonpartial（m2>0）：volumes28,33,35..99。
  - a24 pair(0,2)とa32 pairなどは、tracked explicit a24/a25/a28 sidesとの
    exact coincidenceは選択69 witness中**0**（同一でない別explicit trades）。
    a25 volume25はknown pair差にcount0のためwitnessなし。
    Catalogue全体は既知pair countsの具現化・別family発見ではない。
  
  **(3) Independent clean-room re-verification**
  `verify_witnesses.py`が独立にgeometryを `wplane.build(7)`、quotient/common、
  tracked N.npy/H.npy三経路で再構築・一致確認。Manual point incidence P=N、
  全pairwise line intersection counts、common.verify69、NetworkX all-support/
  cross-sign connectivity69、Bstable69、hash/hex/list再計算、TSV↔JSON同期を
  検査。`verification.json` **verified:true,witnesses_verified:69**、output
  hashes記録。Build13.7秒・independent verify15.5秒。Registry/tracked成果
  `w37-covertrade-catalogue-round31-20261227`703KB
  README/REPORT/witnesses.tsv/json/results/verification/scripts/logs。
  
  **(4) 意味・限界**
  Known10080 pair差という既にexhaustive census済みの集合から、**explicitな
  ordinary general tradeをa24からa99まで69 volume levels**で初めて具体的に
  提示し、独立clean-room驗証とpartial/general・connected分類を付したもの。
  最大a99は既知cover pair差由来で、新orbit/新cover/新trade family発見では
  ない。一般trade最小24 conditional computational・restricted K3541のa42
  partial-spread witness・新2cover/Y0問題とは別。B-fixed2covers literal
  known10080のみ対象、他の2coversや一般trade全部の分類ではない。
---

## 要約

Known10080 B-fixed2coversの全50,798,160 unordered pairsを完全走査し、利用可能な
全nonzero overlap値69値（1..76中69値）についてlex-first代表pairから差
`d=t−s`のexplicit ordinary general tradeを69件構築しました。Volumesは
{24,28,32,33,35..99}、overlap≤65⇔a≥35が65値・50,776,152pairs（99.9567%）。
独立clean-room re-verifierが69/69でequal incidence/P,N disjoint/common ok、
hash・manual incidence/intersection一致、all-support/cross-sign graph両方
connected→conformal indecomposable、B-stableを確認。Partial-spread両側は
a24・a32の2件、他67件はgeneral nonpartial。既知round26 countsのexplicit具現化
・分類・独立検証であり新orbit/cover discoveryではありません。最大a99までの
explicit一般trade catalogueを追加し、既知最小24・新2cover/Y0未決は不変です。
