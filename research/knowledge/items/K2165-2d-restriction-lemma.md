---
id: K2165
title: "列満杯制限定理: UNSAT(a,b)@3a ⟹ UNSAT(a+1,b)@3(a+1)（紙証明）+ 双対 SAT(a+1,b)@3(a+1) ⟹ SAT(a,b)@3a + 帰納で ∀a'≥a に伝播 + position(6)/position(7) の階層構造への適用"
kind: proposition
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, strip-theorem, stabilization-length, monotonicity, paper-proof]
aliases: [restriction lemma column-full, UNSAT propagation in a, column-full restriction]
relations:
- type: proves
  target: K2160
  note: "position(6)=14 の必要成分 (6,11)@18 UNSAT は本定理により (5,11)@15 UNSAT（n=55・v4 健全領域）から紙で従属する。"
- type: related
  target: K2164
  note: "本定理は (6,11)@18 の v5 探索木が (5,11)@15 と完全一致した観察から抽出された。v5 再実行とは独立の紙証明として (7,12)@21（(6,12)@18 UNSAT なら）・(7,13)@21（(6,13)@18 UNSAT なら）にも適用できる。"
- type: related
  target: K2159
  note: "下方遺伝（valid 部分集合は valid）と補題Sと並ぶ、列構造の基本単調性。埋め込み単調性（b 方向・cap(a,b) ≤ cap(a,b+1)）と直交する a 方向の列満杯単調性。"
artifacts:
- path: research/experiments/2d-mask-aliasing-audit-20261212/README.md
  role: proof
  note: 定理・証明・帰結のセクション
scope: >-
  曲線4点ゲーム（q=4）2D格子ストリップの列満杯（各列ちょうど3点・
  T=3a）レベル。全称（すべての a,b ≥ 1）。証明は紙（下方遺伝のみ
  使用・計算不要）。
---

## 定理（制限定理）

**UNSAT(a,b)@3a（列満杯）⟹ UNSAT(a+1,b)@3(a+1)。**

証明: (a+1,b)@3(a+1) 列満杯の valid 設定が存在したとする。各列は
ちょうど3点（pigeonhole: 4点で共線禁止・T=3(a+1) と列数 a+1）。
最初の a 列（x=0..a−1）に制限すると、3a 点・各列3点の設定となり、
下方遺伝（valid な点集合の部分集合は valid）により valid。これは
(a,b)@3a 列満杯の valid 設定であり、UNSAT(a,b)@3a に矛盾。∎

帰納により **∀a' ≥ a: UNSAT(a',b)@3a'**（b を固定して a 方向へ伝播）。

## 双対

**SAT(a+1,b)@3(a+1) ⟹ SAT(a,b)@3a**（同じ制限で (a,b)@3a 列満杯
設定が得られる）。整合確認: (6,14)@18 SAT ⟹ (5,14)@15 SAT ⟹
(4,14)@12 SAT — 既知値 cap(5,14)=15・cap(4,14)=12 と整合。

## 帰結

1. **(6,11)@18 UNSAT は (5,11)@15 UNSAT から紙で従属**（(5,11)@15 は
   n=55 で v4 の健全領域・出版値 218,022n は v5 と一致）。a6 セッション
   の (6,11)@18 計算は不要だった。
2. (6,12)@18 UNSAT ならば **(7,12)@21 UNSAT が紙で従属** — colfull5
   964,973n 完走（K2164）とは独立の二重証明。
3. (6,13)@18 UNSAT ならば **(7,13)@21 UNSAT が紙で従属** — その場合
   position(7) ≥ 14（(7,12)@21 と (7,13)@21 の両 UNSAT）。
4. (5,12)@15 は SAT のため b=12 の列でこの帰納は使えない。列満杯
   UNSAT は各 b で「最左の a」から上方に無限伝播するため、
   **b ごとの列満杯UNSAT起点テーブル**（最左 UNSAT の a）は独立の
   研究対象になる。現時点の確定値: b=11 は a ≤ 5（(5,11)@15 UNSAT）。
   b=12・b=13 は (6,12)/(6,13)@18 の健全再実行（K2164）で a ≤ 6 か
   どうかが決まる。

