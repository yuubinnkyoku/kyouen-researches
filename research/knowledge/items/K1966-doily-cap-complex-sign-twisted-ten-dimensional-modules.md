---
id: K1954
title: "doily の H_2(Δ) は 10 次元既約 χ^(3,1,1,1)、H_1(M) はその符号ツイスト双対 χ^(4,1,1) — trapping による次数シフトは符号指標による捻れを伴う。さらに 6 個の ovoid は S_6 の自然な 6 点集合で、これを決めるのは符号付き不変量だけ（符号を落とすと自然と外側の 2 作用が一致してしまう）"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the doily's H_2(Delta) is the irreducible chi^(3,1,1,1), of dimension 10"
- "the doily's H_1(M) is the irreducible chi^(4,1,1), of dimension 10"
- "H_2(Delta) = H_1(M) twisted by the sign character of S_6"
- "the trapping that shifts the homology degree by one also twists the module by sign"
- "the six ovoids of the doily form the natural 6-set of S_6, not the exotic one"
- "the signed H_1(K_6) character separates the two transitive 6-sets of S_6; the unsigned one does not"
- "doily の 10 次元ホモロジー 2 加群は符号ツイスト対"
- "ovoid 6 点集合は自然な S_6 作用"
relations:
- type: depends_on
  target: K1953
  note: "符号付きトレース公式・promotion 補題・自明性判定をそのまま使う。本項の数値はすべて K1953 の道具で計算し、さらに 3 経路で独立に確認した"
- type: depends_on
  target: K1899
  note: "Δ と M の定義、次数ごとの Betti 数（doily は Δ が次数 2 に 10、M が次数 1 に 10）、および M ≃ nerve を使う。本項の増分は、その 10 次元 2 つが S_6 の 2 つの 10 次元既約で、符号指標で移り合うという同定"
- type: depends_on
  target: K1826
  note: "doily の最大 cap は 6 個の ovoid で、どの 2 個も 1 点で交わり 3 個の共通部分は空。この事実から nerve が K_6 になり、6 点集合としての作用が意味を持つ"
- type: related
  target: K1895
  note: "K1895 は同じ最大層の F_2 符号を K_6 のカット空間と同定している。本項の K_6 は nerve（複体）で、しかも符号付き（向き）で見る点が違う。符号を落とすと 2 つの 6 点集合が区別できなくなる"
- type: related
  target: K1906
  note: "別レーンの K1906 は K_circ の下界に W(3,3) の埋め込みを使う。本項は W(3,3) の最大 cap 複体への PSp(4,3) 作用が自明であることを K1953 経由で示す（対象も主張も独立）"
artifacts:
- path: research/experiments/cap-complex-equivariant-20261209/run.py
  role: source
  note: "4 盤の ψ と、doily の S_6 分解・nerve ゲート・2 つの 6 点集合の比較を artifact に落とす。sha256 6227f022..."
- path: research/experiments/cap-complex-equivariant-20261209/output/characters.json
  role: data
  note: "doily の s6 ブロック（類ラベル・ψ の値・分解）と six_sets ブロック（自然/外側の符号付き H_1 値）"
- path: research/experiments/cap-complex-equivariant-20261209/verify_trace.py
  role: verifier
  note: "境界行列による第 3 経路。tr(g|H_j) = tr(g|ker d_j) - tr(g|im d_{j+1}) を厳密有理数で計算し、H_1(M)（6 元）と H_2(Δ)（同 6 元）の両方が K1953 の ψ と一致することを assert。向き符号を落とすと trace が 122/15 になり assert が落ちる"
- path: research/experiments/cap-complex-equivariant-20261209/test_capchar.py
  role: verifier
  note: "23 テスト。H_2(Δ) = χ^(3,1,1,1) と H_1(M) = χ^(4,1,1)、符号ツイスト、nerve の全 720 元一致、2 つの 6 点集合の分離を固定"
---

## 設定と数値

doily（GQ(2,2)）の 15 点に `S_6 = Sp(4,2)` が作用する（点 = 6 点集合の 2-部分集合、共線 = 交わらない）。最大 cap は 5 個の星（1 点を通る 5 個の 2-部分集合）で、6 個ある。K1899 の Betti 数は

    H_*(Δ): (1, 0, 10, 0, 0)      H_*(M): (1, 10, 0, 0, 0)

なので次数が 1 つに集中し、K1953 の promotion 補題から `ψ_Δ` は `H_2(Δ)` の指標そのもの、`−ψ_M` は `H_1(M)` の指標そのものである（仮想指標ではない）。`S_6` の 11 類で計算した結果：

    H_1(M)     = χ^(4,1,1)          （10 次元、ノルム 1）
    H_2(Δ)     = χ^(3,1,1,1)        （10 次元、ノルム 1）
               = χ^(4,1,1) ⊗ sgn

