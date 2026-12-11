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
  note: "8 複体 × 2 スケジュールの survivor・キャンセル数・残った微分そのもの（residual）・不変因子・rank・Euler・d²。ゲートは True リテラルではなく測定値（d2_max・euler_mismatch_max・min_beta・torsion_count・minimal_against_published・boards_with_zero_differential）で、失敗すれば artifact は書かれない。内部 digest は c2dfba45c3a4b7fb488f22cf470a53d92383d98774c44beb800c025924b4b10b（2 回の実行で byte 一致）。これは artifact 自身のハッシュで、ファイルの sha256 ではない"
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
`p`-セルは `c` だけである。

- `ker d_p`: `x = x' + k·c` が閉鎖なら `d(x)` の `r` 成分は `k·a`、`a` は単元だから
  `k = 0`。よって `ker d_p ⊆ C_p' := C_p / Z·c` で、逆向きは明らか。
- `im d_{p+1}`: `(p+1)`-セル `w` に対し `d(w) = Σ x_j cell_j` と書くと、`d(d(w)) = 0` の
  `r` 成分は `a·x_c + Σ_{c2≠c} b_{c2}·x_{c2}`。掃き出しの後は `b_{c2} = 0` なので
  `a·x_c = 0`、すなわち `x_c = 0`。よって `im d_{p+1} ⊆ C_p'` で、像は変わらない。
- 以上から `H_p(C') = ker d_p / im d_{p+1} = H_p(C)`。
- `H_{p-1}`: `C_{p-1}` を `Z·r` で割る操作である。`z ∈ ker d_{p-1}` が `r` 成分 `k` を持つ
  とき、`z' := z − (k/a)·d(c)` は `d(z') = d(z) − (k/a)·d(d(c)) = 0` で、`d(c) = a·r + b`
  （`b` は `r` を含まない）だから `z'` の `r` 成分は `k − (k/a)·a = 0`。よって `z'` は
  消えた生成元を使わない閉鎖で `z − z' = (k/a)·d(c) ∈ im d_p`、つまり
  `ker d_{p-1} → ker d'_{p-1}` は全射。`im d_{p-1}` は `d(c)` の分だけ増えるが `r` 成分は
  `a` 単元で吸収される。ゆえに `H_{p-1} ≅ H'_{p-1}`。
- `H_{p-2}`: `d² = 0` を `c` に使うと `a·d(r) + d(b) = 0`、すなわち `d(r) = −a^{-1}·d(b)` で
  `b` は残った `(p-1)`-セルの組合せ。だから列 `r` を `D_{p-1}` から落としても像は変わらない。
- 触っていないのは `D_q` (`q ∉ {p-1, p, p+1}`) だけである。落とすのは列 `r`（`D_{p-1}`）と
  行 `c`（`D_{p+1}`）で、後者は新基底で零になるので捨ててよい。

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

零微分まで落ちれば torsion が無いことは**証明**になる（片方向）。survivor が残った
ことは torsion の存在の証明ではない。だから「決定手続き」と言えるのは零微分に到達した
ときだけで、停止しなかった場合は何も言わない。実装は行の**すべての列**を試して単元を
探すので、「単元のピボットが残っていない」という停止条件はコードについても正しい
（round 84 の監査で、最小番号の列だけを見ていた版が単元を見落とすと指摘され、修正した）。

round 65/83 は完全 Morse 証明書を探し、round 66/78 は圧縮複体の Smith 標準形を取った。
本項では matching も acyclicity も経路重みも要らず、残った行列が小さければ SNF で終わる
（8 複体では残らなかったので SNF は一度も走らない）。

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
4. 監査で見つかった 3 点。 (a) 上の `H_{p-1}` の議論が proof から抜けていた（本項で補った）。
   (b) ピボット選択が行の最小番号の列しか見ておらず、単元を見落としていた（修正済み）。
   (c) 「残った行列はすべて artifact に置く」と書きながら不変因子しか置いていなかった
   （residual を追加）。
