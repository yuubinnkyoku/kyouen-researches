---
id: K2382
title: "rank-3のr=7の部分型排除 LAT3-NO7-PARTIAL: 7点on集合=7頂点Delaunay胞（point-minimal: P⊆閉球よりL∩P=S・7点はアフィンにR³を張る）・Euler+次数和で(F3,F4)∈{(10,0),(8,1),(6,2),(4,3),(2,4)}に整理（(0,5)は2E=20<21=3Vで不可能）・矩形面の対角関係qi+qj=qk+ql（辺構造からcyclic順が強制され対角ペアは組合せ的に決まる）・(2,4)縮退立方体型は4対角関係の線形代数がA=C（頂点一致）を強制し不可能・(4,3)box-minus-corner型は矩形条件が直交3つ組u,v,w∈Lと8点boxを強制しon集合≥8でr=7不可（実現すればZ³型r=8のboxそのもの）・奇数r⟹2c0∉L（反転対合・固定点なし）・弦中点恒等式|c−m|²=R²−|p−q|²/4"
kind: proposition
status: proved
topics: [geometry, multiplayer, variants, verification]
aliases: [LAT3-NO7-PARTIAL, EULER-CASES-7V, RECT-DIAG, CONTRACTED-CUBE-IMPOSSIBLE, BOX-MINUS-CORNER-FORCES-8, ODD-R-2C0, DELAUNAY-POINT-MINIMAL]
relations:
  - {type: extends, target: K2380, note: "次課題(a) rank-3 r=7の部分決着: Euler場合分けで5型に整理し(2,4)縮退立方体・(4,3)box-minus-cornerの2型を厳密排除（残り型はopen・予想ach(3)={2,3,4,5,6,8}は不変）"}
  - {type: depends_on, target: K2380, note: "CODIM2-CLASSIFY（Delaunay面=非鈍角三角形/矩形）・PARITY-BOUND-ALL-LAT・NONNEG-PAIRSを前提として使用"}
  - {type: depends_on, target: K2379, note: "4-tie=直交基底矩形の構造（矩形面の対角関係の根拠）"}
