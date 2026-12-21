---
id: K2379
title: "凸定義域とランク2格子のexact r-tie完全分類 TIE-CONVEX / RANK2-DICHOTOMY: 格子凸D⊆Z²ではr≥5不可能（5点→同パリティ対→弦中点∈Dが厳格内部）・exact 4-tie⟺4隅∈Dの単位正方形（Pick+対角原始分割+基底代数で共円条件が垂直辺を強制し|p2|²|p3|²=det²=1）・3-tie必要条件=互いに異なるパリティ+原始三角形（LINE-PARITY: 一直線は高々2パリティ類）・11×11盤面完全census: r=3は0（全287,980トリプルを証明書処理: パリティ179,080+非原始100,356+残り8,544は内部/追加境界点発見）・r=4はちょうど100単位正方形・r≥5は0・任意ランク2格子Lは3-tie XOR 4-tie（4-tie⟺直交基底の矩形・3-tie⟺六角Voronoi（4値頂点は直交基底を強制・5値はr≥5で不可能）・2-tie=Voronoi relevant vector（矩形2方向/六角3方向）・達成rは矩形{2,4}/六角{2,3}）・K2377 R-TIE-ZN-ALLNの丸め積ルートによる独立第三者検証（別実装・別中心集合・n=1..5全値一致）"
kind: proposition
status: proved
topics: [geometry, multiplayer, variants, verification]
aliases: [TIE-CONVEX, TIE5-CONVEX, TIE4-CONVEX, TIE3-CERT, LINE-PARITY, IGPRUNE-3CERT, BOARD-TIE-CENSUS, RANK2-DICHOTOMY, TIE4-ORTHOBASIS, TIE3-HEX, TIE2-RELEVANT]
relations:
  - {type: extends, target: K2376, note: "次課題(b)凸定義域側の主要部を決着: 格子凸Dでr≥5不可能・4-tie=単位正方形・3-tie必要条件・11×11盤面完全census"}
  - {type: extends, target: K2377, note: "次課題(a)凸定義域側・(b)rank-2一般格子側を決着（RANK2-DICHOTOMY・備考7のrank-2厳密化）"}
  - {type: verifies, target: K2377, note: "丸め積ルート・別実装・別中心集合（グリッド+LCG有理中心）による独立第三者検証・n=1..5でR-TIE-ZN-ALLN全値一致"}
  - {type: related, target: K2374, note: "定義域現象のr≥3版・部分格子のtie創出（L_d/L_eの4-tie・(1,0)∈Z²はその円の厳格内部だが格子点でない）の一般格子側での回収"}
  - {type: related, target: K2375, note: "SHORTEST-CONVERSE-FALSEの部分格子L_e・L_dが4-tie側でも創出源であること・A₂の3-tie"}
  - {type: related, target: K2370, note: "IGPRUNE-3CERT: r=3候補へのO(1)証明書pruner（prune interfaceのr=3類似・REJECT_PARITY/REJECT_NONPRIM）"}
  - {type: related, target: K2367, note: "盤面220隣接対の丸めwitness再検証・盤面tie censusの完成（r=2:220・r=4:100・他0）"}
  - {type: related, target: K2368, note: "UNIT-BANDの開帯(−1/2,1/2)と端点の4隅成長が丸め積構造のk=1自由座標と一致"}