## position 階層構造

position(a) = min{b : cap(a,b) = 3a}。本定理は「b を固定した a 方向」の
伝播であり、position の b 方向の単調性（埋め込み）とは直交する。
両者を合わせると、列満杯 UNSAT/SAT の全 (a,b) 格子は各 b の「最左
UNSAT の a」と各 a の「最左 SAT の b」の2つの境界で決まる。

**同値性（2026-12-12 09:4xZ 追記）**: 本定理（両方向は互いの対偶）は
**position の広義単調性 position(a) ≤ position(a+1)** と同値。
（b < position(a) ⟹ b < position(a+1) が単調性そのもの。）
列満杯 SAT 領域は {(a,b) : b ≥ position(a)} と書け、a 方向の単調性
（b ≥ pos(a+1) ⟹ b ≥ pos(a)）と b 方向の単調性（埋め込み）で
上集合をなす。既知値 3,5,7,9,12,13 は単調 ✓（position(6)=13 は
2026-12-12 0930Z 監査で 14 から修正——K2160 erratum）。帰結:
position(6)=13 から position(7) ≥ 13 が紙で従属（(7,12)@21 UNSAT
と一致）。position(7) ∈ {13, ≥14} は (7,13)@21 の完走で決まる
（(6,13)@18 が SAT だったため、これ以上の紙従属はない）。

## 追記（2026-12-12 09:4xZ・エンジン系・探索木同一性）

**系（colfull5 探索木同一性・機械実証+構造論拠）**: UNSAT(a,b)@3a ならば
colfull5 の (a+1,b)@3(a+1) 探索木は (a,b)@3a のそれと完全一致する
（nodes・sumPruned まで同一）。観測: (6,11)@18 ≡ (5,11)@15（218,022n・
双方）、(7,12)@21 ≡ (6,12)@18（964,973n・sumPruned 191,008,670・双方）。
構造論拠: 探索は列を左から詰め、(a+1) 盤の x ≤ a−1 の列の triple・
補題S和・トリガーは (a,b) 盤と同一（列 a の点を含むトリガーは mask に
それらの点が現れない限り不活性）。UNSAT(a,b)@3a ゆえ x = a に到達する
枝はなく、(a+1) 盤の探索は列 a に一切入らない。**系（実務的）**:
UNSAT(a',b)@3a'（a' ≥ a）の証明には最小の a だけ走ればよい
（大きい盤は node 同一で per-node コストだけ増える）。
（checks は (a+1) 盤で不活性トリガー分だけ増え、同一ではない。）

**b ごとの列満杯 UNSAT 起点表（帰結4の具体化・既知値のみから紙導出）**:
leftmost(a) := min{a' : UNSAT(a',b)@3a'} は position の単調性により
leftmost(b) = min{a : position(a) > b} と書け、広義非減少:

| b | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| leftmost | 2 | 2 | 3 | 3 | 4 | 4 | 5 | 5 | 5 | 6 | ≥7（(7,13)@21 完走待ち） |

（例: b=6 は SAT(2,6)@6（position(2)=5）かつ UNSAT(3,6)@9
（colfull5 完走 85n・K2166 パリティ定理の最小ケースとも一致）で
leftmost=3。b=12 は (5,12)@15 SAT（position(5)=12）かつ (6,12)@18
UNSAT（colfull5 完走・K2164）ゆえ leftmost=6。**b=13 は (5,13)@15 SAT
（(5,12) 埋め込み・colfull5 356n witness 検証済み）に加えて
(6,13)@18 も SAT（colfull5 781,873n・witness 検証済み・K2160 erratum）
と判明したため leftmost ≥ 7**。(7,13)@21 が UNSAT なら leftmost=7・
SAT なら ≥ 8 が確定する。）
