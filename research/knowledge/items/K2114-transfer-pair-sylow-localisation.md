---
id: K2114
title: "固定部分複体の移送対 C^G → C^H → C^G — N·i = |G:H| が H_*(C^G) の torsion を素数ごとに Sylow 部分群へ完全に分解し、奇数位数の群には死んだ軌道が無い"
kind: proposition
status: proved
topics: [verification, geometry]
aliases:
- "the transfer pair of the fixed chain complexes: N(i(y)) = |G:H| y"
- "the p-primary part of H_*(C^G) is a direct summand of H_*(C^{Sylow_p})"
- "torsion of the fixed complex factorises prime by prime over Sylow subgroups"
- "an odd-order group has no dead orbit, so round 85's dead orbits are a 2-local phenomenon"
- "the inclusion C^G -> C^H is 0/+-1 with one entry per H-orbit inside a live G-orbit: coeff_G(reference cell)"
- 固定部分複体の移送対
- torsion の Sylow 局所化
- 奇数位数の群に死んだ軌道は無い
- 包含行列は参照セルの係数で書ける
relations:
- type: depends_on
  target: K2112
  note: "C^G・C^H を部分複体として作るのは round 85 の符号つき作用と軌道記録にそのまま乗る。本項は包含とノルムを足すだけで、複体の構成法は再定義しない"
- type: depends_on
  target: K2110
  note: "Sylow 複体の H_* は round 84 の単位ピボット崩壊で読む。崩壊が終われば torsion は生存微分の Smith 標準形だけで決まる"
- type: extends
  target: K2113
  note: "round 85 は 8 複体の H_*(C^G) を出した。本項はその torsion を素数ごとに Sylow 複体へ分解する。数値を書き換えるのではなく、同じ数値の局所的な出所を与える"
- type: related
  target: K2111
  note: "C 自体の H_*(C) が自由（round 84）だからこそ、C^G の torsion は群作用の格子障害であって空間の torsion ではない。Sylow 複体の torsion も同じ意味をもつ"
artifacts:
- path: research/experiments/w3q-transfer-lattice-20261211/transfer.py
  role: solver
  note: "Sylow 部分群の探索（位数が |G| の p-部分と一致することを証明書にする。位数が増えたかだけの判定では位数 48 = 2^4·3 を 2-群として受理してしまう）、p-primary データ、包含行列 i の組み立て、鎖写像 d_H·i = i·d_G の列ごとの検査、定理 A の数値形 split_check"
- path: research/experiments/w3q-transfer-lattice-20261211/run.py
  role: solver
  note: "4 盤 8 複体 × 素数 2,3,5 を回し、round 85 の公開行との完全一致、union-find による独立な軌道数、奇数位数の死んだ軌道が 0 であること、鎖写像、split、Sylow 複体の torsion の素数が p のみであることをゲートにする"
- path: research/experiments/w3q-transfer-lattice-20261211/test_transfer.py
  role: verifier
  note: "25 テスト。S_3/S_4/A_4 の Sylow 位数、位数 48 を棄却する証明書、死んだ軌道が奇置換を要すること、奇数位数では死なないこと、包含列を局所基底で鎖に戻して元の不変鎖と一致すること（自明でない H を含む）、内積読みが |O'| 倍であること、鎖写像、split が破れを実際に棄却すること"
- path: research/experiments/w3q-transfer-lattice-20261211/output/transfer.json
  role: data
  note: "24 行（4 盤 × 2 面 × 素数 2,3,5）＋8 行の C^G。各行に軌道数・生存/死滅・H_*・torsion・torsion の証人（生存微分そのもの）・split の判定・局所にしか現れない torsion の次数。digest は elapsed_seconds を除いた内容の sha256"
---

## 設定

`C` を有限単体的複体、`G` を `C` に単体的に作用する有限群とし、作用は符号つき
（`g . σ = sign(g, σ) · gσ`）でとる（K2112）。`H ≤ G` に対し

```
C^G  ⊆  C^H  ⊆  C
```

