---
id: K2112
title: "群作用つき鎖複体の固定部分複体 C^G — 作用は符号つきでなければ部分複体にならず、Q 上では H_*(C^G)=H_*(C)^G。H_*(C) が自由なら C^G の torsion は |G| のみに現れ、キャラクタはそれを見ない"
kind: method
status: active
topics: [verification, geometry]
aliases:
- "the fixed chain complex C^G of a G-complex"
- "the action must be signed: d(g.sigma)=g(d.sigma) makes C^G a subcomplex, the plain permutation of basis vectors does not"
- "H_*(C^G;Q) = H_*(C;Q)^G, so rank H_k(C^G) is the multiplicity of the trivial representation"
- "if H_*(C) is torsion-free then the torsion of H_k(C^G) is |G|-primary, so it survives everything a character can see"
- "C^G is free on the orbits whose stabiliser acts by even permutations"
- 固定部分複体 C^G
- 符号つき作用でないと固定鎖は部分複体にならない
- キャラクタが見ない torsion は C^G に落ちる
relations:
- type: depends_on
  target: K2110
  note: "C^G の崩壊は round 84 の単位ピボット崩壊をそのまま使う。本項は複体を作るところまでで、崩壊の正しさは K2110 の定理に依存する"
- type: related
  target: K2101
  note: "round 82 は固定単体の個数からキャラクタを出した。本項の rank H_k(C^G) は同じ「自明表現の重複度」をキャラクタ無しで与える。round 82 の値を書き換えるのではなく、独立な第 2 の計算法として使う"
- type: related
  target: K2111
  note: "round 84 が 8 複体すべての H_*(C) を自由と決めた。本項の B はその自由性をそのまま使い、C^G の torsion を |G| に押し込む"
- type: related
  target: K2113
  note: "本項の方法で得た測定値が K2113。方法を先に固定し、結果を別項目に置く"
artifacts:
- path: research/experiments/w3q-invariant-lattice-20261211/invariant.py
  role: solver
  note: "軌道分解（符号つき・係数伝播とモノドロミーの整合検査）、不変微分 d^G の組み立て、C^G の崩壊、H_*(C^G) の読み出し。列ごとに「d が不変である」ことを生成元で検査する（verify_limit でサンプルに落とせるが、その場合は検査数を artifact に残す）"
- path: research/experiments/w3q-invariant-lattice-20261211/run.py
  role: solver
  note: "4 盤 8 複体を回し、次数ごとの軌道数が round 82 の固定面個数の Burnside 平均と一致すること、rank H_k(C^G) <= 公開 Betti 数、torsion の素数が |G| を割ること、正次数の自明重複度の和が round 82 の trivial_multiplicity と一致することをゲートにする"
- path: research/experiments/w3q-invariant-lattice-20261211/test_invariant.py
  role: verifier
  note: "38 テスト。符号の向き（三角形の互換・3-cycle・辺の互換・頂点は符号を持たない）、軌道の分割と死んだ軌道、7 つの制御、不変鎖の判定、Z/3 の証人を Smith 標準形を使わず 2x2 の整数解で検査"
- path: research/experiments/w3q-invariant-lattice-20261211/output/invariant.json
  role: data
  note: "8 複体の軌道数・生存/死滅軌道・survivor・H_*(C^G)・torsion・torsion の証人（不変微分そのもの）・公開 artifact の sha256。digest は自身（digest と elapsed_seconds を除く）の sha256 で、2 回の実行で一致する"
---

## 設定

`K` を有限単体的複体、`G` を `K` に単体的に作用する有限群とする。`C_p = Z[K_p]` を
`p`-単体の自由加群、`d` を境界とする。

**作用は符号つきでとる。** 単体 `σ` の頂点を `v_0 < ... < v_p` と書いたとき

```
g . σ = sign(g, σ) · (gσ),     sign(g, σ) = (g v_0, ..., g v_p) を並べ替える置換の符号
```

とする。このとき `g` は鎖写像で `d(gσ) = g(dσ)`、したがって不変鎖のなす部分加群

```
C_p^G = { x ∈ C_p : g x = x  (∀g ∈ G) }
```

は部分複体になる。

**符号を落とすと部分複体にならない。** 基底ベクトルの単なる置換として作用させると、
`d` は不変鎖を「符号を除いて不変」な鎖に送る。最小の反例は両端を入れ替える 1 本の辺で、
`C_1^G = Z⟨e⟩` なのに `d e = b − a` は不変でない。round 82 の監査で
`W(3,3)` の augmentation キャラクタが符号なしの固定セル数から作られていた問題は、
この区別の裏返しである。

## 定理

