---
id: K2391
title: "on-setサイズのASCENT閉包 SHIFT-APEX: rank n−1格子L0の空球on-set B（中心h・半径²r²>0・h∉L0）から L=L0⊕Z(h,t)（0<s<t・(t−s)²=r²+s²）のon-setがちょうど (B×{0})∪{(h,t)}（サイズ|B|+1）になる初等定理（点を(f+kh,kt)と書いてk=0,±1,±2…の場合分けのみ）・有理パラメータ化 s=(r²−u²)/(2u), t=r²/u（u∈Q∩(0,r)）・系ACH-ASCENT: r∈ach(n−1)⟹r+1∈ach(n)・7∈ach(4)（FCC八面体6+1・rank-4 open {7,11,13,14,15}の初決着で{11,13,14,15}へ縮小・witness L=Z(1,1,0,0)+Z(1,0,1,0)+Z(0,1,1,0)+Z(1,0,0,2)・c=(1,0,0,3/4)・R²=25/16・全座標整数）・9∈ach(4)の直接非積ルート（立方錐cell・3·3積と独立）・11,13,17∈ach(5)・14,19,21,33∈ach(6)（全て新規・29 witness機械検証 checks=109070 failures=0・3回byte-identical）・観察: A4/A4*はdet class 5が平方でないため有理座標実現不可能（代表censusはGram実装が必要）"
kind: proposition
status: proved
topics: [geometry, multiplayer, variants, verification]
aliases: [ASCENT, SHIFT-APEX, ACH-ASCENT, R4-ACH-7, R4-ACH-9-DIRECT, R5-ACH-11-13-17, R6-ACH-14-19-21-33, A4-IRRATIONALITY]
relations:
  - {type: depends_on, target: K2380, note: "ach・on集合・空球の定義とwitness検証方法論（認証済み箱・PARITY・NONNEG-PAIRS）を使用・PARITY-BOUND-ALL-LAT（r≤2^n）は新値の健全性検証に使用"}
  - {type: extends, target: K2386, note: "次課題(a) rank-4正方向テストの第一歩: 6+1 ascentで7∈ach(4)が決着・rank-4 openは{11,13,14,15}へ・残り4値は積/ascent/monotone不可でrank-4直接構成が必要"}
  - {type: related, target: K2383, note: "PRODUCT (r→r1·r2) とASCENT (r→r+1) は独立の成長機構: 9=3·3（積）と9=8+1（ascent）の二重導出が一致・PRODUCT-ACHのrank-4 open {7,11,13,14,15}のうち7を閉じた"}
  - {type: related, target: K2385, note: "7∉ach(3)（K2386条件付き）のためrank-4の14=2·7は積経由もascent経由（13+1は13∉ach(4)）も閉鎖で直接胞のみopen・K2385の28型はrank-3では不実現だがrank-4の7頂点胞はascが実現（八面体錐）"}
  - {type: related, target: K2393, note: "次課題(a)(b)を実施: 高次元整数座標（Gram実装）でA4/A4*を含む12格子のach(L)を完全決定・{11,13,14,15}のうち11,14,15を新格子D4G=D4+Z(¼⁴)のDelaunay胞で決着しrank-4 openは{13}のみ・7∈ach(4)はD4G edge on-set・RND2の7頂点胞で独立に再確認（計3ルート）【K2395訂正: D4Gの11,14,15決着とedge on-setの7は窓バグのartifactで撤回・真のach(D4G)={2,4,8,16}・rank-4 openは{11,13,14,15}に戻る・7∈ach(4)はascentとRND2の2ルートで残存・K2391のascent値自体はK2395の監査で有効確認（ascent kitの窓はambient単位のFraction実装で正しい）】【K2399: A4/A4\* superlattice族掃引（732格子）で7∈ach(4)の族内witnessが160格子追加（例: A4-m3c-00・c=(14,−31,14,9,−6)/45・R²=98/135・on-set 7点）・ascent・RND2と独立な第3ルート群】"}
