---
id: K1849
title: 行対和予算定理の対和パッキングは半普遍的に実行可能（1 ≤ b ≤ m ≤ 182 の全 16,652 セルで N=予算 の witness を構成的生成・二重検証・m ≤ b+1 では全 m に明示構成）— K1755 の対和条件はどのセルでも予算−1 を導けない（方法の厳密な最適性）
kind: theorem
status: proved
topics: [circle-4, 3d-box, capacity, budget-theorem, packing, column-bounds, negative-result, constructive-proof, reduction-lemma]
aliases: [sumpack universal feasibility, pair-sum method optimality, budget theorem tightness, reduction lemmas]
relations:
- type: depends_on
  target: K1755
  note: 対象となる行対和予算定理（Sum2 互いに素・[1,2m−3] 収容・行サイズ≤3・K_circ(2,b,m) ≤ 3分支予算公式）。本項はその必要条件の実行可能性をほぼ全域で構成的に示す
- type: related
  target: K1848
  note: バンド 30 セルの DFS スキャン（先行結果）。本項はこれを構成的帰納法で全セルに一般化する
- type: related
  target: K1757
  note: (2,5,7)=19 < 予算 20。本項の定理により (2,5,7) を含む全セルで対和条件からの予算−1 証明が不可能であることが確定し、予算−1 の原因は幾何条件にあることが定理級で裏付けられた
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/sumpack_lib.js
  role: library
  note: profilesFor / packingSearch / verifyPacking（sumpack_refine.js から抽出・完全 DFS と witness 検証）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/sumpack_universal.js
  role: tool
  note: 予算公式 3 分支の計数限界一致チェック（b=2..30 × m ≤ 5b の 1,885 セルで予算+1 が常に計数禁止・予算が常に計数可否の境界）と DFS スキャンモード
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/sumpack_rand.js
  role: solver
  note: ランダム化再開探索（最小未覆い値規準・選択肢順シャッフル）。存在証明向け（witness 発見即検証）。(7,23) 等 DFS が 8M node で未決のセルも 3 再開で発見
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/sumpack_universal2.js
  role: tool
  note: 全セル走査（プロファイル毎に sumpack_rand を起動し witness を検証）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/sumpack_construct.js
  role: generator
  note: 構成エンジン（補題 L1-L4 をコード化・全セル witness を構成し独立検証内蔵）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/sumpack_construct_verify.py
  role: verifier
  note: Python による独立再実装（移動補題を Lemma 文から再導出・全 witness 再構成・再検証・JS とコード非共有）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sumpack_r3bases.json
  role: data
  note: regime-3 基底 witness (b,3b+2) の b=0..60（b=0 は空・b=1 は手構成・b≥2 はランダム化探索で発見し全数検証済み）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sumpack_construct_m182_digest.md
  role: data
  note: 全 1 ≤ b ≤ m ≤ 182 セル構成の集計ダイジェスト（構成方法別セル数・全件 verify OK）。セル毎の完全構成記録 jsonl（1.5MB）はサイズのため repo 外・`node scripts/sumpack_construct.js output/worklist/sumpack_r3bases.json 182` で決定論的に全件再生成可能（基底とエンジンを同梱）
---

## 定理

K1755 の行対和条件（2b 行・各行 z 値の multiset・サイズ ≤ 3・全行対和が
互いに素で [1, 2m−3] 収容）について:

**T1（半普遍実行可能性・proved）。** すべての 1 ≤ b ≤ m ≤ 182 に対して、
N = 予算(b,m) 点の行配置で条件を満たすものが存在する
（予算 = m ≤ b+1 のとき 2b+2m−3、b+2 ≤ m ≤ 3b+1 のとき m+3b−2、
m ≥ 3b+2 のとき 6b）。16,652 セルすべてで witness を構成的に生成し、
JS 内蔵検証器と独立 Python 再実装の双方で全数検証した（二重 ALL PASS）。

**T2（regime 1 の全称構成・proved）。** m ≤ b+1 では m に上限なく
明示構成が存在する: 対ペア [0,s] (s=1..m−1)・[a,m−1] (a=1..m−2)
（対和 1..2m−3 を隙間なく一意に覆う）+ (2b−2m+3) 個のシングルトン行。
よって m ≤ b+1 の全セル（無限族）で対和条件は予算−1 を導けない。

**T3（系・方法の最適性）。** K1755 の条件のみからは、T1/T2 の範囲の
いかなるセルでも K_circ(2,b,m) ≤ 予算−1 は証明できない。
予算−1 が真のセル（(2,5,7)=19・b=5/b=6 予算−1帯の候補）では、
その原因は対和条件の外の幾何（スライス内 P 型平面円・一般方向 C 型・
共線）にある。これが K1848（バンド 30 セル）の全称化である。

## 構成の骨組み（補題）

- **L1（regime 1・T2 の構成）。** 上記の明示構成。対和は [1, 2m−3]
  をちょうど一意に覆う（slack 0）。
