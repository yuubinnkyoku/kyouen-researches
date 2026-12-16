---
id: K2494
title: "点グラフのもう一つの flag 複体 = 共線複体 Λ（ファセットは線）は pure で、頂点リンクは t+1 個の (s−1)-単体の disjoint union、よって s≥2 で Cohen–Macaulay でない。点-線接続関係の Dowker 双対性から Λ(GQ) ≃ Λ(双対 GQ)。χ(Λ) = (st+1)(1−st) は (s,t) 対称"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the collinearity complex of a generalized quadrangle
- the clique complex of the collinearity graph
- vertex links are t+1 disjoint copies of the (s-1)-simplex
- pure but not Cohen-Macaulay, for the opposite reason to the cap complex
- Dowker duality of the point-line incidence relation
- the Euler characteristic of the collinearity complex
- 共線複体
- クリック複体（共線グラフ）
- 頂点リンクは t+1 個の単体の disjoint union
- Dowker 双対性
- 共線複体のオイラー標数
relations:
- type: depends_on
  target: K2470
  note: "Δ が非共線グラフの clique 複体（flag 複体）であることを使う。本項は同じグラフの反対側、共線グラフの clique 複体を扱う。1 骨格がグラフを決めるので Aut(Λ)=Aut(Γ)=Aut(Δ) で、複体は盤を復元するが、ホモトピー型は復元しない（K2495）"
- type: related
  target: K2476
  note: "同じ 4 盤の Δ 側の面数と Betti 数。本項の較正は、同じ adj から作った Δ の面数 191・2,763・40,054・102,125 と χ 11・27・−86・365 を再現することで行った（K2495 の 8 ゲート）"
- type: related
  target: K1971
  note: "双対盤（点 = 線、共線 = 交わる）と spread 複体の census。本項の双対盤の構成は『線を点とし、交わりを辺とする』だけで、round 64 の双対盤と同じ対象を独立に組み直している"
- type: related
  target: K1900
  note: "Δ の Betti 数と χ。本項の対比（Δ は impure、Λ は pure）の数値側はここから借りている"
- type: related
  target: K2480
  note: "Δ が homology manifold でないことの理由は impure 性（pure でない）。本項の Λ は pure でありながら多様体でない。純粋性は必要条件であって十分条件でないことの、同じ corpus 内での対比"
artifacts:
- path: research/experiments/w3q-collinearity-complex-20261216/collinearity.py
  role: solver
  note: "線の列挙（共線グラフのサイズ s+1 のクリーク）、Λ の構成、頂点リンク、pencil と nerve、双対盤の構成、χ と f-vector、崩壊、対称べき構成（W(3,q) を F_q の symplectic form から）"
- path: research/experiments/w3q-collinearity-complex-20261216/output/line.json
  role: data
  note: "5 盤 + 族 4 盤の全数値と 134 ゲート。canonical JSON（時刻・経路なし）で 2 回の実行が byte 一致、sha256 ad9447bfd381d65f8a11f506e9954893f5237108164193779a6cf47c5dadb267"
- path: research/experiments/w3q-collinearity-complex-20261216/test_collinearity.py
  role: verifier
  note: "26 テスト。手で作った GQ(1,1)（4 点 4 線の 4 周期）での (1,1) 例外、Dowker の仮定（ファセットが 1 点以下で交わる）の機械確認、双対が線形でない場合に同定が壊れる玩具、symplectic 再構成との一致、崩壊の検証"
- path: research/experiments/w3q-collinearity-complex-20261216/mutate.py
  role: verifier
  note: "13 変異。壊れた幾何はクリーク列挙が爆発するので子プロセスに 120 秒の上限を置き、時間切れは独立の status として記録する"
---
## 主張

`Γ` を `GQ(s,t)` の点の共線グラフ、`Δ` を cap 複体（`Γ` の補グラフの clique 複体）とする。
本項は同じ `Γ` の**反対側**の flag 複体

    Λ := Γ の clique 複体 = 線が張る複体

を扱う。`Δ` と `Λ` は 1 つのグラフから作られる 2 つの複体で、局所構造の自由度が正反対である。

