---
id: K2304
title: "RS(g,w,f)右分割族（proved）: 25非V 4ブロックチェーンの群A（右分割4m+1文法・8チェーン46状態）が3パラメータ族RS(g,w,f)に完全統一——状態形式+到達可能性文法+inc閉形式がパラメータボックス上で全称機械検証（16ラン・2196チェック）、46 census状態をbyte-exact再現、cap-20窓[3,22]で11チェーンのRSスライスがbiconditional、さらにRS格子の対角線チェーン4本・交差2本・census不可視のRS(1,3,1)を特定"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, rs-right-split-family, exchange-graph, census-reconciliation, reachability-grammar, inc-closed-form, rs-lattice-geometry]
aliases: [rs-family, theorem-rs, right-split-family, group-a-family, rs-biconditional-slice, rs-lattice-diagonals]
relations:
  - type: extends
    target: K2303
    note: "K2303次課題の筆頭「25非V 4ブロックチェーンの族化: 群A/群Bの到達可能性チェーン構成が本体」の**群A側の完全回答**。群A（sorted signature [0,0,0,1/2,1/2,4,4,4]・右分割4m+1文法・8チェーン）の全46状態が、3パラメータ族 RS(g,w,f)（g≥1, w≥0, f≥1, e=(m−2−g−w(g+2)−f)/2 ≥ max(1−f,−1)、e=−1はw=0のみ・f≥2）の状態形式 B1∪B2∪B3∪B4（B1={−(g+1)} (w=0) / [−(g+1),−g+w−1] (w≥1)、B2=[w,w+e+f−1]、B3=[w+e+f+2,4m−f]、B4=[4m−f+2,4m+1]）に帰着し、**到達可能性文法（e≥1 / e=0・w=0 / e=0・w≥1 / e=−1の4ケース）がパラメータボックス上で全称機械検証**された（16サブドメインラン・全決定無条件・各ステップinc=2(y−x)+2≥4で単調、ゆえに **r(RS(g,w,f)(m)) = inc = m²/2+(1+7f+g+gw)m+C**、C(w=0)=3f+g−3f²/2+fg+g²/2、C(w≥1)=C(w=0)+fgw−gw²−g²w²/2）。inc閉形式は2独立導出（記号Faulhaberテレスコープ+1080点数値グリッド0不一致）。群B（左ドリフト1/2文法・6チェーン）は未解決のまま残る次課題"
  - type: related
    target: K2302
    note: "Theorem V（K2302）と同じ手法のRS版: composite coordinates（Y=w(g+1)）、矩形ボックス上の決定手続き、run分割（境界退化ケースの分離）、Faulhaberテレスコープによるinc閉形式の二重導出。RS版で新たに必要だった修正: ①F位相はf分割+entry/body/last分離（旧body範囲のk=0でF(0)の空capブロックが壊す）、②e=0のfull round矩形は [1,w−1]×[0,Y−2g−2] にタイト化必須（緩い角(w−1,Y−g−1)はカーブ外でclosing-step walker emptinessを偽装する——構築中に反例で発見した健全性クリティカルなボックス・タイトネス）、③w=1ランはアフィン代入Y:=g+1"
  - type: extends
    target: K2297
    note: "K2297残課題②（ラダー外二次族の完全分類）のcensus側会計をさらに更新: 25非V 4ブロックチェーンのうち**14本がRS状態を含み**、8本が定数(g,w,f)のRSチェーンとして完全に族へ帰着、4本がRSパラメータ格子の**直線（対角線）**（idx 10: g-walk (+2,0,0,0)/+2m、idx 13: (g,e)反対角線 (−2,0,0,+2)、idx 16/23: w-walk (0,±2,0,∓2/4)）——K2303 part FのV格子直線現象のRS版、2本が交差チェーン（RS状態ちょうど1つ、idx 11/12）。状態単位の全称証明なので方向は問わず、これら全チェーンの到達可能性・r=incは即座に従う"
  - type: related
    target: K2288
    note: "RS族の証明は全称（全m）なのでcensus窓[3,22]外でも有効。census不可視のRS状態はRS(1,3,1)の@13,@15の2つのみ（m<111なのでK2288のm≥111定理の境界に影響なし）——K2303の6不可視V状態のRS版"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-rs-family-0324z-20261214/scripts/rs_family.py
    role: verifier
    note: "本体検証器（parts X/S/B/E・RS_FAMILY_OK・2196チェック・3回実行byte-identical）。X: inc閉形式の記号証明+数値グリッド+census inc_form照合。S: 16サブドメインラン（R1-R4/F1,F2/R5-R8b/R9-R12）で状態形式と文法を全称検証。B: 46 census状態をbyte-exact再現・canon path一致・inc三重一致。E: cap-20窓[3,22]で完全(g,w,f)走査→11チェーン・50状態のbiconditional"
  - path: research/experiments/parabola-ddim-moment-curve-s0-rs-family-0324z-20261214/scripts/rs_slice.py
    role: verifier
    note: "censusスライス会計検証器（parts S1/S2/S3・RS_SLICE_OK・46チェック・2回byte-identical・rs_family.py非依存の独立再導出）。S1: 50予測状態・11チェーン・census 8チェーンのms一致。S2: 446出版チェーンへの帰属（48可視・2不可視=RS(1,3,1)@13,15のみ・10状態が複数チェーンに所属=grouping非partition）。S3: 25非VチェーンのRS内容分類（8定数+4対角線（方向ベクトル単一性assert）+2交差+11非RS）"
  - path: research/experiments/parabola-ddim-moment-curve-s0-rs-family-0324z-20261214/output/rs-family-log.json
    role: data
    note: "2196機械チェック行"
  - path: research/experiments/parabola-ddim-moment-curve-s0-rs-family-0324z-20261214/output/rs-slice-log.json
    role: data
    note: "46機械チェック行"