artifacts:
  - {path: research/experiments/rtie-completion-0335z-20261215/scripts/rtie_completion.py, role: verifier, note: "5部構成検証器（A丸め積・B分類brute・C盤面census・D rank-2格子・E整合）・stdlibのみ・float不使用"}
  - {path: research/experiments/rtie-completion-0335z-20261215/output/rtie-completion-log.json, role: data, note: "RTIERC_OK checks=64715 failures=0・部別集計・3回byte-identical"}
  - {path: research/experiments/rtie-completion-0335z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# 凸定義域とランク2格子の exact r-tie 完全分類 (TIE-CONVEX / RANK2-DICHOTOMY)

K2376(b)/K2377(a)の凸定義域側とK2377(b)のrank-2一般格子側を決着。
非制限Z^n側はK2377（R-TIE-ZN-ALLN）で完成済みなので、残る本質的
未解決だった「定義域がr-tieをどう変えるか」「一般格子でのr分類」
のうち、格子凸定義域（盤面を含む）とランク2格子を完全に閉じる。
定義はK2376/K2377と同じ（exact r-tie = 境界ちょうどr点・内部0点の
球。定義域Dでは境界・内部ともDの点で数える）。

## 命題

1. **TIE5+-CONVEX（手証明・格子凸D⊆Z²）**: Dが格子凸
   （Z²∩conv(D) ⊆ D）ならD上のexact r-tieでr ≥ 5は存在しない。
   証明: 境界の5点は4パリティ類で鳩の巣→同パリティ対p,q→中点
   m=(p+q)/2 ∈ Z²∩conv(D) ⊆ D→弦中点恒等式
   |m−s|² = R² − |pq|²/4 < R²でmは円の厳格内部→内部にD点。
2. **TIE4-CONVEX（手証明・格子凸D）**: D上のexact 4-tieは
   「4隅がすべてDに属する単位正方形」に限り、逆にそのような
   正方形はすべて4-tie。（⟸）正方形の外接円: 境界∩Z²=4隅
   （丸め/K2377 DECOMP）・内部∩Z²=∅。（⟹）4-tieの4点は共円・
   Q=conv(4点)とするとQの格子点はすべてD（格子凸）だが、Qの
   辺の内部（開弦）もQの内部（開hull・円板の厳格凸性）も円の
   厳格内部なので、tieの空性よりQの格子点は4頂点のみ→Pickで
   I=0・B=4・面積1→両対角分割が面積½の原始三角形→{p₂,p₃}は
   基底・p₄=±p₂±p₃→円の方程式|p|²=w·p（0を通るよう並進）が
   (1,1)でp₂·p₃=0・(1,−1)/(−1,1)で対辺垂直・(−1,−1)は正定値性
   で不可能、と垂直辺を強制→垂直+原始で
   |p₂|²|p₃|² = det² = 1→両軸単位→単位正方形。
3. **TIE3-CERT（手証明・必要条件）とLINE-PARITY（補題）**:
   格子凸D上の3-tieの3点は (a) 互いに異なるパリティ、(b) 原始
   三角形（面積½）を満たす。（a）同パリティ対→中点∈D厳格内部。
   （b）非原始なら辺内部（開弦）または三角形内部（開hull）の
   格子点がDにあり厳格内部（三角形⊆conv(D)）。補題
   **LINE-PARITY**: 一直線上の格子点は原始方向v mod 2の
   2類しか通らない→異パリティ3点は同一直線上にない（censusの
   collinear=0の説明）。残る条件「外接円が他のD点（内部・境界
   共）を含まない」は盤面では一度も成立しない（命題5）。
4. **IGPRUNE-3CERT（方式）**: in-game（石集合S）で3点候補
   {q1,q2,q3}の円評価に対する健全O(1) reject: (a') 同パリティ対の
   中点が石→REJECT_PARITY、(b') 非原始三角形の辺/内部格子点が石
   →REJECT_NONPRIM。K2370 prune interfaceのr=3類似。健全性は
   命題3と同じ論法（violatorが石ならば円は共円でない）。
5. **BOARD-TIE-CENSUS（computed・完全列挙）**: 11×11盤面
   （格子凸）: **r=3のtieは0**。全C(121,3)=287,980トリプルを
   証明書ルートで完全処理: 同パリティkill 179,080→非原始kill
   100,356（collinear 0: LINE-PARITY）→残り8,544は整数外心scan
   で盤面内の厳格内部点6,621または追加境界点1,923を発見。
   **r=4はちょうど100単位正方形**: 円辞書ルート（全非同一直線
   トリプルの外接円167,539個の(中心,R²)キー・on点蓄積）で
   on≥4の円の空性を完全分類: 空かつon=4はちょうど100個の
   単位正方形（TIE4-CONVEXと独立に一致）・on≥5の空円は0。
   **r≥5は0**（TIE5+-CONVEX+辞書brute）。K2367の220隣接対と
   合わせ**盤面のtie censusは完成: r=2: 220・r=4: 100・他: 0**。
6. **RANK2-DICHOTOMY（手証明・任意ランク2格子L）**:
   (i) r≥5不可能（L/2Lは4類・弦中点恒等式はLの計量で成立）。
   (ii) **TIE4-ORTHOBASIS**: exact 4-tie ⟺ Lが直交基底{u,v}を
   持つ。そのとき4-tieはちょうど直交基底上の矩形
   {x, x+u, x+v, x+u+v}。（⟸）中心=矩形中心・任意のp=x+αu+βvに
   対し|p−c|²−R²=(α²−α)|u|²+(β²−β)|v|²≥0・等号はα,β∈{0,1}。
   （⟹）4-tie→共円・Pick-in-L（Pickはアフィン不変・面積は
   covol倍）でI=0・B=4・面積=covol→対角分割原始→{p₂,p₃}基底・
   p₄=±p₂±p₃→共円条件q(p)=w·p（Gram計量）が3ケースで直交を
   強制・(−1,−1)はq(p₂+p₃)=0で不可能→直交原始基底。
   (iii) **TIE3-HEX / 3-tie XOR 4-tie**: Lが直交基底を持た
   ない⟺3-tieが存在。六角Voronoi胞の各頂点はちょうど3価
   （4価なら4-tie→(ii)で直交基底・5価以上なら(i)で不可能）で
   3個の最近傍点=空円=3-tie（Delaunay三角形）。矩形格子は
   格子座標でGramが対角→丸め積構造→最近傍サイズ{1,2,4}で
   3-tieなし。四角形Voronoi胞は矩形であることも初等証明:
   胞の辺法線v₁,v₂に対し頂点xで4胞が会するなら
   |x−v₁−v₂|²=|x|²+2v₁·v₂とx∈cell(0)∩cell(v₁+v₂)から
   v₁·v₂=0が強制され、面積=covolから{v₁,v₂}は基底。
   (iv) **TIE2-RELEVANT**: 2-tieの対{x,x+v}はvがstrict Voronoi
   relevant vectorのものに限る（2-tie witness cはちょうど2胞に
   属す→cはファセット相対内部（頂点は≥3価）→v relevant。
   逆にファセット相対内部の点はちょうど2胞に属す（角度論法:
   2胞で近傍の全角度2πを消費）→witness）。矩形: 2方向・
   六角: 3方向。
   (v) **系**: ランク2格子の達成可能r（≥2）は矩形格子で
   {2,4}・六角格子で{2,3}。K2377備考7のrank-2厳密化: tie=
   Delaunay胞頂点集合（極大）+ relevantペア（2-tie）+単点。
   (vi) **例（機械検証）**: Z²: {2,4}。L_e=Z(2,0)+Z(0,1):
   {2,4}（4-tie=2×1矩形・{(0,0),(2,0)}は2-tie: Z²ではmidrow
   (1,0)がkillするK2375 SHORTEST-CONVERSE-FALSEの4-tie側）。
   L_d=Z(1,1)+Z(1,−1): {2,4}（4-tie=√2正方形
   {(0,0),(1,1),(1,−1),(2,0)}・(1,0)∈Z²はその円の厳格内部
   だがL_dの点でない: 部分格子への移行が4-tieを創出）。
   A₂（Gram [[2,1],[1,2]]）: {2,3}（3-tie=deep hole
   {(0,0),(1,0),(0,1)}・中心(1/3,1/3)・R²=2/3・直交基底は
   不可能: |u||v| ≥ 2 > √3 = covol・q_min=2）。
7. **K2377独立検証（computed）**: part A/B/EでR-TIE-ZN-ALLNを
   丸め積ルート（N(c)=∏Nᵢ・Nᵢ={round(cᵢ)}または半整数対）で
   独立検証: n=1..5・グリッド+LCG有理中心（計~11,000中心）で
   brute=積構造・サイズ2^k・k-box頂点構造・Z³ {2,4,8}・
   TIEDIR(Z²)=4・UNIT-BAND開帯と端点の4隅成長・K2376の
   {2,4}/{2,4,8}再現。K2377 kit（Voronoi sweep・n≤4は全7^n中心
   +n=5層代表）と別実装・別中心集合で全値一致。

## grade と次課題

- grade: 命題1・2・3・6は手証明（弦中点恒等式・Pickの定理の
  アフィン不変性・基底代数・円板の厳格凸性・Voronoi頂点価数・
  正定値性。有限实例・例は機械検証）。命題4は方式（健全性は
  命題3から即座）。命題5・7はcomputed（5は盤面という有限
  集合の完全census・7は有限交差検証でK2377の全称定理を
  再証明はしない）。float不使用・Fraction/intのみ・決定論的。
- エピステミック状態: 11×11空盤の勝敗はUNKNOWN（不変・本項目は
  盤面のtie配置のcensusであって解決ではない）。verdicts不消費。
  check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）。
  パソコン到達不可（scheduled task実行）。
- kit: research/experiments/rtie-completion-0335z-20261215/
  （MANIFEST-sha256付き・run{1,2,3}.{log,err} +
  rtie-completion-log.json + scripts/rtie_completion.py +
  README.md）。RTIERC_OK checks=64715 failures=0・3回byte-identical
  （log sha256 c17f1791…・stderr空）・~1.9s/run。
  part A ~11,000中心（丸め積・摂動70件）・part B n=2..5分類
  brute・part C 盤面census（287,980トリプル+円辞書167,539円）・
  part D 4格子のサイズ/方向/tie構造+恒等式・part E 整合。
  開発中バグ4件を開示（①円辞書キーにR²を含めず同心円がmerge
  （empty_ge5=20誤検出）→キー(中心,R²)に修正、②LCG下位ビット
  退化でn=5の半整数座標が生成されずサイズ{1}に張り付き→上位
  ビット抽出+構造化パターン追加、③隣接対witness中心式の誤記
  (2y+1)/4→(4y+1)/4（180対でFAIL）、④sorted正規化で±方向が
  collapseするのに4ベクトル一致を期待→2方向一致に修正。
  いずれもkit自身のassertが検出・誤PASSなし。C(121,3)の
  見積り288,980は誤りで正しくは287,980（kitが訂正）。
- 意義: 非制限側（K2377）に続き、**凸定義域側とランク2格子側
  が完全に閉じた**。盤面のtie配置の全容（r=2:220・r=4:100・
  r=3,5+は0）が証明書つきで確定し、共円ゲームの「4点共円」の
  盤面レベルでの実体が単位正方形100個に限ることが、手証明
  （TIE4-CONVEX）と完全列挙（census）の双方で確定。3-tieは
  盤面では不可能だが、これは盤面の格子凸性によるものであり、
  非凸定義域（in-gameの穴あき盤面）では TIE3-CERT の必要条件
  を満たす原始異パリティ三角形が候補として残る: IGPRUNE-3CERT
  はそのO(1) pruner。RANK2-DICHOTOMYは「3-tieか4-tieかは格子の
  形だけで決まる」という完全二分法で、K2377備考7をrank-2で
  厳密化し、K2375の部分格子現象（2-tie創出）が4-tie・3-tie
  側でも同じ機構で起きることを示した。
- 次課題:
  (a) 非凸定義域（in-game・穴あき盤面）でのr=3/r=4候補の幾何:
      3-tieは「原始・異パリティ三角形で外接円盤内の格子点が
      すべてD外」の定義域でのみ可能。どのようなDがこれを許す
      かの特徴付け（最小のD・盤面からの除去点数の下界）と
      IGPRUNE-3CERTの実効測定（K2370/K2378方式のfill実験）。
  (b) rank ≥ 3の一般格子: Delaunay胞の頂点数としてのr分類
      （K2377備考7のrank-3+側・直交基底格子は2^kのみ・
      それ以外の格子での達成rの集合は何か）。
      【→ K2380 で主要部を決着: NONNEG-PAIRS・FACE-REDUCTION・
      PARITY-BOUND-ALL-LAT（任意ランクn格子でr≤2^n）・
      PYRAMID-5（r=5達成）・MONOTONE/PRODUCT-DOUBLING（r·2^m達成）・
      RECT-POWERS（矩形格子一般へ拡張）・ach(3)⊇{2,3,4,5,6,8}で
      r=7のみopen・ach(4)∋10・D4={2,3,4,8}で16不達成・
      2D/3D/4D完全census（21格子）。r=7の決着が残る。】
  (c) r人対戦のゲーム理論側（K2376(c)/K2377(c)）: witness構造
      が単位正方形（凸D）・矩形/三角形（ランク2格子）に確定
      したので、「r人同着」witnessとしての十分条件を定義域
      幾何の条件として定式化。