- **L2（regime 3 の単調埋め込み）。** (b, 3b+2) の witness は
  すべての m ≥ 3b+2 でそのまま有効（z 値 ≤ 3b+1 ≤ m−1・
  対和 ≤ 6b+1 ≤ 2m−3）。よって regime 3 は各 b の基底
  (b, 3b+2) に帰着。
- **L3（regime 2 の基底移動・最小 b）。** R3base(b−1)（= (b−1, 3b−1)
  の witness・対和 [1,6b−5] \ {w}）から:
  - m=3b−1: +対ペア（w を覆う）+シングルトン → profile A
    （対和 [1,6b−5]・slack 0・点 6b−3）。
  - m=3b: +2 対ペア（{w, 6b−4, 6b−3} のうち 2 つを覆う）→ profile B
    （対和 6b−4・slack 1・点 6b−2）。
  - m=3b+1: +トリプル [3b−3, 3b−1, 3b]（対和 6b−4, 6b−3, 6b−1）
    +対ペア [3b−2, 3b]（対和 6b−2）→ profile B
    （対和 [1,6b−1] \ {w}・slack 1・点 6b−1）。
    この移動は b によらず w を問わず成立する（新対和はすべて
    6b−4 以上で元の対和と衝突しない）。
- **L4（b 帰納・regime 2 の一般セル）。** (b−1, m) の witness から:
  - profile A → 1 つのトリプルを「同じ 3 対和を実現する 3 つの対ペア」
    に置換（点 +3・行 +2・対和不変）→ (b, m) の profile A。
    任意の s ∈ [1, 2m−3] は対 [x,y] ⊂ [0,m−1] で実現可能なので
    この置換は常に可能。
  - profile B → +対ペア（skip w を覆う）+シングルトン → profile A
    （点 +3・行 +2・対和 +1・slack 1→0）。
  よって固定 m に対し b_min(m) = ⌈(m−1)/3⌉ の基底セル（m ∈
  {3b_min−1, 3b_min, 3b_min+1}）から b 方向に全セルへ伝播する。
- **L5（regime-3 基底）。** (b, 3b+2) の witness 自身は
  b=0（空）・b=1（手構成 [0,1,2],[1,3,4]・skip 6）を除き
  ランダム化探索（sumpack_rand.js・発見即全数検証）で b=60 まで取得。

**被覆範囲**: L1 は regime 1 全セル（m 無制限）。L2〜L5 は
1 ≤ b ≤ m ≤ 3·60+2 = 182 の全 16,652 セル（regime 3 は b ≤ 60 ⟺
m ≤ 182、regime 2 は b_min(m) ≤ 60 ⟺ m ≤ 181、基底は L5 で b ≤ 60）。

## 数値的事実（計算機検証）

- 計数限界 = 予算公式（3 分支）: b=2..30 × m ≤ 5b の 1,885 セルで
  「N=予算+1 の count-feasible プロファイルが 0 個」かつ
  「N=予算のプロファイルが ≥1 個」を全確認（sumpack_universal.js
  count モード）。予算定理の上界は K1755 条件の計数限界そのものである。
- 構成エンジン: 16,652 セル全てで witness 生成・検証 OK
  （sumpack_construct.js・m=182）。
- 独立検証: Python 再実装（sumpack_construct_verify.py）が同じ
  16,652 セル + 基底 60 個を再構成・再検証して ALL PASS
  （JS とコード非共有・移動は文から再導出）。
- DFS では (7,23)・(8,24)・(8,25) が 8M node で未決だったが、
  ランダム化探索はそれぞれ 3・1・1 再開で witness を発見
  （難しさは探索順序の問題で、存在しないことの証明に必要なのは
  DFS 側のみ）。

## エピステミック状態

- T1 は m ≤ 182 の有限だが大きな範囲への全称主張で、各セルの
  witness は明示オブジェクトとして機械検証済み（ヒューリスティック
  で決定したセルは 1 つもない。ランダム化探索は witness 発見のみに
  使用し、発見物は全数検証）。
- T2 は無限族への全称主張（明示構成・手証明可能な簡単な構成）。
- T3 は T1/T2 からの論理的帰結。
- m > 182 の regime 2/3 セルは未決（基底 b > 60 が必要）。
  regime-3 基底 (b, 3b+2) のパラメトリック構成（全 b への全称化）は
  次段階の課題。2 トリプル追加の素朴な帰納移動は小さい skip w を
  持つ基底では z 上限に抵触し、skip 制御付きの構成が必要。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。

## game 論的な意味

K_circ(2,b,m) < 予算 が成り立つ（または予想される）セルでは、
その上界証明は必ず幾何構造を使わなければならない。逆に
K_circ(2,b,m) = 予算 のセル（(2,5,11)=24・(2,5,19)=30・
(2,6,9)=25 など）では、K1755 の計数限界が到達値と一致し、
予算定理は（対和方法の内部で）最適である。decide レーン
（(2,5,13) T=26・(2,7,9) T=28 など）が値を確定するセルの
理論的位置づけがこの定理で固定された。
