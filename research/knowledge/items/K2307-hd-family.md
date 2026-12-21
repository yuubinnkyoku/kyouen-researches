---
id: K2307
title: "HD(a,k)族（sufficiency proved）: 25非V 4ブロックチェーンの個別文法idx 11・12（slope −1/2ドリフトの2本）が単一の2パラメータ族HD(a,k)に一緒に一般化——到達可能性文法 (0,0),(0,1)^a,[(1,1) iff k≥3],(1,2)^(k−2) が記号証明で全称機械検証（健全な正確下界プローバ・場合分割はk=2/k=3/k≥4のみ・48286チェック）、inc閉形式 m²+8m+(a+1)²+(k−2)²−4 は係数正確な2変数多項式恒等式、**2つのオーバーラップライン: HD(a,2)=RS(a,0,1)（k=2部分族はRSのe=0/w=0/f=1退化線そのもの）・HD(a,3)=XR(a,0)（k=3部分族はXRのr=0部分族全体）**で真に新しいのはk≥4、cap-20窓[3,22]で100予測のうちちょうど10状態がincキャップ内到達、**census可視領域はinc劣位集合=楕円a²+ak+k²−4a−7k≤5と正確に決定**（inc−20m=2(a²+ak+k²−4a−7k−5)は係数正確な恒等式、Addendum 10の議論の3番目の族への適用）、one-off残り10→8"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, hd-family, exchange-graph, census-reconciliation, reachability-grammar, inc-closed-form, budget-visibility, inc-sublevel-visibility]
aliases: [hd-family, theorem-hd, idx11-idx12-family, hd-visibility-ellipse, rs-degenerate-line-overlap, xr-r0-overlap]
relations:
  - type: extends
    target: K2306
    note: "K2306が残課題とした「個別文法10本」のうち**idx 11・12の2本を閉じた**（残り8本）。K2306が次の標的候補に指名したslope −1/2ドリフトの2チェーンが、単一の2パラメータ族 HD(a,k)(m) = {−(a+1)}∪{2−k}∪[3,4m−1]∪{4m+1}、ドメイン a≥k−1, k≥2、関係式 m=a+k+1 の2つの対角線（chain 11: HD(1,2)@4, HD(2,3)@6, HD(3,4)@8、inc 48/90/144、chain 12: HD(2,2)@5, HD(3,3)@7, HD(4,4)@9、inc 70/118/178、全byte-exact）。**到達可能性文法 (0,0),(0,1)^a,[(1,1) iff k≥3],(1,2)^(k−2)（k=2では単一の(1,2)がブロック[1,1]からwalker {0}を作ると同時にB3最大値4m→{4m+1}を分割）が記号証明（hd_family.py Part S）でドメイン全点について全称機械検証**された（状態形式は関係式代入後 (a,k,u) アフィン、全合法性/マージ/非マージ/空性決定が正確アフィン比較、プローバはK2305/K2306の健全設計=逐変数正確最小化 u→a→k のみ、場合分割は(1,1)余り空性がk=3で反転しk=2では(1,1)が非法となるk=2/k=3/k≥4のみ、k≥4側はk:=K+4再パラメータ化、generic rounds t∈[1,K]はK=0で空範囲=vacuous健全、明示的singleton-middle round t=K+1はblock2=[2,2]の余りがちょうど空（y==s）、最終roundがB3最大値4m→{4m+1}を分割）。全ステップ合法かつinc=2(y−x)+2≥4単調、ゆえに **r(HD)=inc(HD)=m²+8m+(a+1)²+(k−2)²−4**（Part Xで2変数多項式として係数正確に証明、数値フィッティングなし）。**2つのオーバーラップライン（byte-exact）**: HD(a,3)=XR(a,0)（a≥2、XRのr=0部分族全体がHDに含まれる）と **HD(a,2)=RS(a,0,1)**（a≥1、k=2部分族はTheorem RSのe=0/w=0/f=1退化線そのもの——e=(m−2−g−f)/2が関係式m=g+3上でちょうど0）。真に新しいHDの内容はk≥4（B2={2−k}≤−2はRSのB2 lo=w≥0・XRのB2 lo=−1のいずれの下で、LD/V構造も持たない）。窓会計: cap-20窓[3,22]で100予測状態のうち**ちょうど10状態**（k=2が5個・k=3が3個・k=4が2個）がincキャップ内到達、到達可能HD形状状態で関係式違反はゼロ・予測外もゼロ。**census可視領域の正確な決定（Part E2・PROVED）**: incは経路独立（norm恒等式）で出版bfsのcapは経路inc蓄積へのキャップゆえ、可視⟺inc≤20m⟺**楕円a²+ak+k²−4a−7k≤5**（inc−20m=2(a²+ak+k²−4a−7k−5)、係数正確、正定値、判別式1−4<0）。100予測全点で楕円判定==BFS cap-20m受理を機械検証。これはAddendum 10が予言した「W/V/RS/LDにもそのまま適用できる」議論の3番目の族への適用。可視性会計: 10状態すべてが出版チェーンに含まれ（censusシングルトンゼロ）、k=2の5状態はRS線（chains 0/1/3/5の最小m・RS g-walk線chain 10・RS (g,e)反対角線chain 13）、k=3の3状態はXR r=0線（chains 11/12/14）、k=4の2状態はchains 11/12"
  - type: extends
    target: K2305
    note: "K2305のプローバ設計（健全な逐変数正確最小化・正確等式マージ・決定不能はエラーで場合分割要求・空範囲ループのvacuous健全性）を(a,k,u)ドメインに再利用。HDはaとkにcoupling（a≥k−1）があるぶんXRより複雑で、_min_subはaminをパラメータ化（shared prefix: a:=k−1、k≥4分岐: a:=K+3、k=2分岐: a:=1）"
  - type: related
    target: K2304
    note: "オーバーラップラインHD(a,2)=RS(a,0,1)はK2304 Theorem RSのe=0/w=0/f=1退化線（B2=[0,e+f−1]=[0,0]がsingletonになるのはe+f=1すなわちe=0,f=1のときのみ、K2306出版時の「RSのB2はsingletonにならない」という手計算メモはこの退化線を見落としていた——hd_family.py Part Bの可視性会計が訂正）。k≥4での非重複は構造的（手計算）: RS B2 lo=w≥0、XR B2 lo=−1、いずれも{2−k}≤−2に届かない"
  - type: related
    target: K2302
    note: "idx 11/12は出版full-census V-scanで非V確定済み。Theorem V/RS/LD/XR/HDで共通の手法: アフィン状態形式の記号全称検証"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-hd-family-0414z-20261214/scripts/hd_family.py
    role: verifier
    note: "Theorem HD検証キット（parts S/X/B/E/E2/C・HD_FAMILY_OK・48286チェック・2回実行byte-identical）。S: 記号sufficiency証明（正確アフィンプローバ _min_sub: u→a→K逐変数正確最小化、aminパラメータ化、場合分割k=2/k=3/k≥4、k:=K+4再パラメータ化はsubst_k_reparam（旧k係数をKにそのまま繰り越す。定数代入subst_kとは別ヘルパーでassertが誤用を検出）、singleton-middle round t=K+1のy==s正確処理）。X: inc閉形式の2変数多項式恒等式（Faulhaber、係数正確比較、フィッティングなし）。B: census調整（chains 11/12全6メンバーbyte-exact・inc三重一致、オーバーラップラインHD(a,3)=XR(a,0)とHD(a,2)=RS(a,0,1)のbyte-exact検証、10可視状態の出版チェーン所属会計）。E: 窓会計[3,22] cap 20m（100予測、10状態キャップ内到達、形状違反ゼロ・予測外ゼロ）。E2: 可視性楕円（inc−20m=2(a²+ak+k²−4a−7k−5)の係数正確恒等式+100予測全点で楕円判定==BFS受理）。C: 973点ボックスリプレイ（k≤20×a≤60+遠点(99,2),(60,30),(150,50),(200,2)、m最大203）byte-exact・経路inc==norm恒等式==閉形式"
  - path: research/experiments/parabola-ddim-moment-curve-s0-hd-family-0414z-20261214/output/hd-family-log.json
    role: data
    note: "902機械チェック行（checks: 48286、全Part S証明決定を個別ログ、ルーチン検証は計数と要約）"