で、`C^G` は `C^H` の部分複体である。`i : C^G → C^H` を包含、`T` を `H` の `G` に
おける横断系として

```
N(x) = Σ_{g ∈ T} g . x            (ノルム)
```

とおく。`n = |G:H|` と書く。

`N` が well defined であること: `T` を別の横断系 `T'` に取り替えると `T' = {t h_t}`
（`h_t ∈ H`）で、`x ∈ C^H` だから `h_t x = x`。よって和は変わらない。`N(x) ∈ C^G`
であること: `s ∈ G` に対し `s N(x) = Σ_{g ∈ T} s g x` は横断系 `sT` 上の和で、同じ
値。`N` が鎖写像であること: `d` が `G`-同変だから `d N = N d`。

## 定理

**A（移送）. `C^G` 上で `N i = n · id`、ホモロジーで `N_* i_* = n`.**

証明: `y ∈ C^G` なら `g y = y`（すべての `g`）なので `N(i(y)) = Σ_{g ∈ T} g y =
Σ_{g ∈ T} y = n y`。∎

**系（Sylow 局所化）.** `p` を素数、`H` を Sylow `p` 部分群とすると `p ∤ n`。`Z[1/p]`
で `n` は可逆だから `(1/n) N_*` は `i_*` の左逆になり、`i_*` は分裂単射。したがって

```
H_k(C^G)[1/p]  は  H_k(C^P)[1/p]  の直和因子。
```

`Z[1/p]` で見ているので、これは**自由部分の局所化と `p`-torsion の両方**を含む。
すなわち `H_k(C^G)` の `p`-primary 部分（`Z^b` の `p`-局所化 ＋ `p`-torsion）は
`H_k(C^P)` にそのまま座り、位数も落ちない。

**B（奇数位数なら死んだ軌道は無い）.** `|H|` を奇数とすると `C_p^H` は**すべての**
`p`-胞体軌道の上で自由である。死んだ軌道には stabiliser の元 `k` で
`sign(k, σ) = −1` を満たすものが必要だが、`k` の位数は `|H|` を割るので奇数、
したがって `σ` の頂点上の巡回置換型はすべて奇数長で、各々の符号は `+1`。∎

とくに round 85 が `W(3,3)` や `H(3,4)` で観測した「死んだ軌道」は 2 局所現象
だった。`p = 3, 5` の Sylow 複体には死んだ軌道が 1 つも無い。

**C（包含行列は参照セルで書ける）.** 生きている `G`-軌道 `O` の不変鎖
`x_O = Σ_{c ∈ O} coeff_G(c) c` に対し

```
x_O = Σ_{O' ⊆ O} coeff_G(ref_{O'}) · x_{O'}
```

が厳密に成り立つ（`O'` は `O` に含まれる `H`-軌道、`ref_{O'}` はその参照セル）。
証明: `coeff_G` は `coeff_G(gc) = coeff_G(c) sign(g, c)` を満たすコサイクルで、
`coeff_H(c) = coeff_G(ref_{O'}) coeff_G(c)`（両辺とも参照セルで `1`、同じ伝播規則）。
よって `Σ_{c ∈ O'} coeff_G(c) c = coeff_G(ref_{O'}) Σ_c coeff_H(c) c =
coeff_G(ref_{O'}) x_{O'}`。∎

**C の隠れた仮説.** 上の和は `O` に含まれる `H`-軌道が**すべて生きている**ことを
前提にする（`x_{O'}` が `C^H` の基底ベクトルとして存在しなければならない）。
これは `H ≤ G` から従う: `Stab_H(c) ≤ Stab_G(c)` なので、`Stab_G(c)` の元がすべて
偶なら `Stab_H(c)` の元もすべて偶。対偶をとれば「死んだ `H`-軌道は死んだ `G`-軌道に
入る」。逆向きは成り立たない（`H` が自明なら各胞体は生きた 1 点軌道だが、`G` の軌道は
死にうる）。実装 `inclusion_columns` は死んだ `G`-軌道を像から落とすだけで、
生きた `G`-軌道の中の死んだ `H`-軌道を見つけたら例外を投げる。