**A（Q 上では固定部分がそのまま残る）.** `A_k = (1/|G|) Σ_g g` は鎖写像で、
`C_k^G` 上で恒等。よって `C ⊗ Q = (C^G ⊗ Q) ⊕ ker A` に鎖複体として分解し、

```
H_k(C^G; Q) = H_k(C; Q)^G,      rank H_k(C^G) = ⟨χ_k, triv⟩.
```

右辺は自明表現の重複度である。すなわち `C^G` はキャラクタ表を使わずに自明重複度を
与える。

**B（torsion は |G| のみ）.** `|G|` を可逆にすると A の分解がそのまま成り立つから
`H_k(C^G)[1/|G|]` は `H_k(C)[1/|G|]` に埋め込む。`H_k(C)` が自由なら（round 84 が
8 複体すべてでそう決めた）`H_k(C^G)` の torsion は `|G|` を法として消える。
有限アーベル群が `|G|` の外で消えるなら `|G|`-primary である。

**C（どの軌道が残るか）.** `C_p^G` は、胞体の stabiliser が偶置換で作用する軌道の上で
自由、それ以外の軌道の上で 0。実際、軌道 `O` 上の不変鎖を `x = Σ c_σ σ` とすると
`c_{gσ} = sign(g, σ) c_σ` で、`g` が `σ` を固定するとき `c_σ = sign(g, σ) c_σ`。
よって符号 −1 の stabiliser 元があれば `c_σ = 0`、無ければ参照セルの係数を 1 に
正規化して一意に定まる。軌道の探索中に同じ胞体が逆符号で到達されたら、その軌道の
不変鎖は 0 である。

## 計算法

1. 各次数で胞体をビットマスクとして `G` の生成元で軌道分解する。同時に各軌道の
   不変鎖の係数を伝播させ（`c_{gσ} = sign(g,σ) c_σ`）、矛盾したら軌道を死滅させる。
2. 不変微分 `d^G` を組む。読み違えは 2 か所で捕まる。組み直しゲート（抽出した係数から
   `d(x_O)` を作り直して実物と比べる）と、`sphere_tet_z3` / `cone_z3` の制御
   （読み違えると 0 次に `Z/3` が出る）。`d(x_O)` は不変なので、目標軌道 `O'` の係数は **参照セル（軌道を開いたセル）の
   係数** で読む。軌道和 `Σ_{c∈O'} c` の係数で読むのは誤り。両者が一致するのは
   `Σ_{c∈O'} coeff(c) = 1` のときで、符号が混じっていても一致しうるし、
   すべて +1 でも一致しないことがある（中空四面体の頂点軌道がその例）。
3. `C^G` を K2110 の単位ピボット崩壊で潰し、残った微分から `H_*(C^G)` を読む。
   崩壊前後で `d² = 0`、`rank H_k(C^G) ≤ β_k`、生存/死滅の判定が 2 通りで一致することを
   ゲートにする。Euler 数の一致は `β` の定義から自動で、失敗しえないので**証拠では
   ない**（記録はする）。
4. torsion が出た次数では、その原因になった不変微分 `d^G_{k+1}` をそのまま artifact に
   残す。読む側がコードを追わずに検算できるようにするため。

## 検算

- **軌道数**は次数ごとに round 82 の固定面個数から Burnside 平均
  `(1/|G|) Σ_g F_g(d+1)` で再計算し、一致を要求する。8 行すべてで一致した。
- **生存/死滅の判定**を 2 通りで行う。生成元に沿った係数伝播（`orbit_structure`）と、
  軌道の参照セルに対する stabiliser の偶奇（全群の元を試す）。仮定も算法も違うので、
  一致は言い換えではなく検査になる。8 行すべてで一致した。
- **torsion の証人**は Smith 標準形を使わずに検算できる。`Δ(W(3,3))` の `Z/3` は
  2x2 の整数解（`(1,0)` は像に入る、`3·(0,1)` も像に入る、`(0,1)` は入らない）で
  完全に決まる。テストはこの 3 点を独立に確かめる。

## 限界

- `C^G` は `H_*(C)` の関数ではない。鎖レベルの作用つき複体 `(C, G)` の関数である。
  次数によっては `H_k(C) = 0` でも `H_k(C^G) ≠ 0` になる（K2113 の `Δ(W(3,3))`）。
- B は「torsion が `|G|` にしか現れない」ことしか言わない。どの素数が出るかは
  複体ごとに計算するしかない。
- 有理ホモロジーの重複度は A で決まるが、整数格子そのもの（同じ指標をもつ別の格子との
  区別）は A では決まらない。
- 崩壊は順序依存なので、`C^G` の survivor は一意ではない。ホモロジーだけが不変量である。
