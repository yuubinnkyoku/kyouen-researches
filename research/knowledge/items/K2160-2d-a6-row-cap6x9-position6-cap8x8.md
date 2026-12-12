---
id: K2160
title: "a=6 行の確定 cap(6,9)=14（UNSAT@15 完走）と安定化位置 position(6) ≥ 14（(6,11),(6,12),(6,13)@18 列満杯完走 UNSAT）+ cap(6,10) ≥ 15（SAT@15 証人）+ 対角線連鎖 cap(a,a) ≥ a+7（a=8..17・cap(8,8) ≥ 15 から (17,17) ≥ 24 まで構成的証人連鎖）+ cap(7,7)=14 の三重独立確認"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, strip-theorem, complete-enumeration, stabilization-length, diagonal-law, explicit-witness, engine]
aliases: [cap 6x9 14, position 6 lower 13, cap 8x8 at least 15, colfull4, colprof4, profile search]
relations:
- type: extends
  target: K2156
  note: K2156 未解決① cap(6,9) ∈ [14,18] を閉鎖（=14・UNSAT@15 完走 1,610,596n）。未解決② position(6) ∈ [10,1123] を ≥14 に鋭化（(6,11),(6,12),(6,13)@18 完走 UNSAT）。未解決③ 対角線 a≥8 に下限 cap(8,8) ≥ 15（出版 (7,7)@14 証人からの構成的 −1+2 拡張・両述語検証）。a=6 行は b=6..10 で 11,13,13,14,∈[15,17]。
- type: uses
  target: K2159
  note: 補題Sの和刈り込み（colfull4/colprof4 の O(1) ビットセット枝刈り）が (6,13)@18 の完走を可能にした。cap(6,9) ≤ 16・cap(6,10) ≤ 17 の紙上界も K2159。
- type: related
  target: K2161
  note: 本項の探索はすべて bitOf 修正後（健全）の実行。エイリアス bitOf の初回実行が偽 UNSAT を返した経緯と再実行は K2161。
artifacts:
- path: research/experiments/2d-strips-sumbound-a6-20261212/README.md
  role: proof
  note: 主張・較正・決定性・実行記録一覧
- path: research/experiments/2d-strips-sumbound-a6-20261212/scripts/colfull4.js
  role: code
  note: 列満杯完全探索（T=3a・補題S和刈り+lookahead+健全bitOf）。(6,11),(6,12),(6,13)@18 完走 UNSAT
- path: research/experiments/2d-strips-sumbound-a6-20261212/scripts/colprof4.js
  role: code
  note: プロファイル完全探索（任意T・空列対応）。(6,9)@15 UNSAT・(7,7)@15 UNSAT・(7,7)@14 SAT
- path: research/experiments/2d-strips-sumbound-a6-20261212/scripts/ext88.js
  role: code
  note: (8,8)@15 構成的探索（32基底×{+1,−1+2}）。証人 [0,1,5,9,10,21,22,23,27,29,32,43,44,48,60]
- path: research/experiments/2d-strips-sumbound-a6-20261212/scripts/extdiag.js
  role: code
  note: ext88 の一般化（+1/−1+2/−1+3）。対角線連鎖 (9,9)@16..(17,17)@24 の構成
- path: research/experiments/2d-strips-sumbound-a6-20261212/output/extdiag_9x9_16.json
  role: data
  note: (9,9)@16..(17,17)@24 の9証人記録（check_diag_witnesses.js で両述語再検証・bad=0）
scope: >-
  曲線4点ゲーム（q=4）の2D格子容量。cap(6,9)=14 は完全列挙（UNSAT@15
  完走・下方遺伝で T≥15 全部排除）。position(6) ≥ 14 は列満杯完走 UNSAT
  （3盤面）。cap(6,10) ≥ 15 は SAT@15 証人。cap(8,8) ≥ 15 は構成的証人
  （両述語検証）。すべて bitOf 修正後の健全エンジンでの実行で、
  timeout なし完走のみ証拠に使用。
---

## 主結果

### 1. cap(6,9) = 14（完全確定）

- 下限: SAT@14 証人 [0,1,7,14,15,16,19,21,27,29,36,42,51,53]
  （プロファイル (3,3,2,2,2,2)・両述語全文検査）。出版 c_6x9_s14 と一致。
- 上限: **UNSAT@15 完走（colprof4・1,610,596 nodes・116s・timeoutなし）**。
  valid T点集合の任意の部分集合も valid（下方遺伝）なので、UNSAT@15 は
  T≥15 をすべて排除する。**K2156 未解決①（∈ [14,18]）閉鎖**。
- a=6 行: b=6..9 で **11, 13, 13, 14**。K2156 の「対角+1で+2ジャンプ→
  停滞→+1成長」観察（a=4 と a=6 の共通パターン）と整合。

### 2. position(6) ≥ 14

T=18=3a では列満杯が強制（鳩の巣）。colfull4（補題S和刈り込み）で:

| 盤面 | 結果 | nodes | 時間 |
|---|---|---|---|
| (6,11)@18 | **UNSAT 完走** | 205,863 | 11.9s |
| (6,12)@18 | **UNSAT 完走** | 691,930 | 118s |
| (6,13)@18 | **UNSAT 完走** | 2,085,062 | 981s |

