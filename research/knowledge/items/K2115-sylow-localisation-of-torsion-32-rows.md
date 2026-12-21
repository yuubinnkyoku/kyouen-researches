---
id: K2115
title: "8 複体の Sylow 局所化 — H(3,4)/Δ の Z/30 は 2,3,5 の Sylow 複体に完全に分かれ、逆向きは成り立たず、0 次の torsion は Sylow 複体にだけ現れる"
kind: computation
status: computed
topics: [verification, geometry]
aliases:
- "the Z/30 of H(3,4)/Delta splits as Z/2 in the Sylow-2 complex, Z/3 in the Sylow-3 complex and Z/5 in the Sylow-5 complex"
- "every torsion prime of C^{Sylow_p} is p, and no other prime appears"
- "the global fixed complexes have H_0 = Z with no torsion; all eight Sylow-2 complexes and six of eight Sylow-3 complexes have degree-0 torsion"
- "on all 32 rows every torsion value divides the order of the acting group"
- "restriction to a Sylow subgroup creates torsion that the whole group does not have"
- H(3,4) の Z/30 の素数分解
- Sylow 複体の torsion は素数 p のみ
- 0 次 torsion は Sylow 複体にだけ出る
relations:
- type: depends_on
  target: K2114
  note: "移送対の定理（N i = |G:H|、Sylow での分裂単射）が本項のゲートの内容そのもの。本項はその数値"
- type: extends
  target: K2113
  note: "round 85 の 8 行を再計算して完全一致を確認した上で、その torsion を素数ごとの Sylow 複体へ分解した。round 85 の値を書き換えない"
- type: related
  target: K2112
  note: "C^G・C^H の構成と、torsion が |G|-primary であることは round 85 の定理 B。本項の Sylow 行は位数 p^a の群なので、そこから torsion の素数が p のみという帰結が出る"
artifacts:
- path: research/experiments/w3q-transfer-lattice-20261211/output/transfer.json
  role: data
  note: "32 行（4 盤 × 2 面 × {C^G, Sylow-2, Sylow-3, Sylow-5}）。各行に軌道数・生存/死滅軌道・H_*・torsion・生存微分（証人）・split 判定・局所にしか現れない torsion。digest は elapsed_seconds を除いた内容の sha256 で、正規化してから取る（生存微分は行番号を int キーで持つため）"
- path: research/experiments/w3q-transfer-lattice-20261211/run.py
  role: solver
  note: "上記の 32 行を出す driver。round 85 の artifact との完全一致、union-find による独立な軌道数、奇数位数の死んだ軌道が 0、鎖写像、split、Sylow 複体の torsion の素数が p のみ、Sylow 位数が |G| の p-部分と一致、をゲートにする"
- path: research/experiments/w3q-transfer-lattice-20261211/transfer.py
  role: solver
  note: "Sylow 探索・p-primary データ・包含行列・鎖写像検査・split 判定"
- path: research/experiments/w3q-transfer-lattice-20261211/test_transfer.py
  role: verifier
  note: "25 テスト。とくに split が破れを実際に棄却すること、包含列を局所基底で鎖に戻すと元の不変鎖に一致すること（自明でない H を含む）"
---

## 何を測ったか

4 盤（doily, `GQ(2,4)`, `W(3,3)`, `H(3,4)`）× 2 面（`Δ` と最大帽複体 `M`）× 4 行
（`C^G` と、`|G|` を割る各素数 `p` の Sylow `p`-部分群による `C^P`）。合計 32 行。

Sylow の位数は `|G|` の `p`-部分と一致することを証明書にしている。

| 盤 | `|G|` | Sylow-2 | Sylow-3 | Sylow-5 |
|---|---|---|---|---|
| doily | 720 | 16（指数 45） | 9（80） | 5（144） |
| `GQ(2,4)` | 51840 | 128（405） | 81（640） | 5（10368） |
| `W(3,3)` | 25920 | 64（405） | 81（320） | 5（5184） |
| `H(3,4)` | 51840 | 128（405） | 81（640） | 5（10368） |

表は `H_k` を `k: β_k, torsion` で書く（`β_k` は 0 でないときだけ書く）。β と
torsion がともに 0 の次数は省く。したがって `4: 30` は `Z/30`、`4: 9, 3, 3, 3` は
`β_4 = 9` で `Z/3` が 3 個、を意味する。

