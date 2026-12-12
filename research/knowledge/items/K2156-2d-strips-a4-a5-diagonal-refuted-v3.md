---
id: K2156
title: "2Dストリップ定理の a=4,5 拡張 cap(4,b)=12 (b≥9)・cap(5,b)=15 (b≥12)（全称・紙証明）+ 対角線法則 cap(a,a)=2a−1 の反例 cap(7,7)=14（v3両順序UNSAT@15+両述語検証14点証人）+ 安定化位置予想 b=2a+1 の反例（a=5: 位置12）+ min(a+b−1,3a) の両方向反例 + v2エイリアシングバグの発見と全出版値の健全再検証（K2153の26値は全て存続・(6,6)はv3両順序で再確認）"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, strip-theorem, diagonal-law, refutation, stabilization-length, complete-enumeration, soundness-bug, explicit-witness]
aliases: [strip a4 a5, cap 7x7 14, diagonal law refuted, v2 aliasing bug, bitOf word0 aliasing, stabilization position 12]
relations:
- type: extends
  target: K2153
  note: K2153 ストリップ定理（a=1,2,3）を a=4,5 に拡張し安定化位置を b=3,5,7,9,12 に確定。K2153 の対角線法則予想 cap(a,a)=2a−1 を a=7 で反証（cap(7,7)=14）。K2153 の安定化位置予想 b=2a+1 を a=5 で反証（位置12=2a+2）。K2153 の v2 エンジンの bitOf エイリアシングバグを発見・v3 で修正し、K2153 出版の26盤面精確値がすべて健全に存続することを再検証（(6,6) のみ n≥33 で v3 両順序 5,881,872n/4,667,832n UNSAT@12 で再確認・出版node数と同一）
- type: related
  target: K1939
  note: 本項の cap(4,b)=12 (b≥9)・cap(5,b)=15 (b≥12) は K1939 の2D系閾値 m*(4,4)=243・m*(5,4)=575 を桁違いに鋭化し閾値を確定。ストリップ安定化値 3a=(q−1)C は K1939 列満杯容量と一致。対角線法則の反例 cap(7,7)=14<21=3a は正方形近傍の非列満杯挙動
- type: related
  target: K1654
  note: 3×m・q=4 の μ(3,m)（極大の最小）に対し本項は cap 側（最大）。cap(3,b)=9 ∀b≥7（K2153）と K0302 の全体安定化 m=24 の関係は K2153 amend 参照
artifacts:
- path: research/experiments/2d-strips-diagonal-v3-20261212/README.md
  role: proof
  note: 主張・根拠・バグの機構と影響監査・較正・決定性再現・再現コマンド
- path: research/experiments/2d-strips-diagonal-v3-20261212/scripts/twod_capacity3.js
  role: code
  note: v3 エンジン。v2 との機能差は bitOf 1行のみ（語完全分離）。n≤32 で v2≡v3（node数一致で較正）
- path: research/experiments/2d-strips-diagonal-v3-20261212/scripts/colfull3.js
  role: code
  note: 列満杯構造化探索（T=3a で完全: 鳩の巣により各列ちょうど3点が強制）。(5,11)@15 UNSAT を 191,776 nodes で完走
- path: research/experiments/2d-strips-diagonal-v3-20261212/scripts/colprof3.js
  role: code
  note: プロファイル構造化探索（任意 T で完全: 列サイズ配分全列挙）。(6,9)@15 は 280s で TIMEOUT・未解決
- path: research/experiments/2d-strips-diagonal-v3-20261212/scripts/colfull.js
  role: code
  note: v2マスク版列満杯探索。(5,12) SAT 証人（15点・両述語検証）の発見に使用。SAT は過剰刈り込み不影響
- path: research/experiments/2d-strips-diagonal-v3-20261212/scripts/colfull2.js
  role: code
  note: v2マスク分類済みトリガー実装。(5,12) で UNSAT を返し colfull の SAT と矛盾——この相互矛盾がエイリアシングバグ発見の契機
- path: research/experiments/2d-strips-diagonal-v3-20261212/output/boards/
  role: data
  note: 30 run 記録。c_=v2一般DFS・c3_=v3一般DFS・cf_=colfull(v2)・cf2_=colfull2(v2)・cf3_=colfull3・cp3_=colprof3。全 SAT 証人は両述語検証済み
- path: research/experiments/2d-strips-diagonal-v3-20261212/MANIFEST-sha256
  role: data
  note: 41ファイルのsha256。ablib.js・twod_capacity2.js は出版キットとバイト同一
scope: >-
  曲線4点ゲーム（q=4）の2D格子 a×b 盤の容量。(1) ストリップ定理 a=4,5 は
  全称・紙証明（補題R上界+両述語検証証人+埋め込み単調性）。(2) cap(7,7)=14 は
  v3 両順序完全列挙+両述語検証証人で確定し対角線法則を反証。(3) v2 エンジンの
  bitOf エイリアシングバグ（点 i と i+32 の word0 ビット共有→トリガー誤発火→
  過剰刈り込み→n≥33 の UNSAT が不健全）を発見・修正（v3）し、影響を監査:
  K2153 出版26値はすべて存続、本セッション第1パスの (7,7)=13 は 14 に反転。
  11×11 空盤・verdicts には影響しない。
---

