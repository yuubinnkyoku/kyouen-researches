---
id: K2101
title: "欠損加群は符号付き置換加群 — Δ と M が 1 次数だけ違うとき C_k(Δ,M) = Z^n の G 作用は符号付きで、長完全列の指標等式はその符号付きの読みでしか閉じない。『σ ↦ [∂σ] は G-集合の写像』は一般には偽で、[∂(gσ)] = sign(g,σ)·g[∂σ] が正しい"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "the relative defect module C_k(Delta, M) is a signed permutation module"
- "[d(g.sigma)] = sign(g, sigma) g[d.sigma], so the defect class map is equivariant only up to sign"
- "doily: the unsigned defect count violates the long exact sequence on 3 of 11 classes"
- "the signed 20-point module on the doily is [4,1,1] + [3,1,1,1], not 1+5+9+5"
- "the doily defect module decomposes as 4+1+1 and 3+1+1+1 when signed, and 3+3, 4+2, 5+1, 6 when not"
- "one class is not the same as a trivial action on the target"
- 欠損加群の符号
relations:
- type: extends
  target: K2099
  note: "K2099 の定理 D は『σ ↦ [∂σ] が G-集合の写像』としたが、向きづけた鎖では [∂(gσ)] = sign(g,σ)·g[∂σ] で、符号は固定セル以外でも現れる。本項は正しい形（符号付き置換加群・符号付き指標等式）を与え、doily の 11 類で符号なしの読みが 3 類で破れることを測る。K2099 の W(3,3) の結論は、固定欠損 cap の符号がすべて +1 である測定と、K2100 の完全群の議論で生き残る"
- type: depends_on
  target: K2098
  note: "Δ と M が 1 次数 k だけ違うとき C_*(Δ,M) = Z^n が次数 k に集中し、微分が 0 であることを使う（round 80 の補題）。本項はその加群の G 作用を読む"
- type: related
  target: K2100
  note: "符号付きの欠損加群の指標は χ(H_k(Δ)) + χ(H_{k−1}(M)) に等しく、K2100 の 2 次数の指標と両立する。doily の符号付き 20 次元加群は 2 つの 10 次元既約の直和になる"
artifacts:
- path: research/experiments/w33-homology-characters-20261211/characters.py
  role: solver
  note: "defect_character(cells, g, signed) が符号なし／符号付きの固定欠損セル数を返し、analyse が符号付き等式を gate して符号なしで破れる類を naive_reading_fails_on に残す。Burnside で欠損族の軌道数も出す"
- path: research/experiments/w33-homology-characters-20261211/output/characters.json
  role: data
  note: "各盤の defect ブロック（unsigned / signed / unsigned_identity_fails_on / readings_differ_on / identity_unchecked_on / decomposition_signed / decomposition_unsigned / orbits_by_burnside）。doily は類の**添字** [1,3,5] で符号なしが破れる（サイズは 15 と 120 が 2 回ずつ現れるので添字でしか特定できない）。sha256 133b1f0a9fd8dcf948601fd5d54de29c72325dda6d89b406df91383628ed0fcb"
- path: research/experiments/w33-homology-characters-20261211/test_characters.py
  role: verifier
  note: "符号付き等式が全類で成り立ち、符号なしでは空でない失敗集合が出ることを検査する"
---

# 設定

`Δ ⊃ M` が 1 つの次数 `k` だけで違い、`n = |Δ_k \ M_k|` とする（round 80 の設定）。
相対鎖複体は `C_k(Δ,M) = Z^n`（基底は欠損セル）で、他の次数は 0、微分も 0 である。
問題は `G` の作用の読み方で、向きづけた鎖では

    g · e_σ = sign(g, σ) · e_{gσ},      sign(g, σ) = ±1

