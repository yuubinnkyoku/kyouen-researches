---
id: K2377
title: "非制限格子Z^nのexact r-tie全次元一括完全分類 R-TIE-ZN-ALLN: 達成可能r（r≥2）はちょうど{2^k: 1≤k≤n}で全てのexact r-tieのon集合は軸単位k超立方体の頂点集合（k=log₂r・並転を除き一意）・中心族はVoronoi立方体[−½,½]^nの面の相対内部・CELL-NEC（|c_j|>½なら±e_jが厳格内部）+DECOMP（座標ごとの非負項分解|p−c|²−|c|²=Σ(p_j²−2p_jc_j)≥0・等号条件が立方体頂点を強制）による全n≥1への初等手証明・K2376(a)一般n予想を全nで決着（Z⁴はr∈{2,4,8,16}）・r=2ケースはK2374/K2375主定理の第四の独立証明（TIEDIR(Z^n)=2n）・r=2^n⟺単位n立方体でPARITY-BOUND等号ケースを特徴付け・K2374の許容帯(−½,½)=自由座標範囲・外接球（自由座標0）が最小R witness（R²=k/4・K2375 COR-THALES-ONLYと整合）"
---

# 非制限格子 Z^n の exact r-tie 全次元一括完全分類 (R-TIE-ZN-ALLN)

K2376(a)の一般n予想（r∈{2}∪{2^k: 2≤k≤n}）を、Z⁴列挙どころか
全n≥1で一括決着する。核心はVoronoi立方体の座標分解で、
K2376のZ²/Z³完全列挙の結果（{2,4}/{2,4,8}）をn=2,3の特殊
ケースとして含み、K2376の三角形補題・弦中点の重装備を不要
にする数行の初等証明。THIGH系列の2-tie分類（K2374/K2375）と
r-side分類（K2376）が単一の分解に統一される。

定義はK2376と同じ: exact r-tie = 境界にちょうどr個の格子点を
持ち内部に1つも格子点を含まない球。並進で0∈B（on集合）とし、
中心c・半径R=|c|（0が境界）。

## 命題

1. **CELL-NEC（手証明）**: 空球で0が境界 ⟹ 全座標|c_j|≤½。
   c_j>½なら|e_j−c|²=|c|²+1−2c_j<|c|²でe_jが厳格内部、
   c_j<−½なら−e_jが厳格内部。
2. **DECOMP（手証明・核心）**: |c_j|≤½（∀j）なら全p∈Z^nで
   **|p−c|²−|c|² = Σ_j (p_j²−2p_jc_j) ≥ 0**、
   各項の等号は p_j=0（|c_j|<½）または p_j∈{0,ε_j}
   （c_j=ε_j/2）でのみ成立（|p_j|≥1ならp_j²−2p_jc_j≥
   p_j²−|p_j|>0）。よって球は常に空で、on集合は
   **B = {p: p_j∈{0,ε_j}（j∈S）, p_j=0（j∉S）}**
   （S={j: |c_j|=½}）= 軸単位k超立方体（0を頂点に持つ）の
   頂点集合、**r=2^k、k=|S|**。
3. **R-TIE-ZN-ALLN（主定理・全n≥1）**: Z^nの達成可能r
   （タイとしてr≥2）は**ちょうど{2^k: 1≤k≤n}**。全ての
   exact r-tieのon集合は軸単位k超立方体の頂点集合
   （k=log₂r・並進を除いて一意）で、逆に全ての軸単位
   k超立方体（1≤k≤n）は達成される。中心族は開(n−k)立方体
   {c: c_j=ε_j/2（j∈S）, |c_j|<½（j∉S）}（Voronoi立方体
   [−½,½]^nの(n−k)面の相対内部）。r=1（S=∅）は自明な
   非タイ球としてVoronoi内部の全cで存在。**K2376(a)予想の
   全n決着（Z⁴はr∈{2,4,8,16}）**。
4. **COR-2TIE-FOURTH**: r=2ケース = exact 2-tie ⟺ 軸単位
   ペア——**K2374/K2375主定理の第四の独立証明**（THIGH行
   分解・被覆半径ルート・K2375和恒等式証明書に次ぐ純
   Voronoiルート）。TIEDIR(Z^n)=2n軸方向も従う。
5. **COR-PARITY-EQ**: r=2^n ⟺ on集合=単位n立方体
   （K2376 PARITY-BOUNDの等号ケースの特徴付け完了）。
   COR-KYOENの全次元版: 2^k点のexact r-tie配置はk超立方体
   のみ。
6. **COR-THALES-MIN**: 中心族内でR²=|c|²=k/4+Σ_{j∉S}c_j²で、
   最小は外接球（自由座標0）R²=k/4。r=2ではThales中心=中点
   が最小witness（K2375 COR-THALES-ONLY・K2374許容帯
   (−½,½)=自由座標範囲と完全整合）。
