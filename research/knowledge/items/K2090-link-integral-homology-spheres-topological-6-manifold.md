---
id: K2090
title: "M(W(3,3)) の空でないリンク 37,084 個すべてが（9 型に集約しても同じ）整数係数で球面の homology を持ち torsion はどの素数にも現れない。各リンクは π₁ = 1 なので球面と homotopy 同値であり、次元ごとの分類定理（dim 2 初等・dim 3 Perelman・dim 4 Freedman・dim 5 位相 Poincaré）を経て M(W(3,3)) は閉位相 6 多様体である。これで K2080 の「H₂(1/27) = 0 ならば」という条件と、K2061 以来の p ≤ 97 の留保が同時に消える"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "M(W(3,3)) is a closed topological 6-manifold, unconditionally"
- "every link of M(W(3,3)) is an integral homology sphere with no torsion"
- "the dimension-5 vertex link 1/27 has H_*(L;Z) = Z in degrees 0 and 5"
- "M(W(3,3)) は閉位相 6 多様体"
- "リンクの整数 homology に torsion はない"
relations:
- type: depends_on
  target: K2080
  note: "9 型の census・多重度 37,084・dim ≤ 4 の球面鎖・π₁ = 1。本項はその鎖の dim 5 を埋め、条件付きだった位相多様体性を無条件にする"
- type: depends_on
  target: K2011
  note: "Morse 圧縮複体と、その係数体ごとの Betti。本項は圧縮複体の Smith 標準形をとり、rank ではなく群そのものを読む。K2011 の素数上限は本項のリンクについては解消する"
- type: depends_on
  target: K2010
  note: "圧縮 differential の Schur 符号。本項の SNF はこの differential を入力にする"
- type: related
  target: K2096
  note: "同じ 37,084 リンクを collapse 証明書で PL 球面と判定する版。本項の homotopy 球面性（と χ）はあちらの gate に使われ、あちらは本項の『位相多様体』を『PL 多様体』に上げる"
- type: related
  target: K2061
  note: "9 型の懸垂判定と 2 ≤ p ≤ 97 の 25 素数の torsion scan。本項は素数走査を捨て、同じ 9 型を整数で確定させる"
- type: related
  target: K2033
  note: "M(W(3,3)) の定義（2880 個の 7-cap が生成する部分複体）と f-vector。本項の多重度の総和 37,084 と層別の face 数はこの f-vector に一致する"
- type: related
  target: K2067
  note: "M の単連結性と最上位自己交差。本項で M が位相 6 多様体になると、基本類と Poincaré 双対が M 自身に対して使える"
artifacts:
- path: research/experiments/w33-link-spheres-20261211/sphere.py
  role: solver
  note: "複体の面・coface index・V-path digraph・閉路検出・quota 恒等式 f_d = c_d + p_d + p_{d+1} と quota matching。quota matching は本項の証明には使わない（正整数方向のみで、探索は失敗した）"
- path: research/experiments/w33-link-spheres-20261211/exact.py
  role: solver
  note: "整数行列の Smith 標準形（gcd 消去）と、圧縮複体からの H_p = Z^β + Σ_{d>1} Z/d, β_p = c_p − rank D_p − rank D_{p+1}"
- path: research/experiments/w33-link-spheres-20261211/run.py
  role: solver
  note: "control 8 個と 9 型の代表を圧縮→SNF にかけ、critical vector・f-vector・homology・多重度を artifact に書く"
- path: research/experiments/w33-link-spheres-20261211/output/link-spheres.json
  role: data
  note: "37,084 個すべてを個別に判定し、失敗 0。5/27 は faces 4950・pairs 2096・drops 333・critical (2,29,182,343,195,7)・H₀=H₅=Z。多重度は 10080/8640/5184/2880/6480/360/2880/540/40 で総和 37084、層別の列は f(M) を再現。per-link digest は face を書き下した `face:verdict` の並びの sha256 6cc9b1ea30fcc5147372e5abd4f1c070255a0f6ab4ed37e21f84549031054f2d。sha256 b7221951ecfe8260c96bd3380ccbbb7c8b456a6951f63d271f2187cc827ad5e0"
- path: research/experiments/w33-link-spheres-20261211/test_sphere.py
  role: verifier
  note: "17 tests。SNF の 5 例、閉路検出の正負、Euler 障害（単一 critical cell では 2 球面を証明できない）、torus・∂Δ³・RP²・RP²∨S¹ の整数 homology、5/27 の f-vector と H₀=H₅=Z"
---

## 命題

`M(W(3,3))` の空でないリンク 37,084 個を 1 個ずつ独立に圧縮し、**どれも整数係数で球面の
homology** を持つことを確かめた。9 型（f-vector で 9 類）への集約は表示のためだけで、
f-vector は homology を決めないので主張は 1 個ずつの判定に載せている:

