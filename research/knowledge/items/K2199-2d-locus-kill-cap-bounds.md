---
id: K2199
title: "2D locus kill engine: 軌跡レベル完全強制分割列挙による cap 上界確定 — cap(7,10) ≤ 18・cap(7,11) ≤ 19・cap(8,9) ≤ 19・cap(9,9) ≤ 20・cap(9,10) ≤ 21・cap(9,11) ≤ 22（完全列挙・UNSAT・1430z 第三者検証済み）+ (7,12)@21 real=0 で K2166 パリティの独立エンジン再現 + 16 面検証バッテリ + 1410z amend: L1 正規化補題（順序付き計数=順序なし×a!）・L2 (5,9)@15 三重交差（K2171 R2 122+水平4直線4=126）・L3 向き支配（(11,9)@24・(13,9)@27 は (9,11)@23・(9,13)@25 に支配）"
kind: computation
status: computed
topics: [circle-4, collinear-4, 2d-grid, capacity, pair-sum, pigeonhole, forced-partition, locus, kill-search, cap-table, upper-bound]
aliases: [locus kill, forced partition kill, kill_forced, cap 7x10 18, cap 7x11 19, cap 8x9 19, cap 9x9 20, cap 9x10 21, cap 9x11 22, orientation dominance, count normalization lemma]
relations:
- type: extends
  target: K2194
  note: "K2194 未解決①（(7,10)@19・(7,11)@20 の機械キル探索）を解決し、さらに未確定面 15 面の route 全般へ一般化。count モードの分割実例数は K2194 forcedCases と完全一致。1410z amend の L1 は K2194 センサス計数（順序なし）と kill count（順序付き）が a! 倍で厳密に結びつくことを紙証明+機械検証（(3,4)@7・(5,9)@15）。"
- type: related
  target: K2159
  note: "従来のペア和鳩の巣上界 cap ≤ ⌊(3a+2b−3)/2⌋ の各 face で初めて −1 改善（(7,10) 19→18・(7,11) 20→19・(8,9) 20→19・(9,9) 21→20・(9,10) 22→21・(9,11) 23→22）。"
- type: related
  target: K2166
  note: "(7,12)@21 は real=0（分割実例 0）を全トリガー探索で再現。K2166 の DP 計数との独立交叉確認。"
- type: related
  target: K2180
  note: "a=7 行区間の更新: (7,10) [16,20]→[16,18]・(7,11) [17,20]→[17,19]。下界は不変。"
- type: related
  target: K2164
  note: "トリガー検査機構（最終追加点発火・多語マスク・[4]/[2,2]/[3,1] 除外の健全性論証）は colfull6 = K2164 系列の直接の流用。"
- type: related
  target: K2171
  note: "1410z amend L2: (5,9)@15 で kill count 15,120 = 126 順序なし実現 = K2171 R2解 122 + 水平4直線を含む 4（機械分類）。K2171 の全配置分類（cap(5,9) ≤ 14）を独立経路（sym UNSAT・real=0）で再導出し、3つの独立列挙が相互整合。"
artifacts:
- path: research/experiments/2d-locus-kill-1250z-20261212/README.md
  role: proof
  note: 健全性チェーン（紙）・バッテリ・結果表・エピステミック状態
- path: research/experiments/2d-locus-kill-1250z-20261212/scripts/kill_forced.js
  role: code
  note: 本体エンジン（count/noflip/sym・locus 閉形式照合・プロファイル強制・完全分割・トリガー完全）
- path: research/experiments/2d-locus-kill-1250z-20261212/scripts/verify_kill.py
  role: code
  note: 独立 witness 検証器（Python 整数 Bareiss 行列式・ablib/JS 行列式と独立）
- path: research/experiments/2d-locus-kill-1250z-20261212/output/kf_7x10_19.json
  role: data
  note: (7,10)@19 UNSAT（cap ≤ 18）
- path: research/experiments/2d-locus-kill-queue-1410z-20261212/README.md
  role: proof
  note: 1410z amend — route face キュー実行・L1/L2/L3 補題・較正・count 部分走査の全体記録
