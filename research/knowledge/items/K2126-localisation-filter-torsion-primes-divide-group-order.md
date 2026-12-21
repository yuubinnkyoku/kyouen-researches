---
id: K2126
title: "局所化フィルタ — p が |H| を割らないとき (-)^H と (-)_H は Z_(p) 上完全であり、8 複体の H_* が自由なので格子の捻れの全 torsion 素数は |H| を割る（Sylow 行の単色性と素数の探索の閉鎖が系として出る）"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "the localisation filter: for a prime p not dividing |H| the functors (-)^H and (-)_H are exact over Z_(p), so a twist by H can neither create nor destroy p-torsion"
- "Z_(p) is a direct summand of Z_(p)[H] via 1 -> (1/|H|) sum g, so it is projective and both invariant and coinvariant functors are exact"
- "H_*(C_H) (x) Z_(p) = (H_*(C) (x) Z_(p))_H and H_*(C^H) (x) Z_(p) = (H_*(C) (x) Z_(p))^H whenever p does not divide |H|"
- "for a CYCLIC p-power module a q-group acts through Aut(Z/p^e) of order p^(e-1)(p-1), so q not dividing p-1 forces the action to be trivial; the word cyclic is not removable, because GL_2(F_2) has order 6 and an order-3 element acts nontrivially on (Z/2)^2 although 3 does not divide 2-1"
- "Lemma 2 is redundant for the theorem: Lemma 1 alone gives 'only q on a q-power row', because a q-power order is not divisible by any other prime"
- "every torsion prime of the twisted cap complexes divides the order of the group acting: round 89's 94-vector observation is a theorem, not a count"
- "on a row whose group order is a q-power the torsion is q-primary, forced by Lemma 1 alone and not by the boards"
- "the prime search on the four boards is closed: a subgroup of a group of order 2^a 3^b 5^c has order dividing it, so no subgroup can produce a prime outside {2,3,5}"
- "all torsion in rounds 85-89 is group ring, not geometry: the eight untwisted cap complexes are torsion-free and every Z/n comes from dividing a free complex by its own action"
- 局所化フィルタ
- 捻れは素数を生成しない
- torsion 素数は群の位数を割る
- Sylow 行の単色性は gcd(q, p-1) で強制される
- 素数の探索は閉じている
- torsion はすべて群環から来る
relations:
- type: depends_on
  target: K2111
  note: "8 複体の H_* が自由であることが本項の要。自由でなければ局所化は消滅ではなく移送を与えるだけで、torsion 素数が |H| を割るとは言えない"
- type: extends
  target: K2123
  note: "round 89 の 30 行の整表を、消滅の向きではあるが全部分群・全素数についての定理に置き換える。表の数値は変えない"
- type: related
  target: K2115
  note: "round 86 の移送は双対の向き（全局 → Sylow）で p-primary 部分が直和因子になるという主張。本項は逆向きに「Sylow 行に p 以外は出ない」を与えるので、両立する"
- type: related
  target: K2114
  note: "移送対 N·i = |G:H| も Z[1/p] で |G:H| が可逆であることに依拠する。本項はその局所化を鎖複体ではなく複体の格子そのものに当てる"
- type: supports
  target: K2127
  note: "torsion が群環起源だと分かって初めて「どの bidegree から来たか」を問える。K2127 はその帰属で、本項の系が前提"
artifacts:
- path: research/experiments/w3q-localisation-filter-20261211/filter.py
  role: solver
  note: "素数分解・p-部分・素冪判定・coprime_to_group・trivial_action_forced、生の複体の mod p Betti（fp_rank_sparse はピボットを単位律に正規化する。省略すると別の行列の階数を計算してしまう）、(row, prime) スロットの台帳、Lemma 2 の総当たり制御と反例の証人"
- path: research/experiments/w3q-localisation-filter-20261211/run.py
  role: solver
  note: "8 複体 259,700 胞体の census を p=2,3,5,7 で回し round 84 の Betti ベクトルと一致させる。128 スロットの台帳、禁止スロットの違反 0、閉鎖ゲート、単色性・指数・階数のゲート"
- path: research/experiments/w3q-localisation-filter-20261211/verify.py
  role: verifier
  note: "成果物の全集計を保存された行から再計算する（census・台帳・閉鎖・bidegree・次数 0・digest）。round 89 の監査で自分の真偽値を読むだけのゲートが見つかったので、その型を全項目に適用しないための道具"
- path: research/experiments/w3q-localisation-filter-20261211/test_filter.py
  role: verifier
  note: "26 テスト。疎な mod p 階数を別実装の密消去と 400 回（種固定）比較、手計算複体（輪・2 重巻き・3 重巻き・1 頂点 2 ループのトーラス）、Z/3 が mod 2 で見えず mod 3 で見える非対称、死んだ軌道を持つ記録と非空 B ブロックの 2 つの拒否、Z/4 と Z/2(+)Z/2 の区別、Lemma 2 の掃引、台帳、round 89 の独立な mod 2 経路との一致"