---

# HD(a,k)族: idx 11・12の一般化（sufficiency proved）

## 1. 対象と主張

K2306が残課題とした個別文法10本のうち、idx 11（ms [4,6,8]）とidx 12（ms [5,7,9]）の2本（ともにB1ドリフトslope −1/2、K2306が次の標的候補に指名）を閉じた。

- **主張（PROVED・全称・sufficiency）**: idx 11・12の全6メンバーは2パラメータ族
  HD(a, k)(m) = {−(a+1)} ∪ {2−k} ∪ [3, 4m−1] ∪ {4m+1}、
  ドメイン a≥k−1, k≥2、関係式 m = a+k+1
  の2つの対角線であり（chain 11: (a,k)=(1,2),(2,3),(3,4)、chain 12: (2,2),(3,3),(4,4)）、族の全状態がW(m)から文法
  (0,0), (0,1)^a, [(1,1) iff k≥3], (1,2)^(k−2)
  で到達可能（**記号証明・ドメイン全点**）。関係式は到達可能性予算: prefix (0,1)^aがaを消費し、(1,1)（k≥3でのみ合法）がwalker {0}を作り{k}をB3へ押し込み、中間ブロック[2,k−1]（サイズk−2）をk−2回の(1,2)ラウンドが各1点ずつ上からB3へ移しながらwalkerを1ずつ下げ、最終roundがB3最大値4m→{4m+1}を分割。k=2では中間は(1,1)の時点で既に空——実際ブロック[1,1]はsingletonで(1,1)は非法、単一の(1,2)がwalker作成と最大値分割を兼ねる。ドメインa≥k−1はB1/B2分離が強制（a=k−2ならB1={−(k−1)}がB2={2−k}と隣接、gap 0）。全ステップ合法（y−x≥1、x≠y+2、inc=2(y−x)+2≥4単調）で、ゆえに
  **r(HD(a,k)(m)) = inc(HD) = m² + 8m + (a+1)² + (k−2)² − 4**
  （Part Xで2変数多項式恒等式として係数正確に証明）。
