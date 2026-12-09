---
id: K1953
title: "符号付き Hopf トレース公式 — キャップ複体の G-加群指標は不変 cap の軌道数符号和 ψ(g) = -Σ_C (-1)^orb(C) で計算でき、ホモロジーが単一次数に集中する盤では ψ がそのまま加群を決める（promotion）。さらに ψ_M が定数で各 β_i = 1 なら作用は自明で、W(3,3) の最大 cap 複体がその例になる"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "the character of the cap complex is a signed sum over invariant caps: psi(g) = -sum_C (-1)^orb(C)"
- "counting invariant faces without the orientation sign is a class function but not a character"
- "the unsigned count agrees at the identity, so an Euler-characteristic check cannot detect the omission"
- "promotion: if H_i(Delta) = 0 for i >= 1 except i = d then tr(g|H_d) = (-1)^d psi(g)"
- "if psi_M is constant and every nonzero beta_i of M is 1, then G acts trivially on H_*(M)"
- "PSp(4,3) acts trivially on all three homology classes of the W(3,3) maximum-cap complex"
- "キャップ複体の指標は不変 cap の符号和"
- "符号落としの罠"
relations:
- type: depends_on
  target: K1899
  note: "Δ（キャップ複体）と M（最大 cap 複体）、および次数ごとの Betti 数をそのまま使う。本項の増分は、その 2 複体が G-複体であることを使い、指標を境界行列なしで計算する公式と、集中次数での同定（promotion）、自明性判定の 3 点"
- type: depends_on
  target: K1890
  note: "層（サイズ別 cap 集合）と trapping depth τ の定義。ψ(1) = Σ_i (-1)^i β_i のゲートは K1899 の Betti 数と K1890 のスペクトルに対して取っている"
- type: related
  target: K1895
  note: "同じ最大層を、K1895/K1896 は F_2 符号と整数格子として見る。本項は群環加群として見る。W(3,4) は本項でも規模で落とす（`|PSp(4,4)| = 979200`・面 249 万）"
- type: related
  target: K1754
  note: "「共役類上の平均は盲目」という K1754 の警告とは別の話であることに注意。本項の ψ は類関数ではあるが、類上の和ではなく各元での値を使う。実際 ψ は類ごとに 1 つの整数で、その値が加群を決める（集中次数のとき）"
- type: related
  target: K1826
  note: "doily の最大 cap が 6 個でどの 2 個も 1 点で交わることを使い、nerve が K_6 になる（K1899 定理 A）"
artifacts:
- path: research/experiments/cap-complex-equivariant-20261209/capchar.py
  role: source
  note: "signed_orbit_sum（商グラフ上の独立集合 DP、重みは軌道ごとに -1）、m_signed_orbit_sum（最大 cap の軌道の core 上での列挙）、nerve_psi、S_6 の Murnaghan-Nakayama 表、類の BFS、ゲート群"
- path: research/experiments/cap-complex-equivariant-20261209/verify_trace.py
  role: verifier
  note: "境界行列を陽に作り、tr(g|H_j) = tr(g|ker d_j) - tr(g|im d_{j+1}) を有理数厳密で計算する第 4 の経路。H_1(M) と H_2(Δ) の両方を 6 元で検査。符号付き鎖写像（面ごとの向き符号）を使わないと trace が非整数になる"
- path: research/experiments/cap-complex-equivariant-20261209/output/characters.json
  role: data
  note: "4 盤の ψ（Δ と M）、類サイズ、ノルム、自明指標の重複度、点置換指標との内積、k-cap の軌道数。sha256 6227f022..."
- path: research/experiments/cap-complex-equivariant-20261209/test_capchar.py
  role: verifier
  note: "23 テスト。不変 cap 数え上げ・符号和・M の面・類分割をそれぞれ総当たりで独立検証し、6 点集合の 2 作用の分離も検査する"
---

## 設定

盤（GQ(s,t)）の点集合を `V`、共線グラフを `Γ`、最大 cap サイズを `α` とする。K1899 の 2 複体

    Δ := { C ⊆ V : C は cap }        M := 最大 cap が生成する部分複体

はともに、共線を保つ群 `G`（本項では doily の `S_6 = Sp(4,2)`、GQ(2,4) の 27 直線への `PΓU(4,2)`、W(3,3) の `PSp(4,3)`、H(3,4) の 45 点への `PΓU(4,2)`）の複体である。よって `H_i` は `G`-加群で、その指標を `ψ` と書く：

    ψ(g) := Σ_{i≥1} (-1)^i tr(g | H_i).

## 定理 1（符号付きトレース公式）

`g`-不変な cap `C` に対し `orb(C)` を `C` 内の `<g>`-軌道の個数とする（空 cap も含める）。このとき

    ψ(g) = -Σ_{C 不変} (-1)^{orb(C)}.

**証明.** 単体写像は向き付き面 `[v_0…v_j]` を `[g v_0 … g v_j]` に送り、並べ替えで `sgn(g|C)` 倍になる。`|C|` 点の置換が `orb(C)` 個の巡回をもてばその符号は `(-1)^{|C|-orb(C)}` なので、`C` が固定される寄与は `(-1)^{|C|-1}·(-1)^{|C|-orb(C)} = (-1)^{orb(C)+1}`。Hopf トレース公式 `Σ_j (-1)^j tr(g|C_j) = Σ_i (-1)^i tr(g|H_i)` と `H_0` の自明性から、空 cap の寄与 `+1` が `H_0` を落として上式になる。∎

