---
id: K3529
title: "固定軸L0,L∞を通るspreadのsymmetric-map 48-clique exhaustive census: nonsingular self-adjoint graphs φ_{a,b}=ax+b x^7（294 vertices,37023 edges）の48-cliquesはちょうど21個。1個は標準S0(pack index8)、20個は非standard b-profile[6,7^6]で全てtracked pack indices0..20に一致、新spread0。Bitset DLX+独立Python同一21解/nodes25957、algebra/行列式/wplane disjointness全43071 pairs一致。Skew pair double count68600×21/1225=1176 tracked総数一致"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- exactly21 fixed-axis 48-cliques all tracked spreads
- no new symmetric-map exotic spread containing L0 Linf
- self-adjoint graph294 vertices37023 edges fixed-axis census
relations:
- type: depends_on
  target: K3527
  note: "同じF49 self-adjoint map model φ_{a,b}=ax+b x^7、nonsingular294 countsを独立再確認。Round28 certificate cross-check一致"
- type: related
  target: K3525
  note: "Known10080内部spread0。本項は固定軸を通る全spreads sliceが既知pack indices0..20のみで新exotic0。Spread-pair new2cover候補は出ず"
- type: related
  target: K3390
  note: "Tracked round6 spread pack1176 exhaustiveとdisjoint_pair_count0を再確認・double count。新2cover非存在一般証明でなく、新trade/新coverなし"
artifacts:
- path: research/experiments/w37-spread-cliques-round29-20261227/README.md
  role: source
  note: "verdict: exhaustive21 fixed-axis cliques all tracked0 new、graph/edge counts、verification"
- path: research/experiments/w37-spread-cliques-round29-20261227/REPORT.md
  role: source
  note: "詳細: self-adjoint model/criterion、exact cover384columns294rows、21 solutions、classification/double count/limits"
- path: research/experiments/w37-spread-cliques-round29-20261227/results.json
  role: certificate
  note: "20 top-level keys: criterion triple43071mismatch0, graph294vertices37023edges degree{251:168,253:126}, exactcover21solutions nodes25957 dead1627, new_spreads[], tracked axes indices0..20, verdict exhaustive"
- path: research/experiments/w37-spread-cliques-round29-20261227/cliques_lines.json
  role: data
  note: "21 cliques explicit mapped50-line sets/types tracked_pack_index、standard index8"
- path: research/experiments/w37-spread-cliques-round29-20261227/exactcover.cpp
  role: solver
  note: "bitset DLX exact cover384 columns294 rows rowdegree8:21 solutions25957nodes1627dead no cap/timeout"
- path: research/experiments/w37-spread-cliques-round29-20261227/verify.py
  role: verifier
  note: "独立Python bitset enumeration identical21same node/dead counts, mapped line set pairwise skew/loads{1:400}/tracked equality validation"
- path: research/experiments/w37-spread-cliques-round29-20261227/build_model.py
  role: verifier
  note: "343 maps, nonsingular294, graph triple-check algebra/determinant/wplane"
scope: "Fixed axes L0={y=0},L∞={x=0}を含むspreadsのみのexhaustive slice。Nonsingular self-adjoint graph48-cliques⇔L0,L∞を含むspread。294vertices全48cliques21=tracked indices0..20。他軸・他spread orbitsの新exotic非存在、全spreads分類、disjoint pair/new2cover非存在は意味しない。Tracked round6 pack1176/double countは既存結果の再確認。"
evidence: |
  **(1) Modelとgraph criterion**
  F49=F7[w]/(w²−3)、self-adjoint maps φ_{a,b}(x)=a x+b x^7
  (a∈F49,b∈F7)343本。Nonsingular294本（b=0,a≠0:48；各b≠0:41）、
  singular49本（b=0,a=0；b≠0,a∈b μ8）。L0,L∞を通るspreadは残り48本が
  原点を通るgraphsでpairwise disjoint⇔difference map nonsingular。
  294 vertices graph G: edge iff本graph disjoint。Independent3 criteria
  （algebra rule, direct F7 determinant Δφ, tracked wplane line-disjointness）
  全C(294,2)=43,071 pairsで一致mismatch0。
  G edges **37,023**、degree hist `{251:168,253:126}`。
  Complement Hはb-layer7-partite sizes48,41×6、6048edges、非central affine
  D-lines（D={(u,1):u∈μ8}）のdisjointness graph。48-cliqueは8×48=384本の
  affine D-linesを1回ずつ被覆→exact cover（384columns294rows rowdegree8）。
  
  **(2) Exhaustive enumeration:21 solutions, all tracked**
  Bitset DLX: **21 solutions、nodes25,957、dead ends1,627、capped0・timeout0**。
  独立Python bitset実装が同一21 setsを同じnode/dead countsで再現。
  ```
    fixed-axis 48-cliques total       21
      standard S0 (b-profile[48,0^6]) 1 → tracked pack index8
      nonstandard b-profile[6,7^6]    20 → tracked indices0..7,9..20
    new exotic spreads in slice       0
  ```
  各cliqueをround28 wplane model（L0=57,L∞=0,geometry hash/S0 line map一致）で
  tracked line indicesへ変換、50-line set全件がpairwise skew・point loads{1:400}
  を満たしtracked pack indices0..20とexact一致。Tracked1176中L0,L∞両方を含む
  のも同じくindices0..20のみ。
  
  **(3) Double count・既存round6整合**
  Tracked round6 exhaustive pack total1176、skew line pairs C(50,2)×1176=
  1225×1176=1,440,600。Total unordered skew line pairs68600、各skew pairを
  含むlocal spreads数21 ⇒68600×21/1225 = **1176**で完全一致。
  従ってこれが固定軸sliceのみでなく全1176 tracked spreadsの各skew pair周辺の
  local countとも整合（round28 a28 certificateのtracked count再利用）。
  Tracked round6 packはdisjoint_pair_count0・pairwise intersection histogram
  {1:176400,8:514500}を報告済み。本sliceにはdisjoint partnerなし（そもそも
  固定軸を共有）。Global no-disjoint/new-spread非存在はtracked round6依存、
  本項は独立corroboration。
  
  **(4) 限界**
  固定軸L0,L∞を通るspreadsの完全enumeration。全て既知packに一致したため
  新spread・新partner・新2cover候補0。他軸を含むexotic spread、
  non-Desarguesian flock spreads、全spread orbits、新trade/非対称2cover非存在
  は示さない。Round28 restricted moment theoremとは独立の計算結果。
  Tracked `w37-spread-cliques-round29-20261227`0.57MB。
---

## 要約

Round28のsymmetric-mapモデルを用い、固定軸L0,L∞を通る全spreadを
self-adjoint graphの48-clique exhaustive censusで分類しました。
343 maps中nonsingular294本、graphは294 vertices・37,023 edges・degree
{251:168,253:126}。独立3 criterionが全43,071 pairs一致。Bitset DLXと
独立Pythonが同じ**21解**（nodes25,957/dead1,627）を返し、内訳は標準S0
1個（tracked index8）と非standard profile[6,7^6] 20個（tracked indices
0..7,9..20）。**全21が既知1176 packに一致し新exotic spread0**でした。
68600 skew pairs×local count21/1225=1176でpack総数とも整合。
Fixed-axis sliceの完全negativeであり、他軸・flock spreads・全spreads分類や
新2cover非存在の証明ではありません。