### doily（`S_6`）

| 面 | 行 | `H_*` | 胞体数 |
|---|---|---|---|
| `M` | `C^G` | `0: 1` | 1 |
| `M` | Sylow-2 | `0: 1, 2, 4` | 9 |
| `M` | Sylow-3 | `0: 1, 3` / `1: 2` | 27 |
| `M` | Sylow-5 | `0: 1` / `1: 2, 5` | 35 |
| `Δ` | `C^G` | `0: 1` | 1 |
| `Δ` | Sylow-2 | `0: 1, 2, 4` | 9 |
| `Δ` | Sylow-3 | `0: 1, 3` / `2: 2` | 31 |
| `Δ` | Sylow-5 | `0: 1` / `1: 5` / `2: 2` | 39 |

### `GQ(2,4)`（`PΓU(4,2)`、27 直線）

| 面 | 行 | `H_*` | 胞体数 |
|---|---|---|---|
| `M` | `C^G` | `0: 1` | 1 |
| `M` | Sylow-2 | `0: 1, 2, 8` | 13 |
| `M` | Sylow-3 | `0: 1` / `2: 3` / `3: 4` | 45 |
| `M` | Sylow-5 | `0: 1` / `3: 38` | 515 |
| `Δ` | `C^G` | `0: 1` | 1 |
| `Δ` | Sylow-2 | `0: 1, 2, 8` | 13 |
| `Δ` | Sylow-3 | `0: 1` / `2: 3` | 49 |
| `Δ` | Sylow-5 | `0: 1` / `4: 6` | 559 |

### `W(3,3)`（`PSp(4,3)`）

| 面 | 行 | `H_*` | 胞体数 |
|---|---|---|---|
| `M` | `C^G` | `0: 1` / `2: 1` / `4: 1` / `6: 1` | 8 |
| `M` | Sylow-2 | `0: 1, 2` / `2: 1, 2` / `3: 2,2,2,2,4,4,4` / `4: 1` / `6: 1` | 626 |
| `M` | Sylow-3 | `0: 1, 3, 9` / `1: 3` / `2: 1, 3, 3` / `3: 3,3,3` / `4: 1` / `6: 1` | 612 |
| `M` | Sylow-5 | `0: 1` / `1: 5` / `2: 1` / `4: 1, 5` / `6: 1` | 7996 |
| `Δ` | `C^G` | `0: 1` / `2: 3` / `4: 1` / `6: 1` | 9 |
| `Δ` | Sylow-2 | `0: 1, 2` / `3: 3, 2,2,2,2,4,4,4` / `4: 1` / `6: 1` | 630 |
| `Δ` | Sylow-3 | `0: 1, 3, 9` / `1: 3` / `2: 3, 3` / `3: 5, 3,3,3` / `4: 1` / `6: 1` | 618 |
| `Δ` | Sylow-5 | `0: 1` / `1: 5` / `3: 17` / `4: 1, 5` / `6: 1` | 8014 |

### `H(3,4)`（`PΓU(4,2)`、45 点）

| 面 | 行 | `H_*` | 胞体数 |
|---|---|---|---|
| `M` | `C^G` | `0: 1` / `4: 6` | 5 |
| `M` | Sylow-2 | `0: 1, 4, 8` / `1: 2` / `3: 11` / `4: 2,2,2,2` | 560 |
| `M` | Sylow-3 | `0: 1, 3, 3` / `1: 3` / `2: 3×7` / `3: 22, 3×5` / `4: 3×5` / `5: 3×6` | 1079 |
| `M` | Sylow-5 | `0: 1` / `1: 5` / `3: 360` | 14377 |
| `Δ` | `C^G` | `0: 1` / `4: 30` | 7 |
| `Δ` | Sylow-2 | `0: 1, 4, 8` / `1: 2` / `3: 2` / `4: 1, 2×9` / `5: 1` | 813 |
| `Δ` | Sylow-3 | `0: 1, 3, 3` / `1: 3` / `2: 3, 3` / `3: 3×5` / `4: 9, 3, 3, 3` / `5: 2, 3×5` / `6: 1` | 1469 |
| `Δ` | Sylow-5 | `0: 1` / `1: 5` / `4: 79, 5, 5` / `5: 4` / `6: 1` | 20429 |

（`3×7` は `Z/3` が 7 個、`2×9` は `Z/2` が 9 個。）

