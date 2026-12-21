---
id: K2495
title: "共線複体 Λ の整ホモロジーは次数 0 の Z と次数 1 の Z^{s²t²} だけで torsion なし、明示的な崩壊で Λ ≃ ⋁_{s²t²} S¹（5 盤 + W(3,q) q=2,3,5）。双対盤の共線複体とは nerve が面ごとに一致してホモトピー同値（dim 2 と dim 4 の間でも成立）、よって Λ のホモトピー型は GQ を復元しない"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the integral homology of the collinearity complex
- the collinearity complex collapses to a graph
- b1 equals s squared t squared
- homotopy type of the collinearity complex is a wedge of circles
- the collinearity complex of a quadrangle and of its dual are homotopy equivalent
- the collinearity complex does not determine the generalized quadrangle
- 共線複体の整ホモロジー
- 共線複体はグラフに崩壊する
- 共線複体のホモトピー型は円周の楔
- 双対盤とのホモトピー同値
- 共線複体は GQ を復元しない
relations:
- type: depends_on
  target: K2494
  note: "面の数え上げ（f_k = L·C(s+1,k+1)）、χ = (st+1)(1−st)、リンクの形、Dowker 双対性は K2494。本項はその上の数値と崩壊の証明書"
- type: related
  target: K1827
  note: "α と最大 cap の census。本項の較正は同じ adj から作った Δ の面数 191・2,763・40,054・102,125（round 111）と χ 11・27・−86・365（K1900）の再現で、α は使っていない"
- type: related
  target: K1971
  note: "Q(4,3) の cap の census（α = 10、サイズ 10 の cap が 36 個）。本項は W(3,3) と Q(4,3) が同型でないことの根拠としてこれを引用する（W(3,3) の α は 7 なので ovoid を持たない）"
- type: related
  target: K2489
  note: "W(3,3) と Q(4,3) は同スペクトルな SRG で、critical group（sandpile）も |K| が一致する。本項の Λ も両者で同値になる。等スペクトル対を分離する不変量が今のところ 2-部分だけ、という事情の別の現れ"
- type: related
  target: K2476
  note: "Δ 側のリンクは無関係なグラフの cap 複体で、局所構造に公理の制約がない。本項の Λ は局所構造が完全に決まる。この対比が本項の動機"
artifacts:
- path: research/experiments/w3q-collinearity-complex-20261216/output/line.json
  role: data
  note: "5 盤 + 族 4 盤の全数値、134 ゲート（0 失敗）、対照実験。canonical JSON で 2 回 byte 一致、sha256 ad9447bfd381d65f8a11f506e9954893f5237108164193779a6cf47c5dadb267"
- path: research/experiments/w3q-collinearity-complex-20261216/collinearity.py
  role: solver
  note: "線の列挙、Λ、リンク、pencil/nerve、双対盤、χ、崩壊、F_q の symplectic form からの W(3,q) 再構成。整ホモロジーは corpus の Smith 実装（integral.py）を再利用"
- path: research/experiments/w3q-collinearity-complex-20261216/run.py
  role: verifier
  note: "134 ゲートの駆動。予測値を (s,t) から独立に作り、測定値と並べて記録する（予測で測定値を置き換えない）"
- path: research/experiments/w3q-collinearity-complex-20261216/test_collinearity.py
  role: verifier
  note: "26 テスト。GQ(1,1) の手構成、Dowker の仮定の機械確認、双対が線形でない玩具での同定の破れ、symplectic 再構成との一致、崩壊と χ の保存"
- path: research/experiments/w3q-collinearity-complex-20261216/mutate.py
  role: verifier
  note: "13 変異。12 捕捉・0 生存・1 等価（pure を強制的に True にする変異は、4 盤すべてが pure なので等価）。子プロセスに 120 秒の上限を置き、壊れた幾何でクリーク列挙が爆発する 3 変異は timeout として捕捉に数える"
- path: research/experiments/w3q-collinearity-complex-20261216/mutation.json
  role: data
  note: "各変異の判定と、落ちたテスト名"
- path: research/experiments/w3q-collinearity-complex-20261216/brief.md
  role: proof
  note: "外部監査ブリーフ（A1–A7 と数表）。subagent（文献 + 証明）と opencode 2 本に投げた"
