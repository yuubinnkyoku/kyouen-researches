---
id: K2057
title: "4 盤の cap 複体 Δ はすべて単連結（doily/GQ(2,4)/W(3,3)/H(3,4)）。π₁ が Δ と最大 cap 複体 M を分けるのは doily だけで、そこでは消去の最終表示が ⟨10 生成元 | 関係式 0⟩ になり π₁(M)=F₁₀ が証明される（b₁=10 と一致し、K1990 の M≃∨₁₀S¹ を独立に裏づける）"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the cap complex of every one of the four classical GQs is simply connected"
- "pi_1 of the four cap complexes is trivial"
- "only the doily's maximum-cap complex has a nontrivial fundamental group"
- "pi_1(M(doily)) is free of rank 10"
- "四盤の cap 複体は単連結"
- "基本群が Δ と M を分けるのは doily だけ"
relations:
- type: depends_on
  target: K2045
  note: "edge-path 表示と Tietze 消去器、および「trivial は証明・stall は無主張」という規律をそのまま使う。本項は盤を 4 つに広げ、最終表示が ⟨g|∅⟩ のとき自由群の階数を読む判定を加える"
- type: depends_on
  target: K1899
  note: "4 盤の Δ と M の Betti 数。本項の b₁（境界行列 rank 経由）と π₁ 判定をそこに突き合わせる"
- type: depends_on
  target: K1990
  note: "doily の M ≃ ∨₁₀S¹（完全な acyclic matching による証明）。本項は π₁(M)=F₁₀ を別経路（Tietze）で証明し、独立な裏づけを与える"
- type: related
  target: K1890
  note: "盤ごとの層（サイズ別 cap 数）をゲートに使う。M が落とす面がすべて 4 次元以上の盤では 2 骨格が Δ と一致し、π₁ も一致する"
artifacts:
- path: research/experiments/cap-complex-pi1-census-20261210/run.py
  role: solver
  note: "4 盤 × {Δ, M} の 2 骨格に Tietze をかけ、判定を trivial / free（最終表示 ⟨g|∅⟩）/ unknown に分ける。trivial は b₁=0、free は b₁=階数と assert で突き合わせる。rank_fp は疎消去（密消去と乱数 200 個で一致を確認）"
- path: research/experiments/cap-complex-pi1-census-20261210/output/census.json
  role: data
  note: "boards（盤ごとに n, alpha, maximum_caps, delta_f, M_f, delta と M の V/E/T/rank_d2/b1/pi1, two_skeletons_equal）と links。canonical JSON、sha256 4dd0bd3dbbf64cdecdcb55703272988b6bf169b4dc5095aeadcc7b7488ae7526、2 回連続実行で byte 一致"
- path: research/experiments/cap-complex-pi1-census-20261210/test_census.py
  role: verifier
  note: "12 テスト。rank_fp と密消去の一致（乱数）、円周・球面・円盤・Császár トーラス・RP² の縮約 Betti、cap 数の round 62 一致、四盤 Δ の単連結、doily M の free/rank 10、リンク Betti の素数非依存、リンク多重度の総和"
- path: research/experiments/cap-complex-pi1-census-20261210/README.md
  role: proof
  note: "結果表・doily だけが分かれる理由（M が落とす面の次元）・符号の罠・較正・限界"
---

## 判定法

Δ と `M` の 2 骨格（頂点・辺・三角形）に edge-path 表示を作り、Tietze 変換で生成元を
消す。最終表示が空なら自明（証明）。**関係式が 0 本で生成元が g 個残るなら、その群は
階数 g の自由群**（Tietze 変換は群を保つので、これも証明）。それ以外は `unknown`。

`M` は「極大 cap が生成する部分複体」（round 62 の `subcomplex_generated`）。`M` が落とす
面がすべて 4 次元以上の盤では 2 骨格が Δ と一致するので π₁ も自動的に一致する。

## 結果

| 盤 | Δ `(V,E,T)` | π₁(Δ) | `M` `(V,E,T)` | π₁(`M`) | 2 骨格一致 |
|:--|:--|:--|:--|:--|:--|
| doily | (15, 60, 80) | 1 | (15, 60, **60**) | **F₁₀** | いいえ |
| GQ(2,4) | (27, 216, 720) | 1 | 同 | 1 | はい |
| W(3,3) | (40, 540, 3240) | 1 | 同 | 1 | はい |
| H(3,4) | (45, 720, 5280) | 1 | 同 | 1 | はい |

- **Δ は四盤すべて単連結。** 各盤 1 本の証明書で、4 つの古典的一般化四角形に対する
  system-wide な主張。
- doily の `M` は 4 次元だが 2 骨格が 60 三角形に落ち、消去の最終表示が 10 生成元・
  関係式 0 本になる。よって `π₁(M(doily)) = F₁₀`。b₁ = 10（境界行列 rank 経由の独立計算）
  と一致し、K1990 の `M ≃ ∨₁₀S¹` を別経路で裏づける。
- doily だけ分かれる理由：極大 cap は 5-ovoid で、ovoid に含まれない 3-cap が 20 個ある
  （80 → 60）。他の 3 盤では落ちる面がすべて 4 次元以上なので 2 骨格が動かない。

## 限界

- `unknown` は何も主張しない。本項の 8 判定はすべて `trivial` か `free`（証明）。
- 盤は 4 つだけ。`W(3,4)`、`H(3,9)`、双対盤の spread 複体 Σ/P は未計算。
- 自由群の階数は 2 骨格の b₁ に等しい（`H₁ = π₁^{ab}` と b₁ = 10 の一致で確認）。
