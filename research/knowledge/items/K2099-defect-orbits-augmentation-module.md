---
id: K2099
title: "欠損セルの群軌道と augmentation 加群 — 単一サイズ盤の欠損 cap はすべて 1 軌道で、W(3,3) では H_3(Δ) が 90 点集合の augmentation 加群（指標 tr(g) = 到達固定 cap 数 − 1）になり、これは K1965 の cap 数え上げ公式と 20 共役類すべてで一致する。doily と GQ(2,4) では 20/216 個の類が逆に**すべて相異なる**（同じ機構の別の regime）"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the defect caps of a single-size board are a single collineation orbit
- "transitivity makes sigma -> [d sigma] a map of G-SETS, not a constant"
- "the defect classes coincide only when the action on H_{k-1}(M) is trivial"
- "H_3(Delta(W(3,3))) is the augmentation module of the 90 defect caps"
- "tr(g | H_3(Delta)) = #fix(g) - 1, so psi(g) = 3 - #fix(g)"
- "doily: the 20 defect triangles carry 20 distinct classes spanning H_1(M)"
- "GQ(2,4): the 216 defect cells carry 216 distinct classes spanning Z^190"
- 欠損 cap の軌道分解と 2 つの regime
- 89 は augmentation 加群の階数
relations:
- type: extends
  target: K2098
  note: "K2098 は欠損が 1 次数に載るとき rank H_k(Δ) = n − b_{k−1}(M) + b_{k−1}(Δ) と H_{k−1}(Δ) = coker を出し、『欠損 cap の群軌道は計算していない』『多次数盤は式が無い』を限界に残した。本項はその軌道を 4 盤で計算し（1 / 1 / 1 / 1・3・1・1）、さらに K2098 の n − 1 という**階数**を、W(3,3) では加群の同定（augmentation 加群）に置き換える。K2098 の (3) の『生成』を rank ではなく加群として読むと何が残るかが本項の主題"
- type: depends_on
  target: K1965
  note: "符号付き Hopf トレース ψ(g) = −Σ_C (−1)^orb(C) を使う。K1965 は Δ が単一次数に集中しないため W(3,3) の Δ を promotion できず、H_3(Δ) の加群は決まっていなかった。本項は K2098 の対の完全列で H_3(Δ) を Z^90 → H_2(M) の核として同定し、そこに K1965 の ψ を当てて 20 類すべてで一致を確認する。ψ の符号規約は恒等元（= Euler 標数、本項に依存しない）で 1 bit だけ較正する"
- type: related
  target: K1900
  note: "F_2 Betti 数（doily Δ=(1,0,10,0,0)、GQ(2,4) (1,0,0,0,26,0)、W(3,3) (1,0,0,89,1,0,1)）と整合する。本項の span_rank は mod 2 の消去だけで 10/26/89 を再現するので、K2098 が『doily のみ』としていた検査が 3 盤に広がる"
- type: related
  target: K2096
  note: "M の PL 多様体性とは独立。本項は Δ の新しい次数の加群構造だけを見る"
artifacts:
- path: research/experiments/w33-defect-augmentation-20261211/augment.py
  role: solver
  note: "orbit_census（欠損セルの G 軌道。軌道が欠損族から出たら raise）、F2Basis/defect_class_structure（B_{d−1}(M) で剰余を取った類の個数と span の階数）、conjugacy_classes（生成元による共役 BFS）、orientation_sign/signed_fixed_count（固定セルの符号付き trace）、character_rows、augmentation_check（予測と一致の判定）、two_cell_control。gate は assert ではなく raise"
- path: research/experiments/w33-defect-augmentation-20261211/run.py
  role: solver
  note: "4 盤の軌道 census、3 盤の類構造と mod 2 階数、W(3,3) の指標 20 類を output/augment.json に書く。出力先は引数で受ける（検証が artifact を上書きしないため）。決定的（時刻なし、key は sort）"
- path: research/experiments/w33-defect-augmentation-20261211/output/augment.json
  role: data
  note: "軌道表・類構造・20 共役類の (size, fix, signed_fix, psi, predicted)・制御・gate。sha256 48af6dc92608e5c6fd496cae0a564101c65289013cf57a600e3ff15a6a864b45（このファイル自体の sha256、2 回の実行で byte 一致）"
- path: research/experiments/w33-defect-augmentation-20261211/test_augment.py
  role: verifier
  note: "13 tests。軌道表の期待値、軌道が閉じない族を渡すと gate が発火すること、3 盤の regime、20 類すべての予測一致、符号付き固定数 = 固定数、Burnside（1/|G| Σ size·fix = 1 軌道）、抽象 2-cell 制御、artifact の pin と再実行 byte 一致（別プロセス・別パスに書く）"