7. **備考（面格子の層構造・一般格子）**: on集合の層は
   Voronoi立方体の面格子と双対で、K2376のline-family
   breakpoint=面横断。一般格子Lでは同様の議論でexact r-tie
   のon集合=Delaunay胞の頂点集合となりrはDelaunay胞の頂点数
   を走る（Z^nでは立方体のみ。K2375 SHORTEST-CONVERSE-FALSE
   の部分格子L=Z(2,0)+Z(0,1)では矩形Delaunay胞でr∈{2,4}が
   {0,(2,0)}タイ（r=2）・矩形4頂点（r=4）として再現）。

## grade と次課題

- grade: 命題1〜6は手証明（各々数行の初等証明・等号条件は
  座標ごとの整数不等式・外部依存なし）。命題7は備考
  （Delaunay枠組みの観測・手証明スケッチ）。kitは
  ZNRTIE_OK checks=18884 failures=0・3回byte-identical
  （log sha256 c35254d2…・stderr空）・~4.5s/run・float不使用
  （中心1/6格子を6倍スケールした整数項テーブル+Fraction
  直接交差検証）で機械確認: n≤4は閉Voronoi立方体の全7^n中心
  をsweep（on集合=予測立方体頂点・空性・0∈on・r=2^|S|）・
  n=5は層代表点（{−½,0,½}^5・全層をちょうど1回）+全on集合
  census（r=2^k→C(n,k)2^k個・n=3で12正方形/8立方体=K2376
  完全一致・n=4で8/24/32/16・n=5で10/40/80/80/32）・n≤6の
  k超立方体外接球witness・K2374帯crosswalk（t∈(−½,½)で
  {0,e1}・t=±½で正方形）。
- 開発中バグ1件開示: 集計パッチがsweepの次元引数をカウンタ
  として破壊（n+=4）→zero-on assertが即検出（3038 fail・
  全fail方向）→カウンタ変数分離で修正。誤PASSなし。
- エピステミック状態: 11×11空盤はUNKNOWN（不変）・verdicts
  不消費・check.py/build.py未実行（repo checkoutなし・
  fast-lane慣例・開示）・パソコン到達不可（scheduled task
  実行）。
- kit: research/experiments/zn-rtie-alln-0335z-20261215/
  （MANIFEST-sha256付き・part A 280=項補題2尺度・B 13=
  CELL-NEC・C 12222=全格子sweep+census・D 142=witness
  n≤6+THALES-MIN+帯crosswalk・E 6224=Fraction直接交差検証）。
- 意義: K2376(a)の予想が「Z⁴列挙が最初のテスト」であった
  のに対し、本証明は全nを一括で閉じ、Z⁴の値{2,4,8,16}も
  帰結。非制限格子のr-tie理論はこれで完成し、PARITY-BOUND
  の等号ケースまで特徴付け済み。残る本質的未解決は定義域側
  （K2374(a)/K2376(b)）・一般格子側・ゲーム理論側
  （K2376(c)）に局所化。
- 次課題:
  (a) 定義域D⊆Z^n側: on集合がk超立方体に確定したので、
      定義域タイ（on∩D・interior∩Dの条件）の候補構造は
      「D∩単位立方体」に帰着。K2374(a)/K2376(b)の定義域側
      一般理論への直接の入力を供給。
      【→ K2379 で凸定義域側を決着: 格子凸D⊆Z²では4-tie=4隅∈Dの
      単位正方形・r≥5不可能・3-tie必要条件（異パリティ+原始三角形）。
      11×11盤面の完全census（r=3:0・r=4:100・r≥5:0）。非凸Dは残る。】
  (b) 一般格子L（rank n）: Delaunay胞の頂点数としてのr分類
      （備考7の厳密化・K2375 LAT-BAND-CRITERION・
      COR-THALES-ONLYとの統合・Voronoi理論の既知結果との
      接続）。
      【→ K2379 でrank-2側を決着: RANK2-DICHOTOMY（3-tie XOR 4-tie
      の完全二分法・4-tie⟺直交基底の矩形・3-tie⟺六角Voronoi・
      2-tie=relevant vector・達成rは矩形{2,4}/六角{2,3}）。
      rank≥3は残る。】
      【→ K2380 でrank≥3側の主要部を決着: FACE-REDUCTION（codim-k面
      のon集合はランク≤k部分格子cosetの空内接配置・備考7の厳密化）・
      PARITY-BOUND-ALL-LAT（任意ランクn格子でr≤2^n）・
      RECT-POWERS（矩形格子rank-nのach={2^j}・本項目のZ^n版の
      一般化）・PYRAMID-5（r=5）・PRODUCT-DOUBLING（ach(L⊕Z^m)⊇
      2^m·ach(L)）・ach(3)⊇{2,3,4,5,6,8}（r=7のみopen）・
      ach(4)∋10・D4={2,3,4,8}で16不達成。r=7の決着が残る。】
  (c) r人対戦のゲーム理論側（K2376(c)）: witness構造が
      k超立方体に確定したので、exact r-tieの「r人同着」
      witnessとしての十分条件を定義域幾何の条件として
      定式化。