である。`sign` は「`g` が `σ` の頂点順序を保存するか」で、固定セルでも反転しうる。
したがって `C_k(Δ,M)` は**符号付き置換加群**で `tr(g | C_k(Δ,M))` は固定欠損セルの
符号付き個数であり、符号なしの個数ではない。

連接写像 `δ: C_k(Δ,M) → C_{k−1}(M)` は鎖写像なので `G`-同変で、
`δ(e_σ) = [∂σ]` と書けば

    [∂(gσ)] = sign(g, σ) · g[∂σ].

すなわち `σ ↦ [∂σ]` は**符号指標をねじった G-写像**であり、「G-集合の写像」ではない。

# 測定（doily）

`Δ(doily)` は 20 個の欠損 2-cell を持ち、`H_2(Δ) = Z^10`、`H_1(M) = Z^10`、`H_2(M) = H_1(Δ) = 0`
なので `0 → H_2(Δ) → Z^20 → H_1(M) → 0` が完全。指標は加法的で

    χ_{Z^20}(g) = χ_{H_2(Δ)}(g) + χ_{H_1(M)}(g)

がすべての `g` で成り立たなければならない。符号なしの数え上げを入れると 11 類のうち
**3 類（添字 1, 3, 5。サイズは 15, 45, 120 だが、15 と 120 は別の類にも現れる）で破れる**。位数 2 の元（互換）では 20 個の欠損三角形のうち 8 個が固定され、
そのうち 4 個が符号 −1 なので符号付きは 0、右辺は `−2 + 2 = 0` で一致する。
符号付きの読みでは 11 類すべてで成立する。

位数 2 の元についての対応（サイズ 15 の類）:

| | 固定欠損セル | 符号 −1 | 符号付き | `χ(H_2(Δ)) + χ(H_1(M))` |
|---|---|---|---|---|
| 符号なしの読み | 8 | — | 8 | 0（破れる） |
| 符号付きの読み | 8 | 4 | 0 | 0（一致） |

# 加群としての帰結

`S_6` の指標で分解すると、20 点の**符号なし**置換加群は `1 + 5 + 9 + 5`
（`[6] + [5,1] + [4,2] + [3,3]`）だが、**符号付き**のそれは `10 + 10`
（`[4,1,1] + [3,1,1,1]`、すなわち K2100 の `H_1(M)` と `H_2(Δ)`）になる。
同じ 20 点でも向きの符号が加群を変える。

# 「1 個の類」と「自明作用」は別（K2099 の同値条件の訂正）

K2099 は「classes が 1 点になるのは作用が自明なとき、そのときに限る」としたが、
**必要条件は『その類 `[∂σ]` が `G` で固定されること』**であって、加群の作用の自明性ではない。
反例: `H = Z^2` を `C_2` が基底を入れ替えて作用し、欠損セルを 2 個、`δ` を両方とも `e_1 + e_2` に送る。
classes は 1 個だが `H` への作用は非自明である。
したがって K2099 の 2 regime は「盤 3 つの記述」であって、二分法の判別測定ではない。

# 生き残るもの

- 単一サイズ盤で欠損セルが 1 軌道であること（doily 20、`GQ(2,4)` 216、`W(3,3)` 90。Burnside でも 1）。
- `W(3,3)` の `H_3(Δ)` の指標 `tr(g) = #fix(g) − 1`。固定欠損セルの符号が 20 類すべてで +1
  という round 81 の測定があるので、`tr(g|Z^90) = #fix(g)` はそのまま成り立つ。
- `W(3,3)` の加群の同定は K2100 の完全群の議論で閉じる（`F_2` の類数ではなく、
  完全群 → 目標直線の作用が自明 → 1 軌道 → 係数が定数、という経路）。

# 何を主張しないか

- `GQ(2,4)` の欠損係数の模様（どのセルが −1 か）は主張しない。符号付きの**和**だけを測っている。
- 符号付き加群の整係数の分解（`Z` 上の直和因子）は主張しない。指標は `⊗Q` の話である。