すなわち **trapping が次数を 1 つ上げるのと同じ操作が、加群を符号指標で捻る**。両者は直交し（`⟨ψ_Δ, ψ_M⟩ = 0`）、相対加群は `H_2(Δ,M) ≅ χ^(4,1,1) ⊕ χ^(3,1,1,1)`（K1899 の `Z^20`）になる。

値の表（類は `S_6` の巡回型、`ψ_Δ` と `−ψ_M`）：

| 型 | 1⁶ | 2·1⁴ | 3·1³ | 2²·1² | 4·1² | 3·2·1 | 5·1 | 2³ | 4·2 | 3² | 6 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 類サイズ | 1 | 15 | 40 | 45 | 90 | 120 | 144 | 15 | 90 | 40 | 120 |
| `H_2(Δ)` | 10 | −2 | 1 | −2 | 0 | 1 | 0 | 2 | 0 | 1 | −1 |
| `H_1(M)` | 10 | 2 | 1 | −2 | 0 | −1 | 0 | −2 | 0 | 1 | 1 |

## 4 経路の一致

`H_1(M)` の指標について、独立な 4 経路が一致する。

1. K1953 の符号付きトレース公式を `M` の 171 面に適用。
2. nerve `K_6` と K1899 定理 A（係数付き nerve lemma）。`M ≃_G K_6` なので指標は一致しなければならない。11 類すべてで一致（テストでは全 720 元）。
3. 境界行列による厳密有理数線形代数（`verify_trace.py`）。`tr(g|H_j) = tr(g|ker d_j) − tr(g|im d_{j+1})` を 6 元で計算し、`H_1(M)` が 10, 2, 1, −2, 1, 0、さらに `H_2(Δ)` が 10, −2, 1, −2, 1, 0 で経路 1 と一致（**Δ 側も文字表を一切使わない経路で確認**）。
4. 位数 2 の元での手計算：固定頂点 4、符号付き固定辺 5（両端固定 6 個が `+1`、入れ替わる 1 個が `−1`）だから `tr = 1 − (4−5) = 2`。

経路 3 は罠の最良の説明にもなる：**向き符号を落とすと trace が `122/15` のような非整数になる**。置換作用の trace が非整数になることはあり得ないので、これは鎖写像でないことの証拠である。

## 6 個の ovoid は自然な 6 点集合

`S_6` の 6 点への推移作用は 2 つだけ（自然作用と、`K_6` の 1-因子分解 6 個への外側作用）。ovoid の作用を調べると、位数 2 の元は ovoid を 4 個固定する（自然作用の値）。外側作用では 0 個である。

より強く、**符号付き** `H_1(K_6)` の指標が両者を分離する：

| 6 点集合 | `H_1(K_6)` | 位数 2 の元での値 |
|:--|:--|--:|
| 自然 | `χ^(4,1,1)` | 2 |
| 外側 | `χ^(3,1,1,1)` | −2 |

doily の nerve は 2 を与えるので ovoid は自然な 6 点集合である。**符号を落とすと両者の値は一致する**（自然 4、外側 4）ので、この判定は向き符号があって初めて可能になる。これは K1953 の罠が、単なる実装上の注意ではなく不変量の感度そのものだったことを示している。2 つの 6 点集合が与える 2 つの指標はちょうど符号ツイスト対で、`H_2(Δ)` は `H_1(M)` が持たない側を持つ。

## 他の盤

- **GQ(2,4)**：`H_4(Δ)` は 26 次元でノルム 2（相異なる 2 既約の和）、`H_3(M)` は 190 次元でノルム 4。両者は直交し、どちらも自明指標を含まない（不変類なし）。
- **W(3,3)**：`H_*(M)` は自明（K1953 定理 3）。`ψ_Δ` はノルム 8 で 6 種類の値を取る。
- **H(3,4)**：`M` の単一 1796 次元加群はノルム 84。`Δ` の仮想指標はノルム 10 で、`⟨ψ_Δ, ψ_M⟩ = −19`（直交しない）。

## 限界

`S_6` の文字表は Murnaghan-Nakayama（Frobenius の係数公式＋Vandermonde）で厳密に作り、`Σ dim² = 720`・全 121 対の行直交性・`χ^λ ⊗ sgn = χ^{λ'}` を検査している。`PΓU(4,2)` と `PSp(4,3)` の文字表は offline に無いので、それらの盤の分解は主張しない（ノルムと直交関係のみ）。`W(3,4)` は規模で落とす。符号ツイストが一般の盤で起こるかは未決で、doily 以外に符号指標（2 次の線形指標）を持つ盤が本ラウンドの 4 盤には無いため、ここでは「doily で 1 例」以上の主張をしない。
