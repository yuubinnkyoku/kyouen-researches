---
id: K1955
title: "E2 census twin対合補題: T(d1,d2,r)=(r−d2, r−w−d2, r)（w=d1−d2）は4点共円行列式 Dfun(a,b,c)=(a²+1)(2c−3b)+(b²+4)(3a−c)+(c²+9)(b−2a)（(0,0),(1,d1),(2,d2),(3,r) の共円条件）を保存する多項式恒等式 Dfun(T(P))=Dfun(P) を満たす（Z[d2,w,r]上の係数完全展開・9モノミアルで機械証明）、Tは対合で不動点はちょうど t=r−w−2d2=0 の線、除外行条件（d1=d2∧r=0、d2=2d1∧r=3d1）はTで保存される（twin除外⟹元除外: w=r=0またはw=−r/3∧d2=2r/3は元行自身の除外条件に帰着）、よってcensus（box内完全列挙）はT閉包になる: 668線=332 twin対+4不動点（neg(1,1)のt=0線）、これがcensusの251個のw値すべてが複数線を持つ（単独w=0）という観測を説明する"
kind: proposition
status: proved
topics: [circle-4, census, branch-structure, involution, polynomial-identity, coordinate-structure]
aliases: [twin involution, twin closure, Dfun-preserving involution, census w-multiplicity]
relations:
- type: related
  target: K1943
  note: Dfun（4点共円行列式）の座標レベルの対称性として、twin対合がDfunを保存する。同一(w,r)に対する2円（±s双対）の存在構造の座標明示版
- type: related
  target: K1947
  note: 668点census（sha256 ef6249ba）の構造補題。T閉包（332対+4不動点）と251 w値すべて複数線が機械検証対象
- type: related
  target: K1956
  note: 本補題がK1956のsame-w衝突センサスにおける「単独w=0」の観測を説明する
- type: related
  target: K1953
  note: quartet構成点のt=±τ(r+3w)双対（primary/twin）と5点円構造の座標基盤。twinは同一(w,r)・異(d1,d2)で、r-flip（同一分岐・異r）や5点円（同一(d1,d2)・異r）とは別の対合
artifacts:
- path: research/experiments/e2-collision-census-20261209/scripts/e2_collision_census.js
  role: verifier
  note: S5bセクション: 多項式エンジン（Z[d2,w,r]・指数キーMap）によるDfun(T(P))=Dfun(P)の係数完全展開証明、不動点=t=0の全数検証、census T閉包668/668
- path: research/experiments/e2-collision-census-20261209/output/e2_collision_census_run1.log
  role: log
---

# E2 census twin対合補題（K1955）

## 命題（全称証明）

整数 w, d2, r、d1=d2+w に対し **T(d1,d2,r) = (r−d2, r−w−d2, r)** と置く。

1. **Dfun保存（多項式恒等式）**: Dfun(d1,d2,r) = Dfun(r−d2, r−w−d2, r) が Z[d2,w,r] 上で恒等的に成立。証明は係数完全展開（スクリプト内蔵の多項式エンジンで両辺を展開し9モノミアルの係数が完全一致することを機械検証）。T像は元と同じ w（(r−d2)−(r−w−d2)=w）と同じ r を持つ。
2. **対合**: T(T(P)) = P（直接計算）。
3. **不動点**: T(P)=P ⟺ r−d2=d1 ∧ r−w−d2=d2 ⟺ r=w+2d2、すなわち t=r−w−2d2=0。censusではneg(1,1)（τ=0）の4線が該当。
4. **除外行の保存**: twinが除外行なら元も除外行。(a) twinが d1'=d2'∧r=0 ⟹ w=0∧r=0 ⟹ 元も d1=d2∧r=0 で除外。(b) twinが d2'=2d1'∧r=3d1' ⟹ d2=2r/3・w=−r/3 ⟹ 元は d2=2d1∧r=3d1 を満たし除外。
5. **census閉包**: censusはbox（|w|≤W・|r|≤R）内の完全列挙であり、Tは(w,r)を保存するのでbox性も保存。よって除外されない全census行のtwinはcensus行。668線 = 332 twin対 + 4不動点として機械検証済み。

## 帰結

- censusの251個のw値はすべて複数の線を持つ（単独w=0）。各census行は同(w,r)のtwinを持ち、t=0の4線を除いて必ず相異なる。
- 同一(w,r)に属す2円（K1947のmaster方程式の±s双対）は、この対合で結ばれる。twin対のtは符号が逆（t=±τ(r+3w)）。
- t=r+w−2d1=r−w−2d2 の再構成パラメタはtwinで t↦−t となる（h₁,h₂はtwin間で移り変わる）。

## 限界

- 恒等式・対合・除外保存は全称。census T閉包の数値（332+4）は668点boxでの検証。