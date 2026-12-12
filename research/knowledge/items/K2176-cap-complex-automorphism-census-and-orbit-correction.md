---
id: K2176
title: "キャップ複体の自己同型群 census（8盤×2複体）— 全系統で |Aut(Δ)|=|Aut(M)| かつ群も一致。保存群が真の Aut と異なるのは W(3,3) と双対 Q(4,3) のみで指数 2（PSp(4,3) ⊂ Aut、51840 元、閉包証明書付き）。訂正チャネル: dual(W(3,3))/Δ の 4-cap 軌道数は 5→4、5-cap は 6→5 に減る"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- automorphism groups of the cap complex and the maximum-cap complex coincide on eight boards
- the stored collineation group of W(3,3) has index 2 in the full automorphism group
- orbit counts on caps of Q(4,3) corrected from 5,6 to 4,5 in degrees 4,5
- dual pairs GQ(2,4) and H(3,4) have identical f-vectors on both complexes
relations:
- type: depends_on
  target: K1899
  note: "Δ（全 cap の複体）と M（最大 cap が生成する部分複体）の定義を引用する。本項はその自己同型群を盤ごとに決める"
- type: related
  target: K1971
  note: "K1971 は双対盤の複体（spread 複体 Σ・部分 spread 複体 P）が点側 Δ・M を再現することを示した。本項は同じ双対盤について Aut の位数を stabilizer chain で決め、dual(GQ(2,4)) と H(3,4)、dual(H(3,4)) と GQ(2,4) の f ベクトルが完全一致すること（Δ でも M でも）を記録する。K1971 の Betti 数等の数値は群の大きさに依存しないため影響を受けない"
- type: related
  target: K1900
  note: "同じ 4 点側盤の Δ・M の Betti 数。本項の f ベクトルは K1900 の層数と整合する（例: W(3,3) Δ の f=[40,540,3240,9450,13824,10080,2880]）"
- type: extends
  target: K2021
  note: "K2021 は W(3,3) の最大 cap 複体 M を扱う。本項は Aut(M)=Aut(Δ) を W(3,3) でも確認し（witness の相互保存で検査）、その大きさが保存群の 2 倍であることを与える"
artifacts:
- path: research/experiments/w33-complex-automorphisms-20261211/boards.py
  role: source
  note: "盤と 2 複体の定義。点集合・共線グラフ・cap 列挙・群要素は rounds 56–64 から import し再導出しない（入力の食い違い源を断つ）"
- path: research/experiments/w33-complex-automorphisms-20261211/auto.py
  role: solver
  note: "stabilizer chain による |Aut|、軌道計算、群の閉包"
- path: research/experiments/w33-complex-automorphisms-20261211/run.py
  role: solver
  note: "round 78 ドライバ。全盤 census、閉包証明書（保存生成子+余分な元1個で閉じるとちょうど |Aut| 元になること）、軌道数の訂正チャネル（保存群版と Aut 版の両方を記録）"
- path: research/experiments/w33-complex-automorphisms-20261211/test_auto.py
  role: verifier
  note: "12 テスト。2026-12-12 に再実行し OK"
- path: research/experiments/w33-complex-automorphisms-20261211/output/automorphism-census.json
  role: data
  note: "8盤×2複体の全結果（f ベクトル、|Aut|、保存群との指数、chain、証明書、軌道数の両版、Δ/M witness の相互保存）。sha256 は experiment README に記載"
- path: research/experiments/w33-complex-automorphisms-20261211/output/vertex-link-automorphisms.json
  role: data
  note: "W(3,3) の頂点リンクの自己同型（link の Aut 1296 = 頂点安定化群の像、51840 と整合）"
