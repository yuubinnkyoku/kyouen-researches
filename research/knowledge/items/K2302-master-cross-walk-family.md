---
id: K2302
title: "s0マスタークロスウォーク族V(p,k,a,l)の到達可能性全称証明（Theorem V: 明示チェーンC(p,k,a,l,h)=(0,0),(0,1)×p,(1,1),[(1,2)×p,(1,1)]^(k−1),(1,2)×a,(2,2),[(2,3)×a,(2,2)]^l,(3,3)×hがW(m)→V(p,k,a,l)(m)=[−1−p,−p+k−2]∪[k−1−a,k+l−1−a]∪[k+l,k+l+h]∪[m−2−p−S−l(a+1)−h,4m]（S=(k−1)(p+1)+a・M0=p+5+(k−1)(p+1)+a+k+l(a+2)・m=2h+M0）の合法パスで、全merge/非merge/空性判定が6つのh×l部分定義域上無条件（合成座標S,T,rで全状態形式をaffine化・ボックス決定は真の曲線を含みsound・1002決定）・inc(V)=m²/2+(pk+al+a+1)m+(p+2)k(p−a−pk/2−al)+(a(a+2)/2)(1−l²)がFaulhaber恒等式とステップ和テレスコープの2独立導出で一致→r(V)=inc(V)が全q≥1,a≥1,k≥1,l≥0,h≥0で成立し任意cap Cでreachable⟺C≥inc公式）+ Corollary V1: W(p,a)=V(p,1,a,0)（K2301は(k,l)=(1,0)スライス・多項式恒等式）+ Corollary V2: G~_s=V(2s−2,1,1,0)（スライスのスライス・推移で証明）+ Corollary V3: 支配クラスタ40チェーン213状態すべてがV族（14 W+26 non-W・出版byte-exact再現・cap-20存在域双条件・244 present=93W+151新・797中356状態構造化で残441）+ E2b（0158z+e erratum訂正）: sorted signatureは45チェーンで残り5つはV族パラメータ格子の対角線チェーン——15メンバー全状態が一意にVパラメータに解ける（4本はa=2反対角線k=1・l+h_d一定で頭部はl=0コーナーW(p,2)、1本はa=1のk対角線p=3・h_d=0・k+l=3、incは対角線方向に非二次でcensusのunfitted分類を説明、censusチェーンは状態を共有するschema groupingで分割ではない）"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, master-cross-walk, exchange-graph, reachability, census-reconciliation, five-parameter-family, composite-coordinates]
aliases: [theorem-V, master-cross-walk-family, corollary-V1-W-slice, corollary-V2-Gt-slice-of-slice, corollary-V4-cap-region, forty-chains-unified, diagonal-v-chains, e2b-erratum]
relations:
  - type: extends
    target: K2301
    note: "K2301残課題「同一signature残り26チェーンの族化」（0110z Addendum 2のsecond cross-walk仮説）をクローズし全体を拡大: 支配クラスタ[0,0,0,0,0,1/2,1/2,4]の**全40チェーン213状態**（14 W+26 non-W）が単一**5パラメータ族V(p,k,a,l)**に統一。**V(p,k,a,l)(m)=[−1−p,−p+k−2]∪[k−1−a,k+l−1−a]∪[k+l,k+l+h]∪[m−2−p−S−l(a+1)−h,4m]**（p=q+a・q≥1,a≥1,k≥1,l≥0,h≥0・S=(k−1)(p+1)+a・M0=p+5+(k−1)(p+1)+a+k+l(a+2)・m=2h+M0）が明示チェーン**C(p,k,a,l,h)=(0,0),(0,1)×p,(1,1),[(1,2)×p,(1,1)]^(k−1),(1,2)×a,(2,2),[(2,3)×a,(2,2)]^l,(3,3)×h**でW(m)から到達可能。構造: (0,1)^pプレフィックスが左ウォーカーを降ろし、k−1個の**マージラウンド**[(1,2)×p,(1,1)]が(1,1)ブリッジで生成した新ウォーカーをちょうどp歩降ろして累積左区間に隣接吸収（無条件merge）し、最終レベル1ランはa≤p−1歩のみ（無条件非merge・q=p−a≥1）で歩き、(2,2)クロージングが中央ブロックから新ウォーカー{k}を切り出し、l個の**レベル2ラウンド**[(2,3)×a,(2,2)]が新ウォーカーをちょうどa歩降ろしてウォーカー複合体に吸収し、(3,3)^h降下が中央ブロックをちょうど食べ尽くす。**合成座標法**: 状態形式が2次組合せ(k−1)(p+1),l(a+1),(i−1)(p+1)を含むためS=(k−1)(p+1)+a,T=l(a+1),r=(i−1)(p+1)を補助変数として導入し全状態形式を(h,q,a,k,l,S,T,i,r,u)アフィン化、決定は真の曲線を含むボックスi∈[1,imax],r∈[0,rmax]上で行いsound、恒等式は合成座標で構築後S,T,rを定義に展開して比較。**6つのh×l部分定義域**（h∈{0},{1},≥2 × l∈{0},≥1）で実行（最小mでのブロック空性が退化するため・mergeパターン自体は全6実行で同一）・l≥1では最終レベル2ラウンドを本体ラウンドと分離検証。**1002決定がすべて無条件**（多項式恒等式または厳密affineコーナー最小値）・合法性はy−x≥1（sym_applyの両skipを包摂）。inc閉形式**inc(V)=m²/2+(pk+al+a+1)m+(p+2)k(p−a−pk/2−al)+(a(a+2)/2)(1−l²)**はFaulhaberノルム恒等式（X1）とステップincの記号総和（X3）の**2独立導出**で一致・全ステップinc≥4>0→**r(V(p,k,a,l)(m))=inc(V(p,k,a,l)(m))**が全定義域で成立→任意cap Cでreachable⟺C≥inc公式（Corollary V4: 存在域はm²+2(B−c)m+2C≤0の二次区間・B=pk+al+a+1）。具象交差: 出版byte-exact sym_applyでボックスp=2..12,a=1..p−1,k=1..3,l=0..3・全有効m∈[M0,min(M0+30,340)]の**12,672チェーン**+m≤4001の50 far-spot（p≤40,k≤9,l≤9,a=p−1極値）で全ステップ合法・終点一致・累積inc==公式==ノルム差"
  - type: verifies
    target: K2301
    note: "**Corollary V1**: W(p,a)=V(p,1,a,0)——K2301のブロック形式・inc公式がスライス代入で多項式恒等式として厳密再現（X2）。**Corollary V2**: G~_s=V(2s−2,1,1,0)——K2299はスライスのスライス（V1のa=1・p=2s−2・K2301 E2がG~_s==Wを具象検証済みなので推移で証明・新計算不要）。V族の全称証明はTheorem W/Hの独立再検証を含む"
  - type: extends
    target: K2297
    note: "K2297残課題②「ラダー外m²/2級二次族の完全分類」の最大塊（支配クラスタ40チェーン）を完全クローズ。census照合（Part E）: 全(p,k,a,l)（M0<111）・全有効m∈[1,111)で**V状態∈プール⟺inc≤20mが双条件的に一致**（244 present=93 Wスライス+151新・通過はV状態がQ/Q~/L/Gでないことの証明も含む: それらは2・3ブロックでV状態は4ブロック）。40チェーンはすべてVパラメータに解け（14が(k,l)=(1,0)=W・26がk≥2 or l≥1）・全端点形式・全フィットinc形式・全213メンバーmがbyte-exact再現・各チェーンのms==cap-20存在域。**797中356状態（L_k 72+G_s 40+V 244）が構造化済み**・残441（右分割4m+1族・左ドリフトslope−1/2族・負傾き族・multi-pass close族）。E4: 出版チェーンcensus（len≥3のみ報告）に構造上映らない26の非W Vメンバー（iso状態）を明示リスト"
  - type: related
    target: K2288
    note: "**E2b（computed・0158z+e erratum）**: sorted signature [0,0,0,0,0,1/2,1/2,4]は実は**45チェーン**にマッチし、40以外の**5チェーンはV族パラメータ格子の対角線チェーン**——**15メンバー全状態が一意にVパラメータに解ける**（0158z出版の「位置パターンが異なり任意パラメータでVでない」は**撤回**: 位置パターン引数は固定(p,k,a,l)ラインの否定でしかなく、censusチェーンは対角線方向にも走り得る）。構造: **4本はa=2反対角線**（k=1・p固定・l+h_d一定・lが1歩ずつ増加: p=3でl+h_d=2,3,4・p=4でl+h_d=2。頭部はl=0コーナー=**W(3,2)@{15,17,19}・W(4,2)@16**）、**1本はa=1のk対角線**（p=3・h_d=0・k+l=3: V(3,1,1,2)(16)→V(3,2,1,1)(18)→V(3,3,1,0)(20)）。**15状態のうち13は40固定ラインチェーンのメンバーとも共有**（censusチェーン分解はschema groupingで状態の分割ではない）・残り2状態（V(4,1,2,2)(20)・V(3,3,1,0)(20)）はlen<3ライン上。**incは対角線方向にmの二次式でない**（連続一次差分が異なる）のでcensusのincフィットはunfitted——分類の説明。E1/E2/E3/E4の数値は一切不変（状態レベル検証）・境界分解のone-offプール（833→797）の会計に変更なし・K2288のm≥111定理には影響しない"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-master-walk-0158z-20261214/scripts/master_walk.py
    role: verifier
    note: "Part X（inc閉形式をFaulhaberノルム恒等式X1とステップ和テレスコープX3の2独立導出でassert+W2スライス恒等式X2）・Part S（合成座標Poly環・6つのh×l部分定義域実行・SV0..SV7をラウンド指数iで帰納ステッチ・1002決定すべて無条件・合法性y−x≥1・空性/mergeはprep特化後のconst判定か厳密affineコーナー最小値）・Part B（出版byte-exact sym_applyで12,672チェーン+50 far-spot m≤4001）・Part E（出版592 remainderロード・E0b W93再生・E1全(p,k,a,l)双条件・E2b 5対角線チェーンのV解・対角線構造・状態共有・inc非二次の全assert（0158z+e erratum版）・E2 40チェーン213メンバー再現・E3被覆再会計797=72+40+244+441・E4 iso状態26リスト）。2回実行byte-identical・MASTER_WALK_OK"
  - path: research/experiments/parabola-ddim-moment-curve-s0-master-walk-0158z-20261214/output/master-walk-log.json
    role: data
    note: "全1018機械チェック行（X:3, S:1003, B:2, E:10——0158z+e版。E2b erratumでE行更新・part F追加でF1/F2/F3行・E4行は40ライン外の意味に訂正）の逐次記録"
  - path: research/experiments/parabola-ddim-moment-curve-s0-master-walk-0158z-20261214/scripts/poly_core.py
    role: library
    note: "名前ベース単項式の多変数多項式環（Fraction係数・subst・expand・affine_min）"
