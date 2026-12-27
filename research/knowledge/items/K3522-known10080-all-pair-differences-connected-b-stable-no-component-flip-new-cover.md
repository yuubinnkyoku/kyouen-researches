---
id: K3522
title: "既知B-fixed 2cover 10080の全unordered pair 50,798,160差をexhaustive census: overlap分布は1..76（非零69値、hist合計50,798,160）、全pairでsigned difference d=t−sのsupportがconnected・single component、B-stableでnonstable component0・disconnected0（cross-sign scanも同一）。Component flipはwhole dのみでs→t既知coverに戻るだけ、非B-stable partial component不在→このclosest-cover flip方式から新cover0"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- every difference of two known10080 covers is a connected B-stable signed trade
- all50,798,160 pairs component census no nonstable component
- closest-cover B-component flips yield only known covers
relations:
- type: depends_on
  target: K3481
  note: "既知10080は全件B-fixed。Round26 AI Muse closest-cover component flips提案を全pair exhaustiveに検証。Differenceごとにsingle connected B-stable componentなのでB-swapped pair/partial flipは存在しない"
- type: related
  target: K3517
  note: "全pair差のtrade volume100−overlapは24..99。最小overlap76でvolume24の既知a24 switch。Capstone min volume24 conditional computationalと整合"
- type: related
  target: K3458
  note: "Known orbit外新cover探索の別negative証拠。B-fixed10080内のcomponent flipでは新規explicit cover0。非B-fixed known transportsや一般新orbit非存在は意味しない"
artifacts:
- path: research/experiments/w37-closest-flips-round26-20261227/histogram.txt
  role: certificate
  note: "全pair overlap histogram値1..76、非零69値、合計50,798,160=C(10080,2)"
- path: research/experiments/w37-closest-flips-round26-20261227/fast_ge45.txt
  role: log
  note: "overlap45..76非零25値全pair connected,disconnected0,nonstable_pairs0,nonstable_comps0。scan1.56秒"
- path: research/experiments/w37-closest-flips-round26-20261227/fast_lt45.txt
  role: log
  note: "overlap1..44全44値、全pair connected,disconnected0,nonstable0。scan31.61秒"
- path: research/experiments/w37-closest-flips-round26-20261227/cross_ge45.txt
  role: log
  note: "cross-sign scan overlap45..76も同一全pair connected,nonstable0"
- path: research/experiments/w37-closest-flips-round26-20261227/cross_lt45.txt
  role: log
  note: "cross-sign scan overlap1..44も同一"
- path: research/experiments/w37-closest-flips-round26-20261227/fastdecomp.cpp
  role: solver
  note: "uint64 bitset全50.8M pair差のsupport connectivity/B-stability component census C++"
- path: research/experiments/w37-closest-flips-round26-20261227/fastcross.cpp
  role: verifier
  note: "cross-sign variant scan"
- path: research/experiments/w37-closest-flips-round26-20261227/pairs.cpp
  role: solver
  note: "pairwise overlap histogram/nearest overlap計算"
- path: research/experiments/w37-closest-flips-round26-20261227/per_cover_nearest.txt
  role: data
  note: "各coverのnearest overlap分布: nearest76が4284 covers、mean70.1054等。NearestはB-stable a24等の既知switchのみ"
- path: research/experiments/w37-closest-flips-round26-20261227/README.md
  role: source
  note: "完全census要約:全50,798,160 pairs all-support/cross-sign両graph connected、nonstable0、zero candidate flips、overlap76 nearest5712、独立Python sanity checks、limits conformal sub-trades除外せず"
- path: research/experiments/w37-closest-flips-round26-20261227/REPORT.md
  role: source
  note: "詳細: component balance証明、histogram、二adjacency定義、verify.py独立検証、limits"
- path: research/experiments/w37-closest-flips-round26-20261227/results.json
  role: certificate
  note: "structured summary: pairs50,798,160 connected all, nonstable0 both graphs, candidate_flips0, nearest overlap76"
- path: research/experiments/w37-closest-flips-round26-20261227/verify.py
  role: verifier
  note: "separate Python integer-bitset:400 uniform random pairs+60 low-overlap(1..8)+all5712 nearest ov76で両graph connected、B-stable、flip loads{2:400}"
- path: research/experiments/w37-closest-flips-round26-20261227/nearest_ov76.tsv
  role: data
  note: "all5712 nearest pairs overlap76 distance48 volume24"
