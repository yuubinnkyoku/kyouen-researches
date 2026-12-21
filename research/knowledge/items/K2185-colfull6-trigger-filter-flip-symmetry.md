---
id: K2185
title: "colfull6 の2補題: (A) 列満杯探索のトリガーフィルタは木保存（[4] は発火不能・[2,2] はペア和衝突検査に先取りされ同一局面を刈る・[3,1] は存在しない）+ (B) 第1列高さ反転正準制限は SAT/UNSAT 保存し b 偶数で完了木ちょうど半分（自己対称トリプル補正つき一般式）——紙証明2件 + noflip 5インスタンス木同一・sym verdict/witness 一致・決定性再実行"
kind: proposition
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, engine, complete-enumeration, symmetry-breaking, search-tree, trigger-filter]
aliases: [colfull6, trigger filtering column-full, height flip canonical first column, tree-preserving filter, flip symmetry halving]
relations:
- type: depends_on
  target: K2164
  note: "colfull5（健全多語マスク・K2164）の探索意味論を前提とする。補題A・B は colfull5 の列順探索・列内トリプル・ペア和 used 衝突検査の構造に対して述べられており、colfull6 はこの上に構成される。"
- type: extends
  target: K2164
  note: "エンジン系譜 colfull5 → colfull6。noflip モードは colfull5 と探索木が完全同一（5インスタンスで nodes/sumPruned/witness 完全一致を機械確認）。"
- type: verifies
  target: K2163
  note: "(7,12)@21 UNSAT 964,973n / sumPruned 191,008,670 を別トリガー集合（[1111]+[211] のみ）で完全再現。position(7) ≥ 13 の根拠 run の独立傍証。"
artifacts:
- path: research/experiments/2d-colfull6-engine-1210z-20261212/README.md
  role: proof
  note: 補題A・B の証明と検証バッテリ（noflip 5インスタンス木同一・sym 半減則・決定性再実行・ベンチ）
- path: research/experiments/2d-colfull6-engine-1210z-20261212/scripts/colfull6.js
  role: code
  note: エンジン本体（mode=noflip/sym・ヘッダに補題の証明概略）
- path: research/experiments/2d-colfull6-engine-1210z-20261212/scripts/classify_quads.js
  role: code
  note: クアッドの列パターン分類（[31]=0 の実測）
- path: research/experiments/2d-colfull6-engine-1210z-20261212/output/v6a_7x12_21.json
  role: data
  note: (7,12)@21 noflip UNSAT 964,973n——colfull5 出版値と nodes/sumPruned 完全一致
- path: research/experiments/2d-colfull6-engine-1210z-20261212/output/v6s_7x12_21.json
  role: data
  note: (7,12)@21 sym UNSAT 482,487n = (964,973+1)/2——b 偶数の厳密半減
- path: research/experiments/2d-colfull6-engine-1210z-20261212/output/cls_all.txt
  role: data
  note: 6盤面のクアッド列パターン分類（[31]=0・トリガーエントリ削減率）
scope: >-
  曲線4点ゲーム（q=4）2D格子 a×b 盤の列満杯探索（T=3a・各列ちょうど3点・
  列昇順・列内トリプルは高さ昇順・ペア和 used 衝突検査つき）における
  2つの探索最適化の健全性。全 a,b に対する全称命題。11×11 空盤の
  勝敗には影響しない。
---

## 命題（補題A: トリガーフィルタは木保存）

列満杯探索において、禁制クアッドの点ごとトリガー集合から列パターン
[4]（1列4点）と [2,2]（2列に各2点）を除去しても、探索木は完全に同一
である（nodes・sumPruned・witness すべて同一）。

### 証明

1. **[4] は発火不能**: トリガーは「自分以外の3点がすべて既置換内に
   ある」時にのみ reject を起こす。列満杯配置は各列ちょうど3点なので、
   同一列に4点を含む配置は存在せず、[4] トリガーの3同伴者が同時に
   置かれることはない。よって除去しても reject の列挙順・集合は不変。
2. **[2,2] はペア和検査に先取りされる**: [2,2] クアッド（列 x1 に2点・
   列 x2 に2点）が禁制であることと、2つのペア和が等しい
   h1+h2 = h3+h4 とは同値（2つの縦線上の4点の共円条件——Lemma S
   （K2164 の系譜））。列は昇順に置かれ、列 x1 のトリプル確定時に
   その3ペア和が used に登録される。クアッドの x2 側2点を含む x2 の
   候補トリプルは、その3ペア和のうち必ず s2 = h3+h4 を含み、s2 = s1
   は既に used にあるから、トリプル全体が okPoint（トリガー検査）に
   到達する前にペア和衝突で reject される。トリガーが発火し得る
   局面はすべて、より早い段階で同じ分岐が同じカウンタ（sumPruned）
   で刈られる局面と一致する。[2,2] の直線クアッドは存在しない
   （1列に2点を含む直線はその列自身であり、4点すべてが同列になる）。
