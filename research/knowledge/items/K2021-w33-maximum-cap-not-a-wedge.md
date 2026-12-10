---
id: K2021
title: "W(3,3) の最大 cap 複体 M は球面の wedge ではない — H^*(M;F_2) = F_2[a]/(a⁴)（|a|=2）で a² と a³ が非零。8 複体中 wedge が反証されたのはこの 1 複体のみ、他の 7 行は consistent（6 行は次数で自明）"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the maximum-cap complex of W(3,3) is not a wedge of spheres
- the cohomology ring of M(W(3,3)) is a truncated polynomial ring
- the Betti vector of a wedge is not a wedge, realised on a quadrangle
- 最大 cap 複体は wedge ではない
- キャップ複体のコホモロジー環
relations:
- type: depends_on
  target: K2020
  note: "判定定理（wedge なら正次数のカップ積が消える）と Alexander–Whitney 積の実装を使う。判定は一方向なので、非零の積だけが結論を与える"
- type: depends_on
  target: K1900
  note: "Betti 数を F_2 で独立に再計算し全 8 複体で一致。4 盤 8 複体の Δ/M を対象とする"
- type: related
  target: K1990
  note: "「critical 数 = Betti 数」だけでは wedge を含意しないことを、抽象例（Hopf 写像）ではなく盤の上の実例で示す。K1990 の系自体は単一次数条件付きで正しく、反証ではない"
- type: related
  target: K2033
  note: "本項の rank 1 の積 a·a² はこの複体の 6 次元ポアンカレ双対の pairing である。K2033 は全 39,964 リンクが球面であることを示して M が mod 2 ホモロジー多様体（CP³ 型）だと判定し、『環が CP³ のもの』を多様体の双対性として説明する"
artifacts:
- path: research/experiments/cap-complex-cup-products-20261210/output/cohomology-ring.json
  role: data
  note: "8 複体の f-vector・β・live な積の有無・積行列の rank と非零成分数・判定。canonical JSON、sha256 fceafe1458be282a4d95fd7e3d2146eed3108db448acd2084d0bca7dd3494be9、2 回連続実行で byte 一致"
- path: research/experiments/cap-complex-cup-products-20261210/run.py
  role: solver
  note: "全複体の β を F_2 で再計算し K1900 と照合、live な対ごとに積行列を計算して判定を書くドライバ"
- path: research/experiments/cap-complex-cup-products-20261210/test_cohomology.py
  role: verifier
  note: "36 テスト。W(3,3)/M の (2,2) と (2,4) の rank 1 を固定し、artifact の判定が rank と一致することも検査。重心細分不変性と単体 1 個での公式手展開を含む"
- path: research/experiments/cap-complex-cup-products-20261210/README.md
  role: proof
  note: "判定定理・結果表・限界"
---

## 計算

`K2020` の判定法を 4 盤 8 複体（`Δ` と最大 cap 複体 `M`）に適用した。`β` は
本項で `F_2` 上の消去により**独立に再計算**し、`K1900` の値と全 8 複体で一致した。

| 盤 | 複体 | `β` | live な対 | 積の rank | 判定 |
|---|---|---|---|---|---|
| doily | `Δ` | (1,0,10,0,0) | なし | — | consistent（次数で自明） |
| doily | `M` | (1,10,0,0,0) | なし | — | consistent（次数で自明） |
| GQ(2,4) | `Δ` | (1,0,0,0,26,0) | なし | — | consistent（次数で自明） |
| GQ(2,4) | `M` | (1,0,0,190,0,0) | なし | — | consistent（次数で自明） |
| W(3,3) | `Δ` | (1,0,0,89,1,0,1) | `H³×H³→H⁶`（89×89） | **0** | consistent |
| W(3,3) | `M` | (1,0,1,0,1,0,1) | `H²×H²→H⁴` | **1** | **wedge でない** |
| | | | `H²×H⁴→H⁶` | **1** | |
| H(3,4) | `Δ` | (1,0,0,0,387,24,1,0,0) | なし | — | consistent（次数で自明） |
| H(3,4) | `M` | (1,0,0,1796,0,0,0,0,0) | なし | — | consistent（次数で自明） |

## 主張

1. **`M(W(3,3))` は球面の wedge に homotopy 同値でない。** `H²` の唯一の類 `a`
   について `a² ≠ 0 ∈ H⁴`、`a·a² ≠ 0 ∈ H⁶`。`β = (1,0,1,0,1,0,1)` なので
   `H^*(M;F_2) = F_2[a]/(a⁴)`、`|a| = 2`。ホモロジーは `S²∨S⁴∨S⁶` のものと
   同じで、homotopy type はそうではない。
2. **`Δ(W(3,3))` は consistent。** 40,054 面・`H³` の 89 類について 89×89 の積形式は
   恒等的に 0。wedge を排除できない（証明もしていない）。
3. **同じ盤の `M` と `Δ` で答えが違う。** `M ⊂ Δ` という包含からはどちらの答えも
   予測できない。より小さい `M`（偶数次数に 1 類ずつ）の方が捩れている。
4. **`H(3,4)` は何も分からない。** `Δ` の積はすべて次数 8 以上に落ち、そこは
   `β_8 = 0`（`M` は `β_6 = 0`）。この判定法では決定できない。
5. **副産物.** `Δ(W(3,3))` の `ker δ_3`（2,828 次元）のうち 90 個の基底元が
   単一面（重み 1）である。重み 1 のコサイクルは coface を持たない面、すなわち
   **極大** 4-cap で、その個数はちょうど 90。`K1890`/`K1900` の捕捉数 `90/9450`
   （`τ = 4`）と一致する。捕捉現象はコチェイン複体の側からも数えられる。

## 検証

- 較正は `K2020` の表（`T²` 写像の rank 1・非零の積 2 対、`RP²` rank 1、`S¹∨S²` live で 0、
  `S²` live な対なし、`T²∨S³` 非対称 live で 0）と Leibniz 則のランダム検査、単体 1 個での
  公式手展開、重心細分不変性。
- `Sq¹`（Bockstein）は 8 複体の正次数 2,538 類すべてで 0（最次数の 2 類は行き先が
  `H⁷ = 0` なので自明）。`M(W(3,3))` の 2 類も
  0 なので、上の mod 2 の環は 2-torsion に乗っていない（奇数 torsion は未検査）。
  較正は `RP²` で非零（`Sq¹a = a²` をコチェインとして確認）。
- 積の rank は**写像** `H^p×H^q→H^{p+q}` の rank（対ごとに 1 行、標的の類ごとに 1 列）で
  定義する。`M(W(3,3))` の 2 つの live な対はどちらも 1×1（標的が 1 次元）なので、
  「非零パターンの rank」との区別はこの項の数値を変えない。
- `W(3,3)/M` の rank 1 はテストで固定。artifact の判定は rank から再計算して一致を
  確認（`test_the_only_refutation_is_w33_maximum_cap`）。
- artifact は canonical JSON、タイミングを含まず、2 回連続実行で byte 一致。

## 限界

- 判定は一方向。7 行の "consistent" は wedge の証拠ではなく、そのうち 6 行は
  `β_{p+q} = 0` による自明な consistent。
- `F_2` のみ。`H(3,4)` を決定するには Massey 積や整 Steenrod 演算が要る。
- 反証されたのは 8 複体中 1 つ。「すべての cap 複体は球面の wedge」という素朴な
  期待は `M(W(3,3))` で偽だが、残り 7 複体の homotopy type は未定のまま。