---

# マスタークロスウォーク族V(p,k,a,l)の全称証明（Theorem V）、40チェーン統一、E2b対角線Vチェーン（0158z+e erratum）

## 1. 対象と主張

d=2m・W=((0,m−1),(m+1,4m))・cap=20m。K2301（Theorem W）は支配クラスタ14チェーンをW(p,a)に統一し、0110z Addendum 2は残り26チェーンを「second cross-walk」仮説として地図化した。本項はその仮説をクローズし拡大する: **支配クラスタの全40チェーンが単一5パラメータ族V(p,k,a,l)のインスタンス**であり、その到達可能性を全称証明する。

- **Theorem V（主成果・proved・全称）**: **V(p,k,a,l)(m)=[−1−p,−p+k−2]∪[k−1−a,k+l−1−a]∪[k+l,k+l+h]∪[m−2−p−S−l(a+1)−h,4m]**（q≥1,a≥1,k≥1,l≥0,h≥0・p=q+a・S=(k−1)(p+1)+a・M0=p+5+(k−1)(p+1)+a+k+l(a+2)・m=2h+M0）に対し、明示チェーン **C(p,k,a,l,h)=(0,0),(0,1)×p,(1,1),[(1,2)×p,(1,1)]^(k−1),(1,2)×a,(2,2),[(2,3)×a,(2,2)]^l,(3,3)×h** が合法な単位交換パスW(m)→V(p,k,a,l)(m)である。**全merge/非merge/空性判定が6つのh×l部分定義域上すべて無条件**（多項式恒等式または厳密affineコーナー最小値・Theorem Wを超える一般化でケース分割不要を維持）。構造: k−1個のマージラウンド[(1,2)×p,(1,1)]が新ウォーカーをp歩降ろして累積左区間に隣接吸収し、最終レベル1ランはa歩のみ（q=p−a≥1で非merge）、(2,2)がウォーカー{k}を切り出し、l個のレベル2ラウンド[(2,3)×a,(2,2)]が新ウォーカーをa歩降ろして複合体に吸収し、(3,3)^h降下が中央を食べ尽くす。
- **inc閉形式（2独立導出）**: **inc(V)=m²/2+(pk+al+a+1)m+(p+2)k(p−a−pk/2−al)+(a(a+2)/2)(1−l²)**（X1: Faulhaber恒等式、X3: ステップincの記号総和——両者が多項式として一致）。全ステップinc=2(y−x)+2≥4>0→**r(V(p,k,a,l)(m))=inc(V(p,k,a,l)(m))**→**任意cap CでV∈reachable(m,C)⟺C≥inc公式**（Corollary V4: 存在域m²+2(B−c)m+2C≤0）。
- **Corollary V1/V2（proved）**: **W(p,a)=V(p,1,a,0)**（K2301はスライス・X2多項式恒等式）、**G~_s=V(2s−2,1,1,0)**（K2299はスライスのスライス・推移で証明）。V族の全称証明はTheorem W/Hの独立再検証を含む。
- **Corollary V3（census・computed・[1,111)完備）**: 全(p,k,a,l)（M0<111）・全有効mで**V状態∈プール⟺inc≤20mが双条件**（244 present=93W+151新）。**40チェーンすべてがVパラメータに解ける**（14 W+26 non-W・213メンバーがbyte-exact再現・ms==cap-20存在域）。**797中356状態（L72+G40+V244）が構造化**され残441。E4: 出版censusに映らない26 iso状態を明示リスト。
- **E2b（computed・0158z+e erratum訂正）**: sorted signatureは**45チェーン**にマッチし、残り**5チェーンはV族パラメータ格子の対角線チェーン**——**15メンバー全状態が一意にVパラメータに解ける**。0158z出版の「位置パターンが異なり任意パラメータでVでない」は**撤回**（位置パターン引数は固定(p,k,a,l)ラインの否定でしかない）。**4本はa=2反対角線**（k=1・p固定・l+h_d一定・頭部はl=0コーナーW(3,2)@{15,17,19}・W(4,2)@16）、**1本はa=1のk対角線**（p=3・h_d=0・k+l=3）。**13状態は40固定ラインチェーンと共有**（census分解はschema groupingで分割ではない）・2状態はlen<3ライン上。**incは対角線方向に非二次**（連続一次差分が異なる）→censusのunfitted分類の説明。E1〜E4の数値は不変。