**(1) ファセットは線そのもの.** `GQ` では相異なる 2 点は高々 1 本の線に乗り、しかも
3 点が互いに共線なら同一線上にある（無三角形補題: `p,q` が線 `L` 上、`q,r` が `M` 上、
`r,p` が `N` 上で `L,M,N` が相異なると、線 `N` 上の 2 点 `p,r` がともに `q` と共線になり
GQ の公理に反する）。よって `Γ` のクリークは線の部分集合にほかならず、
`Λ = ∪_{線 L} 2^L`、ファセットは線、`dim Λ = s`、`Λ` は pure。
相異なる 2 本の線は高々 1 点で交わるので、**2 つのファセットは高々 1 頂点で交わる**。

**(2) 頂点リンク.** 点 `p` を通る線はちょうど `t+1` 本で、それらは `p` 以外で交わらない。
したがって

    lk_Λ(p) = (s−1)-単体 t+1 個の disjoint union     （すべての盤のすべての点で）

`Δ` 側のリンクが「無関係なグラフの任意の cap 複体」である（`K2476`）のに対し、
`Λ` 側は公理だけで完全に決まる。

**(3) Cohen–Macaulay 性.** `s ≥ 2` なら `dim lk = s−1 ≥ 1` かつ成分数 `t+1 ≥ 2` なので
`H~_0(lk) ≠ 0` が top 次元より下に残り、`lk` は CM でない。CM のリンクは CM なので `Λ` も CM でない。
一方 `Δ` は impure だから CM でない。**同じグラフの 2 つの flag 複体が、正反対の理由で CM を外す。**
純粋性は必要条件であって十分条件ではない。

**(4) 多様体判定.** `lk ≃ (t+1) 点` がホモロジー `(s−1)`-球面になるのは
`(s,t) = (1,1)` のとき（`lk = S^0`）だけである。`(1,1)` は 4 点 4 線の 4 周期で、
`Λ` は円周。4 盤はすべて `s ≥ 2` なので `Λ` は多様体でない（pure だが多様体でない）。

**(5) 双対性（Dowker）.** 点-線の接続関係 `R ⊂ 点 × 線` の 2 つの複体は
ホモトピー同値である（**Dowker 双対性**, Dowker, *Homology groups of relations*,
Ann. of Math. 56 (1952) 84–95）。`R` の点側は `Λ`、線側は pencil 複体（点 `p` に対し
`p` を通る線の集合を単体とする複体）である。無三角形補題により pencil 複体は
**双対盤（点 = 線、共線 = 交わる）の共線複体**に一致する。よって

    Λ(GQ) ≃ Λ(双対 GQ).

「対で会う ⟹ 共通点を持つ」は無三角形補題から出る: 3 本の線が相異なる 3 点で
対で交わると、その 3 点は対で共線なので GQ の公理で同一線上にあり、交点が一致してしまう。
**線形性は同定に必要**である: 3 つのブロックが対で会うが共通点を持たない場合、
nerve は三角形、双対のクリーク複体は 2-単体になり一致しない（テストで固定）。

**(6) オイラー標数.** サイズ `k ≥ 2` の面は共線で唯一の線に乗るので
`f_{k−1} = L·C(s+1,k)`（`L = (t+1)(st+1)`）。交代和をとると

    χ(Λ) = (st+1)(1 − st).

`(s,t)` 対称であり、(5) の帰結と整合する（(5) がなければ `st` のみに依存することは自明でない）。

## 位置づけ

(1)(2)(6) は folklore である。`Γ` のリンクがクリークの disjoint union になることは
Petro–Phillips の `ω`-clique-regular の条件そのもので、CM が top 次元未満の被約ホモロジーを
消すことは Reisner/Björner の判定である。本項はそれらを GQ の言葉で書き下し、
(5) を Dowker の特殊化として同定した。**新しい主張として出さない。**
本項の使い道は、`Δ` と `Λ` を「1 つのグラフの 2 つの flag 複体」として並べ、
局所構造の自由度が公理で決まるかどうかが分かれることを 1 箇所に固定したことにある。
数値側（整ホモロジー・崩壊・族）は `K2495`。

## 未解決

- `b_1(Λ) = s²t²` の一般証明。`K2495` は 5 盤 + `W(3,q) q=2,3,5` で明示的な崩壊を与えるが、
  すべての `(s,t)` で `Λ` がグラフに崩壊するかは示していない。
- 階数 3 以上の極空間では（平面の錐として）三角形が現れるので、(1) の「クリークは線」
  も (5) の同定も壊れる。本項の記述は階数 2 に固有である。
- `Λ` は cap について何も語らない（`Δ` は補グラフの clique 複体で、両者は Alexander 双対でもない）。
  `Δ` のホモロジーの「予習」には使えない。