artifacts:
  - {path: research/experiments/ach-ascent-0755z-20261215/scripts/ascent_ach.py, role: verifier, note: "ASCENT定理の29 witness（rank-3基底6・rank-4 ascent 6・rank-4直接5・rank-5 ascent 5・rank-5積基底3・rank-6 ascent 4）の完全検証: membership・equidistance・認証済み箱sweep（空性+完全性）・PARITY mod 2L・NONNEG-PAIRS・affdim・ascent構造検査・パラメータ恒等式・h∉L0・stdlibのみ・float不使用・Fraction厳密・決定論的"}
  - {path: research/experiments/ach-ascent-0755z-20261215/output/ascent-log.json, role: data, note: "ASCENTACH_OK checks=109070 failures=0・全witnessの格子・中心・R²・on-set・box・affdim・新規値フラグ・3回byte-identical・stderr空・~2秒/run"}
  - {path: research/experiments/ach-ascent-0755z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# on-setサイズの ASCENT 閉包 (SHIFT-APEX)

K2386次課題(a)（rank-4のach正方向テスト）の最初の一歩として、
rank-3の空球witnessをrank-4へ持ち上げる構成を探していたところ、
**積とも単調埋め込みとも独立の第3の成長機構**を見つけた。
MONOTONE（r→r）・PRODUCT（r→r1·r2）に対し **ASCENT（r→r+1）** が
ランクを1つ増やして成立する。

## 定理（手証明・初等・外部依存なし）

**ASCENT (SHIFT-APEX)**: n≥2、L0をR^{n−1}のランクn−1格子、
h∈R^{n−1}とし、B = S_{L0}(h) ≠ ∅（on集合・半径r>0・空性は
定義から従う。r>0なので **h∉L0**）。実数s,tが

  0 < s < t かつ (t−s)² = r² + s²

を満たすとき、L = L0 + Z·(h,t) ⊂ R^n（h∉L0よりランクn）に対し
c = (h,s) のon集合は

  **S_L(c) = (B × {0}) ∪ {(h,t)}**,  サイズ |B|+1。

証明。Lの点は一意に (f+kh, kt)（f∈L0, k∈Z）と書け、
dist²(c, (f+kh, kt)) = |(1−k)h−f|² + (s−kt)² である。

- k=0: |h−f|²+s²。基底球の空性・on集合定義より
  = r²+s² = R² ⟺ f∈B（それ以外は厳格に大）。
- k=1: |f|²+(t−s)² = |f|²+R²。= R² ⟺ f=0（点(h,t)=apex）。
  厳格に大きい場合も含めapex以外は球の外。
- k=−1: |2h−f|²+(s+t)² ≥ (s+t)² > (t−s)² = R²（s,t>0）。
- k≥2: (kt−s)² ≥ (2t−s)² > (t−s)² = R²（t>s>0より
  (2t−s)−(t−s) = t > 0 かつ両者正）。
- k≤−2: (s−kt)² ≥ (s+2t)² > (s+t)² > R²。

よって距離²≤R²のL点はちょうど (B×{0})∪{(h,t)} で、全て
距離²=R²。∎

**有理パラメータ化**: r²∈Qのとき u∈Q∩(0,r) に対し

  s = (r²−u²)/(2u),  t = r²/u

は有理で、s>0（⟺u<r）・t>s・(t−s)² = ((r²+u²)/(2u))² =
(r⁴+2r²u²+u⁴)/(4u²) = r²+s² を満たす。既知のach witnessは
すべて有理データなので、**ASCENTは有理witnessを保つ**。

**系 (ACH-ASCENT)**: r∈ach(n−1)（有理witness付き）ならば
r+1∈ach(n)。PARITY-BOUND-ALL-LAT（K2380）よりr+1≤2^nは
自動的に健全（r≤2^{n−1}）。

## 観察: なぜ SHIFT が必要か（定理には未使用・開示）

naiveなapex（s=0・c=(h,0)）は失敗する: 中心が基底胞の仿射包に
乗ると、反射apex (h,−t) = 2(h,0)−(h,t) が L 内（2h∈L0は
中心対称な基底胞なら常に成立: 対頂点の和=2h）で球上に現れ、
bipyramid（|B|+2点）に強制される。k=−1の場合分けが示すように
s>0のシフトは (s+t)² > R² を厳格にし、反射apexが球の外に
落ちる。これが **SHIFT-APEX** の名の由来。実際、D4
（=FCC⊕Z(1,0,0,1)）でc=(1,0,0,0)を試すと8点（16-cell）に
なる（kit開発中に確認・K2380のD4={2,3,4,8}と整合）。

## 新規結果（kit機械検証・定理は手証明）

| rank | 新規値 | 基底（rank−1のon-set witness） | witness |
|---|---|---|---|
| 4 | **7** | FCC八面体（6点・h=(1,0,0)・r²=1） | L=Z(1,1,0,0)+Z(1,0,1,0)+Z(0,1,1,0)+Z(1,0,0,2)・c=(1,0,0,3/4)・R²=25/16・u=1/2→t=2,s=3/4・全座標整数・affdim=4（八面体錐=真のDelaunay胞） |
| 4 | 9（直接ルート） | Z³立方体（8点） | L=Z³⊕Z(½,½,½,2)・c=(½,½,½,13/16)・R²=361/256・立方錐cell・従来の3·3積と独立 |
| 5 | **11** | PYR⊕Z（10点・ピラミッド×線分） | u=1/4→t=13/4, s=3/2 |
| 5 | **13** | FCC⊕Z（12点・八面体×線分） | u=1/2→t=5/2, s=1 |
| 5 | **17** | Z⁴（16点・4-cube） | u=1/2→t=2, s=3/4 |
| 6 | **14** | rank-5の13-witness（上記） | u=1→t=9/4, s=5/8 |
| 6 | **19** | Z⊕(立方錐)（18点） | u=1/2 |
| 6 | **21** | Z⊕(ピラミッド×線分)（20点） | u=1/4 |
| 6 | **33** | Z⁵（32点・5-cube） | u=1/2→t=5/2, s=1 |

クロスチェック: 3,4,5,6,9∈ach(4)（ach(3)+1）と8,10∈ach(5)は
ascentで独立に再導出され、既知の積・単調値と一致。特に
**9 = 3·3（積）と 9 = 8+1（ascent）の二重導出**が一致した。

**rank-4 frontier更新**: ach(4) ⊇ {2,3,4,5,6,7,8,9,10,12,16}、
open = **{11,13,14,15}**。残り4値は積・ascent・monotoneの
いずれでも到達不能: 11,13は非分解（11,13∈ach(3)でない積は
存在しない・ascentは10,12∈ach(3)が必要で不成立）・
14=2·7は7∉ach(3)（K2386条件付き）で積経由閉鎖・ascentは
13∈ach(4)が必要・15=3·5はrank 2+3=5必須でrank-4ではrank不足。
**4値ともrank-4の直接胞構成のみが残る**（または不可能）。

## 観察: A4/A4*の有理座標非実現可能性（次課題への記録）

A4・A4*（rank-4の代表格子候補）は **標準計量の有理基底で
（相似込みで）実現不可能**: 有理基底BのGram行列のdetは
det(B)²（有理平方）だが、A4と相似な格子のGramのdetは
c⁸·5（Cartan行列のdet=5・相似はdetをc⁸=(c⁴)²倍する）で、
GL₄(Z)合同で整数行列Mに対しG=c²Mの形からc²∈Qが強制され、
c⁸·5 = 平方 から5が有理平方になる、という矛盾。
A4*（det=1/5）も同様。**rank-4代表census（K2386次課題(a)）で
A4/A4*を扱うにはGram行列ベースのkit実装が必要**（D4・D4*・
PYR4族・Z⁴は有理座標のまま）。

## grade と次課題

- grade: 定理は初等の場合分けによる手証明（外部依存なし）。
  全29 witness（新規値10 + クロスチェック19）をkitで機械検証:
  membership・equidistance・認証済み箱sweep（|αᵢ−γᵢ|≤
  √((G⁻¹)ᵢᵢR²)で空性+完全性を同時認証）・PARITY・NONNEG-PAIRS・
  affdim・ascent構造検査（on-set == (B×{0})∪{apex}）・
  パラメータ恒等式・h∉L0。checks=109070 failures=0・
  3回byte-identical・stderr空・~2秒/run・stdlibのみ・float不使用。
- エピステミック状態: 11×11空盤はUNKNOWN（不変）・verdicts不消費・
  check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）・
  PC到達不可（scheduled task実行）。
- 意義: rank-4で最初のopen値（7）が決着。achの成長機構が
  MONOTONE・PRODUCT・**ASCENT**の3本になり、
  {2}から+1鎖のみで{2,…,n+1}⊆ach(n)（全rank）が従属する
  ことも付記（2∈ach(1)→3∈ach(2)→…→n+1∈ach(n)・MONOTONE併用）。
- 次課題:
  (a) **rank-4代表census（Gram実装）**: Z⁴・D4・D4*・PYR4族
      （h∈{1,3/2,2}・立方錐9の直接 witnessは本itemで確定済み）
      は有理座標、A4・A4*はGram行列ベースでcensus。
      ach(A4)（超単体胞Δ(2,5)の10点=10の直接非積ルートになる
      可能性）・ach(A4*)の決定が最初の目標。【→ K2393: 実施済み・
      ach(A4)={2,3,4,5,6,10}（Δ(2,5)×20+単体×10で10の直接非積
      witness確定）・ach(A4*)={2,3,4,5}】
  (b) **{11,13,14,15}のrank-4直接構成 or 不可能性**: 3機構で
      到達不能なことが確定したので、直接胞構成の探索
      （K2385型の組合せ論＋FACE-REDUCTIONのrank-4版制約:
      胞の2面は三角形/矩形・胞のfacetはrank-3 Delaunay胞型
      {四面体,四角錐,八面体,立方体,三角柱,不等四面体}のみ）。
      【→ K2393: 11,14,15は新格子D4G=D4+Z(¼⁴)のDelaunay胞で
      決着・残るは13のみ【K2395訂正: 撤回・rank-4 openは{11,13,14,15}に戻る】】
  (c) **3機構の閉包の構造**: {2}からMONOTONE・PRODUCT・ASCENTで
      生成される集合族のrank別の記述（semiring的閉包・
      生成されない最小の値の特定）。