## 2. 証明方法

合成座標Poly環（変数h,q,a,k,l,S,T,i,r,u・Fraction係数・名前ベース単項式）で全状態をアフィン形式で表現。2次組合せ(k−1)(p+1),l(a+1),(i−1)(p+1)は補助変数S,T,rとして導入し、決定は真の曲線r=(i−1)(p+1)を含むボックスi∈[1,imax],r∈[0,rmax]上で実行（sound）。多項式恒等式は合成座標で構築後expand()でS,T,rを定義に置換してから比較。実行は6つのh×l部分定義域（h∈{0},{1},≥2 × l∈{0},≥1）で、h=0では中央ブロックが1ステップ早く消滅し、l≥1では最終レベル2ラウンドを本体ラウンド（i∈[1,l−1]）と分離（i:=l,r:=T−a−1代入）。mergeパターン自体は全6実行で同一。空性/merge判定はrun特化（h,l固定代入）後にconstなら即決定、そうでなければ厳密affineコーナー最小値。合法性はy−x≥1（sym_applyの両skipを包摂）。SV0..SV7をラウンド指数iで帰納ステッチし、1002決定がすべて無条件。テレスコープはinc閉形式のFaulhaber導出（X1）とステップ和（X3）の2独立導出で相互検証。具象交差は出版byte-exact q20_extract.sym_applyで12,672チェーン（p=2..12,a=1..p−1,k=1..3,l=0..3・全有効m∈[M0,min(M0+30,340)]）+50 far-spot（m≤4001）。