artifacts:
  - {path: research/experiments/lat3-no7-partial-0455z-20261215/scripts/no7_partial.py, role: verifier, note: "Part A Euler完全列挙・Part B/C 面格子組合せ検査+対角関係の線形代数・外心厳密解・Part D 3 witnessの反転閉性と弦中点恒等式・stdlibのみ・float不使用・決定論的"}
  - {path: research/experiments/lat3-no7-partial-0455z-20261215/output/no7-partial-log.json, role: data, note: "NO7PARTIAL_OK checks=10251 failures=0・3回byte-identical・stderr空"}
  - {path: research/experiments/lat3-no7-partial-0455z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# rank-3 の r=7 の部分型排除 (LAT3-NO7-PARTIAL)

K2380次課題(a)（rank-3のr=7の決着）に着手し、7頂点Delaunay胞の
Euler場合分けを確定して2つの型を厳密に排除した。予想
ach(3) = {2,3,4,5,6,8} は不変（r=7の全体不在はまだ証明でない）。

## 前提の整理（手証明）

rank-3格子Lでr=7のon集合S（空球・中心c0・半径²R²）が存在するとき:

0. **DELAUNAY-POINT-MINIMAL**: SはDelaunay胞Pの頂点集合で
   (i) P = conv(S) ⊆ 閉球（球は凸）なので L∩閉球 = S（空性）から
   **L∩P = S**: Pは全格子点が頂点である7点格子多面体。
   (ii) SがアフィンにR³を張らない場合、S ⊆ p+L'（rank ≤ 2の
   coset・K2380 FACE-REDUCTION）でPARITY-BOUNDよりr ≤ 4 < 7。
   よって**7点はアフィンにR³を張る**（Pは3次元）。
   (iii) K2380 CODIM2-CLASSIFYより**Pの面は非鈍角三角形か矩形のみ**。
1. **EULER-CASES-7V（完全列挙・手証明）**: 7頂点・面が三角形/矩形
   の3次元凸多面体で、F3 = 三角形面数・F4 = 矩形面数とすると
   Euler（7−E+F=2）と面-辺接続（2E = 3F3+4F4）から
   F3+2F4 = 10。全列挙で (F3,F4) ∈ {(10,0),(8,1),(6,2),(4,3),(2,4)}
   のみ（(0,5)はEuler+接続は満たすが**次数和 2E = 20 < 21 = 3V**
   （全頂点次数≥3）で不可能）。kit Part Aが完全列挙で認証。
2. **RECT-DIAG（矩形面の対角関係）**: 矩形は平行四辺形なので
   cyclic順 q1,q2,q3,q4 に対し **q1+q3 = q2+q4**（対角頂点の和が
   一致・頂点はLの点なのでL内の等式）。面内で各頂点の次数は2で
   cyclic順は辺構造から強制されるため、**対角ペアは組合せ的に
   決まる**（kitが両型で面格子から導出して認証）。

## 型排除（手証明・kit機械検証）

3. **CONTRACTED-CUBE-IMPOSSIBLE（(2,4)型・1型目）**: 縮退立方体
   （立方体の1辺を長さ0に潰した7頂点胞・面格子はitem末尾に明示）
   を考える。辺構造から4矩形面の対角関係は
   (1) m+E = A+B・(2) m+F = C+D・(3) A+F = C+E・(4) B+F = D+E。
   (1)から E = A+B−m、(3)から F = C+E−A = B+C−m、(4)から
   D = B+F−E = B+C−A と決まり、このとき (2) の残差は
   m+F−C−D = A−C。よって**4関係の同時成立 ⟺ A = C**（2頂点の
   一致・矛盾）。よりrankに依らず**この型の7点空球は存在しない**。
   kit Part B: 面格子の組合せ検査（Euler・次数列(4,3,3,3,3,3,3)・
   各辺は正確に2面に帰属・cyclic順の強制・対角ペア導出）+200
   乱数实例で(1)(3)(4)の恒等性と(2)⟺A=C、A=C縮退实例で4関係成立。
4. **BOX-MINUS-CORNER-FORCES-8（(4,3)型・1型目）**: box-minus-
   corner（立方体から1頂点を除いた7頂点胞・面格子はitem末尾に
   明示）で3矩形面の対角関係は
   R1: α+φ = νab+νac・R2: β+φ = νab+νbc・R3: γ+φ = νac+νbc。
   R1〜R3から x := νab+νac+νbc−2φ = (α+β+γ−φ)/2 ∈ L が強制
   され（ν,φ ∈ Lなのでx ∈ L・第2式もxと一致）、u := α−x・
   v := β−x・w := γ−x ∈ L と置くと
   νab = x+u+v・νac = x+u+w・νbc = x+v+w・φ = x+u+v+w が
   従い、7点 = x+{u,v,w,u+v,u+w,v+w,u+v+w}。
   矩形条件（3面の直角）は νab−α = v・νac−α = w 等の恒等関係で
   **u,v,w の pairwise 直交と同一視**でき（kitが恒等式として
   認証）、このとき8点 x+{0,u,v,w,u+v,u+w,v+w,u+v+w} は同一球面
   （中心 x+(u+v+w)/2・半径² = (|u|²+|v|²+|w|²)/4・kitが厳密な
   外心解で認証）上にあり、7点の中の4点はアフィン独立なので
   与球はこのbox球と一致し、**xも与球上**（x ∈ L）。よって
   on集合は8点以上で**r=7はこの型では不可能**（実現すれば
   boxそのもの・Z³型r=8）。kit Part C: 200直交3つ組实例
   （u=(a,b,c), v=(b,−a,0), w=u×v）でR1-R3・復元・矩形⟺直交
   恒等式・距離交換 |φ−α|²=|β−γ|² 等・外心一致・8点同一球面、
   200逆方向实例（parity条件→νの積分性・恒等式の再検証）。

## 補題（手証明・kit認証）

5. **ODD-R-2C0**: **r奇数 ⟹ 2c0 ∉ L**。2c0 ∈ L なら反転
   σ(p) = 2c0−p はLを保ち球を保つのでon集合Sに作用し、
   c0 ∈ L なら|c0−c0|² = 0 < R²で空性違反なのでσはS上不動点
   なしの対合 ⟹ |S|偶。対偶でr奇数なら2c0 ∉ L。
   kit Part D: 立方体（2c0=(1,1,1)∈Z³・r=8偶・σ(S)=S）・
   FCC八面体（2c0=(1,1,−1)・r=6偶）・PYR(1,1,1)（2c0∉L・r=5奇）
   で整合を認証。
6. **CHORD-MIDPOINT**: p,qが球上なら中点mについて
   |m−c|² = R²−|p−q|²/4。p ≡ q (mod 2L) ならm ∈ L で厳格内部
   （p≠q）となり空性違反（K2380 PARITY-BOUND-ALL-LATの再導出）。
   kit: 200等長対实例で恒等式を認証・3 witnessでmod 2L
   distinctnessを検査。

## openケース（明示）

- **(10,0) 全三角形型**: 矩形関係が使えない。非鈍角三角形面の
  角度制約（NONNEG-PAIRS）+凸性（各頂点の面角度和 < 2π）での
  組合せ的排除が次の一手。
- **(8,1)型・(6,2)型**: 矩形関係1〜2個。連立で頂点重合やbox
  強制を導けるか。
- **他の(4,3)/(2,4)型**: 7頂点3次元凸多面体の組合せ型の完全
  列挙（plantri等）と突き合わせが必要。本itemの2型は最も
  自然な（box由 来の）(4,3)/(2,4)型である。
  【→ K2385: 完全列挙で28型と確定。(2,4)は縮退立方体の1型のみで閉鎖・(4,3)は5型（RECT-LIN 2型+MOD2-CSP 3型を追加排除・box-minus-cornerは幾何排除済みと整合）。open 21型・r=7は未決着。】
- r=7の予想（ach(3)={2,3,4,5,6,8}）は**未決着**。上記2型の排除は
  進展だが証明ではない。
  【→ K2386: 条件付き決着。Voronoi第二分類（5 L-type）の外部前提で
  ach(3)={2,3,4,5,6,8}・r=7∉ach(3)（文献依存・自己完結ルートは
  openのまま）】

## 面格子（明示・kit Part B/Cの入力）

- 縮退立方体: 頂点 m,A,B,C,D,E,F・辺 11本
  {mA,mB,mC,mD,AC,AE,BD,BE,CF,DF,EF}・矩形面 {mAEB},{mCFD},
  {ACFE},{BDFE}・三角形面 {mAC},{mBD}・次数 (4,3,3,3,3,3,3)。
- box-minus-corner: 頂点 α,β,γ,νab,νac,νbc,φ・辺 12本
  {αβ,αγ,βγ,ανab,βνab,ανac,γνac,βνbc,γνbc,νabφ,νacφ,νbcφ}・
  矩形面 {ανabφνac},{βνabφνbc},{γνacφνbc}・三角形面 {αβγ},
  {βγνbc},{αγνac},{αβνab}・次数 (4,4,4,3,3,3,3)。

## grade と次課題

- grade: 全命題は手証明（初等・外部依存なし。Euler/次数/接続は
  凸多面体の標準的事実）。kitは面格子の組合せ構造・線形代数の
  恒等式・外心の厳密計算・3 witnessの空性を認証する**証明の機械
  検証**であり、r=7全体の決着ではない。float不使用・Fraction・
  決定論的LCG・NO7PARTIAL_OK checks=10251 failures=0・3回
  byte-identical（log sha256 22476506…）・stderr空・~0.1秒/run。
- エピステミック状態: 11×11空盤はUNKNOWN（不変）・verdicts不消費・
  check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）・
  PC到達不可（scheduled task実行）。
- 意義: r=7の探索空間をEuler場合分けの5型に局所化し、そのうち
  boxに近い2型を完全に閉じた。特にbox-minus-corner型の排除は
  「8点boxから1点抜いた7点配置」という最もありそうな反例候補を
  厳密に否定した（実現すればbox自体でr=8になる）。奇数rでは
  2c0 ∉ L という必要条件も新たに得た（r=7なら2c0 ∉ L・
  c0 ∉ L と合わせて中心の位置に強い制約）。
- 次課題:
  (a) (10,0)全三角形型: 非鈍角三角形面のみの7頂点胞の角度計数
      （各面の内角和π・各頂点の角度和<2π・全頂点次数≥3）で
      組合せ的矛盾の有無を厳密化。
  (b) (8,1)/(6,2)型: 矩形の対角関係と三角形面のNONNEG角度制約の
      連立解析。
  (c) 7頂点3次元凸多面体の型の完全列挙（plantriまたはハンド
      列挙）で(4,3)/(2,4)の全型をリストアップし、未検討型が
      あるか確認。
      【→ K2385決着: 28型=(10,0)×5,(8,1)×8,(6,2)×9,(4,3)×5,(2,4)×1。(2,4)は縮退立方体のみ・(4,3)は5型。】
  (d) ODD-R-2C0の活用: r=7なら2c0 ∉ L。c0のL座標の分母構造と
      Voronoi頂点（L-typeごと）の照合で候補中心を絞る。