## 主結果

### 1. ストリップ定理 a=4,5（全称・紙証明）

**cap(4,b) = 12 (∀b≥9)、cap(5,b) = 15 (∀b≥12)。**

- 上界: 補題R（各縦線≤3点・4点共線禁止）で cap ≤ 3·min(a,b) = 12・15。
- 下限: (4,9) 12点証人・(5,12) 15点列満杯証人（いずれも Ptolemy BigInt +
  有理数外心の両述語で全組違反0）。
- 埋め込み単調性で b≥閾値全域に拡大。証明構造は K2153 の a=1,2,3 と同一。

**ストリップ安定化位置: a=1,2,3,4,5 → b=3,5,7,9,12。**
位置の正確性: cap(4,8)=11 < 12 = cap(4,9)、cap(5,11)=14 < 15 = cap(5,12)。
**K2153 の予想 b=2a+1 は a=4 までは成立するが a=5 で反例**（12 = 2a+2）。

### 2. 対角線法則の反例

**cap(7,7) = 14 ≠ 13 = 2a−1。** v3（健全マスク）で SAT@14（証人
[0,1,5,8,9,19,20,24,26,28,38,39,41,42]・両述語検証）+ UNSAT@15 両順序
（通常順 167,864,781 nodes・次数順 140,677,084 nodes）。対角線列は
a=1..7 で **1,3,5,7,9,11,14**（a=7 で+3ジャンプして 2a−1 則を破る）。
a=1..6 の値は健全に存続（(6,6)=11 は v3 両順序で出版 node 数と同一の
5,881,872n / 4,667,832n UNSAT@12 で再確認）。

### 3. min(a+b−1, 3a) 則の両方向反例

- (4,5)=9 > 8 = a+b−1（上側・K2153 既知）
- (6,7)=13 > 12 = a+b−1（上側・新規）
- (5,11)=14 < 15 = a+b−1 = 3a（下側・新規）

小盤面の a+b−1 線上成長は偶然であり、一般則ではない。

### 4. 新規精確値（すべて健全）

(4,8)=11, (4,9)=12, (5,7)=11, (5,8)=12, (5,9)=13, (5,10)=14, (5,11)=14,
(5,12)=15, (6,7)=13, (6,8)=13, (7,7)=14。
a=5 行: 9,10,11,12,13,14,14,15 (b=5..12)。a=6 行: 11,13,13,14 (b=6..9)。
a=4 と a=6 は対角+1で+2ジャンプ→2停滞→+1成長の同一パターン（観察）。

### 5. v2 エイリアシングバグと健全性の監査

`twod_capacity2.js` の `bitOf(i) = [1 << (i & 31), …]` は点 i と i+32 が
word0 の同じビットを共有する。トリガーが点 i (i<32) を含むとき点 i+32 の
word0 ビットが偽装して**誤発火**する（実例: (5,12) でトリガー {2,22,34} が
{22,34} 選択のみで発火）。誤発火は過剰刈り込みのみを引き起こす:
- SAT 結果・証人は無影響（両述語独立検証）
- **n≥33 盤面の UNSAT 結果は不健全**（証人を見逃しうる）

発見経路: colfull2（分類済みトリガー）の較正で (5,12) が UNSAT となり
colfull（素朴）の SAT と矛盾→トリガーデコードで偽発火を特定。v1→v2 に
続き2度目の「独立実装の相互矛盾によるバグ捕捉」。v3 は bitOf 1行修正
（語完全分離）で n≤32 では v2≡v3（node 数一致で較正）。

影響監査: K2153 出版26値はすべて存続（25面は n≤30 で構造的に無影響、
(6,6) は v3 再確認）。本項第1パス（v2）の (7,7)=13 は 14 に反転した
唯一の実害例。3D箱キット（K2151/K2152）は別実装で本バグの系統外
（K2152 は独立第3実装で再現済み）。

## 未解決

1. **cap(6,9)**: v2 の UNSAT@15 (489,925,019n) は不健全。v3 では一般DFS
   967,901,184n で TIMEOUT、colprof3（プロファイル完全）1,355,776 nodes で
   TIMEOUT。cap(6,9) ∈ [14,18]（SAT@14 は健全・424,675n）。
2. a=6 ストリップの安定化位置: (6,13)@18 colfull は 634,880 nodes で
   TIMEOUT。位置 ∈ [10, 1123]（K1939 の m*(6,4)=1123）。
3. 対角線列 a≥8（cap(8,8)=? — 2a−1=15 か 2a=16 かそれ以上）。
4. ストリップ安定化位置の一般則（3,5,7,9,12,? — 差分 2,2,2,3）。

## 証拠の区分

- ストリップ定理 a=4,5: 全称・紙証明（上界は補題R・下限は構成的証人）。
- 精確値: 完全列挙（UNSAT は v3 単一または両順序・SAT 証人は両述語検証）。
  (5,11)@15 は colfull3 による構造化完全列挙（T=15=3a で列満杯が強制）。
- 対角線法則の反例: cap(7,7)=14 の完全列挙証明（SAT@14+UNSAT@15 両順序）。
- a=4/a=6 行のジャンプ・停滞パターン: 有限観察（ヒューリスティック）。
- 決定性: 環境リセットを経た全計算の再実行で全 node 数が完全一致。
