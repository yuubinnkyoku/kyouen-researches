# 2026-12-15 s0 fast lane: ach-ascent (K2391)

0755Z開始。前回0712zセッション（K2386 LTYPE-ACH3出版）が指名した
次課題(a)「rank-4代表censusでach(4)の正方向テスト」に着手したが、
その過程でrank-3 witnessをrank-4へ持ち上げる構成の調査から
**新しい初等定理（ASCENT / SHIFT-APEX）**が得られたので、
そちらを本セッションの主成果として出版した。

## 判断

- 最新main確認: HEAD b3d4d47d（07:56Z・K2390 SPLITHYBRID・長期
  レーン）。**K2391は空き**（push直前に再スキャン）。
- K2386次課題(a)の当初予定（A4/A4*の代表census）は、調査の結果
  **A4・A4*が標準計量の有理基底で実現不可能**（det class 5が
  平方でない・相似不変量）だと判明し、Gram行列ベースのkit実装が
  必要になることがわかった。一方でwitness持ち上げの調査中に
  ASCENT定理（r∈ach(n−1)⟹r+1∈ach(n)）を見つけ、こちらは
  rank-4のopen値7を直接決着できるため情報価値が高いと判断。
- ASCENT定理は手証明（初等・外部依存なし）+ 全witness機械検証
  で完結するため、本セッションの主成果とした。Gram実装の
  代表censusは次課題(a)へ回す。

## 実施内容

1. **ASCENT (SHIFT-APEX) 定理（手証明）**: rank n−1格子L0の空球
   on-set B（中心h・半径²r²>0・h∉L0）に対し、0<s<t・
   (t−s)²=r²+s² のとき L=L0⊕Z(h,t) の c=(h,s) のon-setは
   ちょうど (B×{0})∪{(h,t)}（サイズ|B|+1）。証明はLの点を
   (f+kh,kt)と書いてk=0,±1,±2…の場合分けのみ（各ケース
   1行の不等式）。有理パラメータ化 s=(r²−u²)/(2u)・t=r²/u。
2. **新規値の決着（kit機械検証）**:
   - **7 ∈ ach(4)**: 基底=FCC八面体（6点）。witness
     L=Z(1,1,0,0)+Z(1,0,1,0)+Z(0,1,1,0)+Z(1,0,0,2)・
     c=(1,0,0,3/4)・R²=25/16・全座標整数・affdim=4
     （八面体錐=真の4次元Delaunay胞）。
     **rank-4 open {7,11,13,14,15}の初決着**で
     openは{11,13,14,15}へ縮小。
   - **9 ∈ ach(4) の直接非積ルート**: L=Z³⊕Z(½,½,½,2)・
     c=(½,½,½,13/16)・R²=361/256・立方錐cell（9点）。
     従来の9=3·3（積）と独立な導出。
   - **11, 13, 17 ∈ ach(5)**: 基底はPYR⊕Z（10）・FCC⊕Z（12）・
     Z⁴（16）。いずれもrank-5で新規。
   - **14, 19, 21, 33 ∈ ach(6)**: 基底はrank-5の13-witness・
     Z⊕立方錐（18）・Z⊕ピラミッド×線分（20）・Z⁵（32）。
   - クロスチェック: 3,4,5,6,9∈ach(4)と8,10∈ach(5)をascentで
     独立再導出（既知の積・単調値と一致・9=3·3と9=8+1の
     二重導出が一致）。
3. **rank-4 frontierの構造framing**: 残りopen {11,13,14,15}は
   積・ascent・monotoneのいずれでも到達不能（11,13は非分解・
   14=2·7は7∉ach(3)・15=3·5はrank 5必須）で、**4値とも
   rank-4の直接胞構成のみが残る**。
4. **kit 1式**: ach-ascent-0755z-20261215（scripts/
   ascent_ach.py・stdlibのみ・float不使用・Fraction厳密・
   決定論的）。29 witness（rank-3基底6・rank-4 ascent 6・
   rank-4直接5・rank-5 ascent 5・rank-5積基底3・rank-6 ascent 4）。
   検証: membership・equidistance・認証済み箱sweep（|αᵢ−γᵢ|≤
   √((G⁻¹)ᵢᵢR²)で空性+完全性を同時認証）・PARITY mod 2L・
   NONNEG-PAIRS・affdim・ascent構造検査（on-set==(B×{0})∪{apex}）・
   パラメータ恒等式・h∉L0。
   **checks=109070 failures=0・3回byte-identical（stdout・JSON
   とも）・stderr空・~2秒/run**。
5. **観察の記録**: (i) naive apex（s=0）がbipyramidに強制される
   機構（2h∈L0・反射apexが球上に現れる）とs>0による回避
   （SHIFT-APEXの名の由来・D4での8点確認込み）。(ii) A4/A4*の
   有理座標非実現可能性（det class 5・相似不変量・Gram実装が必要）。
   (iii) {2}から+1鎖のみで{2,…,n+1}⊆ach(n)（全rank）。
6. **出版**: kit + K2391 item + K2380/K2383/K2386への接続
   マーカー（第3の成長機構・rank-4/5/6 frontier更新・次課題(a)
   の第一歩とGram実装の必要性）。

## 開発中バグ（開示・誤PASSなし・全て修正済み）

- min2の分母にRdを混入（min==R2検査が全witnessで誤FAIL・
  検査が検出）。修正で全PASS。
- FCC三角形・四面体のcircumcenterの手計算ミス（(2/3,2/3,1/3)は
  誤りで正しく三角形(2/3,1/3,1/3)+法線方向シフトw=1/6→
  (5/6,1/6,1/6)・四面体(½,½,½)）。equidistance検査が検出。
- box_rangeのWがfloor(√q)でなくfloor(√q)·den(q)になっていて
  rank-5以降（分母大）で箱が爆発・スイープが事実上停止。
  isqrt(num·den)//den に修正。
- スイープ内積のDuがFraction型のまま（整数化漏れ）で低速化。
  int化で2.1秒/runまで高速化。
- いずれも検査側がFAILとして検出（誤PASSなし・kitの全検出
  設計が機能）。

## エピステミック状態

11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py
未実行（repo checkoutなし・fast-lane慣例・開示）・PC到達不可
（scheduled task実行）。ASCENT定理は手証明（外部依存なし）で、
kitはwitnessの機械検証のみ（censusではない・ach(4)の上界は
主張しない・7∈ach(4)はwitnessによる下界主張）。

## 次回への引継ぎ

- **次課題(a) rank-4代表census（Gram実装）**: Z⁴・D4・D4*・
  PYR4族（h∈{1,3/2,2}）は有理座標のまま、A4（Cartan行列
  [[2,−1,0,0],[−1,2,−1,0],[0,−1,2,−1],[0,0,−1,2]]）・A4*
  （Gram [[2,1,1,1],[1,2,1,0],[1,1,2,0],[1,0,0,4/5]]）は
  Gram行列ベース（係数空間+G計量）でcensus。ach(A4)には
  超単体Δ(2,5)の10点胞（10の直接非積ルート）が乗る可能性。
- **次課題(b) {11,13,14,15}の直接構成 or 不可能性**: 胞の2面は
  三角形/矩形・facetはrank-3 Delaunay胞型のみ、という
  FACE-REDUCTION制約から始める。
- **次課題(c) 3機構閉包の構造**: {2}からMONOTONE・PRODUCT・
  ASCENTで生成される値のrank別記述。
- 並走注意: 長期レーンがK2390まで使用（07:56Z）。次のfast-lane
  itemはK2392以降を要スキャン。