scope: "既知literal B-fixed10080 masks内の全unordered pairs C(10080,2)=50,798,160のみ。各pair差supportのconnected/B-stability component census（cross-sign scan含む）。非B-fixed known-orbit transports、10080外の任意cover pair、他trade/flip方式は対象外。新orbit非存在・非対称2cover非存在の証明ではない。"
evidence: |
  **(1) 対象と方法**
  Round26 AI Muse提案「closest-cover component flips」を全pair exhaustiveに検査。
  Tracked `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`
  のliteral known10080 B-fixed masks（各100lines/load2）と固定B line perm
  （8fixed,196pairs）を使用。任意の異なる既知s,tについて signed difference
  d=t−sをsupport lines（s\t negative, t\s positive）で表し、support linesが
  共有点でつながるincidence graphのconnected componentsを求める。
  各pointは1componentに属し合計load差0なので各componentは独立なbalanced
  signed trade。Bはs,t双方を固定するのでdを保存し、componentsを置換する。
  Component CがB-stableならflip s+d_CもB-fixed。Cが非B-stableなら、その
  B像C'とのpairから片方をflipしたcoverはfixed Bに対しnon-B-fixedとなり
  literal既知10080外へ出る。そのようなcomponentが1つでもあるか全pair確認。
  
  **(2) Pairwise overlap histogram**
  全10080 coversのunordered pair **50,798,160**をbitsetで全数走査。
  overlap |s∩t| histogramは1..76の非零69値、counts合計
  **50,798,160=C(10080,2)**で全pairを被覆。
  例: ov76:5712,ov72:12096,ov68:1512,ov64:10080,ov60:22512,ov48:126000,
  ov40:525840,ov24:2559984,ov8:125664,ov1:2688。
  各coverのnearest(max overlap with other)分布はnearest76が4284 covers、
  nearest72が1262等、mean nearest overlap70.1054。
  Pair差のsigned support size=2(100−overlap)、trade volume=100−overlap∈[24,99]。
  overlap76の最近接pairはvolume24の既知a24 switch（K3517 min24と整合）。
  
  **(3) 全pair component census: connected=all, nonstable=0**
  ```
    scan overlap range   nonzero overlap values  pairs evaluated   connected   disconnected   nonstable_pairs  nonstable_comps
    45..76               25                     (ge45全部)          全pair       0              0                0
    1..44                44                     (lt45全部)          全pair       0              0                0
    cross_ge45 45..76    25                     同上                全pair       0              0                0
    cross_lt45 1..44     44                     同上                全pair       0              0                0
  ```
  fast_ge45 scan1.56秒、fast_lt45 scan31.61秒。全pairでsupportは
  **single connected component**、disconnected0、nonstable_pairs0・
  nonstable_comps0。Cross-sign variantでも全く同じ。
  Cross-sign graphはopposite-sign support linesのみ共有点でadjacentにする
  細かい定義だが、各点でsupport lineがあれば同数±があり完全二部adjacencyに
  なるため、この定義でも各component balanced。両定義全pair connected。
  よって任意の既知s,t差dはB-stableな1つのconnected signed tradeであり、
  component flipはwhole dをflipしてt自身に戻る以外にない。非B-stableな
  swapped pair/proper componentは全50,798,160 pairs中0。
  Independent Python検証も別実装で400 uniform random pairs＋60 low-overlap
  (overlap1..8 extreme含む)＋all5712 nearest ov76 pairsの両graph connected、
  B-stable、flip後loads{2:400}を確認。Ov76 5712 pairsは最大overlap/min
  symmetric diff48=volume24の既知switch。
  
  **(4) 限界**
  Known B-fixed 10080内のpair差component censusのみ。全known Sp orbitには
  非B-fixed transportsが含まれ、それらや10080外のcover同士のpairは対象外。
  Connected signed difference内の任意のconformal sub-trade（incidence component
  のunionでないflip）は排除せず、他cover family/m4 coversにも触れない。
  このflip方式で新explicit cover0というbounded negativeであり、
  非対称2cover・新orbit非存在の証明ではない。新B-minus探索で見つかった
  k82候補もwalkでknown1428へ移送された既知orbit transportであり、
  本項の「literal既知census内component flipでは出ない」と矛盾しない。
  Tracked `w37-closest-flips-round26-20261227` source/log/results/report。
---

## 要約

Muse round26最上位提案のclosest-cover component flipを、既知B-fixed 2cover
10080の全unordered pair **50,798,160**についてexhaustiveに検査しました。
Overlap histogramは1..76の非零69値で合計50,798,160、diff trade volumeは
24..99です。全pairについてsigned difference supportは**single connectedかつ
B-stable**で、disconnected0・nonstable component0（cross-sign scanも同一）。
したがってcomponent flipはwhole differenceをflipして既知の相手coverへ戻る
だけで、非B-stable partial componentを利用した新cover生成は0でした。
Closest pairはvolume24の既知a24 switchで、capstone K3517と整合します。
既知literal10080内部の完全censusであり、非B-fixed known transportや
known orbit外の新cover非存在を意味しません。
