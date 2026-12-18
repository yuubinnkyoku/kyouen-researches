---
id: K2636
title: 固定ペア応答戦略の勝敗は禁止組ごとの静的危険条件と同値（根石あり・任意の固定点なし対合・任意の禁止族）
kind: proposition
status: proved
topics:
- rules
- certificates
- formalization
aliases:
- pairing lemma
- 固定ペア補題
- pairing criterion
relations:
- type: extends
  target: K0181
  note: 4×4で固定応答の破れを証明した局所条件（U安全・U+p安全・U+p+M(p)非安全）を、根石S0つき・任意の対合・任意の禁止族についての必要十分条件へ一般化し、同値性を証明した
- type: related
  target: K0337
  note: 奇数qの鏡映定理は幾何的対合にブロック不変性を課す十分条件。ここでは対合を任意にし、全ての対称安全局面に関する全称命題を禁止組ごとの有限個の局所条件へ帰着した
- type: related
  target: K0123
  note: 2点制約だけの残余C5で固定ペア応答が不可能だった例は、この補題の危険条件の特殊例
- type: related
  target: K2197
  note: 二色Simのミラー定理は各自の石の安全性に成り立つ。共石の通常プレイでは長方形等の共円4点が鏡映応手を違法にするため、任意の対合を扱う本補題が必要になる
artifacts:
- path: research/experiments/fixed-pairing-strategy-census-20261219/README.md
  role: proof
  note: 設定・危険条件・定理の証明・Pペア必要条件・全点対共禁止補題・枝刈り事実
- path: Kyouen/PairingCriterion.lean
  role: lean
  note: Lean 4.35.0で構築済み。danger_iff（定理A）・pairing_losing（定理B）・danger_pairing_fails（定理C）。sorryなし。依存公理はpairing_losingがpropext・Classical.choice・Quot.sound、他はpropext・Quot.sound
- path: research/experiments/fixed-pairing-strategy-census-20261219/scripts/pair_ref.cpp
  role: verifier
  note: 参照実装。静的判定と全対称局面の逐次判定の一致検証、枝刈り全数探索
- path: research/experiments/fixed-pairing-strategy-census-20261219/scripts/py/run_all.py
  role: verifier
  note: Python標準ライブラリのみの独立実装（Briefから独立作成）
- path: research/experiments/fixed-pairing-strategy-census-20261219/scripts/pairing_census_muse.cpp
  role: verifier
  note: 逆順探索・行列式直計算の独立C++実装（Briefから独立作成）
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/ref_small_boards.log
  role: data
  note: 自己検証945/945・標本900/900と小盤の実行ログ
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/lean_build_repo.log
  role: log
  note: repo上でのlake build Kyouen.PairingCriterionの成功記録
- path: research/experiments/fixed-pairing-strategy-census-20261219/MANIFEST-sha256.txt
  role: manifest
  note: 実験ディレクトリ内の全ファイルのsha256（自己エントリなし）
scope: 有限盤上の禁止ブロック追加ゲーム（通常プレイ）。根石S0は安全、対合MはB∖S0上の固定点なし対合（|B∖S0|偶数）
evidence: 数学的証明とLean 4.35.0による形式検証。3×3の全945マッチングと4×4・5×5の標本900件で静的判定と逐次判定が一致（3実装）
---

# 固定ペア応答戦略の勝敗は静的な危険条件と同値

## 設定

有限集合 B（点集合）と禁止族 ℱ（B の部分集合の族。共円・共線4点組など）。S ⊆ B が安全とは
ℱ の元を部分集合として含まないこと。安全局面から石を1つ追加して安全なら合法手で、合法手が
ない手番側が負ける（通常プレイ）。根石 S0（安全）が既に置かれ、相手 O が先手、応答する側 P が
後手。M は B∖S0 上の固定点なし対合（完全マッチング）。P は O の手 x に毎回 M(x) で応じる。

## 危険条件

禁止組 F ∈ ℱ と応答点 y ∈ F∖S0 について x := M(y) とおき、

    U(F,y) := S0 ∪ ⋃ { {r, M(r)} : r ∈ F∖S0, r ≠ y, r ≠ x }

とする。x ∉ U(F,y) は自動的に成り立つ。**(F,y) が危険**とは U(F,y) が安全かつ
U(F,y) ∪ {x} が安全なこと。