## 3. 未解決・次課題

- **対角線構造の一般化**（E2b erratumが開いた次課題）: **K2303（part F）で大規模展開済み**——出版446チェーン中238がV格子の直線（全メンバーV状態・方向単一性機械検証・244 present中238被覆・6不可視・9交差・25非V 4ブロック新文法）。残りは25非Vチェーンの族化と格子方向の代数分類（a=1のl対角線のパリティ予想の検証を含む）。元の課題文: censusの446チェーン中に他のsignatureの対角線チェーンがあるか。a=2反対角線はmがlあたり+2で歩むためcap-20 censusにlen≥3で現れる（p=5以上・l+h_d≥5の長い反対角線がcensus範囲外でどこまで伸びるか）。a=1のl対角線はmが+1でパリティを跨ぐためcensusに現れない予想（262はk対角線）。対角線方向のinc一般式（lをmの関数として代入した非二次形）の導出。
- 残441状態の族分解（右分割4m+1族・左ドリフトslope−1/2族・負傾き族・multi-pass close族）。K2297残課題②の完結条件は「797全状態の族化」。
- V族とL_k/G_sのinc階層の代数関係（iso-inc補題のV版）、swap対称性W(p,a)=W(a−1,p+1)のV版。
- 2259z2 kitのoneoff_structure.py fit_quadratic符号バグ修正は依然未実施（K2299 part Fでerratum記録済み・出版JSONはデータ正確）。
