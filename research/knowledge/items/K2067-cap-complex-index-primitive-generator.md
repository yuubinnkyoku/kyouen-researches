---
id: K2067
title: "M(W(3,3)) の不変 2-コサイクルは原始生成元の 12 倍で、⟨a³,[M]⟩ = -1。指数は p 進持ち上げ（12 | k）と最高次自己交点数（k³ | 1728）で挟むと k = 12 に確定し、原始生成元 w = (z-δb)/12 の直接計算も ⟨w³,[M]⟩ = -1 を与える。よって分類写像 M → CP³ は次数 -1 で、β(M;F_p) は p ≤ 97 のすべてで CP³ 型"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the invariant 2-cocycle of M(W(3,3)) is 12 times the primitive generator"
- "the index of the invariant cocycle lattice in H^2(M;Z) is exactly 12"
- "k is squeezed between the p-adic lift (12 divides k) and the cube relation (k^3 divides 1728)"
- "w = (z - delta b)/12 is an integral cocycle representing the primitive generator"
- "<w^3,[M]> = -1 computed directly agrees with -1728/12^3"
- "a^2 generates H^4 because a^3 = m(a b) forces m = +-1"
- "the classifying map M -> CP^3 has degree -1"
- "beta_k(M;F_p) = (1,0,1,0,1,0,1) for every prime p <= 97"
- "指数 k は 12 に確定する"
- "⟨a³,[M]⟩ = -1"
- "M(W(3,3)) は CP³ と次数 1 で写像される"
- "mod p の witness は e = 0 でのみ証明になる"
relations:
- type: depends_on
  target: K2065
  note: "不変 2-コサイクル z（値 ±1, ±3）と ⟨z³,[M]⟩ = -1728 は本項の入力。本項は K2065 が未決とした指数 k と |ι| を確定させ、|G| による絞り込みを k³ | 1728 に置き換える。"
- type: depends_on
  target: K2033
  note: "H^2(M;Z) = Z と mod 2 環 F_2[a]/(a^4)。a はこの整係数生成元。"
- type: related
  target: K2059
  note: "π₁(M) = 1 と H_2 = π_2 = Z。a の存在と分類写像 M → CP³ の構成に使う。"
- type: related
  target: K2062
  note: "M が唯一の向き付け可能 pseudomanifold であること。基本類 [M] と Poincaré 双対性の根拠。"
- type: related
  target: K2061
  note: "M のリンクが球面ホモトピー型であること。M が CP³ と同型でない可能性を残す撹乱要因は奇次数の torsion のみ。"
- type: related
  target: K2073
  note: "双対盤 Δ(Q(4,3)) は同じ 40 点・同じ SRG パラメータ (40,12,2,4) をもちながら単一次数の wedge で、CP³ 型の環も次数 1 の写像ももたない。本項の次数 -1 の写像と CP³ 型の β は W(3,3) の点側に固有であり、双対性で保たれない。本項の主張はその限りで読む。"
artifacts:
- path: research/experiments/cap-complex-index-20261210/lattice.py
  role: solver
  note: "F_p 疎消去・後退代入・witness 構成・p 進ラダー・厳密恒等式チェック（exact_check）。各段の持ち上げは 3,240 成分の整恒等式として検証し、12 での合成は成分ごとの % k 検査で確認する（別経路）。witness は mod p の閉鎖列にすぎないことを docstring に明記"
- path: research/experiments/cap-complex-index-20261210/run.py
  role: solver
  note: "K2065 のパイプラインを再実行して z と D = -1728 を再導出し、下界（持ち上げ）と上界（立方関係）が一致することを assert し（片方が他方を割るだけでは通さない）、原始生成元 w と ⟨w³,[M]⟩ を計算。output/index.json を書く"
- path: research/experiments/cap-complex-index-20261210/betti.py
  role: solver
  note: "M の δ_k 行列の F_p 階数を全次数で計算し β(M;F_p) を出す。output/betti.json"
- path: research/experiments/cap-complex-index-20261210/test_index.py
  role: verifier
  note: "22 テスト。密消去との一致（160 乱択系）、トーラス較正（指数 1, 3, 4, 6）、∂Δ⁴ の完全コサイクル拒否、狭い bound が指数を過小報告することの検出、本項の数値を artifact ではなくその場で再計算して照合し、⟨w³,[M]⟩ が k = 6 でも通る整合性検査にすぎないことを固定、最後に sha256"
- path: research/experiments/cap-complex-index-20261210/output/index.json
  role: data
  note: "D、下界・上界・指数、p 進付値、合成持ち上げ、w の値と内容・台、⟨w³,[M]⟩、不変性とスケーリング、判定。内部ダイジェスト 9a32376b…、2 回連続実行で byte 一致"
---

## 主張

`M = M(W(3,3))`（39,964 個のセル、2,880 個の 7-cap が生成する最大 cap 複体）と、
`PSp(4,3)` 不変な整 2-コサイクル `z`（値 `±1, ±3`、内容 1）について、
`H^2(M;Z)` の自由部分の生成元を `a`、`[z] = k·a` と書く。本項は次を計算で確定した。

1. **指数は 12。** `k = 12`。したがって `[z]` は原始類の 12 倍で、
   `ι := ⟨a³,[M]⟩ = -1728/12³ = -1`。`|ι| = 1`。
2. **両側から挟む。** 下界は p 進持ち上げ：`z - δ(b) = 12·w` を**整数の恒等式**として
   3,240 個の三角形すべてで検証した（各段階の残差が `p` で割り切れることも検証）。
   よって `12 | k`。上界は最高次の自己交点数：`[z³] = k³[a³]` なので
   `k³·ι = -1728`、`ι` は整数だから `k³ | 1728`、すなわち `k | 12`。
   両者が一致して `k = 12`。上界は Alexander–Whitney 立方と基本類だけを使い、
   持ち上げには一切依存しない。