よって cap(6,11), cap(6,12), cap(6,13) ≤ 17 であり
**position(6) ≥ 14**（補題S の紙下界 ≥11 から探索で +3）。
前セッションの (6,13) colfull 634,880n TIMEOUT に代わる初の健全完走。
cap(6,10) ≤ 17 も補題Sで確定済みなので position(6) ≥ 11 は紙証明。
position 系列 3,5,7,9,12,≥14（差分 2,2,2,3,≥2）。

さらに **(6,10)@15 は SAT（colprof4・8,687 nodes・0.49s・証人
[0,1,2,11,16,19,21,23,25,37,39,48,54,58,59]・両述語検証・2回実行で同一）**
→ **cap(6,10) ∈ [15,17]**（上界17は補題S）。a=6 行は b=6..10 で
**11, 13, 13, 14, ∈[15,17]**。単調性で cap(6,11), cap(6,12), cap(6,13)
≥ 15。（(6,10)@16 の UNSAT 完走が次の確定候補。）

### 3. cap(8,8) ≥ 15（対角線 a=8）と対角線連鎖 cap(a,a) ≥ a+7（a=8..17）

出版 (7,7)@14 証人 [0,1,5,8,9,19,20,24,26,28,38,39,41,42] を8×8に埋め込む
32基底（8面 dihedral × 4平行移動）から:
- +1点拡張（32×50）: 不成立。
- **−1+2点交換で (8,8)@15 証人を発見（両述語全文検査 ok）**:
  **[0,1,5,9,10,21,22,23,27,29,32,43,44,48,60]**
  （基底0・点42=(6,0) を除去し 32=(4,0), 60=(7,4) を追加）。

extdiag.js（ext88 の一般化）でこの証人から連鎖構成すると
**対角線列 a=1..17 は 1, 3, 5, 7, 9, 11, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24**
（a=8..17 の10連続値で **cap(a,a) ≥ a+7**・各証人は両述語で C(n,4) 全組検査・
違反0・キット output/extdiag_*.json の9件）。a=7 の+3ジャンプの後は +1 ずつ。
「∀a≥8 で a+7」の全称は未証明（連鎖の各ステップは個別検証済み・帰納構成の
紙証明が残課題）。補題S上界 ⌊(5a−3)/2⌋ との差は a=17 で 24 vs 40。

上限は補題Sで cap(8,8) ≤ 18。K2156 未解決③「cap(8,8) = 15 か 16 かそれ以上」
への下限回答。UNSAT@16（colprof4・長時間実行）の結果は追って本項または
実験READMEに記録する。(11,11)@18 証人は容量（safe-set）の事実であり
11×11 空盤の game-theoretic 値とは無関係。verdicts 不消費。

### 4. cap(7,7)=14 の三重独立確認

colprof4（プロファイル+和刈り・bitOf修正）で:
- UNSAT@15: **686,004 nodes・23s 完走**（出版 v3 一般DFS 両順序
  167,864,781n / 140,677,084n の 1/200 以下の構造化完走）。
- SAT@14: **28,074 nodes で出版証人を逐語再発見**（陽性対照）。
3実装系（v2一般/v3一般/colprof4）で cap(7,7)=14 が確定。

## 較正

修正版 colfull4: (4,9)@12 SAT 1,266n（出版12と一致）, (5,11)@15 UNSAT
218,022n（出版14と一致・K2161 の健全化）, (5,12)@15 SAT 3,501n（出版15と一致）。
修正版 colprof4: (6,6)@12 UNSAT 90,852n（出版11と一致）, (6,9)@14 SAT
1,909n, (7,7)@14 SAT（出版証人逐語一致）, (7,7)@15 UNSAT（出版と一致）。
決定的: 主要実行の2回実行で node 数完全一致（キット output/determinism.txt）。

## エピステミック状態

- cap(6,9)=14: 完全列挙（UNSAT@15 完走 + SAT 証人両述語検証 + 下方遺伝）。
- position(6) ≥ 14: 完全列挙（T=3a 列満杯強制の完走 UNSAT・3盤面）。
- cap(6,10) ≥ 15: 構成的証人（両述語検証）。上限 ≤17 は K2159（紙）。
- cap(8,8) ≥ 15: 構成的証人（有限全検査）。上限 ≤18 は K2159（紙）。
- 対角線連鎖 cap(a,a) ≥ a+7（a=8..17）: 構成的証人（各ステップ両述語全組検査）。
  全称化は未証明（観察）。
- cap(7,7)=14: 三重独立確認（本項は3系統目）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は
  chain owner 専限。check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補）

1. position(6) の上限: (6,14)@18 以降の列満杯完走（SAT なら位置確定）。
2. cap(8,8) の上限: UNSAT@16 完走（=15 の確定）または SAT@16。
3. cap(6,10) ∈ [15,17]・cap(6,11), cap(6,12), cap(6,13) ∈ [15,17] の精確化
   （(6,10)@16 の UNSAT 完走が最初の標的）。
4. a=7 ストリップ: position(7) ≥ 12（K2159）。列満杯完走の開始点 b の特定。