- **オーバーラップ構造（byte-exact・PROVED）**: 族は既知の2定理と直線で交わる。
  1. **HD(a,3) = XR(a,0)**（a≥2）: XR（K2306）のr=0部分族全体。
  2. **HD(a,2) = RS(a,0,1)**（a≥1）: k=2部分族はRS（K2304）のe=0/w=0/f=1退化線そのもの（e=(m−2−g−w(g+2)−f)/2が関係式m=g+3上でちょうど0、B2=[0,0]がsingletonになるのはこの線のみ）。
  真に新しいHDの内容は**k≥4**（B2={2−k}≤−2）。
- **census側の帰結（computed・機械検証）**:
  1. chains 11/12全6メンバーbyte-exact再現・inc三重一致（閉形式==BFS inc==経路inc、48/90/144と70/118/178）。
  2. 可視性会計: 窓内の10到達可能HD状態はすべて出版チェーンに含まれる（**censusシングルトンゼロ**）——k=2の5状態はRS線（chains 0/1/3/5の最小m、RS g-walk線chain 10、RS (g,e)反対角線chain 13）、k=3の3状態はXR r=0線（chains 11/12/14）、k=4の2状態はchains 11/12。
  3. cap-20窓[3,22]完全走査: 100予測状態のうち**ちょうど10状態**だけがキャップ内で到達、残り90はincキャップ外（inc>20m）。**これはキャップの帰結であって非到達の主張ではない**（sufficiencyはPart Sで無条件）。到達可能状態のうちHD形状に構造解決するものは関係式違反ゼロ・予測外ゼロ。
  4. **可視領域の正確な決定（PROVED・Part E2）**: incは経路独立ゆえcensus可視⟺inc≤20m⟺**楕円a²+ak+k²−4a−7k≤5**（inc−20m=2(a²+ak+k²−4a−7k−5)、係数正確、正定値）。Addendum 10が予言した「W/V/RS/LDにもそのまま適用できる」議論の3番目の族への適用。
- **明示的にNOT proved（necessity）**: 到達可能なHD形状状態が関係式を満たすという**必要性方向はcap-20窓[3,22]の有限完全列挙のみ**。

## 2. 方法

Theorem LD/XR（K2305/K2306）の記号検証手法の(a,k,u)ドメイン版。HDはaとkにcoupling（a≥k−1）があるため、_min_subのa最小値をパラメータ化（shared prefixではa:=k−1、k≥4分岐ではk:=K+4代入後にa:=K+3、k=2分岐ではa:=1）。場合分割はk=2/k=3/k≥4のみ: (1,1)の余り空性がちょうどk=3で反転（ブロック[1,k−1]はk=3で対、k=2でsingletonかつ(1,1)非法）、k≥4側はk:=K+4再パラメータ化（subst_k_reparam: 旧k係数を新Kにそのまま繰り越す。定数代入用subst_kのassertがこの誤用を検出した）。ラウンド: generic t∈[1,K]（K=0すなわちk=4で空範囲=vacuous健全）+ 明示的singleton-middle round t=K+1（block2=[2,2]の余りがy==sでちょうど空、分割不要）+ 最終round（4m→{4m+1}分割）。3分岐すべての最終形式が同一のuniform形式HD(a,k)に置換で一致することを証明。inc閉形式はFaulhaber展開を2変数多項式として表現し係数正確比較。hd_family.py 2回実行byte-identical（48286チェック、全Part S証明決定を個別ログ、ルーチン検証は計数と要約）、973点ボックス+窓+censusを出版sym_apply・出版BFSで検証。

## 3. 未解決・次課題

- **必要性方向**: 窓外での「到達可能HD形状状態⇒関係式・族所属」の全称証明（rs_family Part E類推）がTheorem HDの残り半分（XR/LDと共通の残課題）。
- 個別文法**残り8本**の族化（25チェーンのうち群A=RS 8本・群B=LD 6本・idx 14=XR・idx 11/12=HDが族に帰着し、one-off 11本のうち残る8本）。
- オーバーラップ構造の示唆: 残るone-offチェーンも、RS/XR/HDのような既知族とのオーバーラップラインを低k端に持つ2パラメータ族の対角線として組にできるかが次の調査対象。
