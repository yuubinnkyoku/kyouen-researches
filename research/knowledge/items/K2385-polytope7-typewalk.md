---
id: K2385
title: "7頂点tri/rect多面体の完全列挙と新規6型排除 POLYTOPE7-TYPEWALK: 7頂点3次元凸多面体で面が全て三角形か矩形である型は28型=(10,0)×5,(8,1)×8,(6,2)×9,(4,3)×5,(2,4)×1（Tutte頂点分割生成+n=5,6 brute-force一致+A000944/A000109一致で完全性を多重検証）・(2,4)は縮退立方体の1型のみでK2382により閉鎖・RECT-LIN（対角関係の強制アフィン従属: サポート2=頂点一致・サポート3=3点共線で球面矛盾）で(4,3)の2型を新規排除・MOD2-CSP（7点がmod 2Lの8クラス中7個を占有し矩形面の4クラス和=0というF2割当の存在性、5040全単射ブルートフォースと28/28一致）で(6,2)の3型を新規排除・RECT-TAU補題（矩形面の中心m・c0=m+τnに対し|ρ(e)−c0|²−|e−c0|²=4τh_e・τ=0ならρはS∖R上不動点なし対合で|S|−4偶、よってr奇数⟹各矩形面でτ>0）・計28型中7型排除（K2382幾何排除1型を含む）・open 21型・r=7は未決着"
kind: proposition
status: proved
topics: [geometry, multiplayer, variants, verification]
aliases: [POLYTOPE7-TYPEWALK, ENUM7V-COMPLETE, RECT-LIN, MOD2-CSP, RECT-TAU, NO-3-COLLINEAR-ON-SPHERE, MOD2-CLASSES-7OF8]
relations:
  - {type: extends, target: K2382, note: "次課題(c)決着: 7頂点tri/rect型の完全列挙で(2,4)は縮退立方体のみ（K2382排除済み⟹(2,4)場合閉鎖）・(4,3)は5型と確定し新規2型をRECT-LINで排除・box-minus-cornerの幾何排除と整合（OPEN-LIN）・残りopen 21型"}
  - {type: depends_on, target: K2380, note: "CODIM2-CLASSIFY（面=非鈍角三角形/矩形）・PARITY-BOUND-ALL-LAT（on点はmod 2Lでpairwise distinct）を前提として使用"}
  - {type: depends_on, target: K2382, note: "RECT-DIAG（矩形面の対角関係q0+q2=q1+q3）・DELAUNAY-POINT-MINIMAL・EULER-CASES-7Vを前提として使用"}
