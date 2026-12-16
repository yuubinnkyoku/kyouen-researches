---
id: K2486
title: "連結グラフの臨界群で p が割る不変因子の本数は Laplacian の mod p 退化次数から決まる: #{i : p | d_i} = nullity_{F_p}(L) - 1。証明は行和・列和が 0 だから行と列を 1 本ずつ落としても rank_p が変わらない、の 2 行で、Z^n = Z·1 + Λ の分解も「L' が L|_Λ を表す」も使わない（どちらも偽。K_2 で L'=[1]、L|_Λ=[2]）。代数としては標準的な elementary-divisor/rank 関係の mod p の場合で新規ではない"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the number of invariant factors of the critical group divisible by p is the p-nullity of the Laplacian minus one
- the sandpile p-torsion pattern is a mod p spectral invariant
- deleting one row and one column of a Laplacian does not change its p-rank
- do not split Z^n into constants and the sum-zero lattice
- 臨界群の p ねじれ本数は Laplacian の mod p 退化次数
- サンドパイル群の support prime は (k-r)(k-s)n の素因子
relations:
- type: related
  target: K2487
  note: "本項の等式を 9 グラフ × 25 素数で検査し、対応すべてで成立したのが K2487。本項は等式と証明、K2487 は値・等スペクトル対・先行研究の再現"
- type: related
  target: K2480
  note: "対照のための参照。K2480 は『純粋でない複体はホモロジー多様体でない』を定義から落とす。本項も代数だけで落とす種類の命題だが、対象はホモロジーではなく Laplacian の Smith 標準形で、依存関係はない"
artifacts:
- path: research/experiments/w3q-sandpile-20261216/sandpile.py
  role: solver
  note: "snf（最小絶対値ピボット + 決定論的な順列再試行）、det_bareiss、nullity_mod_p、dictionary_scan（本項の等式の検査器）、critical_group。冒頭の docstring に定理と証明、初稿の 2 つの誤りの記録"
- path: research/experiments/w3q-sandpile-20261216/test_sandpile.py
  role: verifier
  note: "35 テスト。等式の一般形（正則でない道 P5 でも nullity_p(L) で成立）と、正則形が非正則グラフで壊れることの両方を固定する"
- path: research/experiments/w3q-sandpile-20261216/output/oc-muse.txt
  role: prose
  note: "証明の 2 つの誤り（分解と L' の同定）と K_2 の反例、Z^n/im L の定義誤り、C_4 の型不一致、先行研究の指摘を含む監査"
---

# 命題

`G` を連結グラフ、`n = |V|`、`L` をその Laplacian、`L'` を `L` から 1 行 1 列除いたもの、
`K = coker(L')` を臨界群（サンドパイル群）、不変因子を `d_1 | ... | d_{n-1}` とする。
**任意の素数 `p`**（`p | n` を含む）で

    #{ i : p | d_i }  =  nullity_{F_p}(L) - 1,

`G` が `k` 正則なら `L = kI - A` なので `= nullity_{F_p}(A - kI) - 1`。

# 証明

1. `L` は行和が 0。よって第 `n` 行は他の行の和の符号反転で、落としても `F_p` 上の rank は
   変わらない。
2. 残った行列は列和が 0。よって第 `n` 列も他の列の和の符号反転で、落としても rank は変わらない。

したがって任意の Laplacian と任意の `p` で `rank_p(L') = rank_p(L)`。一方
`dim_{F_p} K/pK = (n-1) - rank_p(L')` で、この次元は `p` で割れる不変因子の個数に等しい。ゆえに
`# = (n-1) - rank_p(L) = nullity_p(L) - 1`。正則性は最後の書き換えにだけ使う。

連結性は要る。`2K_2` では簡約 Laplacian が特異で `K` は無限群になる（本ラウンドの実装は非連結
グラフを拒否する）。

# 初稿の 2 つの誤り（監査で判明）

- `Z^n = Z·1 + Λ`（`Λ` は和ゼロ格子）と分解した。`Z` 上で偽（指数 `n`）、`p | n` のとき `F_p`
  上でも偽（全 1 ベクトルが `Λ` に入る）。deepseek と muse の両方が指摘。
- 「`L'` は `L` の `Λ` への制限を格子同型の差で表す」と書いた。これも偽。`K_2` で `L'=[1]`、
  `L|_Λ=[2]` となり cokernel が違う。実際 `K = Λ / L(Z^n)` であって `Λ / L(Λ)` ではない。
  muse が反例つきで指摘。

上の 2 行証明はどちらの主張も使わない。**この 2 つの誤りを踏まないことが本項の主要内容**で、
等式そのものは `Z` 上の帳簿付けに過ぎない。

# 新規性について

代数として新規ではない。標準的な elementary-divisor/rank 関係の mod `p` の場合で、
`rank_p(L)` は Ducey らが `e_0` と呼ぶ量そのもの。関連する先行研究は
Lorenzini（Smith normal form and Laplacians, JCTB 2008）と
Brouwer–van Eijl（SRG の隣接行列の p-rank, J. Algebraic Combin. 1 (1992)）。
本項が corpus に対して主張するのは (i) 証明の罠を避けた形で記録すること、(ii) 辞書としての
使い方（p ねじれの「本数」は mod p のスペクトル退化次数で Smith 標準形なしに読める、逆に
valuation は読めない）の 2 点。

# 限界

- 個数だけ。`p^e` の `e` ではない。
- 位数も構造も与えない（位数は Kirchhoff、構造は Smith 標準形）。
- 群作用とは無関係。`K/pK` の `F_p[G]` 加群としての分解は主張しない。