---

# 設定

盤の cap 複体 `Δ` と最大 cap 複体 `M`、および `Δ \ M` のセル（欠損セル）を取る。
K2098 は単一サイズ trapping の 3 盤で `Δ − M` が 1 次数 `k = τ−1` にだけ載ることを示し、
`rank H_k(Δ) = n − b_{k−1}(M) + b_{k−1}(Δ)` を出した。本項はそこに群を入れる。

`G` を盤の collineation 群（doily は `S_6`、`GQ(2,4)` は 27 直線上の `PΓU(4,2)`、
`W(3,3)` は 40 点上の `PSp(4,3)`、`H(3,4)` は 45 点上の `PΓU(4,2)`）とする。
`Δ` と `M` は `G`-複体で、`G` は欠損セルの集合を保つ。

# 軌道表（仮説の検証）

| 盤 | `G` | 次数ごとの欠損セル数 → 軌道サイズ |
|---|---|---|
| doily | `S_6`（720） | 2: 20 → **[20]** |
| GQ(2,4) | `PΓU(4,2)`（51,840） | 4: 216 → **[216]** |
| W(3,3) | `PSp(4,3)`（25,920） | 3: 90 → **[90]** |
| H(3,4) | `PΓU(4,2)`（51,840） | 3: 1,080 → [1080] / 4: 11,880 → **[216, 5,184, 6,480]** / 5: 12,960 → [12960] / 6: 4,320 → [4320] |

単一サイズの 3 盤はいずれも **1 軌道**。`H(3,4)` だけ次数 4 が 3 軌道に割れる
（216 は「5 点で極大な cap のうち平面型」のサイズと一致するが、本項は幾何型を主張しない）。
`W(3,3)` では Burnside で独立に確かめた：`(1/|G|) Σ_g #fix(g) = 25,920 / 25,920 = 1`。

# 定理 D（軌道が classes を決める）

欠損セルが次数 `k` の単一 `G`-軌道 `O`（`|O| = n`）をなすとき、
`σ ↦ [∂σ] ∈ H_{k−1}(M)` は **`G`-集合の写像**である（`∂` が鎖写像で、`G` が `C_*` に作用するから）。
したがって

1. `{[∂σ] : σ ∈ O}` は `H_{k−1}(M)` の**ただ 1 つの軌道**である。
2. これが 1 点になるのは、`G` が `H_{k−1}(M)` に**自明に**作用するとき、そのときに限る。
3. 自明なとき、像は `Z` の同じ元 `m` で、`m ≠ 0` なら
   `H_k(Δ) = ker(Z^n → Z) =` **augmentation 加群**（`Σ a_σ = 0`）。
   階数は `n − 1` で、K2098 の `n − b_{k−1}(M)` の「1」は自明加群の分である。
4. その指標は、`C_k` 上の `g` の trace を `#fix(g)` と書けば
   `tr(g | H_k(Δ)) = #fix(g) − 1`
   （`Z^n → Z` は `Z` が自由なので加群として分裂し、trace は加法的）。

**「単一軌道だから classes は一致する」は誤りである。** 一致を強制するのは軌道ではなく
`H_{k−1}(M)` 上の作用の自明性で、下の測定がその区別を実際に踏む。

# 2 つの regime（測定）

| 盤 | 欠損セル数 | 相異なる類の個数 | span の階数 | `rank H_k(Δ)` |
|---|---|---|---|---|
| doily | 20 | **20**（全部相異） | 10 | 10 ✓ |
| GQ(2,4) | 216 | **216**（全部相異） | 190 | 26 ✓ |
| W(3,3) | 90 | **1**（一致、非零） | 1 | 89 ✓ |

doily では 20 個の欠損三角形の境界が `H_1(M) = Z^10` の中で 20 個とも異なる類を持ち、
その span が `H_1(M)` 全体（階数 10）。`GQ(2,4)` も同様に 216 個が相異なり `Z^190` を張る。
つまり `σ ↦ [∂σ]` は全単射的な `G`-写像で、`H_{k−1}(M)` の加群構造が自明でないことが
**測定で見える**。`W(3,3)` だけが 1 点に潰れる（`H_2(M) = Z` は 1 次元で作用が自明）。

この 3 盤の `span` の階数は 10 / 190 / 1 で、`n − span = 10 / 26 / 89` が K2098 の式の値に一致する。
これは**整数消去なしの mod 2 計算**で出るので、K2098 が「doily のみ」としていた検査が 3 盤に広がる。

# 主定理（W(3,3) の加群）

`k = 3`、`n = 90`、`b_2(M) = 1`（作用は自明）、`b_2(Δ) = 0`、`b_3(M) = 0` なので

    0 → H_3(Δ) → Z^90 → H_2(M) = Z → 0