- path: research/experiments/w3q-localisation-filter-20261211/output/filter.json
  role: data
  note: "census 8 行（各 p の Betti・Euler・f ベクトル）、厳密検査 2 行、32 行のゲート記録、128 スロットの台帳と集計、閉鎖、Lemma 2 の 16 対の制御と反例の証人、bidegree 帰属。digest は elapsed_seconds を除いた内容の sha256 で 2 回の独立実行で一致"
---

# 設定

`C` を有限単体的複体の整セル鎖複体（各次数で自由）、`H` を有限群とし、
符号つきで作用させる：`g . σ = sign(g, σ) · gσ`（K2112）。鎖準同型の複体として

    C_H,k = C_k (x)_{Z H} Z,        C^H,k = Hom_{Z H}(Z, C_k)

をとる。本項の主張は**複体の中身によらない**。効くのは二つだけ、`H` の位数と、
`H_*(C)` が自由かどうかである。

# 補題 1（局所化）

`p` を `|H|` を割らない素数とする。`Z_(p)` において `|H|` は可逆なので

    s : Z_(p) → Z_(p)[H],    s(1) = (1/|H|) Σ_{g ∈ H} g

は augmentation `ε : Z_(p)[H] → Z_(p)` の切断（`ε s = id`）である。よって `Z_(p)` は
`Z_(p)[H]` の直和因子で、とくに射影的。射影加群による `Hom` と `(x)` は完全なので、
`(-)^H = Hom_{Z_(p)H}(Z_(p), -)` と `(-)_H = - (x)_{Z_(p)H} Z_(p)` はどちらも
`Z_(p)[H]`-加群の複体の上で完全である。したがって

    H_*(C_H) (x) Z_(p)  ≅  ( H_*(C) (x) Z_(p) )_H
    H_*(C^H) (x) Z_(p)  ≅  ( H_*(C) (x) Z_(p) )^H.

`Z_(p)` が射影的であることから「捻れは `p`-torsion を作らない」だけでなく
「壊しもしない」が出る。両辺が一致するので、`p`-primary 部分は捻れで保存される。

# 補題 2（算術、巡回加群に限る）

`|H|` を `q`-冪、`p ≠ q` を素数とし、`M` を**巡回** `p`-冪加群 `Z/p^e` とする。作用は
`Aut(Z/p^e)` を経由し、その位数は `p^(e-1)(p-1)`。`q ≠ p` だから `q` は `p^(e-1)` を
割らず、したがって `q` が `p-1` を割らないなら像の位数は `gcd(q^k, p-1) = 1`。作用は
自明で、補題 1 の右辺は `M` 自身になる。

**「巡回」は外せない。** `Aut((Z/p)^2)` は `GL_2(F_p)` を含み、その位数は
`p (p-1)^2 (p+1)`。`p+1` の因子があるので、`q` が `p-1` を割らなくても `q`-群が
非自明に作用しうる。最小の反例は `p = 2, q = 3`：`GL_2(F_2)` は位数 6 で、位数 3 の元が
`(Z/2)^2` に非自明に作用し、固定ベクトルは 0 だけである。`3` は `p-1 = 1` を割らない。
よって「巡回」を落とした補題 2 は**偽**である（当初そう書いていたのを監査で直した）。

**補題 2 は定理に不要である。** `|H| = q^a` なら他の素数は `|H|` を割らないので、
補題 1 だけで「Sylow-`q` 行に `p ≠ q` の torsion は出ない」が出る。補題 2 は
「なぜ生き残るか」の説明として残す。

巡回加群ではもう一つ鋭いことが成り立つ：`q ≠ p` で作用が非自明なら `a - 1` は
`p^e` を法として単元なので、不変加群も余不変加群も**完全に消える**。`Z/9` に
`x ↦ 8x` を作用させると `8 - 1 = 7` は単元で、両方 0 になる。したがって逆は
別の理由で成り立たない：`q | p-1` は非自明な作用を**許す**が強制はしない。
非巡回加群では非自明な作用が生き残ることもある（`Z/5 (+) Z/5` に `diag(-1,1)` を
作用させると位数 2 の非自明な作用で余不変加群は `Z/5`）。いずれにせよフィルタは
禁止するだけで、何も保証しない。

# 定理と系

`C` を 4 盤 8 複体のいずれかとする。K2111 により `H_*(C)` は自由で、torsion を
もたない。よって `p ∤ |H|` なら補題 1 の右辺は自由加群の商で、その torsion は
`q`-primary（`q` は `|H|` の素因子）。`q ≠ p` だから `p`-torsion は 0。

**定理.** `H_*(C_H)` と `H_*(C^H)` の任意の torsion 素数の任意の部分群 `H` に対して、
その素数は `|H|` を割る。

