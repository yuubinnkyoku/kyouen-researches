---
id: K2166
title: "2D 列満杯パリティ境界定理: 3a = 2b−3 かつ b 偶数（⟺ a ≡ 3 (mod 4)）なら UNSAT(a,b)@3a（紙証明・K2157 定理Aの slack パリティの2D slack-0 境界への適用）+ 系: a ≡ 3 (mod 4) に対し position(a) ≥ (3a+5)/2（position(3) ≥ 7・position(7) ≥ 13 は既知値と一致・後者は (7,12)@21 の12分間の完全列挙を紙で代替）+ 開放側: a ≡ 1 (mod 4) の境界 (9,15)@27・(13,21)@39 はパリティ不活性で未解決 + amend: 開放側の和システム緩和は高々SAT（b=9:126解・b=15,21:>20万解）で幾何必須が確定"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, column-full, pair-sum, parity, stabilization-length, strip-theorem, paper-proof]
aliases: [column-full parity boundary, position 3a+5 over 2, slack-0 parity 2d, a=3 mod 4 family]
relations:
- type: sharpens
  target: K2159
  note: "補題Sの系 position(a) ≥ ⌈(3a+3)/2⌉ を、境界 b = 3(a+1)/2 かつ a ≡ 3 (mod 4) のとき +1 して (3a+5)/2 に鋭化（slack-0 でのみ成立。a=3: 6→7（実測 position(3)=7 と一致）・a=7: 12→13（実測 ≥13 と一致）・a=11: 18→19・a=15: 24→25・a=19: 30→31）。"
- type: depends_on
  target: K2157
  note: "証明の中核（使用ペア和の総和は偶数）は K2157 定理A（slack パリティ Σuᵢ ≡ W(W+1)/2 (mod 2)・box レーンで出版済み）と同一の引数の2D slack-0 適用。新規なのは適用先（2D 列満杯の 3a = 2b−3 境界）と系（position の無限族下界）。"
- type: depends_on
  target: K2159
  note: "前提「3a 個のペア和がすべて相異なり値域 [1,2b−3] に収まる」（補題S の E 歩骤・2+2 共円 ⟺ ペア和一致）が slack-0 で「全値使用」を強制する。"
- type: related
  target: K2163
  note: "position(7) ≥ 13 の代替紙証明を与える（K2163 の colfull5 (7,12)@21 完走 964,973n と独立・機械実行は本定理により不要だった）。"
- type: related
  target: K2165
  note: "本定理の無限族（a ≡ 3 mod 4）と K2165 の position 単調性を合わせると position(a) ≥ max((3a' +5)/2 : a' ≤ a, a' ≡ 3 (mod 4))（例: position(8..11) ≥ 13・position(11) ≥ 19・position(12..15) ≥ 19・position(15) ≥ 25）。"
artifacts:
- path: research/experiments/2d-all2-pairs-20261212/scripts/sumsys.js
  role: code
  note: 列満杯境界の和システム緩和の完全計数（b=6,9,12,15,21）
- path: research/experiments/2d-all2-pairs-20261212/output/sumsys_b15.json
  role: data
  note: (9,15) 境界の緩和 >200,000解（開放側は幾何必須の主要証拠）
- path: research/experiments/2d-mask-aliasing-audit-20261212/README.md
  role: proof
  note: アドエンダム節（パリティ定理・機械確認 (3,6)@9 85n・(7,12)@21 964,973n・(1,3)@3 否定対照）
- path: research/experiments/2d-mask-aliasing-audit-20261212/output/cf5_3x6_9.json
  role: data
  note: (3,6)@9 UNSAT 85n（最小境界ケース・定理の機械確認）
- path: research/experiments/2d-mask-aliasing-audit-20261212/output/cf5_7x12_21.json
  role: data
  note: (7,12)@21 UNSAT 964,973n（定理予測との一致確認・出版済み）
scope: >-
  曲線4点ゲーム（q=4）2D格子 a×b 盤の列満杯（各列ちょうど3点・T=3a）
  の境界ケース b = 3(a+1)/2（a 奇数）。全称定理（すべての a ≡ 3 mod 4,
  a ≥ 3）。証明は紙（K2157 定理A の引数 + K2159 補題S の前提）。
  機械確認は有限例（(3,6)・(7,12)）で、定理自体は計算に依らない。
---

## 定理（列満杯パリティ境界）

**a ≡ 3 (mod 4), a ≥ 3 のとき UNSAT(a, 3(a+1)/2)@3a。**
（等価形: 3a = 2b−3 かつ b 偶数なら UNSAT(a,b)@3a。）

### 証明（紙）

列満杯 valid 設定（各列ちょうど3点・T=3a）を仮定する。

1. **全値使用（slack 0）**: 補題S（K2159）の步骤E・3: 各列の3点
   {y₁<y₂<y₃} のペア和 y₁+y₂, y₁+y₃, y₂+y₃ は、列内で自動的に
   相異なり（単調性）、列間で相異なる（2+2 分割のペア和一致 ⟺ 共円。
   円 x²+y²+Dx+Ey+F=0 の縦線上の制限は z²+Ez+const で2根の和は列に
   よらず −E）。よって 3a 個のペア和がすべて相異なる。値域は
   [1, 2b−3]（z₁<z₂ ⟹ 和 ≥ 1、z₂ ≤ b−1, z₁ ≤ b−2 ⟹ 和 ≤ 2b−3）で
   ちょうど 2b−3 個。3a = 2b−3 のとき **[1, 2b−3] の全値が使われる**。
