# 高速レーン s0 0335z: 凸定義域・ランク2格子の exact r-tie 完結 (K2379)

## 背景

K2376出版時点の残課題は (a) 一般nのr分類予想と (b) 有界定義域
（盤面）でのr-tie。本セッション開始時に(a)を主標的として丸め補題
（N(c)=∏Nᵢ・最近傍集合の座標積構造）による全n証明とkitを開発
していたが、出版直前のHEAD再取得で並走レーンが K2377
（R-TIE-ZN-ALLN・CELL-NEC+DECOMP）として(a)を全n決着済みと判明
（03:32:58Z・commit 30d6b66f）。K2378も別レーンが出版済み
（L2PRUNE）。そこで本セッションの成果を、まだ手つかずだった
(b)凸定義域側とK2377次課題(b)のrank-2一般格子側に再配置し、
開発済みの丸め積ルートはK2377の独立第三者検証として昇格した。
項目番号はK2379。

## 成果

1. **TIE5+-CONVEX（手証明）**: 格子凸D⊆Z²（Z²∩conv(D)⊆D）では
   r≥5のexact r-tieは不可能。5境界点→4パリティ類→同パリティ対→
   弦中点∈Dが円の厳格内部。
2. **TIE4-CONVEX（手証明）**: 格子凸D上のexact 4-tieは4隅∈Dの
   単位正方形に限る。Pick（I=0,B=4,面積1）→対角原始分割→基底代数
   p₄=±p₂±p₃→共円条件が3符号ケースで垂直辺を強制・(−1,−1)は
   正定値性で不可能→|p₂|²|p₃|²=det²=1→軸単位。盤面を含む全凸
   定義域へのCOR-KYOEN一般化。
3. **TIE3-CERT（手証明・必要条件）+ LINE-PARITY**: 3-tieの3点は
   互いに異なるパリティかつ原始三角形（面積½）。補題: 一直線上の
   格子点は高々2パリティ類（censusのcollinear=0の説明）。
   IGPRUNE-3CERT: in-gameのr=3候補への健全O(1) pruner
   （K2370 interfaceのr=3類似）。
4. **BOARD-TIE-CENSUS（computed・完全）**: 11×11盤面のtie配置が
   完全確定: r=2: 220（K2367・再検証）・r=4: 100単位正方形・
   r=3: 0・r≥5: 0。3-tie側は全C(121,3)=287,980トリプルの証明書
   処理（パリティ179,080・非原始100,356・残り8,544は内部点6,621/
   追加境界点1,923を整数外心scanで発見）。4-tie側は円辞書
   （167,539個の(中心,R²)）でon≥4の円の空性を完全分類し、
   空かつon=4がちょうど100単位正方形（TIE4-CONVEXと独立一致）。
   なお C(121,3)=287,980（旧メモの288,980は誤り）。
5. **RANK2-DICHOTOMY（手証明・任意ランク2格子L）**:
   3-tie XOR 4-tieの完全二分法。4-tie⟺直交基底（矩形
   {x,x+u,x+v,x+u+v}・両方向を明示証明）。3-tie⟺六角Voronoi
   （頂点はちょうど3価: 4価なら(ii)で直交基底・5価以上なら(i)で
   不可能・矩形は丸め積で{1,2,4}）。2-tie=Voronoi relevant
   vector（ファセット相対内部の角度論法で両方向）。達成rは
   矩形{2,4}・六角{2,3}。例: Z²/L_e/L_dは{2,4}（部分格子が4-tie
   を創出: (1,0)∈Z²はL_d・L_eの4-tie円の厳格内部だが格子点で
   ない・K2375 SHORTEST-CONVERSE-FALSEの4-tie側）・A₂は{2,3}
   （deep hole 3-tie・直交基底不可能: |u||v|≥2>√3=covol）。
   K2377備考7のrank-2厳密化。
6. **K2377独立検証（computed）**: 丸め積ルート（別実装・別中心
   集合: n=1..5グリッド+LCG有理中心~11,000件）でR-TIE-ZN-ALLNの
   全有限値と一致（サイズ2^k・k-box構造・Z³{2,4,8}・TIEDIR=4・
   UNIT-BAND端点の4隅成長・K2376 {2,4}/{2,4,8}）。

## kit

research/experiments/rtie-completion-0335z-20261215/
（MANIFEST-sha256付き・README.md + scripts/rtie_completion.py +
output/run{1,2,3}.{log,err} + output/rtie-completion-log.json）。
RTIERC_OK checks=64715 failures=0・3回byte-identical（log sha256
c17f1791…・stderr空）・~1.9s/run・stdlibのみ・float不使用・
Fraction/intのみ・決定論的（LCG固定seed・上位ビット抽出）。
開発中バグ4件を開示（円辞書キーにR²欠落で同心円merge・LCG下位
ビット退化・witness中心式誤記・dirs期待値誤り。いずれもkit自身
のassertが検出・誤PASSなし）。

## 残務

- 非凸定義域でのr=3/r=4候補の幾何（どのDが3-tieを許すか・
  IGPRUNE-3CERTのfill実験による実効測定: K2370/K2378方式）。
- rank≥3の一般格子でのr分類（K2377備考7のrank-3+側）。
- r人対戦のゲーム理論側（K2376(c)/K2377(c)・witness構造の
  定義域幾何条件としての定式化）。

## エピステミック状態

11×11空盤の勝敗はUNKNOWN（不変・本項目はtie配置のcensusであって
盤面解決ではない）。verdicts不消費。check.py/build.py未実行
（repo checkoutなし・fast-lane慣例・開示）。パソコン到達不可
（scheduled task実行）。並走レーンへの配慮: 出版直前にHEADと
items pathのコミット一覧を再取得し、K2377/K2378の出版を確認の
うえK2379に番号を確定した（K2378と同じ教訓の再発動）。
