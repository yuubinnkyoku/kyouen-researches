---
id: K2480
title: "極大面のサイズが 2 種類ある複体は Z ホモロジー多様体ではどの次元でもない（純粋性は定義から出る）— よって Δ の非多様体性は K2479 の欠陥の系で、K2476 のリンク census は Δ 側には不要だった。4 盤すべてで欠陥ファセットが定義を破り、上端ファセットでは破らないという対照つき"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- a complex with two facet sizes is a homology manifold of no dimension
- homology manifolds are pure
- the non-manifoldness of the cap complex follows from impurity
- 不純な複体はホモロジー多様体でない
- 純粋性は定義から出る
relations:
- type: depends_on
  target: K2479
  note: "欠陥 cap（最大でない極大 cap）の存在を K2479 が 4 盤すべてで計算している。本項はその存在だけを使い、個数もサイズも使わない"
- type: related
  target: K2476
  note: "K2476 は Δ 側の判定を 4 盤すべてでリンクごとに census して下した。本項の系はその判定を欠陥 1 個の存在から結論する。リンク census は M 側の判定（M が多様体なのは W(3,3) だけ）には依然必要で、本項はそれを否定しない"
- type: related
  target: K2034
  note: "K2034 は M の必要条件 β_d = 1, β_i = β_{d-i} で判定した。本項の論法は必要条件ではなく定義そのものを使う点が違う"
- type: related
  target: K2011
  note: "Δ の整ホモロジー（doily [1,0,10,0,0] など）。純粋でない複体の Betti 数は多様体のそれと読めないという注意のために引く"
artifacts:
- path: research/experiments/w3q-defect-spectrum-20261216/defect.py
  role: solver
  note: "proper_facets（極大面を包含で判定）、manifold_failure（定義の破れを証人として返す）、max_independent（alpha の独立検証）を含むドライバ"
- path: research/experiments/w3q-defect-spectrum-20261216/output/defect-spectrum.json
  role: data
  note: "4 盤の極大面サイズ・欠陥・impurity_at_defect・control_at_top_facet。canonical JSON、時刻を含めず 2 回連続実行で byte 一致"
- path: research/experiments/w3q-defect-spectrum-20261216/test_defect.py
  role: verifier
  note: "38 テスト。不純の証人が contradiction 真、上端ファセットの対照が偽、純粋な 7 点上の複体が偽、という 3 方向を固定する"
- path: research/experiments/w3q-defect-spectrum-20261216/mutate.py
  role: verifier
  note: "15 種の mutation。contradiction を偽に固定する変異と required_degree を 1 ずらす変異が落ちることを確認"
- path: research/experiments/w3q-defect-spectrum-20261216/README.md
  role: proof
  note: "証明と 4 盤の表、限界"
---

# 命題（純粋性）

`X` を有限単体複体、`d = dim X`（極大面の最大サイズ − 1）とする。`X` が閉じた
`Z` ホモロジー `d` 多様体であるとは、空でない各面 `sigma` で

    H~_i(lk_X sigma) = 0  (i < d-1-|sigma|),   H~_{d-1-|sigma|}(lk_X sigma) = Z

となること。このとき `X` の極大面はすべてサイズ `d+1` である。

**証明.** `sigma` をサイズ `s+1 < d+1` の極大面とする。極大だから `lk_X sigma` は空で、
その被約ホモロジーはすべて消える。一方 `d-1-|sigma| = d-s-1 >= 0` なので定義は
`H~_{d-s-1}(lk sigma) = Z` を要求し、`0 = Z` で矛盾。∎

これは「ホモロジー多様体は純粋」という folklore の言い換えで、新しい定理ではない。
本項の内容は**この系をこの corpus に入れること**にある。

# 系（Δ 側の判定は欠陥だけで決まる）

`Delta` が極大面を 2 種類のサイズで持てば、`Delta` はどの次元の `Z` ホモロジー多様体でも
ない。K2479 は 4 盤すべてで「最大でない極大 cap」の存在を計算しており、極大 cap は
`Delta` の極大面だから、**`Delta` が 4 盤すべてで多様体でないことは欠陥 1 個の存在から
出る**。K2476 が Δ 側に費やしたリンク census（doily の頂点リンク `H~_1 = Z^3`、
`GQ(2,4)` の `H~_3 = Z^9`、mod 2 での `W(3,3)`・`H(3,4)` の数値）は、この判定には
不要だった。M 側の判定（M が多様体なのは `W(3,3)` だけ）は `M` が flag でないので
リンク還元が効かず、依然として census を要る。本項はそちらを否定しない。

# 4 盤の計算

`d = dim Delta` は最大ファセットサイズ − 1。欠陥ファセットは必ず `d - |facet| >= 0` を
満たすので、定義の破れを証人として書ける。

| 盤 | 極大面サイズ | `d` | 欠陥ファセット | 要求次数 | リンク |
|:--|:--|--:|:--|--:|--:|
| doily | {3, 5} | 4 | 3 点 | 1 | 空 |
| `GQ(2,4)` | {5, 6} | 5 | 5 点 | 0 | 空 |
| `W(3,3)` | {4, 7} | 6 | 4 点 | 2 | 空 |
| `H(3,4)` | {5, 7, 9} | 8 | 5 点 | 3 | 空 |

`H(3,4)` は 3 種類のサイズを持つ（5 点 216 個・7 点 4,320 個・9 点 200 個）。

# 対照（この検査が空振りでないこと）

上端ファセットでは `d - |facet| = -1` で、空リンクは正しい。したがって同じ関数が
上端ファセットでは `contradiction = false` を返さなければならない。返さないなら
検査は「極大面なら常に真」を見ているだけになる。`test_top_facet_is_not_a_contradiction`
と `test_pure_complex_has_no_witness`（7 点上の 6 単体）がこれを固定する。

# 限界

- 「純粋 ⟹ 多様体」は偽（2 枚の三角形は純粋だが 1 次元多様体でない）。本項は
  多様体性の**必要条件**を与えるだけで、`W(3,3)` の `M` が多様体であることの
  説明には使えない。
- `alpha` を独立に検証した（`max_independent`、色付け限界つき最大独立集合）。
  4 盤で 5, 6, 7, 9 がローダの値と一致した。cap 列挙は `alpha` で打ち切られるので、
  列挙との照合は循環になる。
- `W(3,3)` の `M` が閉 6 多様体であることは `K2090`/`K2096` が既に示している。
  本項はその主張を再導出しない。