## 定理

固定ペア応答が P の勝利戦略になるのは、危険な (F,y) が存在しないとき、かつそのときに限る。

証明（⇐）: O が合法手だけを指し P が M で応じる任意の対局で、O の手前の局面 S が安全かつ
M 閉（r ∈ S∖S0 ⇒ M(r) ∈ S）であることを帰納法で示す。O が x を打ち S∪{x} が安全なら、
y = M(x) ∉ S∪{x} である。S∪{x,y} が安全でないとすると F ⊆ S∪{x,y}、y ∈ F となる F がある。
F ∋ r が y でも x でもなければ r ∈ S であり、M 閉性から M(r) ∈ S。よって U(F,y) ⊆ S で、
U(F,y) も U(F,y)∪{x} も安全だから (F,y) は危険となり矛盾。したがって応手は合法で、
S∪{x,y} は安全かつ M 閉。対局は有限なので P が応手できなくなることはなく、O が合法手を
失って負ける。

証明（⇒）: 危険な (F,y) があるとき、O は U(F,y)∖S0 の各 M 対の片方の点を順に打つ。各手は
U(F,y) の部分集合に安全に追加でき、強制応手 M(r) も U(F,y) が安全なので合法。その後 x を
打つ（U(F,y)∪{x} は安全）と、P の応手 y = M(x) は F を完成させ違法になる。∎

## 系と補題

1. **Pペア必要条件**: M に危険がないなら、各マッチ対 {x,y} について x が S0 で合法なら
   y も合法で S0∪{x,y} は安全、かつ S0∪{x,y} は手番側が負ける局面。したがってゼロ危険の
   マッチングは「2手で P になる」ペアだけで構成される。Pペアグラフに完全マッチングが
   なければ固定ペア戦略は存在しない。
2. **全点対共禁止**: n ≥ 2 のとき B_n の任意の相異なる2点は共通の禁止4点組に含まれる。
   同じ行 (列) なら他の行 (列) 上に長方形が取れる。違う行 a=(xa,ya), b=(xb,yb) なら
   {(xa,ya), (xa+d,ya), (xb,yb), (2xa+d−xb,yb)} は軸 x = xa+d/2 について対称な二等辺台形
   （長方形を含む）なので共円。d は 2つの長さ n の整数区間 [−xa, n−1−xa] と
   [xb−2xa, n−1+2xa−xb] の共通部分から d ≠ 0 と d ≠ 2(xb−xa) を避けて選べる
   （共通部分の大きさは n−max(xb−xa,0)、xb−xa ∈ {n−2, n−1} の場合は直接確認）。
   n = 2..11 は `scripts/quad_pairs.cpp` でも確認（どの点対も少なくとも1つの禁止4点組に含まれる）。
3. **枝刈り事実**: 危険 (F,y) の真偽は F∖{y} の点の相方だけに依存する。部分マッチングで
   確定した危険は以後変わらないので、全数探索で枝刈りできる。

## Lean形式化の範囲

`Kyouen/PairingCriterion.lean` は禁止族を明示的な点リストのリスト `fam : List (List α)` として
扱い、τ を α 上の全域対合、根 s0 を τ 閉 (`∀ r ∈ s0, τ r ∈ s0`) として定式化する。
`danger_iff` が定理A（危険の存在 ↔ ある τ 閉安全 S ⊇ s0 と合法手 x で応手 τ x が違法）、
`pairing_losing` が定理B（危険なし ⇒ 根は手番側の負け局面。仮定は根の外で τ x ≠ x、盤の
τ 不変性、根の安全性・重複なし）、`danger_pairing_fails` が定理C。
初手 c を打ってからペアを打つ場合は τ c = c とすれば同じ定理で扱える。
盤が整数格子で禁止族が共円・共線4点組であること、具体的なマッチングの存在・非存在は
このファイルの範囲外（K2637 参照）。

## 限界

- この補題が判定するのは「固定ペア応答」という戦略クラスであって、勝敗そのものではない。
  危険な組の存在は固定ペア戦略の失敗を意味するだけで、P が他の戦略で勝てないことは意味しない。
- 自己検証は有限確認（3×3 全945件、4×4・5×5 の標本）であり、定理の根拠は証明と形式検証である。