- path: research/experiments/2d-locus-kill-queue-1410z-20261212/scripts/count_hlines.js
  role: code
  note: L2 の水平4直線分類器（count モードと同一 DFS・実現完了時に水平4直線判定を追加）
- path: research/experiments/2d-locus-kill-queue-1410z-20261212/output/kq_9x11_23.json
  role: data
  note: (9,11)@23 sym UNSAT 完走（28,471,703n・cap(9,11) ≤ 22）
scope: >-
  曲線4点ゲーム（q=4）2D格子 a×b 盤の容量 cap(a,b)（quad-free 最大点数）。
  軌跡レベル T における完全強制分割列挙による面上完全 UNSAT と cap 上界の確定。
---

## 手法

T ∈ locus(a,b)（minΣC(T,a,b) = 2b−3 = S、K2194 の全称特性化）では、
任意の quad-free T 点集合が (i) 最小プロファイル（分岐B: 3列×(S−a)/2 +
2列×(3a−S)/2・1列 0。分岐A: 2列×S + 1列×(a−S)）(ii) ペア和族 = [1,S] の
完全分割、の両方を強制される（各列 ≤ 3 は鉛直 4 共線禁止、ペア和の全域単射性は
[2,2] 共円の Lemma S による。ΣC(k_i,2) ≤ S と minΣC = S で等号）。
このクラスを完全列挙し [1,1,1,1]+[2,1,1] トリガー（[4]/[2,2]/[3,1] は構造上
不可能、全列挙で [3,1] は 0 件を機械確認）で禁止 4 点組を完全検査する。

- **UNSAT** ⟺ レベル T に quad-free T 点集合は存在しない（面上の完全 UNSAT）
  ⟹ **cap(a,b) ≤ T−1**。
- **SAT** ⟹ witness が存在し minΣC(T+1) > S（閉形式）から **cap(a,b) = T 確定**。

## 結果（noflip・完全列挙・決定的・2 回実行 byte-identical）

| face | T | 判定 | 新上界 | 従来の上界 |
|---|---|---|---|---|
| (7,10) | 19 | UNSAT | **cap ≤ 18** | 区間 [16,20]・K2159 ≤19 |
| (7,11) | 20 | UNSAT | **cap(7,11) ≤ 19** | 区間 [17,20]・K2159 ≤20 |
| (7,12) | 21 | UNSAT（real=0） | cap(7,12) ≤ 20（不変） | 区間 [18,20]・K2159 ≤21 |
| (9,8) | 20 | UNSAT | **cap(8,9) ≤ 19** | 区間 [15,23]・K2159 ≤20 |
| (9,9) | 21 | UNSAT | **cap(9,9) ≤ 20** | 区間 [15,26]・K2159 ≤21 |
| (9,10) | 22 | UNSAT (sym) | **cap(9,10) ≤ 21** | 区間 [15,26]・K2159 ≤22 |
| (9,11) | 23 | UNSAT (sym・1410z amend) | **cap(9,11) ≤ 22** | K2159 ≤23 |

(7,12)@21 の real=0 は K2166（b ≡ 0 mod 6 の分割不存在・偶奇性）を独立エンジン
（全トリガー探索）で再現した交叉確認。

## 検証バッテリ

1. count モード（円検査なしの分割実例数）: (3,3)@6=6・(3,4)@7=24・(3,5)@8=24・
   (3,6)@9=0 — K2194 forcedCases・K2188 出版計数と完全一致。
2. verdict バッテリ 16 面（出版 cap 表 K2177 行 a≤6 + 転置）: SAT 制御 4 面
   （cap=T: (2,2)@3・(3,2)@4・(4,2)@5・(5,2)@6、witness は内部 verify3d に加え
   Python 独立行列式検証で WITNESS_OK）+ UNSAT 制御 11 面（T=cap+1 で全部正解）。
   非軌跡面 (3,7)（S=11 > 3a=9）は入力拒否で正しく除外。
3. 決定性: 見出し面（(9,10) sym 以外の noflip 5 面）を 2 回実行し、
   決定的フィールド（ms 以外全フィールド）が完全一致。