実用上の意味：`g`-不変 cap は `<g>`-軌道の和であるから、右辺は `V/<g>` の商グラフ上の独立集合数え上げ（選んだ軌道ごとに重み `-1`）で、境界行列も安定化部分群の和も文字表も要らない。`g` を類の代表だけ回せば良い。

**罠（このラウンドで実際に踏んだ）.** 符号を落として不変面を数えると `Σ_C (-1)^{|C|-1}` になるが、これは境界と可換でない行列のトレースで、類関数ではあるがどんな仮想加群の指標でもない。恒等元では `ψ` と一致するので Euler 数ゲートでは見えない。本ラウンドでは最初の実装と独立オラクルの両方がこの罠に落ち、どちらも同じゲート（自明指標の重複度 `(1/|G|)Σ_g ψ(g)` が整数でない）で検出された。doily の `M` では全類で両者が一致するため、1 パス目は生き延びた。`Δ` では最初の非恒等類から食い違う。`test_capchar.TestDoilyModules` が両方の事実を固定している。

## 定理 2（promotion）

`i ≥ 1` で `H_i(Δ) = 0`（`i = d` を除く）なら、`ψ` は仮想指標ではなく `H_d(Δ)` の指標である：

    tr(g | H_d) = (-1)^d ψ(g)   （すべての g）.

`M` でも同じ。これが「計算」を「同定」に変える。次数が 1 つに集中する盤（doily の Δ と M、GQ(2,4) の M、H(3,4) の M）では、不変 cap の数え上げがそのまま加群になる。

## 定理 3（自明性判定）

`M` の非零 `β_i` がすべて `1` で、`ψ_M` が `G` 上定数なら、`G` は `H_*(M)` に自明に作用する。

**証明.** 各 `H_i` は 1 次元なのでその指標は線形指標 `λ_i` で、`ψ_M = Σ_i λ_i`（偶数次数では符号が `+`）。任意の `g` で `Σ_i λ_i(g)` は絶対値 1 の数の和として最大値に達するから、すべての `λ_i(g) = 1`。∎

**W(3,3) の例**：`ψ_M` は 20 類すべてで定数 `3`、`β_2 = β_4 = β_6 = 1` だから、`PSp(4,3)` は 3 つのホモロジー類すべてに自明に作用する。対照的に `Δ` の `ψ` は 6 種類の値（−87, −15, −9, −3, 1, 3）を取る。

## 4 盤の ψ

| 盤 | 群 | 位数 | 類 | ψ_Δ(1) | ‖ψ_Δ‖ | ψ_M(1) | ‖ψ_M‖ |
|:--|:--|--:|--:|--:|--:|--:|--:|
| doily | `S_6` | 720 | 11 | 10 | 1 | −10 | 1 |
| GQ(2,4) | `PΓU(4,2)`（27 直線） | 51,840 | 25 | 26 | 2 | −190 | 4 |
| W(3,3) | `PSp(4,3)` | 25,920 | 20 | −87 | 8 | 3 | 9 |
| H(3,4) | `PΓU(4,2)`（45 点） | 51,840 | 25 | 364 | 10 | −1,796 | 84 |

`‖·‖` は `⟨ψ,ψ⟩`。`ψ` が仮想指標なので、複数次数に散る盤ではノルムが「既約成分の数の下界」以上の情報を与えない（分解は主張しない）。GQ(2,4) の `ψ_Δ` は 26 次元の真の指標でノルム 2、すなわち相異なる 2 既約の和。`ψ_M` は 190 次元でノルム 4。両者は直交する。H(3,4) は `⟨ψ_Δ, ψ_M⟩ = −19` で直交しない。

## 検証の範囲

- 各盤で、生成元が共線を保つことと、生成元の閉包が保存された元集合に一致することを assert している（51,840 元を個別に検査せずに「全元が共線写像」と言えるのはこの 2 点から）。
- `ψ(1) = Σ_i (-1)^i β_i` を K1899 の Betti 数と照合（4 盤 8 値）。`M` の恒等元の f-ベクトルは実験側で再計算して一致を確認。
- `⟨固定 k-面, 1⟩` が `k`-cap の `G`-軌道数（BFS で直接計算）に一致（Burnside ゲート）。
- 指標和・ノルム・自明重複度・点置換指標との内積がすべて整数であること、`|ψ(g)| ≤ Σ_i β_i`、類関数性（各類の追加 2 元で検査）。
- 数え上げ機械そのものの総当たり照合（不変 cap 多項式・符号和・`M` の面・類分割を独立実装と比較）。

## 限界

`W(3,4)` は規模で落とす（`|PSp(4,4)| = 979,200`、`|PΓSp(4,4)| = 1,958,400`、面 249 万）。`PΓU(4,2)` と `PSp(4,3)` の文字表を offline で持たないため、それらの盤ではノルムと直交関係までしか主張しない（分解は主張しない）。`ψ` が仮想指標である盤では `ψ` の一致は加群の同型より弱い。その隙間を埋めるのが定理 2 で、次数が 1 つに集中する場合に限り使える。