**系 1（単色性）.** `|H|` が `q`-冪なら、両側の torsion はすべて `q`-torsion。
とくに Sylow-`q` 行に `p ≠ q` の torsion は出ない。

**系 2（探索の閉鎖）.** これらの群の部分群の位数は `|G| = 2^a 3^b 5^c` を割るので、
どの部分群も `{2,3,5}` の外の素数を出せない。round 85–89 のグリッドは素数の水準で
**完備**である。

系 1 は round 89 が「単色的」と観測したことに機序を与える。理由は盤ではなく
`gcd(q, p-1)` である。グリッドの 6 つの非対角対のうち `(3,2), (3,5), (5,2), (5,3)` の
4 つは `q ∤ p-1` なので作用が自明になり、Sylow-3 行に 2- と 5-torsion、Sylow-5 行に
2- と 3-torsion は出てはいけない。出ていない。残る `(2,3), (2,5)` は `2 | p-1` なので
非自明な作用がありえて、Sylow-2 行に 3- と 5-torsion が出ることは**許されている**。
出ていないのは盤の性質である。

# census（本項で新しく計算した部分）

定理は `H_*(C)` が自由であることに依存するので、それを独立に確かめた。round 84 は
Morse 崩壊で微分が恒等的に 0 の複体に落として自由性を証明している（K2111）。本項は
その機構を一切使わず、自明部分群の軌道記録（すべて生存）を作って `F_p` 上の疎な消去で
`dim H_k(;F_p)` を素の複体のまま計算する。

| 盤 / 面 | 胞体 | `b` と `dim H_*(;F_p)`（`p = 2,3,5,7` のすべてで一致） |
|:--|--:|:--|
| doily / Δ | 191 | `[1,0,10,0,0]` |
| doily / M | 171 | `[1,10,0,0,0]` |
| GQ(2,4) / Δ | 2,763 | `[1,0,0,0,26,0]` |
| GQ(2,4) / M | 2,547 | `[1,0,0,190,0,0]` |
| W(3,3) / Δ | 40,054 | `[1,0,0,89,1,0,1]` |
| W(3,3) / M | 39,964 | `[1,0,1,0,1,0,1]` |
| H(3,4) / Δ | 102,125 | `[1,0,0,0,387,24,1,0,0]` |
| H(3,4) / M | 71,885 | `[1,0,0,1796,0,0,0,0,0]` |

8 / 8 で一致し、Euler 標数も一致する。普遍係数公式は
`dim H_k(;F_p) = rank_k + t_k + t_(k-1)` なので、`p`-加群は**2 つの次数**の数を
動かす。ゆえに比較はベクトル全体でなければならない（1 次数ずつ見てはならない）。
doily は整数スミス標準形で厳密にも計算し、両面とも自由であることを確かめた。

台帳：32 行 × 4 素数 = 128 スロット。`p ∤ |H|` の 80 が**禁止**、48 が**許容**。
既知ベクトルをもつ禁止スロットは 154（余不変 74・不変 80）で、**違反 0**。

# 何を主張していないか

- **等式形はこのグリッドで内容をもたない。** 右辺 `(H_*(C) (x) Z_(p))_H` は台が自由
  なので自由で、消滅に退化する。内容をもたせるには「`p`-torsion をもつ台」と
  「`p` が指数を割らない正規部分群の鎖」の両方が要る。ここにある鎖は `1 ≤ H` だけで
  台は自由、Sylow 部分群は正規でないので `H <| K` の鎖も無い。
- 禁止スロットのゲートは**反証不能**である：補題 1・K2111・K2123 のどれも正しければ
  落ちない。通ったことは定理の証拠ではなく、別々のラウンドの別々のコードを突き合わせた
  監査である。
- `p | |H|` の側では何も言わない。そこは生成が可能なだけで、生成の大きさ・指数の
  精密な上限は主張しない（`q^e | |H|` は 46 ベクトルで確認したが、より鋭い bound は
  見えていない。最大指数は 9 に対して `|Sylow3| = 81`）。
- 補題 2 の制御は算術であって鎖複体ではない。round 88/89 のブロック模型は `Z` と
  `Z/2` の直和しか表せないので `Z/3`-torsion の台を表現できず、「算術が禁じる」から
  「ホモロジーが従う」への橋は補題 1（本文の証明）であって fixture ではない。
- 補題 2 は巡回加群でしか主張していない。非巡回の場合が偽であることは
  `lemma2_noncyclic_counterexample` で固定してあるが、では非巡回加群に対して
  何が成り立つかは本項では何も言わない。
- `p = 2,3,5,7` の外は 7 複体で見ていない。Euler 標数と Betti の一致は
  「その素数で torsion がない」ことしか言わない。
- `Z_(p)` が射影的であることは 3 行の証明で、機械検証はしていない。