- path: research/experiments/w3q-collinearity-complex-20261216/output/oc-muse.txt
  role: log
  note: "muse-ember-1.1-free の判定。A1–A7 すべて OK、3 つの注意（W(3,7) は χ からの外挿・崩壊は証明書が要る・Q(4,3) の 36 個の 10-cap は計算前提）"
- path: research/experiments/w3q-collinearity-complex-20261216/output/oc-deepseek.txt
  role: log
  note: "deepseek-v4.1-flash-free は予算内に判定を書かなかった（バナーだけ）。レビューではなく実行記録"
---
## 測定

`Λ` の完全な数値（`(s,t)` は盤の位数、`L = (t+1)(st+1)`）。

| 盤 | (s,t) | 点 | 線 | dim Λ | f-vector | χ | b₁ = 1−χ | 整ホモロジー |
|---|---|---|---|---|---|---|---|---|
| doily | (2,2) | 15 | 15 | 2 | [15, 45, 15] | −15 | 16 | 厳密 |
| GQ(2,4) | (2,4) | 27 | 45 | 2 | [27, 135, 45] | −63 | 64 | 厳密 |
| W(3,3) | (3,3) | 40 | 40 | 3 | [40, 240, 160, 40] | −80 | 81 | 厳密 |
| H(3,4) | (4,2) | 45 | 27 | 4 | [45, 270, 270, 135, 27] | −63 | 64 | 厳密 |
| W(3,4) | (4,4) | 85 | 85 | 4 | [85, 850, 850, 425, 85] | −255 | 256 | `F_2` |
| W(3,2) | (2,2) | 15 | 15 | 2 | [15, 45, 15] | −15 | 16 | 厳密 |
| W(3,3) | (3,3) | 40 | 40 | 3 | [40, 240, 160, 40] | −80 | 81 | 厳密 |
| W(3,5) | (5,5) | 156 | 156 | 5 | [156, 2340, 3120, 2340, 936, 156] | −624 | 625 | `F_2` |
| W(3,7) | (7,7) | 400 | 400 | 7 | [400, 11200, 22400, 28000, 22400, 11200, 3200, 400] | −2400 | 2401 | χ のみ |

下 4 行は `W(3,q)` を `F_q` の symplectic form から組み直したもので、corpus の盤モジュールを
使っていない。`W(3,2)` は doily、`W(3,3)` は corpus の `W(3,3)` と f-vector・χ・`F_2` Betti・
**厳密ホモロジーまで一致**する（交差構成のゲート）。`q = 4` は素体でないので族には入れず、
corpus の盤（`F_4` で構成済み）を使った。

**(1) ホモロジー.** 厳密に測った 4 盤すべてで

    H_0(Λ) = Z,  H_1(Λ) = Z^{s²t²},  H_k(Λ) = 0 (k ≥ 2),  torsion なし

`s²t² = 16, 64, 81, 64` は `1 − χ` と一致し、`K2494` の χ 公式から
`1 − (st+1)(1−st) = s²t²` が出る。`W(3,4)`・`W(3,5)` は `F_2` で
`[1,256,0,0,0,0]`・`[1,625,0,0,0,0]`、`W(3,7)` は面数 102,400 で `F_2` も予算外なので
χ だけ（`b₁ = 2401` は公式から）。

**(2) 崩壊（ホモトピー型）.** 単体的崩壊はホモトピー型を保つ。欲張り崩壊を回すと
5 盤すべて + `W(3,2)`, `W(3,3)`, `W(3,5)` で **次元 1 で止まる**:

| 盤 | 崩壊後の f | 辺 − 点 + 1 |
|---|---|---|
| doily | [15, 30] | 16 |
| GQ(2,4) | [27, 90] | 64 |
| W(3,3) | [40, 120] | 81 |
| H(3,4) | [45, 108] | 64 |
| W(3,4) | [85, 340] | 256 |
| W(3,5) | [156, 780] | 625 |

連結グラフは `b₁` 本の円周の楔と同値なので、これら 8 盤で

    Λ ≃ ⋁_{s²t²} S¹

