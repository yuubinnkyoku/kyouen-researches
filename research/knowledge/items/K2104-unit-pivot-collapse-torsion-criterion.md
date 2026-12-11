---
id: K2104
title: "鎖複体の単位ピボット崩壊 — 境界行列の ±1 成分はいつでも消せて、全セルを吸収した残りが零微分なら H_p = Z^{c_p} で torsion は無い。証明書の探索も経路重みも Smith 標準形も要らない"
kind: method
status: active
topics: [verification, geometry]
aliases:
- "unit-pivot elementary collapse of a chain complex"
- "a +-1 entry of a boundary matrix can always be cancelled: d^2 = 0 forces the discarded coefficient to vanish"
- "if the collapse absorbs every cell then the homology is free and there is no torsion"
- "Morse matching search replaced by a decision procedure for torsion-freeness"
- 単位ピボット崩壊
- 零微分 survivor は torsion なしの証明
relations:
- type: depends_on
  target: K1990
  note: "対・critical cell・Morse 複体・acyclicity という語彙は round 65 のものをそのまま使う。本項の増分は、その語彙を捨てて鎖複体の初等変形だけで同じ圧縮ができるという言い換えと、torsion 判定が決定手続きになること"
- type: related
  target: K2091
  note: "同じ整数ホモロジーを Morse 圧縮 + Smith 標準形で読む方式。本項は圧縮と対角化を 1 つの操作に統合する。K2091 の SNF は残った小行列にだけ必要で、本項では 8 複体すべてで不要になった"
- type: related
  target: K2103
  note: "round 83 は完全 Morse 証明書をマッチング探索に還元した。本項の崩壊はその上位集合で、完全証明書が無くても零微分まで到達しうる。逆に本項はホモトピー型を与えない（K2102 の楔の主張は本項からは出ない）"
- type: related
  target: K1899
  note: "盤の複体（Δ と M）・単一サイズ trapping・相対複体の消滅は K1899 の設定をそのまま使う。本項は複体の構成には触れない"
artifacts:
- path: research/experiments/w3q-effective-homology-20261211/effective.py
  role: solver
  note: "疎な鎖複体（列 dict、行→列の occurrence 集合）、単位ピボットの掃き出しと削除、掃き出しごとに『捨てる係数が 0 である』ことを計算して検査するゲート、残った微分の rank と不変因子。入力の境界表は深いコピーで受け取る"
- path: research/experiments/w3q-effective-homology-20261211/output/effective.json
  role: data
  note: "8 複体 × 2 スケジュールの survivor・critical 数・不変因子・rank・Euler・d² ゲート。sha256 5796fa87c1447f21d0da131125db73089a02808e263b3a3300a7350a8563206d（2 回の実行で byte 一致）"
- path: research/experiments/w3q-effective-homology-20261211/test_effective.py
  role: verifier
  note: "28 テスト。RP² が Z/2 を保つこと、錐が [1,0,0,0] に落ちること、3×3 格子トーラスが [1,2,1] になること、抽象鎖複体の Z/3 と Klein 模型、非単位ピボットの拒否、coface を持つセルをピボットにしてよいこと、入力が書き換わらないこと、不変因子の既知行列、8 盤の値と artifact の一致"
- path: research/experiments/w3q-effective-homology-20261211/run.py
  role: solver
  note: "4 盤 8 複体を 2 つのスケジュール（次数 top-down / bottom-up）で崩壊させ、ホモロジー一致・d²・Euler・負の Betti・torsion の各ゲートを通し、round 78 と round 66 の公開 artifact を実行時に読んで照合する"
---

## 設定

`C` を有限生成自由加群の鎖複体とし、境界行列 `D_p : C_p → C_{p-1}` が `d² = 0` を満たすとする。

> **定理（単位ピボット崩壊）.** `D_p` の成分 `(行 r, 列 c)` が `a = ±1` だとする。
> 行 `r` を持つ他のすべての列 `c2`（係数 `b`）を `cell_{c2} ← cell_{c2} − (b/a)·cell_c`
> で置き換え（`C_p` の基底変換）、その後で生成元 `r` と `c` を削除する。
> この操作は `H_*` を変えない。

**証明.** 基底変換は `C_p` の同型なので何も動かない。したがって以後、`r` を境界に持つ
`p`-セルは `c` だけである。`(p+1)`-セル `w` に対し `d(w) = Σ x_j cell_j` と書くと、
`d(d(w))` の `r` 成分は `a·x_c` に `b·x_{c2}` の項を加えたものだが、掃き出しの後は
`x_{c2}` の係数 `b` がすべて 0 なので `a·x_c = 0`、`a` は単元だから `x_c = 0`。
よって `im d_{p+1} ⊆ C_p' := C_p / Z·c` であり、`ker d_p` も `x = x' + k·c` の `r` 成分
`k·a` から `k = 0` が出るので `C_p'` の中で同じ部分群として記述できる。両者から
`H_p` は変わらない。`H_{p-1}` は `d² = 0` を `c` に適用した `a·d(r) + d(b) = 0` から
`d(r) ∈ im d_{p-1}|_{C_{p-1}'}` が出るので、生成元 `r` を落としても像は変わらない。
（残る次数の行列は触っていない。）

要点は 2 つ。

- 削除する `c` が上の微分に持つ係数は **`d² = 0` が強制的に 0 にする**。
  だから `D_{p+1}` を書き換えずに行 `c` を捨ててよい。
- 本当に効く仮定は **`a` が単元**であることだけ。`Z` 上で 2 は逆を持たず、
  torsion はまさにそこに住む。

## 判定基準

崩壊を「単元のピボットが無くなるまで」繰り返すと、残った微分はすべて 0 か
絶対値 2 以上の成分だけになる。

> **系.** 崩壊が全セルを吸収すれば、残った微分はすべて 0 で `H_p = Z^{c_p}`。
> torsion は無い。

これは探索ではなく決定手続きである。round 65/83 は完全 Morse 証明書を探し、
round 66/78 は圧縮複体の Smith 標準形を取った。本項では matching も acyclicity も
経路重みも要らず、残った行列が小さければ SNF で終わる（残らなければ SNF も不要）。

## 何を与えないか

- ホモトピー型は与えない。`M(GQ(2,4)) ≃ ⋁₁₉₀S³`（K2102）は本項からは出ない。
- 崩壊は順序依存で、残セルが多いことは「これ以上還元できない」証明ではない。
  残った行列はすべて artifact に置く。
- 逆に、残セルが `β` に一致しても、それは*そのスケジュール*が吸収したという
  主張であって、複体の位相的な単純性の主張ではない。

## この round で踏んだ誤り

1. 最初の実装は「行 `r` を共有するすべての列が maximal（coface を持たない）」という
   十分条件を余分に要求していた。証明を書き直すと不要である。
2. 制限版と無制限版が食い違って見えたのは、テストハーネスが同じ境界表を 2 回の
   実行で共有したまま書き換えていたため（`Chain` の浅いコピー）。食い違いは
   制限のせいではなく別名参照のせいだった。深いコピーと
   `test_the_input_columns_are_not_mutated` はこの事故の産物。
3. `D_{p+1}` を書き換えないので、保存されている `c` 行は「古い基底での値」である。
   これを「空でなければ不正」と検査した版は誤り（新基底では 0）。正しいゲートは
   **捨てる係数を毎回計算して 0 を確かめる**ことで、いまはそうしている。
