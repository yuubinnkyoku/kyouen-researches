---
id: K2306
title: "XR(p,r)クロスラウンド族（sufficiency proved）: 25非V 4ブロックチェーンの個別文法idx 14（RS状態ゼロ・LD状態ゼロの唯一のチェーン）が2パラメータ族XR(p,r)に一般化——到達可能性文法 (0,0),(0,1)^p,(1,1),(1,2),[(2,2),(2,3)]^r が記号証明で全称機械検証（健全な正確下界プローバ・場合分割はr=0/r>=1のみ・27430チェック）、inc閉形式 m²+8m+(p+1)²−3r²−6r−3 は係数正確な2変数多項式恒等式、cap-20窓[3,22]で57予測のうちちょうどp+r<=4の6状態が予算内到達（51は予算外で非到達ではない）、census idx 14は対角線p+r=4、XR(2,1)@9はcensusシングルトン"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, xr-cross-rounds-family, exchange-graph, census-reconciliation, reachability-grammar, inc-closed-form, budget-visibility]
aliases: [xr-family, theorem-xr, cross-rounds-family, idx14-family, xr-budget-triangle]
relations:
  - type: extends
    target: K2303
    note: "K2303次課題「25非V 4ブロックチェーンの族化」の個別文法11本のうち**idx 14を閉じた**（残り10本）。idx 14は25チェーン中でRS状態ゼロ・LD状態ゼロの唯一のチェーンで、2パラメータ族 XR(p,r)(m) = {−(p+1)}∪[−1,r−1]∪[r+3,4m−1]∪{4m+1}、ドメイン p≥2, r≥0、関係式 m=p+3r+4 の対角線 p+r=4（XR(4,0)@8, XR(3,1)@10, XR(2,2)@12、byte-exact、inc 150/184/222）。**到達可能性文法 (0,0),(0,1)^p,(1,1),(1,2),[(2,2),(2,3)]^r が記号証明（xr_family.py Part S）でドメイン全点について全称機械検証**された（状態形式は関係式代入後 (p,r,u) アフィン、全合法性/マージ/非マージ/空性決定が正確アフィン比較、プローバはK2305の健全設計=逐変数正確最小化 u→p→r のみ、場合分割はP2余り空性がちょうどr=0で反転するr=0/r≥1のみ、r≥1側はr:=R+1再パラメータ化、generic round j∈[1,R]はR=0で空範囲=vacuous健全、最終round j=R+1で(2,3)がB3最大値4m→{4m+1}を分割）。全ステップ合法かつinc=2(y−x)+2≥4単調、ゆえに **r(XR)=inc(XR)=m²+8m+(p+1)²−3r²−6r−3**（Part Xで2変数多項式として係数正確に証明、数値フィッティングなし）。census側の新事実: 族は出版チェーンと交差し、XR(2,0)@6=chain 11のm=6メンバー、XR(3,0)@7=chain 12のm=7メンバー（単交差点）、**XR(2,1)@9は到達可能だがどの出版チェーンにも含まれないcensusシングルトン**（端点形式群付けでは3メンバーのアフィン直線が作れない）。窓会計: cap-20窓[3,22]で57予測状態のうち**ちょうどp+r≤4の6状態だけが予算内到達**（残り51はp+r≥5でBFSノード予算外=予算アーティファクトであり非到達ではない、sufficiencyはPart Sで無条件）、到達可能XR形状状態で関係式違反はゼロ・予測外もゼロ"
  - type: extends
    target: K2305
    note: "K2305が残課題とした「個別文法11本」の第一本を閉じた（残り10本）。プローバ設計（健全な逐変数正確最小化・正確等式マージ・決定不能はエラーで場合分割要求・空範囲ループのvacuous健全性・種(0,0)からの遡行）を(p,r,u)ドメインに再利用——LDの(a,c,t,u)ドメインと違いpとrにcouplingがないぶん単純"
  - type: related
    target: K2304
    note: "非重複確認（構造的・手計算）: XR≠RS（RS(g,w,f)のB2 lo=w≥0に対しXRはB2 lo=−1、f=1ならB4 singleton{4m+1}・B3 hi=4m−1は一致するがB2=[0,e]≠[−1,r−1]）、XR≠LD（LDのB4=[4+s+t,4m]は最大4m・4m穴なしに対しXRはB4={4m+1}・B3 hi=4m−1で4mが穴）"
  - type: related
    target: K2302
    note: "idx 14は出版full-census V-scanで非V確定済み（メンバーはいかなるVパラメータにも解けない）。Theorem V/RS/LD/XRで共通の手法: アフィン状態形式の記号全称検証"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-xr-family-0402z-20261214/scripts/xr_family.py
    role: verifier
    note: "Theorem XR検証キット（parts S/X/B/E/C・XR_FAMILY_OK・27430チェック・2回実行byte-identical）。S: 記号sufficiency証明（正確アフィンプローバ _min_sub: u→p→r逐変数正確最小化、pは係数正のとき2、rは0、非有界はNone=loud FAIL）。X: inc閉形式の2変数多項式恒等式（Faulhaber、係数正確比較、フィッティングなし）。B: census調整（idx 14対角線3メンバーbyte-exact・inc三重一致、chain 11/12との交差点、XR(2,1)@9シングルトン会計）。E: 窓会計[3,22] cap 20m（57予測、p+r≤4の6状態予算内到達、51予算外、形状違反ゼロ・予測外ゼロ）。C: 628点ボックスリプレイ（p≤40×r≤15+遠点(99,0),(2,30),(60,25),(200,50)、m最大1354）byte-exact・経路inc==norm恒等式==閉形式"
  - path: research/experiments/parabola-ddim-moment-curve-s0-xr-family-0402z-20261214/output/xr-family-log.json
    role: data
    note: "606機械チェック行（checks: 27430、全Part S証明決定を個別ログ、ルーチン検証は計数と要約）"
