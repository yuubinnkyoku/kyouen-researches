---
id: K2103
title: "パリティ二部グラフ還元 — 完全 Morse 証明書の探索は偶数次面と奇数次面の間のマッチングに帰着し、V-cycle の付け替えと降下列の回転は critical 数を変えない"
kind: method
status: active
topics: [verification, geometry]
aliases:
- "the parity bipartite reduction of discrete Morse matching search"
- "a perfect Morse certificate is a bipartite matching with prescribed unmatched counts"
- "re-pairing a V-cycle keeps every critical count"
- "Forman cancellation as a rotation along a descent path"
- 完全 Morse 証明書のマッチング還元
- critical 数を保存する 2 つの手
relations:
- type: depends_on
  target: K1990
  note: "matching・V-path・acyclicity・wedge の系は K1990（round 65）の定義と定理をそのまま使う。本項の増分は探索の言い換えと、critical 数を保存する手の同定"
- type: related
  target: K2102
  note: "本項の方法で得た結果が K2102。方法を先に固定し、結果を別項目に置く"
artifacts:
- path: research/experiments/w33-perfect-morse-20261211/perfect.py
  role: solver
  note: "incidence（面と codim-1 余面の双方向リスト）、greedy + Kuhn のマッチング、次数を指定して 1 個解放する shift、V-cycle の flip、降下列に沿った回転 cancel、そして round 65 の検証器を最終ゲートに呼ぶ certificate"
- path: research/experiments/w33-perfect-morse-20261211/test_perfect.py
  role: verifier
  note: "flip が critical ベクトルを変えないこと、回転が被覆面集合を old ∪ {σ, τ} に保つこと、incidence が対称で codim-1 であること、RP² と誤目標の拒否"
---

## 観察

Morse の対は「面 `σ` と、`σ` を facet に持つ `τ`」で、`dim τ = dim σ + 1`。
したがって両端の次元の偶奇は必ず異なる。

> **命題 1（還元）.** 有限単体複体 `K` の対集合 `P` が matching であることと、
> `P` が「偶数次面の集合 `E` と奇数次面の集合 `O` の間の二部マッチング」であることは
> 同値である。critical ベクトルが `β` であることは、各次数 `i` で
> 「未被覆の面がちょうど `βᵢ` 個」であることに他ならない。

証明は定義の読み替えのみ。効くのは次の 2 点である。

1. **必要条件が検査可能になる。** 完全証明書が存在すれば、それは「各次数で `βᵢ` 個だけ
   未被覆にするマッチング」なので、そのようなマッチングが存在しないときは
   完全証明書も存在しない（Hall 型の障害）。探索を「マッチング + acyclicity」に分けると、
   失敗の原因が「マッチングが無い」のか「acyclicity が取れない」のかを区別できる。
2. **critical 数を保存する手が書ける。** round 65 の `repair` は V-cycle を消すために
   対を**削除**する。削除は critical 数を増やすので、完全証明書へは絶対に戻れない。
   代わりに次の 2 つを使う。

> **命題 2（付け替え）.** `σ₀ < τ₀ > σ₁ < τ₁ > … > σ_{k-1} < τ_{k-1} > σ₀` を
> V-cycle とする（`(σᵢ, τᵢ)` は対、`σ_{i+1}` は `τᵢ` の facet）。対を
> `(σ_{i+1}, τᵢ)` に付け替えても、被覆面集合は変わらない。よって critical ベクトルは不変で、
> acyclicity だけが変わる。

> **命題 3（回転 = Forman cancellation）.** `(σ, τ)` を critical 対、
> `τ ⊃ f₁`, `uᵢ = low[fᵢ]`, `f_{i+1} ⊂ uᵢ`, `f_m = σ` を降下列とする。対
> `(fᵢ, uᵢ)` を `(f_{i+1}, uᵢ)`（`i < m`）と `(f₁, τ)` に置き換えると、
> 被覆面集合は「元の被覆 ∪ {σ, τ}」になり、対の個数は 1 増える。
> すなわち `σ` と `τ` が同時に critical 集合から外れ、他は 1 個も外れない。

命題 3 の証明は添字の確認だけである（`f_{i+1} ⊂ uᵢ` は降下列の定義、
`f₁ ⊂ τ` は構成）。**acyclicity は保存されない**ので、適用のたびに
round 65 の `find_cycle` で検査し、cycle が出る候補は捨てる。本 round の探索は
「削除ではなく回転で critical を減らす」ことを繰り返すだけで、
最終的な証明書は round 65 の検証器（対の有効性・重複なし・acyclicity・Euler 一致）が
独立に受け入れる。

## 使って分かったこと

- `M(GQ(2,4))` は parities のマッチング + 回転で `[1,0,0,190,0,0]` に着く（K2102）。
- 同じ手で `Δ(GQ(2,4))` は `[1,0,1,1,26,0]` で止まる。マッチングの障害ではなく
  acyclicity の障害として残る、という切り分けができる。
- 降下列の探索は上限つき BFS（本 round は 200 状態）で足りた。上限は
  「経路が無い」ではなく「この上限で見つからない」を意味するので、artifact にもそう書く。

## 何を主張しないか

- 命題 3 は acyclicity を保存しない。保存するのは被覆面集合だけである。
- マッチングの非存在は完全証明書の非存在を意味するが、**探索の失敗は何も意味しない**。
- この方法は探索の言い換えであって、完全証明書の存在判定を多項式時間にしたわけではない
  （acyclicity の制約が残る）。