したがって `i` は 0/±1 行列で、各列の非零成分は「その `G`-軌道に含まれる `H`-軌道」
の数だけ。軌道和をとる読み方（`Σ_{c ∈ O'} coeff(c)`）は**内積**を与えるだけで、
`|O'| · coeff_G(ref_{O'})` になる。`|O'| = 1`（`H` が自明）のときだけ両者は一致する
ので、この規約は自明でない `H` でしか試験できない。

**D（単調性は無い）.** `i_*(x) = 0` なら `n x = 0`。よって `ker i_*` は `n` で殺される
類だけからなる。逆に `p | n` の素数では `i_*` は単射でなくてよく、実際 **Sylow 複体は
`C^G` がもたない torsion をもつ**（K2115 の測定値）。移送が保証するのは
「全局 → 局所」の向きだけで、`H_*(-^G)` は `G` について単調ではない。

## 何を主張していないか

- `H_k(C^G)` と `H_k(C^P)` が同型だとは主張しない。系は直和因子までで、余核は
  `p`-群に固有の格子障害をもつ。
- `p` 以外の素数については何も言わない。`Δ(W(3,3))` の `Z/3` は Sylow-3 複体に
  座るが、Sylow-2 複体に座ることは系からは出ない。
- `N` を具体的な行列として全列について計算はしていない。系に必要なのは
  `N i = n` の 1 本だけで、`i` は定理 C で明示的に作れる。
- Sylow 複体の torsion が「空間の」torsion だとは主張しない。`C` 自身の `H_*` は
  自由（K2111）なので、出てくる torsion はすべて作用の格子障害である。

## 検証

- `test_transfer.py` の 25 テスト。Sylow 探索は `S_3`（位数 2, 3）、`S_4`（位数 8）、
  `A_4`（位数 4、Klein 四元群）で位数を確認し、位数が `p`-部分を割らない群を棄却する
  証明書を試験する（この判定が無いと位数 48 を 2-群として受理してしまう。実装中に
  実際にそうなった）。
- 定理 C は、包含列を局所基底で**鎖に戻して**元の `x_O` と比較する。参照セルを読まない
  ので、係数が軌道サイズ倍になっていれば落ちる。自明でない `H`（`A_3 ⊂ S_3`、`H = G`）
  を含めないと、自明な `H` では両規約が一致してしまうので試験にならない。
  実際、最初のテストは 4 例すべて `H` が自明で、内積読みと同じ値しか見ていなかった。
  いまは「内積読みは `|O'|` 倍で、確かに異なる」ことも別テストで固定している。
- 定理 A の数値形 `split_check` は、破れを実際に棄却することをテストで確認する
  （ゲートが失敗しえないならゲートではない）。
- `d_H · i = i · d_G` を全列で検査する。ただし `C^G` が正次数に胞体をもたない行では
  この検査は**空回りする**（本 run の 24 Sylow 行のうち 12 行。実際に列を検査できた
  のは `W(3,3)` と `H(3,4)` の 12 行、75 列）。artifact に
  `inclusion_columns_checked` を残して、空回りと検査済みを区別できるようにしてある。
- 継承の補題は `transfer.py` の `check_inclusion_injective_on_orbit_cells` で全
  `H`-軌道について確かめられる（生きた `G`-軌道の中の死んだ `H`-軌道を探す）。ただし
  **driver はこの検査を記録していない**: 全 `H`-軌道を回る費用を測定量に含めないため、
  run では `inclusion_columns` が「生きた `G`-軌道の中の生きた `H`-軌道」だけを見て
  列を作る。補題自体は証明済みで、制御では 4 つの手計算値（5, 7, 3, 1）で固定してある。
  この検査は**部分群性の検査ではない**: `H` が `G` の部分群でないときも、生きた
  `G`-軌道の中の `H`-軌道がすべて生きていれば通ってしまう（`G = ⟨(01)⟩`,
  `H = ⟨(012)⟩` の三角形が反例）。