3. **[3,1] は存在しない**: 円は3共線点を含まない。1列に3点の直線は
   その列自身なので4点目も同列となり [3,1] は [4] に退化する。
   よって保持すべき [3,1] トリガーは最初から存在しない（6盤面の
   分類実測でも pat31=0）。

保持されるのは [1,1,1,1] と [2,1,1] のみであり、これらの reject
挙動は colfull5 と同一。∎

## 命題（補題B: 第1列反転正準制限は健全かつ半減）

全列同時の高さ反転 σ: h → b−1−h について:

1. σ は盤面の等長変換であり、禁制クアッド（円・直線）を禁制クアッド
   に写す。列パターンは保存され、補題A のフィルタ済みトリガー集合は
   σ 不変である。
2. σ は列内ペア和を s → 2(b−1)−s に写し、これは [1, 2b−3] から
   [1, 2b−3] への全単射である。したがってペア和 used 衝突検査は
   σ で保存され、配置 C が探索で到達可能（全検査を通過）であることと
   σ(C) が到達可能であることは同値。特に C が有効 ⟺ σ(C) が有効。
3. 第1列トリプル t = (z1,z2,z3)（高さ昇順）に対し σ(t) =
   (b−1−z3, b−1−z2, b−1−z1)。辞書式比較で t ≤ σ(t) のみを第1列の
   候補として許すと、任意の配置 C に対し C と σ(C) の少なくとも
   一方（t = σ(t) のときは両方）が探索される。SAT witness はその
   まま有効（両 ablib 述語検証で確認可能）、UNSAT なら σ(C) も
   不可能なので判定は保存される。
4. 第2列以降に同制限を課すと σ は全列同時の変換であるため健全性が
   壊れる（第1列のみの制限は上の対論法で正当化される）。
5. **半減則**: 第1列候補は C(b,3) 個で、σ によるペア
   {t, σ(t)} に分割される。自己対称トリプルは z2 = (b−1)/2・
   z1+z3 = b−1 を満たすもの、計 (b−1)/2 個（b 偶数なら 0 個）。
   対の部分木は σ 同型で等サイズなので、完了探索のノード数は
   - b 偶数: nodes_sym = (nodes_noflip + 1)/2（根ノード共有の +1）
   - b 奇数: nodes_sym = (nodes_noflip + 1 + Σ_fixed)/2
     （Σ_fixed = 自己対称第1列トリプルの部分木ノード総数）
   が厳密に成り立つ。∎

## 機械検証（上の全称証明に対する有限確認であり代替ではない）

- **木同一性（noflip）**: (3,6)@9 85n・(5,11)@15 218,022n・
  (5,13)@15 356n SAT（witness 同一）・(6,14)@18 87,397n SAT
  （witness 同一）・(7,12)@21 964,973n / sumPruned 191,008,670——
  すべて colfull5 出版値と完全一致。
- **半減則（sym）**: (3,6) 43 = (85+1)/2（b=6 偶）・(7,12)@21
  482,487 = (964,973+1)/2（b=12 偶）・(5,11)@15 111,396 =
  (218,022+1+4,769)/2（b=11 奇・Σ_fixed=4,769）。
- **verdict/witness 保存（sym）**: 5インスタンスすべて noflip と
  同 verdict・SAT 2件は同一 witness（正準側に存在）。
- **決定性**: (5,11)@15 sym 2回実行で nodes/sumPruned/symPruned
  完全一致。
- **速度**: 同一マシン (5,11)@15 で colfull5 6,711ms → noflip
  4,109ms（1.63x）→ sym 1,808ms（3.71x）。

## エピステミック状態

- 補題A・B は全称命題として紙証明済み（本項本文）。機械検証は有限
  確認。両者を混同しない。
- colfull6 sym は以後の列満杯 UNSAT 完走の標準エンジン候補。
  (7,13)@21 UNSAT 完走 2,354,704n で position(7) ≥ 14
  （K2163 amend・kit 2d-a7-position7-13-1215z-20261212）。
  (7,14)@21 は実行中（結果は K2163 に反映）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。check.py/build.py
  未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補）

1. b 奇数の自己対称トリプル部分木（Σ_fixed）のさらなる対称性刈り込み
   （σ と他の対称性の複合）。
2. ペア和全単射 s → 2(b−1)−s を用いた used マスク対称性による
   追加枝刈りの健全性。
3. フィルタの一般化: 列内 k 点制約（k=3 以外）での [2,2] 先取りの
   条件の理論化。