が完全で、`H_3(Δ)` は 90 点集合の **augmentation 加群**、指標は `tr(g) = #fix(g) − 1`。
`Δ` の他の非零類は `M` から来る（`H_4 = Z`、`H_6 = Z`、いずれも自明作用：K1965）。
したがって

    ψ(g) = −(#fix(g) − 1) + 1 + 1 = 3 − #fix(g)

が**予測**になる。`ψ` は K1965 の cap 数え上げ公式（境界行列を一切使わない）で計算する。
20 共役類すべてで一致した（`n_agree = 20`、`mismatches = 0`）。

| 類の大きさ | 1 | 40 | 40 | 240 | 480 | 45 | 360 | 360 | 720 | 1,440 |
|---|---|---|---|---|---|---|---|---|---|---|
| `#fix` | 90 | 18 | 18 | 12 | 6 | 2 | 2 | 2 | 2 | 2 |
| `ψ` | 87 | 15 | 15 | 9 | 3 | −1 | −1 | −1 | −1 | −1 |

| 類の大きさ | 720 | 2,880 | 2,880 | 540 | 2,160 | 2,160 | 270 | 2,160 | 3,240 | 5,184 |
|---|---|---|---|---|---|---|---|---|---|---|
| `#fix` | 2 | 0 | 0 | 2 | 2 | 2 | 6 | 0 | 0 | 0 |
| `ψ` | −1 | −3 | −3 | −1 | −1 | −1 | 3 | −3 | −3 | −3 |

`ψ` の符号規約（`signed_orbit_sum` は上の `ψ` の**逆符号**を返す）は恒等元で 1 bit だけ較正する。
恒等元では `ψ(1) = Σ_i (−1)^i β_i = −87` で、これは Euler 標数であって本項の主張ではない。
残り 19 類は予測であり、当てはめではない。

導出は `C_k` 上の trace を `#fix` と同一視しているので、固定欠損セルの向きの符号が
すべて `+1` であることを別に確かめた（`signed_fix = fix` が 20 類すべて、`orientation_sign`）。
`−1` のセルが 1 個でもあれば予測は外れる。

# 制御

| 制御 | 内容 | 結果 |
|---|---|---|
| `two_cell_not_constant` | 抽象鎖複体（`C_2 = Z^2`、`C_1 = Z`、`D = [1 0]`）。2 個の 2-cell の類は 1 と 0 | classes は一致しない。しかし `rank H_2(Δ) = 1 = n − b_1(M)` は成り立つ |
| doily / GQ(2,4) の測定 | 上の 2 regime | 「単一軌道 ⇒ 一致」の反例。同時に、階数の式が regime を区別できないことの証拠 |

`two_cell` が示すのは、`rank` の式（K2098）が**類の一致を検出できない**ことである。
doily がその実例になっていて、`rank` は 10 で正しいが classes は全部相異なる。

# 何を主張しないか

- **`H(3,4)` には定理を適用しない。** 欠損が次数 3・4・5・6 に散り（K2098）、さらに次数 4 が
  3 軌道に割れる。本項が `H(3,4)` について言うのは軌道表だけである。
- **doily と `GQ(2,4)` の指標は主張しない。** 目標の階数が 10 / 190 で、作用も自明でないため、
  `tr(g | H_k(Δ))` には `H_{k−1}(M)` の指標が要る。本項はその指標を計算していない
  （`span` の階数と classes の個数までが測定）。
- **類の一致を軌道から導かない。** 一致するのは `W(3,3)` で作用が自明なときだけであり、
  一般には「1 軌道」しか言えない（doily・`GQ(2,4)` がその実例）。
- **`H(3,4)` の位数 3 の 3 軌道の幾何型は主張しない。**
- **`ψ` の一致から加群の分解（既約成分）は主張しない。** 指標が一致することと分解が分かることは別。

# Gates

1. 欠損セルの族が `G` で閉じていること（軌道が族から出たら raise）。閉じない族を渡すと
   発火することをテストで確認。
2. 軌道サイズの和 = 欠損セル数。
3. Burnside：`(1/|G|) Σ_g #fix(g)` が整数で、1 に等しい（`W(3,3)`）。
4. `signed_fix = fix`（固定欠損セルの向きの符号がすべて `+1`）。
5. `ψ(1)` と `Σ_i (−1)^i β_i` の絶対値一致（符号規約の較正）。
6. 20 類すべてで `ψ(g) = 3 − #fix(g)`。
7. `n − span_rank` が整数 Betti 数 `β_k(Δ)`（再計算）と一致（3 盤）。
8. artifact の sha256 が pin と一致し、別パスへの再実行が byte 一致（artifact を上書きしない）。