scope: "8 盤（doily, GQ(2,4), W(3,3), H(3,4) とその双対）× 2 複体（Δ, M）の有限計算。|Aut| は stabilizer chain の完全探索（候補を尽くしたこと）で決まる。保存群との指数 2 は、保存生成子に witness を 1 個足した閉包がちょうど 51840 元になること（閉包証明書）と、stabilizer chain の位数が 51840 であることの両方で確認されている。点側（W(3,3)）の余分な元は次数 6 で盤の直線集合を保存する（line 保存を直接検査）。双対側の余分な元は次数 2 で、点が元の直線であるため line 保存の検査欄は定義上 null になる。軌道数の訂正は dual(W(3,3))/Δ の k=4,5 のみ（後述）。"
evidence: "全 16 系統で |Aut(Δ)| = |Aut(M)|（doily 系 720、他はすべて 51840）、かつ Δ の witness 全員が M を保存し M の witness 全員が Δ を保存する（両方向 True、8 盤すべて）。保存群（rounds 56–64 の collineation 列挙）との指数は、W(3,3) と dual(W(3,3)) の 2 盤でのみ 2（保存群 PSp(4,3) の 25920 元に対し Aut 51840 元）、他はすべて 1。W(3,3) では保存生成子+次数 6 の余分な元（直線保存 True）で閉包がちょうど 51840 元。訂正チャネル（保存群の生成子で数えた軌道数 vs Aut 全体の生成子で数えた軌道数）は dual(W(3,3))/Δ の k=4（5→4）と k=5（6→5）でのみ食い違い、W(3,3) 点側を含む他の全系統では一致する。すなわち rounds 61–74 で保存群によって数えられた軌道数は、この 2 箇所を除き真の Aut の下でも正しい。f ベクトルの一致: dual(GQ(2,4)) の Δ/M は H(3,4) の Δ/M と完全一致し、dual(H(3,4)) は GQ(2,4) と一致する。"
---

# キャップ複体の自己同型群 census と軌道数の訂正

## 1. 結果

8 盤（doily, GQ(2,4), W(3,3), H(3,4) とその双対）について、Δ（全 cap）と
M（最大 cap が生成する部分複体）の自己同型群を stabilizer chain で数えた。

| 盤 | \|Aut(Δ)\| | \|Aut(M)\| | 保存群との指数 | 証明書 |
|---|---:|---:|---:|---|
| doily / dual(doily) | 720 | 720 | 1 | 自明（群が一致） |
| GQ(2,4) / dual(H(3,4)) | 51840 | 51840 | 1 | 同上 |
| H(3,4) / dual(GQ(2,4)) | 51840 | 51840 | 1 | 同上 |
| **W(3,3)** | **51840** | **51840** | **2** | 余分な元（次数 6、直線保存）+ 保存生成子で閉包 = 51840 |
| **dual(W(3,3)) = Q(4,3)** | **51840** | **51840** | **2** | 余分な元（次数 2）+ 保存生成子で閉包 = 51840 |

- 全系統で |Aut(Δ)| = |Aut(M)| であるだけでなく、Δ の witness（Aut の生成元候補）が
  全員 M を保存し、M の witness が全員 Δ を保存することを両方向で検査した。
  すなわち **Aut(Δ) と Aut(M) は同じ群**である（少なくともこれらの生成子集合の範囲で）。
- 保存されていた群（rounds 56–64 の collineation 列挙）が真の Aut と異なるのは
  W(3,3) 系の 2 盤のみ：PSp(4,3)（25920 元）は Aut（51840 元）の指数 2 部分群。
- dual(GQ(2,4)) と H(3,4) の f ベクトルは Δ でも M でも完全一致し、
  dual(H(3,4)) と GQ(2,4) も一致する（K1971 の双対再現と整合）。

## 2. 訂正チャネル：軌道数

rounds 61–74 の軌道数は保存群の生成子で数えられていた。本項は各系統について
保存群版と Aut 版（証明書で得た余分な元を加えた生成子集合）の両方を記録する。

食い違いは **dual(W(3,3))/Δ の 2 箇所だけ**である：

| 系統 | k | 保存群での軌道数 | Aut での軌道数 |
|---|---:|---:|---:|
| dual(W(3,3))/Δ | 4 | 5 | **4** |
| dual(W(3,3))/Δ | 5 | 6 | **5** |

W(3,3) 点側では群が 2 倍になっても軌道数は変わらない（余分な元が既存の軌道を
潰さない）。他の全系統でも軌道数は一致する。

したがって、保存群ベースで公表された軌道数のうち訂正を要するのは
Q(4,3) の部分 spread 複体側のこの 2 数だけであり、点側の結果はすべて保存される。

## 3. 方法と限界

- |Aut| は stabilizer chain の完全探索による。chain の各段で候補を尽くしたことが
  探索木の構造から保証される（`chain` フィールドに全段を記録）。
- 指数 2 の主張は二重に確認されている：(a) chain による位数 51840、
  (b) 保存生成子 + witness 1 個の閉包がちょうど 51840 元（`certificate`）。
  (b) は「大きい群が存在する」ことと「その生成子集合で Aut 全体が生成される」ことを
  同時に示す。
- Δ については Aut(Δ) = Aut（点グラフ）が定理として知られ、本項の実験でも
  ゲートとして使っている（`boards.py` の注記参照）。
- 双対盤の「line 保存」欄は定義上 null（点が元の直線のため）。双対側の余分な元の
  検証は、複体 Aut であることと閉包の大きさに依る。