| 型 | dim | 多重度 | faces | critical | `H_*` |
|:--|--:|--:|--:|:--|:--|
| `0/2` | 0 | 10,080 | 2 | (2) | `S⁰` |
| `1/4` | 1 | 8,640 | 8 | (1,1) | `Z`, `Z` |
| `1/5` | 1 | 5,184 | 10 | (1,1) | `Z`, `Z` |
| `2/6` | 2 | 2,880 | 26 | (2,1,1) | `Z`, 0, `Z` |
| `2/8` | 2 | 6,480 | 38 | (2,1,1) | `Z`, 0, `Z` |
| `3/8` | 3 | 360 | 80 | (2,4,3,1) | `Z`, 0, 0, `Z` |
| `3/12` | 3 | 2,880 | 156 | (3,5,4,2) | `Z`, 0, 0, `Z` |
| `4/18` | 4 | 540 | 770 | (3,17,38,23,1) | `Z`, 0, 0, 0, `Z` |
| `5/27` | 5 | 40 | 4,950 | (2,29,182,343,195,7) | `Z`, 0, 0, 0, 0, `Z` |

torsion は 1 つも現れない。型ラベルは `dim/頂点数`（`5/27` が頂点リンク）で、K2080 の
`1/27` は同じ対象を逆順の第 1 座標で書いたもの。多重度の総和は 37,084 = 39,964 − 2,880
（facet のリンクは空）で、層別の列は `f(M) = (40, 540, 3240, 9360, 13824, 10080, 2880)`
を再現する。

homotopy 球面性は次元で場合分けする。dim 0 は 2 点、dim 1 は連結で χ = 0 の 1 次元複体
＝円なので検査で足りる。dim ≥ 2 は K2080 が全リンクで edge-path Tietze により π₁ = 1 を
出しており（本項は再計算せず継承する）、Hurewicz と Whitehead により
**各リンクはその次元の球面と homotopy 同値**である。この段階では分類定理も係数体も
素数上限も使っていない。

なお dim 1 のリンク（`1/4` 8640 個と `1/5` 5184 個）は π₁ = Z であり、「全リンクが
単連結」は成り立たない。上の場合分けはそのためのもの。

homotopy 球面から位相球面への移行は 2 段階で、第 1 段（球面 → 多様体）は書き落とし
やすい。有限単体的複体のすべての頂点リンクが次元 `dim − 1` の位相球面なら、頂点の開星は
そのリンクの開錐なので `R^dim` であり、pseudomanifold の pure 性から閉でもある。よって
次元について上向きの帰納になる: dim 0,1,2 は初等（閉曲面は χ = 2）、dim 3 は位相
3 多様体で π₁ = 1・χ = 0 だから Poincaré、dim 4 は位相 4 多様体で Freedman、dim 5 は
位相 5 多様体で次元 5 の位相 Poincaré、dim 6 が `M` 自身。したがって

> **`M(W(3,3))` は閉位相 6 多様体である。**

## 根拠

- 圧縮: 貪欲 matching を閉路が消えるまで 1 対ずつ落とし（`drops`）、K2011 の
  `boundary_matrices` で Morse differential を作る。5/27 は 4,950 faces → 2,096 pairs →
  758 critical cells、最大のブロックは 343 × 182。実測は全体 280 s で、40 個の頂点
  リンクが約 216 s、残り 37,044 個が合わせて約 64 s。
- 確定: 各 differential の Smith 標準形の不変因子がそのまま torsion を与える
  （`H_p = ker D_p / im D_{p+1}`、torsion は `D_{p+1}` の不変因子から来る）。素数は
  一切走査しない。
- 較正: `RP²` が `H₁ = Z/2`、`RP² ∨ S¹` が `H₁ = Z + Z/2` を返す。`F_p` rank だけの
  手法では `Z` と `Z/2` が区別できず、この control がないと「torsion なし」は何も
  言っていないのと同じになる。Torus `Z²`・∂Δ³・八面体・16-cell・`C₄`・`C₅` も既知値に一致。

## 限界

- 盤面 `M(W(3,3))` 自身と `Δ(W(3,3))` の整数 homology は本項の範囲外。39,964 faces の
  貪欲 matching は K2011 の 1,132 critical cells よりはるかに悪く、`boundary_matrices` が
  280 s で終わらなかった。K2011 の matching を使うのが筋で、素数 11 超の torsion は
  盤面については未決のまま。
- homotopy 同値は同相ではない。位相多様体性は上に列挙した分類定理に依存する。
- **その後の強化**: 各リンクは整数 homology 球面であるだけでなく PL 球面でもあり、
  `M` は combinatorial（したがって PL）6 多様体である（K2096）。あちらは homology を
  経由せず、リンクごとの collapse 証明書だけで結論する。本項の分類定理の鎖は不要に
  なったが、間違っていたわけではない（PL 球面は位相球面である）。
- 9 型への分類は f-vector による表示上のもので、定理は 1 個ずつの判定に載っている。
  表の `critical`・`pairs`・`drops` は各類で最初に処理したリンクの値で、canonical な
  代表ではない。
- per-link digest は `face:verdict` を 1 行ずつ、face を書き下して並べた sha256。
  どの面を判定したかと 37,084 個の verdict は固定するが、37,084 個の matching 自体は
  固定しない。
- 位相多様体性は dim 3/4 のリンクについても上のように帰納で示す必要があり、本項はその
  一段を明記した。dim 5 のリンクだけを見て Freedman を引くのは飛躍だった。
- Smith 標準形は gcd 消去の素朴な実装で、342 × 199 では 6 s だが盤面規模には伸びない。