## 読み取れること

**1. `Z/30` は素数ごとに完全に分かれる。** `Δ(H(3,4))` の `C^G` は 4 次に `Z/30` を
もつ。Sylow-2 の 4 次には `Z/2` が 9 個あり、そのうち 1 個が 2-部分。Sylow-3 の 4 次には
`Z/3` が 3 個あり、そのうち 1 個が 3-部分。Sylow-5 の 4 次には `Z/5` が 2 個あり、
そのうち 1 個が 5-部分。**3 つの素数はそれぞれ別の複体にしか現れず、どの Sylow 複体の
torsion も自分の素数のみ**（24 Sylow 行すべてでゲート）。`H(3,4)/M` の `Z/6` も同様に
Sylow-2 の `Z/2` と Sylow-3 の `Z/3` に分かれる。

**2. 逆向きは成り立たない。** Sylow 複体には `C^G` がもたない torsion が現れる。
`H(3,4)/M` の Sylow-5 は 1 次に `Z/5`、`W(3,3)` の Sylow-5 は 1 次と 4 次に `Z/5`、
`GQ(2,4)` の Sylow-3 は 2 次に `Z/3`。doily と `GQ(2,4)` の `C^G` は 1 胞体しかもたず、
そもそも torsion をもてない。移送 `N i = |G:H|` が保証するのは「全局 → 局所」の向きだけ。

**3. 0 次の torsion は Sylow 複体にだけ現れる。** 8 つの `C^G` 行はすべて
`H_0 = Z`（torsion なし）。Sylow-2 の 8 行は**すべて** 0 次に torsion をもち
（`Z/2`, `Z/4`, `Z/8`）、Sylow-3 は 8 行中 6 行（`Z/3`, `Z/9`）、Sylow-5 は 0 行。
0 次は `coker(d_1)` なので、これは「不変 1-鎖の境界が飽和しない」度合いを測っている。
`GQ(2,4)` の `C^G` が 1 胞体しかない（正次数の軌道がすべて死んでいる）ことは、
`PΓU(4,2)` の stabiliser がすべて向きを反転する元を含むという事実の裏返し。

**4. 位数の観測。** 32 行すべてで、torsion の値はその行の群の位数を割る
（`Z/8` と 128、`Z/9` と 81、`Z/30` と 51840、…）。これは**観測**であって証明ではない。
値は `2, 3, 4, 5, 6, 8, 9, 30` の 8 種のみ。

**5. 圧縮率。** `H(3,4)` の `M` は 71,885 面が Sylow-2 で 560 胞体、`Δ` は 102,125 面が
813 胞体。`C^G` はさらに小さく 5 胞体と 7 胞体。不変複体は「群作用で割った複体」では
ないが、計算量の意味では割ったのと同じ桁で小さくなる。

## ゲート（すべて測定値）

| ゲート | 結果 |
|---|---|
| `published` | 8 つの `C^G` 行が round 85 の artifact と完全一致（Betti・torsion・軌道数とも） |
| `orbits` | 32 行すべてで、係数伝播を一切通らない union-find の軌道数と一致 |
| `dead` | `p = 3, 5` の 16 行すべてで死んだ軌道が 0（K2114 の定理 B） |
| `chain_map` | `d_P i = i d_G` を全列で。実際に検査したのは 75 列（`W(3,3)` と `H(3,4)` の 12 行）。doily と `GQ(2,4)` の 12 行は `C^G` が 0 次に 1 胞体しかもたないので、正次数では**空回りする**（`W(3,3)` 7〜8 列/行、`H(3,4)` 4〜6 列/行） |
| `split` | 24 行の全次数で、`rank H_k(C^P) ≥ rank H_k(C^G)` かつ `p`-part の包含が成立。ただし比較が非自明なのは 162 スロット中 45 個だけ（12 行は `C^G` が 1 胞体なので `0 ≥ 0` と `∅ ⊆ •` に退化する） |
| `local_primes` | 24 行すべてで torsion の素数は `p` のみ |
| `sylow_order` | 12 個の Sylow の位数が `|G|` の `p`-部分と一致 |
| `d2` | 全行で崩壊の前後とも `d² = 0` |

## 再現

```sh
cd research/experiments/w3q-transfer-lattice-20261211
python run.py            # output/transfer.json（214 秒、digest fa6130ef…）
python -m unittest test_transfer
```