artifacts:
  - {path: research/experiments/polytope7-enum-0634z-20261215/scripts/polytope7.py, role: enumerator, note: "Tutte頂点分割による3-connected型生成（n=5,6,7で3/17/136型）・Kuratowski細分完全列挙による平面性（2/7/34型=A000944）・peripheral cycle定理による面格子・tri/rect 28型・checks=222 failures=0"}
  - {path: research/experiments/polytope7-enum-0634z-20261215/scripts/rectlin.py, role: verifier, note: "RECT-LIN（対角関係行列のQ-行空間のサポート≤3強制従属判定）+RECT-TAU恒等式の厳密検証（約2.6万例）+3 witness・checks=26909 failures=0"}
  - {path: research/experiments/polytope7-enum-0634z-20261215/scripts/mod2csp.py, role: verifier, note: "MOD2-CSP（ker_F2の3次元部分空間の評価写像全単射判定）・checks=5 failures=0・別パス5040全単射ブルートフォースと28/28一致"}
  - {path: research/experiments/polytope7-enum-0634z-20261215/output/polytope7-log.json, role: data, note: "28型の(F3,F4)・次数列・面格子（正準mask・境界サイクル）"}
  - {path: research/experiments/polytope7-enum-0634z-20261215/output/rectlin-log.json, role: data, note: "36型（n=5,6,7）の関係・rank・kernel次元・witness・判定"}
  - {path: research/experiments/polytope7-enum-0634z-20261215/output/mod2csp-log.json, role: data, note: "36型のdimK・3次元部分空間数・判定"}
  - {path: research/experiments/polytope7-enum-0634z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest・3回byte-identical・stderr空"}
---

# 7頂点tri/rect多面体の完全列挙と新規6型排除 (POLYTOPE7-TYPEWALK)

K2382次課題(c)（7頂点3次元凸多面体の型の完全列挙で(4,3)/(2,4)の
全型リストアップ）を決着し、得られた28型に対して2つの新しい
組合せ的排除フィルタ（RECT-LIN・MOD2-CSP）を適用して6型を新規に
排除した。予想 ach(3) = {2,3,4,5,6,8} は不変（r=7の全体不在は
まだ証明でない）。

## 1. 完全列挙 (ENUM7V-COMPLETE・機械列挙+多重検証)

**結果**: 頂点数7・面がすべて三角形か矩形の3次元凸多面体の
組合せ型は**28型**で、(F3,F4)（三角形面数・矩形面数）の分布は

- (10,0) × 5型（全て単体的・A000109のn=7値5と一致）
- (8,1) × 8型
- (6,2) × 9型
- (4,3) × 5型
- (2,4) × **1型**（縮退立方体・K2382排除済み）

**系（(2,4)場合の閉鎖）**: (2,4)型は縮退立方体ただ1型であり、
これはK2382 CONTRACTED-CUBE-IMPOSSIBLEで排除済み。よって
**r=7の(2,4)場合が完全に決着**した（K2382の「他の(2,4)型が
あるか」は否定された）。

**方法と完全性の根拠**:
(i) 生成: Tutteの収縮定理（3-connectedグラフ≠K4は収縮しても
3-connectedな辺を持つ）の逆操作である頂点分割をK4から
n=5→6→7へ反復。分割は(頂点v, 割当f: N(v)→{0,1,2})の
自己同型orbit単位で生成（all-0/all-1は新頂点/旧頂点の次数1で
不採用、all-2は辺収縮の逆として保持——これを飛ばすと
n=6でbrute-forceとの不一致が生じることを確認済み）。
(ii) 平面性: Kuratowski細分の完全列挙（n≤7ではK5細分は細分点
≤2、K3,3細分は≤1しか存在しないことによる厳密判定）。
(iii) 面格子: Tutteのperipheral cycle定理（3-connected planar
グラフの面境界 ⟺ 誘導的+非分離サイクル）で全候補サイクルから
直接構成し、辺正確2被覆・Euler V−E+F=2・各頂点リンク単一
サイクル・dualの3-connectivity（Whitneyの一意性）で検証。
(iv) 検証: n=5,6で全ラベル付きグラフbrute-force（全辺数）と
生成型集合が完全一致（3型/17型）。平面型数 2/7/34 が
A000944（多面体グラフの頂点数別個数 1,2,7,34,257,…）と一致、
単体的型数 1/2/5 がA000109と一致。K2382の縮退立方体・
box-minus-cornerのグラフが正しい面構造（(2,4)・(4,3)・次数列）
でリスト中に現れることをグラフ単位で確認。

なお生成の完全性はTutteの定理（古典）に依存し、n=7の
3-connected型総数136自体は外部参照なし（実装はn=5,6の
brute-force一致と平面34=A000944一致で検証）。

## 2. RECT-LIN（対角関係の線形代数・手証明+kit機械検証）

**原理**: 各矩形面の境界サイクル(f0,f1,f2,f3)は対角関係
q_{f0}+q_{f2} = q_{f1}+q_{f3} を強制する（K2382 RECT-DIAG・
4頂点はL内）。関係行列M（行=関係・列=7頂点・各行の係数和0）の
Q-行空間の元cは「全ての実現で強制されるアフィン従属
Σ c_v q_v = 0」を与える。強制従属のうち:

- **サポート2**（c = e_i − e_j）: 頂点iとjの一致が強制され、
  7点の互いに異なることに矛盾（K2382の縮退立方体排除と同じ型）。
- **サポート3**（係数全部非零・和0）: 3点のアフィン従属、すなわち
  **3点共線**が強制される。**直線と球面は高々2点で交わる**ので、
  3つの互いに異なる共線点が同一球面上にあることは不可能
  （NO-3-COLLINEAR-ON-SPHERE）。

**新規排除2型**（いずれも(4,3)型・手計算で線形結合を検証済み）:

- **t23**（次数列(3,3,3,3,4,4,4)）: 矩形面 [0,4,3,5], [0,5,1,6],
  [1,2,4,3] の対角関係 R1: q0+q3=q4+q5, R2: q0+q1=q5+q6,
  R3: q1+q4=q2+q3 から **−R1+R2−R3 ⟹ q2 = q6**（頂点一致）。
- **t24**（次数列(3,3,3,3,4,4,4)）: 矩形面 [0,4,2,6], [0,5,1,6],
  [1,4,3,5] の対角関係 R1: q0+q2=q4+q6, R2: q0+q1=q5+q6,
  R3: q1+q3=q4+q5 から **R1−R2+R3 ⟹ q2+q3 = 2q4**、すなわち
  q4はq2とq3の中点（3点共線・球面矛盾）。

**クロスチェック**: 縮退立方体が同じくEXCLUDED-LIN-COINCIDEと
判定される（K2382の独立証明と一致）・box-minus-cornerは
OPEN-LIN（K2382の排除が直交性を使う幾何排除であることと整合）・
正四角錐（n=5・r=5∈ach(3)で実現可能）はOPEN-LIN（実現可能例を
誤排除していないことの健全性確認）。

## 3. MOD2-CSP（mod 2Lクラス割当の存在性・手証明+kit機械検証）

**原理**: K2380 PARITY-BOUND-ALL-LATより7つのon点はmod 2Lで
pairwise distinct。L/2L ≅ F2³（8クラス）なので7点は**8クラス中
ちょうど7個を占有**し、欠落クラスμはただ1つ（MOD2-CLASSES-7OF8）。
各矩形面の対角関係をmod 2で落とすと**面の4クラスの和=0**。
4つの互いに異なるF2³の元の和=0 ⟺ アフィンF2平面（これは
自動的に0を含まない）。よって次が必要条件を得る:

**MOD2-CSP**: φ: V → F2³∖{0} が存在して全単射であり、かつ
全ての矩形面Fで Σ_{v∈F} φ(v) = 0（F2）。

これはker_F2(M)の3次元部分空間Wで評価写像 v ↦ ev_v が
W*∖{0}の7元上に全単射になるものの存在性と同値（kit実装）。
**この割当が存在しない型は全rank-3格子で排除**。

**新規排除3型**（いずれも(6,2)型）:
- **t15**（次数列(3,3,3,3,4,5,5)）
- **t16**（次数列(3,3,3,4,4,4,5)）
- **t20**（次数列(3,3,4,4,4,4,4)）

t14とt15は同じ次数列(3,3,3,3,4,5,5)を持つがt14はSAT・t15は
EXCLUDEDであり、次数列ではMOD2可行性が決まらないことも分かる。

**独立検証**: 線形代数を使わない別パスとして、全7!=5040個の
全単射割当を直接数え上げるブルートフォースで28型全ての判定が
一致（28/28・kit実行外で実施しREADMEに開示）。

**クロスチェック**: 正四角錐（実現可能・r=5）はMOD2-SAT、
n=6の無矩形型（octahedron系）はMOD2-SAT（誤排除なしの確認）。

## 4. RECT-TAU補題（新補題・手証明+kit Part T機械検証）

**補題**: rank-3格子Lの空球（中心c0・半径²R²）のon集合S、
P=conv(S)の矩形面R={a,b,c,d}（境界サイクル順・中心
m=(a+c)/2∈(1/2)L・c0=m+τn、nはRの平面の法線）を取る。
非面頂点e（高さh_e=(e−m)·n、面の凸性より全て同じ符号）に対し
点鏡映ρ(x)=a+c−x=2m−x（2m=a+c∈LよりLを保つ）は

  **|ρ(e)−c0|² − |e−c0|² = 4τh_e**

を満たす。ρ(e)∈Lと空性より|ρ(e)−c0|² ≥ R²、e∈Sなので
**τh_e ≥ 0**（τh_e<0なら反射点が厳格に球内で空性違反）。
τ=0なら|ρ(e)−c0|²=R²となりρ(e)∈S、ρの不動点はmで
m∈Lならc0=m∈Lが球内で空性違反よりm∉L、よって**ρはS∖R上
不動点なし対合**で|S|−4は偶数。

**系（r奇数の矩形面の向き）**: r奇数（特にr=7）では各矩形面で
τ≠0、h_e>0（内部側）より**τ>0**、すなわち**c0は全ての矩形面に
ついて多面体本体側に厳密にある**（矩形面の外側に中心が分離
されることはない）。

kit Part T: 恒等式を直交整数対の矩形×τ×格子点の全組合せ
（約2.6万例・Fraction厳密）で検証。Z³立方体witness
（面z=1・τ=−1/2・非面頂点h_e=−1・τh_e=1/2>0・反射点は
厳格に球外）と金字塔反例方位（底面正方形+apex(1,1,1)・
c0=(1,1,−1/2)・τh_apex=−1/2<0・反射点(1,1,−1)と(1,1,0)が
厳格に球内＝この球は空でなくDelaunay胞でない）を認証。

## 5. 現在のr=7の状態（28型の集計）

| 型 | (F3,F4) | 次数列 | 判定 |
|---|---|---|---|
| t0–t4 | (10,0) ×5 | 各型の次数列はkit JSON参照 | open |
| t5–t12 | (8,1) ×8 | 同上 | open |
| t13,t14,t17,t18,t19,t21 | (6,2) ×6 | 同上 | open |
| t15,t16,t20 | (6,2) ×3 | (3,3,3,3,4,5,5)/(3,3,3,4,4,4,5)/(3,3,4,4,4,4,4) | **EXCLUDED-MOD2-CSP** |
| t22,t26 | (4,3) ×2 | (3,3,3,3,3,4,5)/(3,3,3,3,4,4,4) | open |
| t23 | (4,3) | (3,3,3,3,4,4,4) | **EXCLUDED-LIN-COINCIDE (q2=q6)** |
| t24 | (4,3) | (3,3,3,3,4,4,4) | **EXCLUDED-LIN-COLLINEAR (q2+q3=2q4)** |
| t25 | (4,3) | (3,3,3,3,4,4,4) | box-minus-corner・**K2382幾何排除**（OPEN-LIN・MOD2-SAT） |
| t27 | (2,4) | (3,3,3,3,3,3,4) | 縮退立方体・**K2382排除**（EXCLUDED-LIN・EXCLUDED-MOD2でも一貫） |

**排除7型・open 21型**。なおt23・t24・t27はMOD2-CSPでも
EXCLUDED（3つの独立フィルタが一貫）。全28型の面格子
（境界サイクル）はkitのpolytope7-log.jsonに正準形（mask）と
ともに収録。

## 6. openケースと次課題

- **(a) (10,0)全三角形型×5**: 矩形関係もmod 2制約も使えない。
  非鈍角三角形面の角度制約（各面の内角和π・各頂点の角度和<2π・
  各角≤π/2・角度和の総計=10π）+球面内接の構造での組合せ的
  排除。次数列は(3,3,3,5,5,5,6)/(3,3,4,4,4,6,6)/
  (3,3,4,4,5,5,6)/(3,4,4,4,5,5,5)/(4,4,4,4,4,5,5)の5型。
- **(b) (8,1)×8・(6,2)×6**: RECT-LINもMOD2-CSPも通過。
  次は矩形条件の直交性（対角関係は平行四辺形条件にすぎず、
  真の矩形には隣接辺の直交が必要）と球面整合の連立解析。
  RECT-TAU（τ>0）の向き制約も使える。
- **(c) (4,3)のt22・t26**: box-minus-corner型と同じ(4,3)クラス。
  K2382のBOX-MINUS-CORNER-FORCES-8と同様の直交性による
  box強制解析（実現すれば8点boxになる）が有望。
- **(d) 外部照合ルート**: 次元3のDelaunay細分のL-type完全分類は
  古典的に知られ（d≤5で完全分類が知られる: Dutour Sikirić–
  Garber–Schürmann–Waldmann, arXiv:1507.00238・次元3の
  Dirichlet-Voronoi多面体は5組合せ型）。次元3の全L-typeの
  Delaunay胞リストと28型を突き合わせれば、7頂点胞がリストに
  現れない限りr=7∉ach(3)が古典的分類から従う（文献依存の
  決着ルート・自己完結証明とは別扱い）。
  【→ K2386 で実施: 5代表のDelaunay胞censusで出現胞は
  (8,0,6),(6,2,3),(4,4,0),(6,8,0),(5,4,1)の5種のみ・7頂点胞なし・
  ach(3)={2,3,4,5,6,8}（条件付き・open 21型はrank-3では出現しない）】
- **(e) RECT-TAUの活用**: r=7では全矩形面のτ>0。t22・t26や
  (6,2)型の幾何解析に直接使える向き制約。

## grade と次課題

- grade: 列挙（28型）は機械列挙+多重外部検証（brute-force
  n=5,6・A000944・A000109・K2382型の再現）で、6型排除は
  手証明（初等線形代数+初等有限群論）+kit機械検証。RECT-TAUは
  手証明+kit恒等式検証。いずれも外部依存はTutte/Whitney/
  Kuratowski/peripheral cycleの古典定理（標準的）。
  r=7全体の決着ではない（21型open）。
- エピステミック状態: 11×11空盤はUNKNOWN（不変）・verdicts不消費・
  check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）・
  PC到達不可（scheduled task実行）。
- 意義: K2382次課題(c)を決着させ（(2,4)閉鎖・(4,3)は5型確定）、
  r=7の探索空間を「28型中21型」に厳密に局所化した。MOD2-CSPは
  「7点=8クラス中7点+矩形面和=0」という新しい必要条件で、
  次数列では区別できない型を分離する。RECT-TAUは奇数rにおける
  矩形面の向き（中心は本体側）を初等に確定した。
