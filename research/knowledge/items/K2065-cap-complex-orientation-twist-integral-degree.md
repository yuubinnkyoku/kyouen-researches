---
id: K2065
title: "最大 cap 複体 M(W(3,3)) の整係数 2-コサイクルは向き twist 付きでしか不変でなく、その空間は 1 次元で値 ±1, ±3 をとり、⟨z³,[M]⟩ = -1728 = -12³ を与える。z = k·a の指数 k は偶数かつ |G| を割るので |ι| ∈ {216, 27, 8, 1} に絞られ、CP³ を与えるのは k = 12 のみ"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "cochains on ascending tuples carry an orientation twist under a simplicial automorphism"
- "1620 of the 3240 triangles of M(W(3,3)) have orientation sign -1"
- "the naive orbit-constant ansatz collapses the invariant 2-cocycle space to the constants"
- "with the twist the invariant 2-cocycle space is one dimensional, with values +-1 and +-3"
- "the invariant coboundary space is zero: a constant cochain is not invariant"
- "the top self-intersection of the invariant cocycle is -1728 = -12^3"
- "向き twist"
- "不変 2-コサイクルは 1 次元"
- "指数 k は 2, 4, 6, 12 のいずれか"
relations:
- type: depends_on
  target: K2033
  note: "M の mod 2 環 F_2[a]/(a^4) と β(M) = (1,0,1,0,1,0,1)。本項の a はその整係数持ち上げの生成元で、|ι| は mod 2 では見えない。"
- type: depends_on
  target: K2062
  note: "M が唯一の pseudomanifold で向き付け可能であること。本項の基本類 [M] = Σ_Q sign(Q) Q はその符号割当を使い、9,360 個の 5-面すべてで消えることを検証した。"
- type: depends_on
  target: K2046
  note: "M のリンクは 39,964 個すべて球面ホモトピー型。本項はその複体の整係数コサイクルを扱う。"
- type: related
  target: K2059
  note: "π₁(M) = 1 と H_2 = π_2 = Z。H^2(M;Z) = Hom(H_2,Z) = Z が a の存在と |ι| の一意性の根拠。"
- type: related
  target: K2066
  note: "本項が未決とした指数 k と |ι| を確定させた項（k = 12, |ι| = 1）。決め手は p 進持ち上げと立方関係の突き合わせ。"
artifacts:
- path: research/experiments/cap-complex-degree-obstruction-20261210/run.py
  role: solver
  note: "盤の構成、向き符号、twist 付き不変解、Alexander-Whitney 積、基本類、トーラス較正。output/degree.json を書く"
- path: research/experiments/cap-complex-degree-obstruction-20261210/test_degree.py
  role: verifier
  note: "19 テスト。RP^2 の非向き付け拒否、∂Δ⁴ 上の δ²=0 と Leibniz 則、次数付き可換性、トーラス較正（原始対 ±1・3 倍対 ±9・比 9）、零空間、artifact の数値と sha256"
- path: research/experiments/cap-complex-degree-obstruction-20261210/output/degree.json
  role: data
  note: "f-vector、面軌道、不変コサイクル空間の次元と値、D とコバウンダリずらし・符号反転、較正、k の候補と |ι| の候補。canonical JSON、内部ダイジェスト 6819cf29…、ファイル sha256 78cace9c…、2 回連続実行で byte 一致"
---

## 主張

`M = M(W(3,3))`（2,880 個の 7-cap が生成する最大 cap 複体）について、次を計算で確かめた。

1. **向き twist。** コチェインを昇順タプルで表すと、単体の自己同型 `g` の作用は
   `z(gσ) = ε(g,σ)·z(σ)`（`ε` は昇順の並びが像で何回入れ替わるかの符号）という twist を伴う。
   `M` の 3,240 個の三角形のうち **1,620 個**で `ε = -1` になる。
   この twist を落とす（軌道上で値を一定にする）と不変 2-コサイクル空間は定数 1 個に潰れる。
   twist を入れると **1 次元**で、値は `±1, ±3`、不変なコバウンダリは **0 次元**
   （定数コチェインは不変でない）。得た `z` は 9,360 個の 4-面すべてで `δz = 0` を満たす（検証済み）。
2. **整数。** 基本類 `[M]` は 9,360 個の 5-面すべてで消える（閉・向き付け可能の検証）。
   Alexander–Whitney の正面積で `⟨z³,[M]⟩ = -1728 = -12³`。
   この値は `z` をコバウンダリ `δ(1_E)`（全三角形で 1）だけずらしても変わらない（検証済み）。
3. **読み方。** `z = k·a`（`a` は `H^2(M;Z) = Z` の生成元）と書け、
   `z mod 2` は定数 1 = `δ(1_E)` なので `k` は偶数。
   `k³ | 1728` と合わせて `k ∈ {2, 4, 6, 12}`、したがって
   `|ι| = |⟨a³,[M]⟩| ∈ {216, 27, 8, 1}`。**`k = 12` のときだけ `|ι| = 1`**（つまり CP³ の次数 1 写像）。

## 較正

3×3 トーラス（9 頂点・18 三角形）で、周期 1 の整 1-コサイクル対の交点数は `±1`、
座標差コサイクル（周期 3）対では `±9`、比は 9。Alexander–Whitney の正面積と
向き符号がここで固定される。ほかに `∂Δ⁴` 上の Leibniz 則（点ごと、全 5 個の 4-面）も通す。

## 限界

- `|ι|` は本項では確定していない。**K2066 が確定させた**：`k = 12`、`|ι| = 1`。
  決め手は指数の p 進持ち上げ（`12 | k`）と立方関係（`k³ | 1728`、つまり `k | 12`）を
  突き合わせることで、`k` の候補を絞るだけでは足りなかった。
  なお本項の候補絞り込みで `|G| = 25,920` を使っていたが、必要十分な上界は `k³ | 1728` である。
- `D = -1728` は「偶数の面数 × 奇数の値」で偶数になる。`k` が偶数であることと整合する。
- `β₂(M) = 1` を `p = 1000003` で独立に再確認した（`rank ∂₂ = 501`, `rank ∂₃ = 2,738`, `3,240 - 501 - 2,738 = 1`）。
  これは K2033 の値の再計算であって新しい主張ではない。

## 再現

```sh
cd research/experiments/cap-complex-degree-obstruction-20261210
python run.py            # writes output/degree.json, byte identical over two runs
python -m unittest test_degree
```

19 tests。artifact は `output/degree.json`（ファイル sha256 `78cace9c…`、内部ダイジェスト `6819cf29…`）。
