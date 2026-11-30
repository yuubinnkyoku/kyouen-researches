---
id: K1477
title: "W(3,5) の K(s) ラダー — τ ∈ {28,29} と最大 partial ovoid ∈ [18,25]、LP/θ 上界は q²+1 で飽和し役に立たない"
kind: computation
status: computed
topics: [geometry, maximum-safe, search-methods, statistics]
aliases:
- K(s) ladder of W(3,5)
- blocking number of W(3,5) is 28 or 29
- LP and theta bounds saturate at q^2+1
relations:
- type: related
  target: K1476
  note: m-ovoid の完全国勢（s=2,3,4,6 の天井達成はこれで確定）
- type: related
  target: K1472
  note: 天井 s(q²+1) の達成条件（CIS）
- type: depends_on
  target: K1465
  note: 奇 q の古典的下界 τ > q²+1+(q−1)/3
- type: related
  target: K1475
  note: モーメント筛と LP/GF(2) が決着しないこと
artifacts:
- path: research/experiments/w35-movoid-class-20261201/independent_ladder5/result.json
  role: data
  note: ラダー、18 点 partial ovoid の証明書、29 点ブロッキング集合、τ=27 の結合則
- path: research/experiments/w35-close-k1-tau-20261201/independent_lpbound/result.json
  role: verifier
  note: LP・Lovasz theta・ブロッキング LP がすべて q²+1 に飽和することの証明
- path: research/experiments/w35-close-k1-tau-20261201/output/w35_ladder_bounds_check.json
  role: data
  note: 18 点証明書のヒストグラム {0:48,1:108}、余剰 6、Hoffman 上界 26 の検証
scope: W(3,5) = GQ(5,5)（156 点、156 直線、各直線 6 点）の K(s) = max{|S| 全直線で高々 s 点} の全ラダー、ブロッキング数 τ、最大 partial ovoid、および LP/θ 上界の飽和。
evidence: 天井 s(q²+1) の達成は全直線がちょうど s 点を含むことと同値なので、m-ovoid の完全国勢（K1476: m=0,2,3,4,6 が存在、m=1,5 は不存在）から s=0,2,3,4,6 は確定。残る s=1 は 18 点の明示 partial ovoid（直線ヒストグラム {0:48,1:108}）で K(1) ≥ 18、Hoffman 上界 26 から 26 点 ovoid 非存在を用いて K(1) ≤ 25。s=5 は K(5) = 156 − τ で、τ ≤ 29 は明示的な 29 点ブロッキング集合、τ ≥ 28 は奇 q の古典的下界 τ > q²+1+(q−1)/3 = 27.33 から従う。LP（直線制約付き独立集合）と Lovasz θ はどちらも q²+1 = 26 に飽和し、K(1) 側では上界として緩すぎ（真値 ~18 に対し 26）、τ 側では下界として緩すぎる（真値 28 か 29 に対し 26）。
---

# W(3,5) の K(s) ラダー

## ラダー

| s | 天井 26s | K(s) | 達成 | 根拠 |
|---:|---:|---|---|---|
| 0 | 0 | **0** | ✓ | 空集合 |
| 1 | 26 | **[18, 25]** | ✗ | 18 点証明書・Hoffman 25 |
| 2 | 52 | **52** | ✓ | 4,950,000 個の 2-ovoid |
| 3 | 78 | **78** | ✓ | 605,800,000 個の 3-ovoid |
| 4 | 104 | **104** | ✓ | 3-ovoid の補集合 |
| 5 | 130 | **{127, 128}** | ✗ | `156 − τ`、`τ ∈ {28,29}` |
| 6 | 156 | **156** | ✓ | 全点集合 |

## τ（ブロッキング数）は 28 か 29

- `τ ≥ 28`: 奇 q の古典的下界 `τ > q²+1+(q−1)/3 = 27.33`（K1465 の文献整理）。
  `τ = 27` はこの下界に反するので、以前の「27 も可能」という評価は**誤り**だった。
- `τ ≤ 29`: 明示的な 29 点ブロッキング集合（直線交差 `{1:145, 2:5, 3:5, 4:1}`）。
- 追加の構造（K1474 の結合則の q=5 版）: `|C| = 27` なら余剰 6 から共線対がちょうど 6 個、
  各対の片端を除くとサイズ 21 以上の partial ovoid が残る。τ=27 は既に古典下界で否定されるが、
  この結合則は「`K(1) ≤ 20` なら `τ ≥ 28`」という別ルートも与える。

## 最大 partial ovoid は [18, 25]

- 下界 18: 明示証明書（全直線で高々 1 点、ちょうど 108 = 6·18 直線が 1 点）。
  ランダム貪欲＋2-swap 局所探索 300k 回がすべて 18 で頭打ち、W(3,3) では既知の 7 を再現。
- 上界 25: Hoffman `α ≤ 156·6/(30+6) = 26`、`α = 26` は 26 点 ovoid を要求するが存在しない。

## LP と θ は q²+1 で飽和する（負の結果）

| q | K(1) 既知 | LP_A | θ | τ 既知 | LP_C |
|---:|---:|---:|---:|---:|---:|
| 2 | 5 | 5 | 5 | 5 | 5 |
| 3 | 7 | 10 | 10 | 11 | 10 |
| 4 | 17 | 17 | 17 | 17 | 17 |
| 5 | [18,25] | 26 | 26 | {28,29} | 26 |

- 直線制約付き LP・Lovasz θ・ブロッキング LP の**すべてが `q²+1` に一致**する。
  偶数 q では ovoid が存在するのでタイト、奇数 q では厳密に緩い。
- したがって **W(3,5) の K(1) と τ を LP/θ で閉じることは原理的に不可能**。
  必要なのはカット（奇閉路・パリティ、fractional ovoid）、Sherali–Adams/Lasserre 持ち上げ、
  あるいは別の重み付き構造での θ。

## 限界

- `K(1)` は [18,25]、`τ` は {28,29} で未確定。決着には上記の強化された上界が必要。
- `K(5) = 156 − τ` なので `K(5) ∈ {127,128}`、これも τ 待ち。