2. **使用和の総和は偶数（K2157 定理A と同一の引数）**: 各列の3ペア和の
   総和は (y₁+y₂)+(y₁+y₃)+(y₂+y₃) = 2(y₁+y₂+y₃) なので偶数。
   全列で足しても偶数。
3. **矛盾**: 全値使用なので使用和の総和 = Σ_{v=1..2b−3} v
   = (2b−3)(2b−2)/2 = (2b−3)(b−1)。2b−3 は常に奇数ゆえ、b 偶数
   （⟺ b−1 奇数）のときこの積は奇数で、偶数であるべきものと矛盾。∎

（言い換え: K2157 定理A の slack パリティ Σuᵢ ≡ W(W+1)/2 (mod 2) で
slack s = 0 とすると 0 ≡ (2b−3)(b−1) (mod 2) を要求し、b 偶数で破れる。
）
（奇数和の個数による同等な導出: 各列の奇数ペア和の個数は 0 か 2
（3和の総和が偶数）なので使用奇数和の総数は偶数だが、全値使用のとき
それは [1,2b−3] の奇数の個数 b−1 に等しく、b 偶数なら奇数個で矛盾。）

### 系（position の無限族下界）

**a ≡ 3 (mod 4), a ≥ 3 に対し position(a) ≥ 3(a+1)/2 + 1 = (3a+5)/2。**

（UNSAT(a, 3(a+1)/2)@3a ⟹ cap(a, 3(a+1)/2) < 3a ⟹ position(a) >
3(a+1)/2。K2165 の単調性と組み合わせると position(a) ≥
max{(3a'+5)/2 : 3 ≤ a' ≤ a, a' ≡ 3 (mod 4)}。）

| a | 境界 b = 3(a+1)/2 | パリティ定理の下界 | 補題S の下界 | 実測・既知値 |
|---|---|---|---|---|
| 3 | 6 | **7** | 6 | position(3) = 7（一致） |
| 7 | 12 | **13** | 12 | position(7) ≥ 13（機械と一致・K2163/K2164） |
| 11 | 18 | **19** | 18 | 未解決（≥ 19） |
| 15 | 24 | **25** | 24 | 未解決（≥ 25） |
| 19 | 30 | **31** | 30 | 未解決（≥ 31） |

## 機械確認（有限例・定理は計算に依らない）

- **(3,6)@9 UNSAT 85 nodes**（colfull5・1ms・完走・output/cf5_3x6_9.json）。
  最小の境界ケース（a=3, b=6 偶数）。既知の position(3)=7 と整合。
- **(7,12)@21 UNSAT 964,973 nodes**（colfull5・完走・出版済み
  output/cf5_7x12_21.json）。定理の予測どおり。**この12分間の完全列挙は
  紙2ステップで代替された**（発見は監査セッションの機械実行の後）。
- 否定対照（b 奇数でパリティ不活性）: (1,3)@3 SAT（cap(1,3)=3）。
  (5,9)@15 は境界だが b=9 奇数でパリティは沈黙——それでも
  position(5)=12 により UNSAT（より深い構造。パリティは必要条件）。

## 開放側（a ≡ 1 mod 4 の境界）

a ≡ 1 (mod 4) の境界 b = 3(a+1)/2 は奇数でパリティ不活性:
**(9,15)@27・(13,21)@39・(17,27)@51 は SAT/UNSAT 未解決**。
(9,15)@27 が SAT なら position(9) = 15（補題S の下界 ⌈(3·9+3)/2⌉ = 15
でちょうど飽和）。27 点の列満杯探索は (7,12)@21 の ~10³ 倍規模で
長期レーン向き。境界ケースの二分構造（a mod 4 で UNSAT/開放が分かれる）
は position 列 3,5,7,9,12,14 の既知の縞模様（+2,+2,+2,+3,+2）の
一部説明の候補になる。

### 追記（10:xxZ・amend: 開放側の和システム緩和は高々 SAT・幾何必須）

列満杯のペア和系のみを取り出した緩和問題（境界 3a=2b−3 で
[1,2b−3] の全値を列実現可能な3つ組 {u<v<w}（u+v ≥ w・u+v+w 偶・
y₃=(v+w−u)/2 ≤ b−1）に分割する組合せ）の解数を完全計数した
（2d-all2-pairs-20261212/scripts/sumsys.js・output/sumsys_b*.json）:

- b=6・b=12（a ≡ 3 mod 4・パリティ定理側）: **ちょうど0解**
  （パリティ定理の緩和レベルでの数値確認）。
- b=9（a=5）: **126解**。b=15（a=9）: **>200,000解**。
  b=21（a=13・新規）: **>200,000解**。

**a ≡ 1 (mod 4) の境界はペア和の任何の引数では UNSAT に到達
しない**——(9,15)@27・(13,21)@39 の決着には幾何（2+1+1 円・
1+1+1+1 円）が必須。なお (5,9)@15 は緩和が126解なのに
position(5)=12 により UNSAT——緩和の SAT 性と本体の SAT 性の
差の実例（幾何障害の存在証明）。

## エピステミック状態

- 定理・系: 紙証明（全称）。計算には依らない。
- 機械確認2件は定理の有限例での一致確認（証明の一部ではない）。
- (9,15)@27 等の開放側: 未解決であることを明示。ヒューリスティックな
  予想はしない。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