---

# RS(g,w,f)右分割族: 群Aの完全統一（proved）

## 1. 対象と主張

K2303が次課題とした「25非V 4ブロックチェーンの族化」のうち、群A（8チェーン・46状態・右分割4m+1文法）を閉じた。

- **主張（PROVED・全称）**: 群Aの全状態は3パラメータ族 RS(g,w,f)（g≥1, w≥0, f≥1、e=(m−2−g−w(g+2)−f)/2 ≥ max(1−f,−1)、e=−1はw=0のみ・このときf≥2）の状態形式
  B1∪B2∪B3∪B4（B1={−(g+1)} (w=0) / [−(g+1),−g+w−1] (w≥1)、B2=[w,w+e+f−1]、B3=[w+e+f+2,4m−f]、B4=[4m−f+2,4m+1]）
  であり、W(m)から文法
  - e≥1: (0,0), (0,1)×g, (1,1), [(1,2)×g,(1,1)]×w, (2,2)×(e−1), (2,3)×f
  - e=0, w=0: (0,0), (0,1)×g, (1,2), (2,3)×(f−1)
  - e=0, w≥1: (0,0), (0,1)×g, (1,1), [(1,2)×g,(1,1)]×(w−1), (1,2)×g, (1,2), (2,3)×(f−1)
  - e=−1 (w=0): (0,0), (0,1)×(g−1), (0,2), (1,2), (2,3)×(f−2)

  で到達可能。全ステップが合法（y−x≥1、x≠y、x≠y+2を包括）で、全マージ/非マージ/空性決定がパラメータボックス上で無条件。各ステップinc=2(y−x)+2≥4>0で単調なので
  **r(RS(g,w,f)(m)) = inc = m²/2+(1+7f+g+gw)m+C**（C(w=0)=3f+g−3f²/2+fg+g²/2、C(w≥1)=C(w=0)+fgw−gw²−g²w²/2）。
  任意のcap cに対する存在域はこの二次不等式とパリティ領域で決まる（Theorem Vと同型）。