3. **原始生成元の構成。** 持ち上げが与える `w = (z - δb)/12` は
   **整 2-コサイクル**（`δw = 0` を 9,360 個の 4-面で検証）で、その類は原始生成元 `a`。
   `w` は 3,240 個の三角形のうち 1,487 個で値 `{-2,-1,0,1}` をとり内容 1。
   `w³` を Alexander–Whitney で直接評価すると `⟨w³,[M]⟩ = -1`。
   ただしこれは**指数 `k` の独立検証ではない**：任意の整 `b` と、`z - δb` を成分ごとに
   割る任意の `k` について `(z - δb)³ - z³` の各項は δ 因子を持ち、コバウンダリはサイクル
   と 0 で交わる（`⟨δφ,C⟩ = ⟨φ,∂C⟩ = 0`）。よって `⟨w³,[M]⟩ = ⟨z³,[M]⟩/k³` は
   **どの許容 `k` でも**成り立ち、`k = 6` で止まっていれば `-8` を返して通過していた。
   この検査が捕まえるのは「`z - δb` が割り切れない `b`」と「コサイクルでない `w`」だけである。
4. **帰結。** `⟨a³,[M]⟩ = -1` から
   - `a²` は `H^4(M;Z)` の生成元：`a² = m·b` なら `a³ = m·(a·b)` で
     `-1 = m·⟨a·b,[M]⟩`、よって `m = ±1`。偶数次数の整係数環は `Z[a]/(a⁴)`。
   - `a` の分類写像 `f : M → CP³` が存在し（`dim M = 6 = dim CP³`）、
     `deg f = ⟨a³,[M]⟩ = -1`。
   - `β_k(M;F_p) = (1,0,1,0,1,0,1)` が **p ≤ 97 の全 25 素数**で成り立つ。
     `a^i` は各偶数次数で非零（`a³ ≠ 0` から従う）なので、これらの係数環では
     `H^*(M;R) = R[a]/(a⁴)` で `f^*` は環同型、`f` は `R` ホモロジー同値。
     両空間は単連結なので Whitehead により `f` は `Z[1/S]`（`S` = 97 以下の素数）
     局所化でホモトピー同値。

## 方法について

この Round の要点は「両側から挟む」ことにある。下界（格子の持ち上げ）と上界（最高次の
自己交点数）は別のコード・別の数学から出ていて、互いの答えを出力できない。片方だけでは
`k` の候補集合しか得られない（K2065 はそこで止まった）。上界は K2065 の
Alexander–Whitney 実装を再利用するので、独立なのは格子側であって AW 側ではない。

**否定的な副産物。** 持ち上げが失敗したとき solver が返す `y` は
`y^T δ ≡ 0 (mod p)` を満たすだけで、**整 2-サイクルではない**。したがって
`⟨y, δb⟩` は `p` で割れるが `p^e` では割れず、整係数の等式 `⟨y,z⟩ = p^e⟨y,w⟩` は
`e ≥ 1` で成り立たない（当初この等式を主張していたが誤り）。
ただし witness が `e ≥ 1` で示すのは mod `p` の命題で、それで十分である：
`w` が `F_p` 上のコバウンダリでないことから `[z] = p^e[w]`、`[w] ≠ 0`、すなわち
`v_p(k) = e` がちょうど従う。`e = 0`（`b = 0`）では両者は一致するので、
`p = 5, 7` の witness（pairing `1`, `-13`）は整係数の証明にもなる。
上界はどちらにせよ立方関係から取っており、witness を必要としない。

## 較正

- 3×3 トーラスの整 1-コサイクル：原始類の指数 1、`3z` で 3、`4z` で 4、`6z` で 6。
  「常に解ける」solver ならすべて 1 になるので、この較正は solver の誤りを検出する。
- `∂Δ⁴`（`H^2 = 0`）：完全コサイクルは witness に会わず、指数を報告しない（拒否）。
- `k(z + δ(1_E)) = 12`（コバウンダリずらしで不変）、`k(2z) = 24`、`k(3z) = 36`。
- 疎消去は密消去と 160 個の乱択系（`p ≤ 7`）で一致。
- `bound` を `6` に狭めると `v₂` を 1 と過小報告する（テストで固定）。

## 限界

- `p > 97` の torsion は排除していない。`M ≃ CP³` を妨げうるのは `H_3` の
  `97` より大きい素数位数の torsion だけ（`H^1 = H^5 = 0` は `π₁ = 1` と
  Poincaré 双対性から、`H^3` の自由部分は 0）。
- 整係数 Poincaré 双対性は「リンクが `Z` ホモロジー球面」を要し、それは
  `p ≤ 97` と `Q` でしか確認していない（K2046, K2060, K2062）。したがって
  `H^*(M;Z) = Z[a]/(a⁴)` は素数 `≤ 97` を可逆化した環で主張する。
- `M` が位相的・PL 多様体かは未決（K2046）。
- `k | |G|` という K2065 の絞り込みは使っていない。必要十分な上界は `k³ | D`。

## 再現

```sh
cd research/experiments/cap-complex-index-20261210
python run.py                       # output/index.json, 2 回連続で byte 一致
python betti.py 97                  # output/betti.json, 全 25 素数で CP³ 型
python -m unittest test_index       # 22 tests
```

artifact は `output/index.json`（内部ダイジェスト `9a32376b…`）と `output/betti.json`。