4. **第三者検証（1430z・2026-12-12）**: 独立実装エンジン（indep_kill_check.js・
   出版エンジンとコード共有ゼロ）が見出し 6 面を nodes+quads exact で再現
   （(9,10)@22 noflip 全木 11,011,138n UNSAT の独立完走を含む）・
   輸送 29/29 pin 一致・バッテリ全再現・Python L1-L5 all PASS。

## Amend（2026-12-12 1410z・route face キュー実行・補題群）

キット `research/experiments/2d-locus-kill-queue-1410z-20261212/`（出版エンジンを
git blob pin で使用・較正再現済み）。

### キュー結果（sym モード・完全列挙・単回実行）

| face | T | 判定 | 新上界 | 実行 |
|---|---|---|---|---|
| (9,11) | 23 | **UNSAT** | **cap(9,11) ≤ 22** | 1,383.8s / 28,471,703 nodes・real=0・symPruned=105 |

- 較正: (7,10)@19 noflip 再現 nodes=1,708,142（出版値 node-exact 一致）。
- **L3 により同盤回転面 (11,9) も cap ≤ 22 が従属**（(11,9)@24 の実行は
  上界としては不要）。

### L1（正規化補題・紙）: kill count（順序付き）= K2194 センサス計数（順序なし）× a!

分割実例では2つの列が同一の高さ組を持つことは不可能（同一高さ組は同一ペア和
集合を持ち、和の分割性に反する）。よって順序付き実例 ↔ (順序なし分割 ×
列割当) は全単射で、割当数は C(a,t3)·t3!·t2!·t1! = a!。
検証: (3,4)@7 24 = 4×3!・(5,9)@15 15,120 = 126×5!。
予測（未完走・部分記録）: (7,10)@19 の kill count は 35,380 × 7! = 178,312,320
（部分走査 19,634,112 実例で軌道整合）。

### L2（(5,9)@15 三重交差）

kill count 15,120（順序付き）= 126 順序なし実現 = K2171 R2 122 + 水平4直線を
含む 4（機械分類 count_hlines.js: withHorizontal4=480=4×5!・
withoutHorizontal4=14,640=122×120 で出版 R2 計数と完全一致）。
(5,9)@15 sym UNSAT（real=0・5,495n・2回実行で決定的フィールド完全一致）により
cap(5,9) ≤ 14 を K2171 全配置分類と独立な経路で再導出。

### L3（向き支配・紙）: kill level T=(3a+2b−3)/2 は a<b 向きが厳密に小さい

T(a,b) < T(b,a) ⟺ a < b（同一盤の回転向き）。UNSAT の下方遺伝（quad-free
T'-set は quad-free T-subset を含む）により、小さい kill level の UNSAT が上界
として支配する。よって **(11,9)@24 は (9,11)@23 に・(13,9)@27 は (9,13)@25 に
支配される**（交差確認コントロールとしての価値のみ）。

### count 部分走査（route face の分割実例の下限）

(9,11)@23: 116,650,836 実例（138s TIMEOUT）・(11,9)@24: 814,063,502 実例
（138s TIMEOUT）。route face の分割実例は天文数字で、K2166 型の count=0
即時キルはこの帯では不成立（円トリガー完全列挙が必須）。

### position(9) への接続

(9,15)@27 UNSAT なら cap(9,15) ≤ 26 < 27 = 3a → **position(9) ≥ 16**
（K2159 紙下界 ⌈(3·9+3)/2⌉ = 15 を +1 超える・a=9 行で初の機械改善）。

## 未解決（次回候補）

1. 残り route face の sym モード実行（バックグラウンドキュー・1410z セッション
   で (9,12)@24 実行中・予算6000秒）:
   (9,12)@24・(9,13)@25・(11,10)@25・(9,14)@26・(9,15)@27・(13,10)@28・
   (15,10)@31。着地順次本項目へ amend。
   (11,9)@24・(13,9)@27 は L3 で支配されるためコントロール扱い（最後）。
2. SAT が出た face は cap がその場で確定する（= T）。
3. 下界との組み合わせで a=9 行・面 (8,9)・(9,9) の区間のさらなる圧縮。
4. L1 予測 (7,10)@19 kill count = 178,312,320 の完走による確認（約18分 CPU）。