- **census側の帰結（computed・機械検証）**:
  1. **Part B**: 8 censusチェーン（RS(1,0,1), RS(1,0,2), RS(1,1,1), RS(1,2,1), RS(2,0,1), RS(2,1,1), RS(3,0,1), RS(4,0,1)、(g,w,f)は各チェーンで定数）の46状態すべてを文法+出版sym_applyでbyte-exact再現、canon path一致、norm-inc==census inc==閉形式の三重一致。
  2. **Part E（biconditional）**: cap-20窓[3,22]での完全(g,w,f)走査で可視RSチェーンは**11本**（census 8本 + (5,0,1), (1,3,1), (1,4,1)）。全m∈[3,22]で、予測cap-20 RS状態（50状態）はすべてcensus BFSに到達可能でinc==閉形式、かつBFS内でRS構造解を持つ状態はすべて予測リスト内（双方向biconditional）。
  3. **rs_slice.py（独立再導出）**: 50予測状態のうち48は出版チェーンに所属、**census不可視はRS(1,3,1)の@13,@15の2状態のみ**（どの出版チェーンにも属さない——K2303の6不可視V状態のRS版）。**出版チェーン分解はschema groupingであってpartitionではない**（10予測状態が複数チェーンに所属）。25非Vチェーンのうち**14本がRS状態を含む**: 8定数チェーン（群A本体）+ **4本のRS格子直線（対角線）**（idx 10: g-walk、idx 13: (g,e)反対角線、idx 16/23: w-walk、方向ベクトル単一性を検証——K2303 part FのV格子直線のRS版）+ 2交差チェーン（idx 11/12、RS状態ちょうど1つ）。残り11本はRS状態ゼロ（群B左ドリフト1/2文法6本+個別文法5本…実際の内訳はidx 7,8,14,15,17,18,19,20,21,22,24）。

- **帰結**: 群Aの8チェーン（および対角線4本・交差2本のRSメンバー）の到達可能性・r=inc公式・cap存在域はすべて状態単位の全称証明から即座に従う。

## 2. 方法

Theorem V（K2302）のcomposite coordinates決定手続きのRS版。16サブドメイルン（R1-R4: e≥1のw×e分割+prefix/widen rounds/descent/F(0) stitch、F1/F2: e≥1のF位相をf=1/f≥2分割しentry F(0)→F(1)・body F(k)→F(k+1) (k∈[1,f−2])・last F(f−1)→RSに分離、R5-R8b: e=0のw=0/w=1/w≥2×f=1/f≥2（w=1はアフィン代入Y:=g+1）、R9-R12: e=−1のg=1/g≥2×f=2/f≥3）。widen roundは記号(t,Z)を矩形ボックス t∈[1,T_HI], Z∈[0,Z_HI]（曲線Z=(t−1)(g+1)を含む）で検証し、e≥1は[1,w]×[0,Y−g−1]、**e=0のfull roundは[1,w−1]×[0,Y−2g−2]にタイト化**（緩い角はカーブ外でclosing-stepのwalker emptinessを偽装）。inc閉形式は記号Faulhaberテレスコープ（B1両分岐）と1080点数値グリッドの2独立導出で一致、census inc_formとも全fit済みチェーンで一致。rs_family.py 3回実行byte-identical（2196チェック）、rs_slice.py 2回byte-identical（46チェック、rs_family.pyに非依存の独立実装）。

## 3. 未解決・次課題

- **群B（左ドリフト1/2文法・6チェーン）の族化**が次の本体: B1/B2がslope 1/2で動く単点、B3=[0,j]、cap=[4,4m]（例: chain[98] m=15で{−7}∪{−2}∪[0,0]∪[4,60]）。状態文法は特定済み（K2303 Addendum 5 addendum）、到達可能性チェーン構成が未解決。nov-canon.jsonのBセクションにcanon pathデータあり。
- 11本の個別文法チェーン（slope −1/−1/2/1のB1ドリフト等）の族化。
- RS格子の方向分類: 対角線4本の方向ベクトル（(+2,0,0,0), (−2,0,0,+2), (0,+2,0,−2), (0,−2,0,+4) per +2m）の一般則・どの方向がcap-20で可視長≥3になるか（K2303のV版と同様の問い）。
- census不可視RS(1,3,1)の構造的位置づけ（なぜこのチェーンだけ出版チェーンを形成しないか）。