が**証明**される（ホモロジーより強い）。証明書は最終の数え上げではなく、盤ごとに
「崩壊後の複体が入力の**部分複体**であること・χ が保存されること・次元が 1 以下で
連結であること」を記録している（`H(3,4)` では 747 面のうち 594 面を落とし、頂点 45・辺 108、
χ は両側で −63）。一般の `(s,t)` での崩壊は未証明（`K2494` の未解決）。
`W(3,7)` だけは面数 102,400 で崩壊も `F_2` 消去も予算外なので、`b₁ = 2401` は
χ 公式からの**外挿**であり、測定ではない。

**(3) 双対性.** 5 盤すべてで nerve と双対盤の共線複体が**面ごとに一致**した（ホモロジーでは
なく複体の等式）。帰結として

- `Λ(GQ(2,4))`（dim 2、27 点 45 線）と `Λ(H(3,4))`（dim 4、45 点 27 線）は次元を上げる
  ホモトピー同値で、両方 `Z ⊕ Z^{64}`。
- `Λ(W(3,3))` と `Λ(Q(4,3))`（dim 3 同士、40 点 40 線）は `Z ⊕ Z^{81}` で一致。

**(4) ホモトピー型は GQ を復元しない.** `W(3,3)` と `Q(4,3)` は位数 `(3,3)` の相異なる GQ で
（`Q(4,3)` は α = 10 でサイズ 10 の cap を 36 個持つ `K1971`、`W(3,3)` の α は 7 で ovoid を
持たない）、共線複体はホモトピー同値である。1 骨格がグラフを決めるので
`Aut(Λ) = Aut(Γ)`、つまり複体は盤を復元するが、**ホモトピー型は復元しない**。
`K2489` の等スペクトル対を分離したのは critical group の 2-部分だけで、共線複体も分離しない。

**(5) Δ との対比（同じグラフ、較正を兼ねる）.** 同じ `adj` から作った cap 複体は
面数 191・2,763・40,054・102,125、χ 11・27・−86・365 で、公表値（`K2476`/`K1900`）と一致した。
`Λ` の面数は 75・207・480・747 で、`Δ` の 1/2.5（doily）から 1/137（H(3,4)) まで小さい。
`W(3,4)` では `Λ` が 2,295 面、`Δ` が 2,493,484 面で、`Δ` が予算外の盤でも `Λ` は厳密に扱える。

## 検証

- ゲート 134 個、失敗 0。予測値（`(s,t)` だけから出る点・線・f-vector・χ・リンク・b₁）と
  測定値を並べて記録し、一致を判定している。
- 対照: 線を 1 本落とすと、その線上の点のリンクは `t+1` 個ではなく `t` 個の成分になり、
  リンク予測が**落ちる**（doily で 3 → 2）。ゲートが空でないことの確認。
- 監査（opencode 2 本）: `muse-ember-1.1-free` は A1–A7 すべて OK とし、3 点を指摘した。
  (i) `W(3,7)` の `b₁` は χ からの外挿（本項はそのように明記した）、(ii) 崩壊は最終の
  数え上げではなく証明書が要る（本項は部分複体・χ 保存・次元・連結性を記録するようにした）、
  (iii) `Q(4,3)` の 36 個の 10-cap は計算前提（`K1971`）で、`W(3,3)` と `Q(4,3)` の非同型は
  奇 `q` では独立に標準。`deepseek-v4.1-flash-free` は予算内に判定を書かなかったので
  レビューではなく実行記録として残す。
- 先行調査: これら 5 盤の共線複体の整ホモロジー・torsion は公表が見つからなかった。
  最も近いのは arXiv:2508.05871 §6（`GQ(3,3)` = `W(3,3)` の点グラフのスペクトル）だが、
  ホモロジーは述べていない。`Dowker` 双対性・`ω`-clique-regular・Reisner/Björner は
  それぞれ `K2494` で先行として明記した。

## 未解決

- 一般 `(s,t)` での「`Λ` はグラフに崩壊する」。8 盤の証明書はあるが全称ではない。
- `W(3,7)` のホモロジー（面数 102,400 で `F_2` の消去も予算外）。
- `Λ` のホモトピー型が同じで GQ が異なる組の分類（`W(3,3)`/`Q(4,3)` 以外）。