---

# XR(p,r)クロスラウンド族: idx 14の一般化（sufficiency proved）

## 1. 対象と主張

K2305が残課題とした個別文法11本のうち、idx 14（25非Vチェーン中でRS状態ゼロ・LD状態ゼロの唯一のチェーン、ms [8,10,12]、inc_kind unfitted、B1ドリフトslope 1/2）を閉じた。

- **主張（PROVED・全称・sufficiency）**: idx 14の3メンバーは2パラメータ族
  XR(p, r)(m) = {−(p+1)} ∪ [−1, r−1] ∪ [r+3, 4m−1] ∪ {4m+1}、
  ドメイン p≥2, r≥0、関係式 m = p+3r+4
  の対角線 p+r=4 であり（XR(4,0)@8, XR(3,1)@10, XR(2,2)@12）、族の全状態がW(m)から文法
  (0,0), (0,1)^p, (1,1), (1,2), [(2,2),(2,3)]^r
  で到達可能（**記号証明・ドメイン全点**）。関係式は到達可能性予算: (1,2)後の中間ブロック[2,3r]を各generic roundが3ずつ縮め（1点をB2へ、2点をB3へ）、最終roundが最後の対[r+1,r+2]をちょうど消費、r=0では(1,1)の時点で中間ブロックが消える。ドメインp≥2はB1/B2分離が強制（p=1ならB1={−2}がB2 lo=−1と隣接）。全ステップ合法（y−x≥1、x≠y+2、inc=2(y−x)+2≥4単調）で、ゆえに
  **r(XR(p,r)(m)) = inc(XR) = m² + 8m + (p+1)² − 3r² − 6r − 3**
  （Part Xで2変数多項式恒等式として係数正確に証明）。census対角線p=4−r（m=8+2r）に制限すると閉形式はmの二次式で、idx 14の「unfitted」ラベル（3メンバー・フィッティングなし）を説明する。
- **census側の帰結（computed・機械検証）**:
  1. idx 14全3メンバーbyte-exact再現・inc三重一致（閉形式==BFS inc==経路inc = 150/184/222）。
  2. 族は出版チェーンと交差: XR(2,0)@6 = chain 11のm=6メンバー、XR(3,0)@7 = chain 12のm=7メンバー（単交差点、これらのslope −1/2ドリフトチェーンの他メンバーはXR状態でない）。
  3. **XR(2,1)@9は到達可能だがどの出版チェーンにも含まれない**（端点形式群付けで3メンバーのアフィン直線が組めないcensusシングルトン、族視点が生む新可視性事実）。
  4. cap-20窓[3,22]完全走査: 57予測状態のうち**ちょうどp+r≤4の6状態**（XR(2,0)@6, XR(3,0)@7, XR(4,0)@8, XR(2,1)@9, XR(3,1)@10, XR(2,2)@12）だけが予算内到達、残り51（すべてp+r≥5）はBFSノード予算外。**これは予算アーティファクトであって非到達の主張ではない**（sufficiencyはPart Sで無条件）。到達可能状態のうちXR形状に構造解決するものは関係式違反ゼロ・予測外ゼロ。
- **明示的にNOT proved（necessity）**: 到達可能なXR形状状態が関係式を満たすという**必要性方向はcap-20窓[3,22]の有限完全列挙のみ**。

## 2. 方法

Theorem LD（K2305）の記号検証手法の(p,r,u)ドメイン版。関係式代入後、文法に沿う全状態形式が (p,r,u)（u=ラウンド変数）アフィンになるので、全決定を正確アフィン比較で証明。プローバ _min_sub はK2305の健全設計（逐変数正確最小化 u→p→r、uはアフィン上下界で正確代入、pは係数正のとき2、rは0、非有界係数はNone=loud FAIL）。場合分割はr=0/r≥1のみ（P2余り空性がちょうどr=0で反転、r≥1側はr:=R+1再パラメータ化でR≥0がプローバのr最小値0と正確一致）。ラウンド: generic j∈[1,R]（R=0すなわちr=1で空範囲=vacuous健全、小rの別分割不要）+ 明示的最終round j=R+1（(2,2)が最後の対[r+1,r+2]を分割、(2,3)がB3最大値4m→{4m+1}を分割、rem [r+3,4m−1]）。両分岐の最終形式が同一のuniform形式XR(p,r)に置換で一致することを証明。inc閉形式はFaulhaber展開を2変数多項式として表現し係数正確比較（数値グリッドは補強であって証明ではない）。xr_family.py 2回実行byte-identical（27430チェック、全Part S証明決定を個別ログ、ルーチン検証は計数と要約）、628点ボックス+窓+censusを出版sym_apply・出版BFSで検証。

## 3. 未解決・次課題

- **必要性方向**: 窓外での「到達可能XR形状状態⇒関係式・族所属」の全称証明（rs_family Part E類推）がTheorem XRの残り半分。
- 個別文法**残り10本**の族化（25チェーンのうち群A=RS 8本・群B=LD 6本・idx 14=XR 1本が族に帰着し、one-off 11本のうち残る10本。chain 11・12はXRと単交差するslope −1/2ドリフトのone-off候補で、族化の次の標的候補）。
- **予算三角形p+r≤4の説明**: cap-20m BFSフロンティアの深さモデルで、なぜ可視カットがちょうどp+r=4で入るか（XR文法の長さ3+p+2rとBFSノード予算20mの比較的一般則）。
- XR(2,1)@9のようなcensusシングルトンの会計: 25チェーン群付けが見落とす到達可能4ブロック状態の総数の見積り。
