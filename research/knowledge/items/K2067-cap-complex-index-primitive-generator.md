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
artifacts:
- path: research/experiments/cap-complex-index-20261210/lattice.py
  role: solver
  note: "F_p 疎消去・後退代入・witness 構成・p 進ラダー・厳密恒等式チェック。witness は mod p の閉鎖列にすぎず e ≥ 1 では証明にならないことを docstring に明記"
- path: research/experiments/cap-complex-index-20261210/run.py
  role: solver
  note: "K2065 のパイプラインを再実行して z と D = -1728 を再導出し、下界（持ち上げ）と上界（立方関係）を突き合わせ、原始生成元 w と ⟨w³,[M]⟩ を計算。output/index.json を書く"
- path: research/experiments/cap-complex-index-20261210/betti.py
  role: solver
  note: "M の δ_k 行列の F_p 階数を全次数で計算し β(M;F_p) を出す。output/betti.json"
- path: research/experiments/cap-complex-index-20261210/test_index.py
  role: verifier
  note: "21 テスト。密消去との一致（160 乱択系）、トーラス較正（指数 1, 3, 4, 6）、∂Δ⁴ の完全コサイクル拒否、狭い bound が指数を過小報告することの検出、本項の数値と sha256"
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
3. **割り算を経由しない再計算。** 持ち上げが与える `w = (z - δb)/12` は
   **整 2-コサイクル**（`δw = 0` を 9,360 個の 4-面で検証）で、その類は原始生成元 `a`。
   `w` は 3,240 個の三角形のうち 1,487 個で値 `{-2,-1,0,1}` をとり内容 1。
   `w³` を Alexander–Whitney で直接評価すると `⟨w³,[M]⟩ = -1`。
   `-1728/12³` と独立に一致する。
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

この Round の要点は「両側から挟む」ことにある。下界（持ち上げ）と上界（立方関係）は
別のコード・別の数学から出ていて、互いの答えを出力できない。片方だけでは
`k` の候補集合しか得られない（K2065 はそこで止まった）。

**否定的な副産物。** 持ち上げが失敗したとき solver が返す `y` は
`y^T δ ≡ 0 (mod p)` を満たすだけで、**整 2-サイクルではない**。したがって
`⟨y, δb⟩` は `p` で割れるが `p^e` では割れず、`⟨y,z⟩ = p^e⟨y,w⟩` は `e ≥ 2` で
成り立たない。witness が証明になるのは `e = 0`（`b = 0` のとき）だけで、
実際 `p = 5, 7` の witness（pairing `1`, `-13`）は有効、`p = 2, 3` のものは無効。
本項の上界はこの理由で立方関係から取っている。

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
python -m unittest test_index       # 21 tests
```

artifact は `output/index.json`（内部ダイジェスト `9a32376b…`）と `output/betti.json`。
