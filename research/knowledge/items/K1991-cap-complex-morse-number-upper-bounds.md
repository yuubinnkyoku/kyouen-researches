---
id: K1991
title: "cap 複体の Morse 数上界（doily 以外の 3 盤 6 複体）— 完全 matching は見つからず、W(3,3) は (1,0,43,297,405,354,116)、H(3,4) は (1,31,422,2334,5310,4144,1141,0,0)"
kind: computation
status: computed
topics: [geometry]
aliases:
- Morse numbers of the cap complexes
- upper bounds on the number of critical cells
relations:
- type: depends_on
  target: K1900
  note: 照合に使う Betti 数（4 盤）を与える。Morse 不等式の右辺
- type: related
  target: K1990
  note: 同じ engine による完全証明の側。本項目はその残り 6 複体の上界
artifacts:
- path: research/experiments/cap-complex-morse-20261210/output/morse.json
  role: data
  note: 8 複体の critical vector・対の数・repair 回数・探索予算・再ラベル検査回数
- path: research/experiments/cap-complex-morse-20261210/morse.py
  role: solver
  note: default facet + repair + augmentation。各挿入で acyclicity を再検査する
---

## 内容

`K1900` の Betti 数を持つ 4 盤について、cap 複体 `Δ` と最大 cap 複体 `M` の
計 8 複体に acyclic matching を構成し、得られた critical vector（Morse 数）を
記録した。`K1990` の 2 複体（doily）は完全、残り 6 複体は完全に到達していない。

| 盤 | 複体 | critical vector | Betti | 完全 |
|---|---|---|---|---|
| GQ(2,4) | `Δ` | 1, 2, 12, 12, 28, 0 | 1, 0, 0, 0, 26, 0 | no |
| GQ(2,4) | `M` | 1, 1, 7, 196, 0, 0 | 1, 0, 0, 190, 0, 0 | no |
| W(3,3) | `Δ` | 1, 0, 43, 297, 405, 354, 116 | 1, 0, 0, 89, 1, 0, 1 | no |
| W(3,3) | `M` | 1, 0, 48, 205, 396, 359, 123 | 1, 0, 1, 0, 1, 0, 1 | no |
| H(3,4) | `Δ` | 1, 31, 422, 2334, 5310, 4144, 1141, 0, 0 | 1, 0, 0, 0, 387, 24, 1, 0, 0 | no |
| H(3,4) | `M` | 1, 31, 474, 3281, 1527, 582, 97, 0, 0 | 1, 0, 0, 1796, 0, 0, 0, 0, 0 | no |

全ての行で Morse 不等式 `cᵢ ≥ βᵢ` と Euler 恒等式
`Σ(-1)ⁱcᵢ = Σ(-1)ⁱfᵢ` が成立する。この 2 つは matching が壊れていれば落ちる
ゲートで、構成時・driver・テストの 3 箇所で検査している。ただし Euler 恒等式は
妥当な matching なら各対が `(-1)^d + (-1)^{d+1} = 0` を寄与するため自動的に成り立つ。
実際に効くゲートは `validate`（対が face で codim 1・重複なし）と `acyclic` である。

## 読み方

- 各行の `cᵢ` は **上界** である。完全 matching が存在しないとは主張しない。
  より良い matching があれば `cᵢ` は下がり、`βᵢ` まで下がれば homotopy type が
  確定する。
- `GQ(2,4)/M` が最も近い: 3 次元で 196 対 190、余剰は 1・2 次元に 8 個。
  完全化には Morse 微分を計算して `±1` の対を消す cancellation が必要で、
  本実験には実装していない。
- exploration budget は複体の面数で決めている（≤5,000 面: 1,200 挿入、
  ≤50,000 面: 120 挿入、それ以上: 0）。この予算は artifact に記録した。
- `W(3,4)` は `K1900` と同じ理由で対象外（最小 5 層だけで 2,487,797 面）。

## 検証

- artifact は canonical JSON で、2 回の実行が byte 一致（sha256 `cb8d8787…`）。
- `verify_certificate` が face list から critical 数・対の数・Euler を再導出し、
  driver がそれを報告値と突き合わせてから artifact に書く。
- 頂点ラベルを変えた再計算でも、acyclic になった生存者だけが同じゲートを満たす。
  試行回数は複体あたり 12 回（面数 50,000 超では 3 回）で、artifact の
  `relabellings_trials` が試行、`relabellings_checked` が生存者の数である
  （生存者は 1〜4 程度で、大半のラベル替えは巡回になる）。

## 限界

- 有限計算であり、探索の非最適性を含む。`cᵢ` を Betti 数と混同してはならない。
- 単体複体の homotopy type はこの 6 複体では未確定。
